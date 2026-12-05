"""Check the official templates: every file listed in templates.json, its format and graph shape.

    python scripts/check_templates.py

Each file in workflows/ is a Sonara Flow workflow file (format "sonara-flow", format_version 1) listed in
templates.json with its registry id and tags, and named in the README. Each file in profiles/ is a portable
monitoring profile (format "sonara-collection-profile", format_version 1; the registry's template kind
``collection_profile``) listed under ``profiles`` the same way. The format and graph checks are the same as
Sonara-Registry's scripts/check_registry.py (check_workflow), so a template that passes here passes there; keep the
two in step. Sonara itself checks the node types and their settings against its catalogue:

    cd ../Sonara/server && uv run python -m sonara.services.flow.portable ../../Sonara-Templates/workflows/*.json

Standard library only.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
ID = re.compile(r"^[a-z0-9][a-z0-9-]*(\.[a-z0-9][a-z0-9-]*)+$")
SEMVER = re.compile(r"^(\d+)\.(\d+)\.(\d+)(?:[-+][0-9A-Za-z.-]+)?$")
WORKFLOW_KEYS = {"format", "format_version", "name", "description", "version", "author", "min_sonara", "scope",
                 "graph", "options", "requires", "needs_setup"}  # fmt: skip
NODE_ID = re.compile(r"^[A-Za-z0-9_-]{1,64}$")
NODE_TYPE = re.compile(r"^[a-z][a-z0-9_]*(\.[a-z0-9][a-z0-9_-]*)+$")
PROFILE_KEYS = {"format", "format_version", "name", "description", "version", "author", "min_sonara", "settings"}
UUID = re.compile(r"^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$")
MAX_NODES, MAX_EDGES, MAX_GRAPH_BYTES, MAX_WORKFLOW_BYTES = 300, 600, 1024 * 1024, 2 * 1024 * 1024


def _strings(value: Any, depth: int = 0) -> list[str]:
    if depth > 30:
        return []
    if isinstance(value, str):
        return [value]
    if isinstance(value, list):
        return [s for item in value for s in _strings(item, depth + 1)]
    if isinstance(value, dict):
        return [s for item in value.values() for s in _strings(item, depth + 1)]
    return []


def _cycle(nodes: set[str], edges: list[tuple[str, str]]) -> bool:
    following: dict[str, list[str]] = {n: [] for n in nodes}
    for source, target in edges:
        following[source].append(target)
    state: dict[str, int] = {}
    for start in nodes:
        if state.get(start):
            continue
        stack = [(start, iter(following[start]))]
        state[start] = 1
        while stack:
            current, children = stack[-1]
            child = next(children, None)
            if child is None:
                state[current] = 2
                stack.pop()
            elif state.get(child) == 1:
                return True
            elif not state.get(child):
                state[child] = 1
                stack.append((child, iter(following[child])))
    return False


def check_workflow(where: str, flow: Any) -> list[str]:
    """A Sonara Flow workflow file: its format, and its graph's shape (ids, connections, a trigger, no loops,
    limits, no secrets or ids of someone's server)."""
    if not isinstance(flow, dict):
        return [f"{where}: a workflow file (a JSON object)"]
    problems = []
    if flow.get("format") != "sonara-flow":
        problems.append(f'{where}.format: "sonara-flow"')
    if flow.get("format_version") != 1:
        problems.append(f"{where}.format_version: 1")
    unknown = sorted(set(flow) - WORKFLOW_KEYS)
    if unknown:
        problems.append(f"{where}: unknown keys {', '.join(unknown)}")
    if not isinstance(flow.get("name"), str) or not flow["name"].strip() or len(flow["name"]) > 200:
        problems.append(f"{where}.name: 1 to 200 characters")
    if flow.get("scope", "personal") not in ("personal", "system"):
        problems.append(f"{where}.scope: personal or system")
    for key in ("version", "min_sonara"):
        if flow.get(key) is not None and not SEMVER.fullmatch(str(flow[key])):
            problems.append(f"{where}.{key}: a version like 1.2.3")
    if not isinstance(flow.get("options", {}), dict):
        problems.append(f"{where}.options: an object")
    requires = flow.get("requires", {})
    if (
        not isinstance(requires, dict)
        or not isinstance(requires.get("permissions", []), list)
        or not all(isinstance(m, dict) and ID.fullmatch(str(m.get("id", ""))) for m in requires.get("modules", []))
    ):
        problems.append(f"{where}.requires: {{permissions: [...], modules: [{{id, version}}]}}")
    try:
        if len(json.dumps(flow, separators=(",", ":")).encode("utf-8")) > MAX_WORKFLOW_BYTES:
            problems.append(f"{where}: larger than 2 MB")
    except (TypeError, ValueError):
        problems.append(f"{where}: values that aren't JSON")
    graph = flow.get("graph")
    if not isinstance(graph, dict):
        return [*problems, f"{where}.graph: an object"]
    if graph.get("schema") != 1:
        problems.append(f"{where}.graph.schema: 1")
    if len(json.dumps(graph, separators=(",", ":")).encode("utf-8")) > MAX_GRAPH_BYTES:
        problems.append(f"{where}.graph: larger than 1 MB")
    nodes, edges = graph.get("nodes"), graph.get("edges")
    if not isinstance(nodes, list) or not isinstance(edges, list):
        return [*problems, f"{where}.graph: nodes and edges lists"]
    for key in ("groups", "notes", "variables"):
        if not isinstance(graph.get(key, []), list):
            problems.append(f"{where}.graph.{key}: a list")
    if len(nodes) > MAX_NODES or len(edges) > MAX_EDGES:
        problems.append(f"{where}.graph: at most {MAX_NODES} nodes and {MAX_EDGES} connections")
    types: dict[str, str] = {}
    for n, node in enumerate(nodes):
        here = f"{where}.graph.nodes[{n}]"
        if not isinstance(node, dict):
            problems.append(f"{here}: an object")
            continue
        node_id, node_type = node.get("id"), node.get("type")
        if not isinstance(node_id, str) or not NODE_ID.fullmatch(node_id):
            problems.append(f"{here}.id: 1-64 letters, digits, - or _")
            continue
        if node_id in types:
            problems.append(f"{here}.id: {node_id} is used twice")
        if not isinstance(node_type, str) or not NODE_TYPE.fullmatch(node_type):
            problems.append(f"{here}.type: a node type like action.playlist.add_track")
        if not isinstance(node.get("config", {}), dict):
            problems.append(f"{here}.config: an object")
        types[node_id] = str(node_type)
    if not any(t.startswith("trigger.") for t in types.values()):
        problems.append(f"{where}.graph: no trigger (every workflow starts with one)")
    links: list[tuple[str, str]] = []
    edge_ids: set[str] = set()
    for n, edge in enumerate(edges):
        here = f"{where}.graph.edges[{n}]"
        if not isinstance(edge, dict) or not NODE_ID.fullmatch(str(edge.get("id", ""))):
            problems.append(f"{here}: an object with an id")
            continue
        if edge["id"] in edge_ids:
            problems.append(f"{here}.id: {edge['id']} is used twice")
        edge_ids.add(edge["id"])
        source, target = edge.get("source"), edge.get("target")
        if source not in types or target not in types:
            problems.append(f"{here}: connects a node that doesn't exist")
            continue
        if source == target:
            problems.append(f"{here}: connects {source} to itself")
            continue
        if types[target].startswith("trigger."):
            problems.append(f"{here}: nothing can connect into the trigger {target}")
        links.append((source, target))
    if _cycle(set(types), links):
        problems.append(f"{where}.graph: the connections form a loop (use For Each or Wait Until to repeat)")
    for n, node in enumerate(nodes):
        if not isinstance(node, dict):
            continue
        texts = _strings(node.get("config", {}))
        if any(t.startswith("enc:v1:") for t in texts):
            problems.append(f"{where}.graph.nodes[{n}]: holds an encrypted secret (export removes them)")
        if any(UUID.fullmatch(t.strip()) for t in texts):
            problems.append(f"{where}.graph.nodes[{n}]: holds an id of someone's server (a UUID)")
    for item in flow.get("needs_setup", []) or []:
        if not isinstance(item, dict) or (item.get("node_id") is not None and item.get("node_id") not in types):
            problems.append(f"{where}.needs_setup: {item!r} names a node that doesn't exist")
    return problems


def check_profile(where: str, profile: Any) -> list[str]:
    """A portable monitoring profile: its format, and settings without ids of someone's server or secrets. Sonara
    checks the settings themselves when the profile is imported."""
    if not isinstance(profile, dict):
        return [f"{where}: a profile file (a JSON object)"]
    problems = []
    if profile.get("format") != "sonara-collection-profile":
        problems.append(f'{where}.format: "sonara-collection-profile"')
    if profile.get("format_version") != 1:
        problems.append(f"{where}.format_version: 1")
    unknown = sorted(set(profile) - PROFILE_KEYS)
    if unknown:
        problems.append(f"{where}: unknown keys {', '.join(unknown)}")
    name = profile.get("name")
    if not isinstance(name, str) or not 0 < len(name.strip()) <= 100:
        problems.append(f"{where}.name: 1 to 100 characters")
    if not profile.get("description") or len(str(profile.get("description"))) > 1000:
        problems.append(f"{where}.description: what it does, at most 1000 characters")
    for key in ("version", "min_sonara"):
        if not SEMVER.fullmatch(str(profile.get(key, ""))):
            problems.append(f"{where}.{key}: a version like 1.0.0")
    settings = profile.get("settings")
    if not isinstance(settings, dict) or not settings:
        problems.append(f"{where}.settings: an object")
    else:
        texts = _strings(settings)
        if any(UUID.fullmatch(t.strip()) for t in texts):
            problems.append(f"{where}.settings: holds an id of someone's server (a UUID)")
        if any(t.startswith("enc:v1:") for t in texts) or {"password", "secret", "token"} & set(_keys(settings)):
            problems.append(f"{where}.settings: holds a secret")
    return problems


def _keys(value: Any, depth: int = 0) -> list[str]:
    if depth > 30:
        return []
    if isinstance(value, dict):
        return [*map(str, value), *(k for item in value.values() for k in _keys(item, depth + 1))]
    if isinstance(value, list):
        return [k for item in value for k in _keys(item, depth + 1)]
    return []


def _check_profiles(root: Path, listing: dict[str, Any], readme: str, ids: set[str]) -> list[str]:
    problems: list[str] = []
    items = listing.get("profiles", [])
    if not isinstance(items, list):
        return ["templates.json: profiles is a list"]
    files: set[str] = set()
    for n, item in enumerate(items):
        where = f"templates.json profiles[{n}]"
        if not isinstance(item, dict):
            problems.append(f"{where}: an object")
            continue
        template_id, file = str(item.get("id", "")), str(item.get("file", ""))
        if (
            not ID.fullmatch(template_id)
            or not template_id.startswith("io.github.open-sonara.profile.")
            or len(template_id) > 64
        ):
            problems.append(f"{where}.id: io.github.open-sonara.profile.<name> (at most 64 characters)")
        if template_id in ids:
            problems.append(f"{where}.id: {template_id} is listed twice")
        ids.add(template_id)
        tags = item.get("tags", [])
        if not isinstance(tags, list) or len(tags) > 10 or any(not isinstance(t, str) or not 0 < len(t) <= 40
                                                               for t in tags):  # fmt: skip
            problems.append(f"{where}.tags: at most 10 tags of 1 to 40 characters")
        if not re.fullmatch(r"profiles/[a-z0-9][a-z0-9-]*\.sonara-collection-profile\.json", file):
            problems.append(f"{where}.file: profiles/<name>.sonara-collection-profile.json")
            continue
        files.add(file)
        try:
            profile = json.loads((root / file).read_text(encoding="utf-8"))
        except (OSError, ValueError):
            problems.append(f"{file}: missing or not valid JSON")
            continue
        problems += check_profile(file, profile)
        if file.removeprefix("profiles/") not in readme:
            problems.append(f"README.md: list {file}")
    if (root / "profiles").is_dir():
        for path in sorted((root / "profiles").glob("*.json")):
            if path.relative_to(root).as_posix() not in files:
                problems.append(f"{path.relative_to(root).as_posix()}: not listed in templates.json")
    return problems


def check_repository(root: Path = ROOT) -> list[str]:
    """templates.json, the files it lists, and the README."""
    problems: list[str] = []
    try:
        listing = json.loads((root / "templates.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return ["templates.json: missing or not valid JSON"]
    readme = (root / "README.md").read_text(encoding="utf-8") if (root / "README.md").exists() else ""
    items = listing.get("templates") if isinstance(listing, dict) else None
    if not isinstance(items, list):
        return ["templates.json: a templates list"]
    ids: set[str] = set()
    files: set[str] = set()
    for n, item in enumerate(items):
        where = f"templates.json templates[{n}]"
        if not isinstance(item, dict):
            problems.append(f"{where}: an object")
            continue
        template_id, file = str(item.get("id", "")), str(item.get("file", ""))
        if (
            not ID.fullmatch(template_id)
            or not template_id.startswith("io.github.open-sonara.")
            or len(template_id) > 64
        ):
            problems.append(f"{where}.id: io.github.open-sonara.<name> (at most 64 characters)")
        if template_id in ids:
            problems.append(f"{where}.id: {template_id} is listed twice")
        ids.add(template_id)
        tags = item.get("tags", [])
        if (
            not isinstance(tags, list)
            or len(tags) > 10
            or any(not isinstance(t, str) or not 0 < len(t) <= 40 for t in tags)
        ):
            problems.append(f"{where}.tags: at most 10 tags of 1 to 40 characters")
        if not re.fullmatch(r"workflows/[a-z0-9][a-z0-9-]*\.sonara-flow\.json", file):
            problems.append(f"{where}.file: workflows/<name>.sonara-flow.json")
            continue
        files.add(file)
        try:
            flow = json.loads((root / file).read_text(encoding="utf-8"))
        except (OSError, ValueError):
            problems.append(f"{file}: missing or not valid JSON")
            continue
        problems += check_workflow(file, flow)
        if isinstance(flow, dict):
            if len(str(flow.get("name", ""))) > 100 or len(str(flow.get("description") or "")) > 1000:
                problems.append(f"{file}: a template's name is at most 100 characters, its description 1000")
            if not flow.get("description"):
                problems.append(f"{file}: describe what it does (description)")
        if file.removeprefix("workflows/") not in readme:
            problems.append(f"README.md: list {file}")
    for path in sorted((root / "workflows").glob("*.json")):
        if path.relative_to(root).as_posix() not in files:
            problems.append(f"{path.relative_to(root).as_posix()}: not listed in templates.json")
    problems += _check_profiles(root, listing, readme, ids)
    return problems


def main() -> int:
    problems = check_repository()
    for problem in problems:
        print(problem, file=sys.stderr)
    print(f"{len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
