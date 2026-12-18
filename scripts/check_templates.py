"""Check the official templates: every file listed in templates.json, its format and graph shape.

    python scripts/check_templates.py

Each file in workflows/ is a Sonara Flow workflow file (format "sonara-flow", format_version 1) listed in
templates.json with its registry id and tags, and named in the README. Each file in profiles/ is a portable
monitoring profile (format "sonara-collection-profile", format_version 1; the registry's template kind
``collection_profile``) listed under ``profiles`` the same way. Each file in plans/ is a Sonara Migration plan
preset (format "sonara-migration-plan", format_version 1; the template kind ``migration_plan``) listed under
``plans``: categories, modes and policies Sonara knows, and never a credential, an address, a path or an id of someone's
server (the rules of Sonara's services/migrate/templates.py). Each file in covers/ is a cover design for Sonara Blend:
a whole template of the registry's kind ``blend_artwork`` (Sonara 1.14.0 and later) listed under ``covers``, whose
``content`` is the design file Sonara reads (format "sonara.blend_artwork", version 1: layout, pictures, colors and
the name, never code, pictures or addresses), checked with the rules of Sonara's services/templates.py and
services/blend/cover.py. The format and graph checks are the same as Sonara-Registry's scripts/check_registry.py
(check_workflow, check_profile, check_migration_plan, check_cover), so a template that passes here passes there; keep
the two in step. Sonara itself checks the node types and their settings against its catalogue:

    cd ../Sonara/server && uv run python -m sonara.services.flow.portable ../../Sonara-Templates/workflows/*.json

Standard library only.
"""

from __future__ import annotations

import json
import re
import sys
import unicodedata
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


# Sonara Migration plan presets (format "sonara-migration-plan", format_version 1; the template kind
# ``migration_plan``). The same rules as Sonara's services/migrate/templates.py validate_plan_template: keep in step.
PLAN_FILE_KEYS = {"format", "format_version", "name", "description", "version", "author", "min_sonara", "plan"}
PLAN_KEYS = {"adapters", "mode", "categories", "media_mode", "matching", "metadata_policy", "playlist_conflict",
             "automation_policy", "sync"}  # fmt: skip
PLAN_CATEGORIES = ("users", "media", "storage", "library", "metadata", "artwork", "tags", "playlists",
                   "smart_playlists", "favorites", "ratings", "follows", "play_counts", "history", "wishlist",
                   "collections", "monitoring", "quality_profiles", "automation", "lyrics", "music_videos",
                   "preferences", "settings")  # fmt: skip
PLAN_CATEGORY_KEYS = {"enabled", "media_mode", "conflict", "options"}
MEDIA_MODES = ("zero_copy", "read_only", "copy", "move", "metadata_only", "reference_only", "cloud")
PLAYLIST_CONFLICTS = ("separate", "merge", "append", "replace", "skip", "ask")
METADATA_POLICIES = ("preserve", "prefer_source", "prefer_verified", "fill_missing", "merge_compatible",
                     "prefer_providers", "ask")  # fmt: skip
ADAPTER = re.compile(r"^(?:[a-z][a-z0-9_]{1,40}|module:[a-z0-9][a-z0-9.-]{1,80}:[a-z0-9_-]{1,64})$")
# keys that hold secrets or one server's things (compared lower case; also as a "_suffix")
PLAN_FORBIDDEN_KEYS = ("password", "passwd", "secret", "token", "access_token", "refresh_token", "api_key", "apikey",
                       "credential", "credentials", "cookie", "session", "authorization", "auth", "private_key",
                       "access_key", "secret_key", "salt", "url", "base_url", "uri", "host", "hostname", "path",
                       "paths", "user_id", "user_ids", "owner_id", "source_id", "source_user_id", "users",
                       "user_mappings", "path_mappings", "library_root_id", "workflow_ids", "email", "username")  # fmt: skip
_URL = re.compile(r"[a-z][a-z0-9+.-]*://", re.IGNORECASE)
_USERINFO = re.compile(r"^[^\s/@:]+(?::[^\s/@]*)?@[^\s/@]+\.[^\s/@]+", re.IGNORECASE)
_WWW = re.compile(r"(?:^|\s)www\.[a-z0-9-]+\.", re.IGNORECASE)
_ABSOLUTE = re.compile(r"^(?:/|~[/\\]|[a-z]:[\\/]|\\\\)", re.IGNORECASE)
_ANY_UUID = re.compile(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}", re.IGNORECASE)
_JWT = re.compile(r"eyJ[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}")
_TOKENISH = re.compile(r"^[A-Za-z0-9_\-+/=.]{32,}$")


def _plan_scan(value: Any, where: str, problems: list[str], depth: int = 0) -> None:
    """Refuse anything that could carry a secret, an address, a path or an id."""
    if depth > 12:
        problems.append(f"{where}: nested too deeply")
        return
    if isinstance(value, dict):
        for key, item in value.items():
            lowered = str(key).lower()
            if any(lowered == bad or lowered.endswith(f"_{bad}") for bad in PLAN_FORBIDDEN_KEYS):
                problems.append(f"{where}.{key}: plan templates never hold credentials, addresses, paths or accounts")
                continue
            _plan_scan(item, f"{where}.{key}", problems, depth + 1)
        return
    if isinstance(value, list):
        for index, item in enumerate(value[:500]):
            _plan_scan(item, f"{where}.{index}", problems, depth + 1)
        return
    if not isinstance(value, str):
        return
    text = value.strip()
    if text.startswith("enc:"):
        problems.append(f"{where}: holds an encrypted secret")
    elif _URL.search(text) or _WWW.search(text) or _USERINFO.search(text):
        problems.append(f"{where}: holds an address (plan templates never name a server)")
    elif _ABSOLUTE.search(text):
        problems.append(f"{where}: holds a file path (paths are chosen when the plan is used)")
    elif _ANY_UUID.search(text):
        problems.append(f"{where}: holds an id of someone's server (a UUID)")
    elif _JWT.search(text) or (_TOKENISH.fullmatch(text) and not text.replace("_", "").isalpha()):
        problems.append(f"{where}: looks like a token or key")


def check_plan(where: str, data: Any) -> list[str]:
    """A Sonara Migration plan preset: its format, the plan's categories, modes and policies, and nothing that could
    carry a credential, an address, a path or an id of someone's server. Sonara checks it again (and the
    categories against the source and the person) when someone uses it."""
    if not isinstance(data, dict):
        return [f"{where}: a plan file (a JSON object)"]
    problems: list[str] = []
    if data.get("format") != "sonara-migration-plan":
        problems.append(f'{where}.format: "sonara-migration-plan"')
    if data.get("format_version") != 1:
        problems.append(f"{where}.format_version: 1")
    unknown = sorted(set(data) - PLAN_FILE_KEYS)
    if unknown:
        problems.append(f"{where}: unknown keys {', '.join(unknown)}")
    name = data.get("name")
    if not isinstance(name, str) or not 0 < len(name.strip()) <= 100:
        problems.append(f"{where}.name: 1 to 100 characters")
    if not data.get("description") or len(str(data.get("description"))) > 1000:
        problems.append(f"{where}.description: what it does, at most 1000 characters")
    for key in ("version", "min_sonara"):
        if not SEMVER.fullmatch(str(data.get(key, ""))):
            problems.append(f"{where}.{key}: a version like 1.10.0")
    try:
        if len(json.dumps(data, separators=(",", ":")).encode("utf-8")) > 64 * 1024:
            problems.append(f"{where}: larger than 64 KB")
    except (TypeError, ValueError):
        problems.append(f"{where}: values that aren't JSON")
    _plan_scan({k: v for k, v in data.items() if k != "plan"}, where, problems)
    plan = data.get("plan")
    if not isinstance(plan, dict):
        return [*problems, f"{where}.plan: an object with the plan's settings"]
    # category names are checked against the list below ("users" is the accounts category, not an account)
    _plan_scan({k: v for k, v in plan.items() if k != "categories"}, f"{where}.plan", problems)
    if isinstance(plan.get("categories"), dict):
        for category, item in plan["categories"].items():
            _plan_scan(item, f"{where}.plan.categories.{category}", problems)
    unknown = sorted(set(plan) - PLAN_KEYS)
    if unknown:
        problems.append(f"{where}.plan: unknown keys {', '.join(unknown)}")
    adapters = plan.get("adapters", [])
    if not isinstance(adapters, list) or len(adapters) > 20 or not all(
            isinstance(a, str) and ADAPTER.fullmatch(a) for a in adapters):  # fmt: skip
        problems.append(f"{where}.plan.adapters: a list of source types (plex, subsonic, lidarr …)")
    if plan.get("mode", "simple") not in ("simple", "advanced"):
        problems.append(f"{where}.plan.mode: simple or advanced")
    if plan.get("media_mode") is not None and plan["media_mode"] not in MEDIA_MODES:
        problems.append(f"{where}.plan.media_mode: one of {', '.join(MEDIA_MODES)}")
    if plan.get("playlist_conflict", "separate") not in PLAYLIST_CONFLICTS:
        problems.append(f"{where}.plan.playlist_conflict: one of {', '.join(PLAYLIST_CONFLICTS)}")
    if not isinstance(plan.get("matching", {}), dict):
        problems.append(f"{where}.plan.matching: an object")
    categories = plan.get("categories")
    enabled = False
    if not isinstance(categories, dict):
        problems.append(f"{where}.plan.categories: an object of categories")
        categories = {}
    for category, item in categories.items():
        here = f"{where}.plan.categories.{category}"
        if category not in PLAN_CATEGORIES:
            problems.append(f"{here}: unknown category")
            continue
        if isinstance(item, bool):
            item = {"enabled": item}
        if not isinstance(item, dict):
            problems.append(f"{here}: an object ({{enabled, options}})")
            continue
        unknown = sorted(set(item) - PLAN_CATEGORY_KEYS)
        if unknown:
            problems.append(f"{here}: unknown keys {', '.join(unknown)}")
        enabled = enabled or bool(item.get("enabled", True))
        if not isinstance(item.get("options", {}), dict):
            problems.append(f"{here}.options: an object")
        if item.get("media_mode") is not None and item["media_mode"] not in MEDIA_MODES:
            problems.append(f"{here}.media_mode: one of {', '.join(MEDIA_MODES)}")
        if item.get("conflict") is not None and item["conflict"] not in PLAYLIST_CONFLICTS:
            problems.append(f"{here}.conflict: one of {', '.join(PLAYLIST_CONFLICTS)}")
    if not enabled:
        problems.append(f"{where}.plan.categories: enable at least one kind of data")
    policy = plan.get("automation_policy", {})
    if not isinstance(policy, dict) or set(policy) - {"mode"} or policy.get("mode", "suppress") not in (
            "suppress", "defer"):  # fmt: skip
        problems.append(f"{where}.plan.automation_policy: suppress or defer (automations on imported data are only "
                        "allowed when a migration is approved)")  # fmt: skip
    metadata = plan.get("metadata_policy", {})
    if not isinstance(metadata, dict) or metadata.get("mode", "preserve") not in METADATA_POLICIES or any(
            v not in METADATA_POLICIES for v in dict(metadata.get("fields") or {}).values()):  # fmt: skip
        problems.append(f"{where}.plan.metadata_policy: modes from {', '.join(METADATA_POLICIES)}")
    sync = plan.get("sync", {})
    if not isinstance(sync, dict) or sync.get("mode", "manual") not in ("manual", "scheduled") or (
            sync.get("mode") == "scheduled" and not (isinstance(sync.get("interval_hours", 24), int)
                                                      and 1 <= sync.get("interval_hours", 24) <= 720)):  # fmt: skip
        problems.append(f"{where}.plan.sync: {{mode: manual}} or {{mode: scheduled, interval_hours: 1 to 720}}")
    return problems


# Sonara Blend cover designs (Sonara 1.14.0, Phase 42; the template kind ``blend_artwork``). A file in covers/ is the
# whole template (Sonara's services/templates.py TemplateManifest); its content is a design file (cover.py parse and
# Design, read strictly: a number in quotes or 4.0 for 4 is refused). Keep in step with Sonara and check_registry.py.
TEMPLATE_KEYS = {"id", "type", "kind", "name", "version", "author", "license", "description", "sonara_api_version",
                 "minimum_sonara_version", "maximum_sonara_version", "tags", "content"}  # fmt: skip
COVER_LICENSE, COVER_MIN_SONARA = "AGPL-3.0-or-later", (1, 14, 0)  # Blend's covers came with Sonara 1.14.0
DESIGN_FORMAT, DESIGN_VERSION, DESIGN_MAX_BYTES = "sonara.blend_artwork", 1, 16 * 1024
DESIGN_FILE_KEYS = {"format", "version", "name", "description", "design"}
COLOR = re.compile(r"^#[0-9a-fA-F]{6}$")
# each part of a design: its fields, with the choices (a tuple), the whole numbers (a range) or the kind of value it
# takes, and its default
DESIGN_PARTS: dict[str, dict[str, tuple[Any, Any]]] = {
    "layout": {"kind": (("grid", "row", "circles", "plain"), "grid"), "tiles": (range(1, 17), 4),
               "gap": (range(0, 61), 0), "margin": (range(0, 201), 0), "radius": (range(0, 101), 0)},
    "gradient": {"source": (("covers", "genre", "participants", "fixed"), "covers"), "colors": (list, []),
                 "angle": (range(0, 360), 135), "shade": (range(0, 101), 60)},
    "text": {"show": (bool, True), "position": (("top", "middle", "bottom"), "bottom"),
             "align": (("left", "center", "right"), "left"), "size": (("small", "medium", "large"), "medium"),
             "color": (COLOR, "#ffffff")},
}  # fmt: skip
DESIGN_SOURCES, MAX_DESIGN_SOURCES, MAX_DESIGN_COLORS = ("covers", "artists", "initials"), 3, 4


def _line(value: str) -> str:
    """Text on one line, as Sonara keeps a design's name (control characters and other spaces as spaces)."""
    return " ".join("".join(" " if unicodedata.category(c)[0] in "CZ" else c for c in value).split())


def _design_part(where: str, name: str, value: Any) -> tuple[dict[str, Any], list[str]]:
    """One part of a design (layout, gradient or text) with its defaults filled in, and what's wrong with it."""
    fields = DESIGN_PARTS[name]
    if not isinstance(value, dict):
        return {k: default for k, (_, default) in fields.items()}, [f"{where}.{name}: an object"]
    problems = [f"{where}.{name}.{k}: unknown field" for k in value if k not in fields]
    out: dict[str, Any] = {}
    for key, (rule, default) in fields.items():
        item, at = value.get(key, default), f"{where}.{name}.{key}"
        out[key] = item
        if isinstance(rule, tuple):
            if not isinstance(item, str) or item not in rule:
                problems.append(f"{at}: one of {', '.join(rule)}")
        elif isinstance(rule, range):
            if type(item) is not int or item not in rule:
                problems.append(f"{at}: a whole number from {rule.start} to {rule.stop - 1}")
        elif rule is bool:
            if not isinstance(item, bool):
                problems.append(f"{at}: true or false")
        elif rule is COLOR:
            if not isinstance(item, str) or not COLOR.fullmatch(item):
                problems.append(f"{at}: a color like #1d4ed8")
        elif not isinstance(item, list) or len(item) > MAX_DESIGN_COLORS or not all(
                isinstance(c, str) and COLOR.fullmatch(c) for c in item):  # fmt: skip
            problems.append(f"{at}: at most {MAX_DESIGN_COLORS} colors like #1d4ed8")
    return out, problems


def check_design(where: str, content: Any) -> list[str]:
    """A Blend cover design file (the content of a ``blend_artwork`` template): the rules of Sonara's cover.parse and
    its Design, so a design that passes here is one Sonara reads."""
    if not isinstance(content, dict):
        return [f"{where}: a Blend cover file (a JSON object)"]
    try:
        size = len(json.dumps(content, separators=(",", ":"), ensure_ascii=False).encode("utf-8"))
    except (TypeError, ValueError, RecursionError):
        return [f"{where}: values that aren't JSON"]
    if size > DESIGN_MAX_BYTES:
        return [f"{where}: a cover design is at most {DESIGN_MAX_BYTES // 1024} KB"]
    if content.get("format") != DESIGN_FORMAT:
        return [f'{where}.format: "{DESIGN_FORMAT}"']
    version = content.get("version")
    if isinstance(version, bool) or not isinstance(version, int) or not 1 <= version <= DESIGN_VERSION:
        return [f"{where}.version: {DESIGN_VERSION} (the format's version)"]
    problems = [f"{where}.{k}: unknown field" for k in sorted(set(content) - DESIGN_FILE_KEYS)]
    name = content.get("name")
    if not isinstance(name, str) or not 0 < len(_line(name)) <= 100:
        problems.append(f"{where}.name: 1 to 100 characters")
    description = content.get("description", "")
    if not isinstance(description, str) or len(description) > 1000:
        problems.append(f"{where}.description: text of at most 1000 characters")
    design = content.get("design")
    if not isinstance(design, dict):
        return [*problems, f"{where}.design: an object (layout, sources, gradient, text)"]
    here = f"{where}.design"
    problems += [f"{here}.{k}: unknown field" for k in design if k not in (*DESIGN_PARTS, "sources")]
    parts: dict[str, dict[str, Any]] = {}
    for part in DESIGN_PARTS:
        parts[part], wrong = _design_part(here, part, design.get(part, {}))
        problems += wrong
    sources = design.get("sources", ["covers"])
    if not isinstance(sources, list) or len(sources) > MAX_DESIGN_SOURCES or not all(
            isinstance(s, str) and s in DESIGN_SOURCES for s in sources):  # fmt: skip
        problems.append(f"{here}.sources: at most {MAX_DESIGN_SOURCES} of {', '.join(DESIGN_SOURCES)}")
        sources = None
    if problems:
        return problems
    layout, gradient, text = parts["layout"], parts["gradient"], parts["text"]
    if (gradient["source"] == "fixed") != bool(gradient["colors"]):
        problems.append(f"{here}.gradient: colors belong to the source fixed, which needs at least one")
    if sources is not None:
        if len(set(sources)) != len(sources):
            problems.append(f"{here}.sources: each one once")
        if (layout["kind"] == "plain") == bool(sources):
            problems.append(f"{here}.sources: at least one, and none for the layout plain")
    if layout["kind"] == "circles" and text["show"] and text["position"] == "middle":
        problems.append(f"{here}.text.position: top or bottom with the layout circles")
    return problems


def check_cover(where: str, data: Any, template_id: str | None = None) -> list[str]:
    """An official cover design: the whole ``blend_artwork`` template as Sonara's services/templates.py reads it
    (fields, lengths, versions), for Sonara 1.14.0 or later, with the design file as its content (:func:`check_design`),
    whose name and description are the template's. ``template_id``: the id templates.json lists it under."""
    if not isinstance(data, dict):
        return [f"{where}: a template (a JSON object)"]
    problems = [f"{where}.{k}: unknown field" for k in sorted(set(data) - TEMPLATE_KEYS)]
    text = {k: v.strip() if isinstance(v, str) else v for k, v in data.items()}  # Sonara trims texts
    if not isinstance(text.get("id"), str) or not ID.fullmatch(text["id"]) or len(text["id"]) > 64:
        problems.append(f"{where}.id: a reverse-DNS style id of at most 64 characters")
    elif template_id is not None and text["id"] != template_id:
        problems.append(f"{where}.id: {text['id']}, but templates.json lists it as {template_id}")
    if text.get("type", "template") != "template":
        problems.append(f'{where}.type: "template"')
    if text.get("kind") != "blend_artwork":
        problems.append(f'{where}.kind: "blend_artwork"')
    if not isinstance(text.get("name"), str) or not 0 < len(text["name"]) <= 100:
        problems.append(f"{where}.name: 1 to 100 characters")
    if not isinstance(text.get("description"), str) or not 0 < len(text["description"]) <= 1000:
        problems.append(f"{where}.description: what it looks like, at most 1000 characters")
    for key, most in (("author", 200), ("license", 64)):
        if not isinstance(text.get(key, ""), str) or len(text.get(key, "")) > most:
            problems.append(f"{where}.{key}: at most {most} characters")
    if text.get("license") != COVER_LICENSE:
        problems.append(f"{where}.license: {COVER_LICENSE}, like the other official templates")
    if text.get("sonara_api_version", "1") != "1":
        problems.append(f'{where}.sonara_api_version: "1"')
    for key in ("version", "minimum_sonara_version", "maximum_sonara_version"):
        value = text.get(key, "1.0.0" if key == "minimum_sonara_version" else None)
        if (value is not None or key == "version") and (
            not isinstance(value, str) or len(value) > 32 or not SEMVER.fullmatch(value)
        ):
            problems.append(f"{where}.{key}: a version like 1.14.0")
    found = SEMVER.fullmatch(str(text.get("minimum_sonara_version", "")))
    if found and tuple(int(found.group(n)) for n in (1, 2, 3)) < COVER_MIN_SONARA:
        problems.append(f"{where}.minimum_sonara_version: 1.14.0 or later (Sonara Blend's covers came with 1.14.0)")
    tags = data.get("tags", [])
    if not isinstance(tags, list) or len(tags) > 10 or any(
            not isinstance(t, str) or not t.strip() or len(t.strip()) > 40 for t in tags):  # fmt: skip
        problems.append(f"{where}.tags: at most 10 tags of 1 to 40 characters")
    content = data.get("content")
    problems += check_design(f"{where}.content", content)
    if isinstance(content, dict):
        for key in ("name", "description"):
            if isinstance(content.get(key), str) and isinstance(text.get(key), str) and content[key] != data[key]:
                problems.append(f"{where}.content.{key}: the same as the template's {key}")
    return problems


def _check_covers(root: Path, listing: dict[str, Any], readme: str, ids: set[str]) -> list[str]:
    """Sonara Blend cover designs listed under ``covers`` (ids ``io.github.open-sonara.cover.<name>``)."""
    problems: list[str] = []
    items = listing.get("covers", [])
    if not isinstance(items, list):
        return ["templates.json: covers is a list"]
    files: set[str] = set()
    for n, item in enumerate(items):
        where = f"templates.json covers[{n}]"
        if not isinstance(item, dict):
            problems.append(f"{where}: an object")
            continue
        template_id, file = str(item.get("id", "")), str(item.get("file", ""))
        if (
            not ID.fullmatch(template_id)
            or not template_id.startswith("io.github.open-sonara.cover.")
            or len(template_id) > 64
        ):
            problems.append(f"{where}.id: io.github.open-sonara.cover.<name> (at most 64 characters)")
        if template_id in ids:
            problems.append(f"{where}.id: {template_id} is listed twice")
        ids.add(template_id)
        tags = item.get("tags", [])
        if not isinstance(tags, list) or len(tags) > 10 or any(not isinstance(t, str) or not 0 < len(t) <= 40
                                                               for t in tags):  # fmt: skip
            problems.append(f"{where}.tags: at most 10 tags of 1 to 40 characters")
        if not re.fullmatch(r"covers/[a-z0-9][a-z0-9-]*\.json", file):
            problems.append(f"{where}.file: covers/<name>.json")
            continue
        files.add(file)
        try:
            cover = json.loads((root / file).read_text(encoding="utf-8"))
        except (OSError, ValueError):
            problems.append(f"{file}: missing or not valid JSON")
            continue
        problems += check_cover(file, cover, template_id)
        if isinstance(cover, dict) and cover.get("tags", []) != tags:
            problems.append(f"{file}.tags: the same as in templates.json")
        if file.removeprefix("covers/") not in readme:
            problems.append(f"README.md: list {file}")
    if (root / "covers").is_dir():
        for path in sorted((root / "covers").glob("*.json")):
            if path.relative_to(root).as_posix() not in files:
                problems.append(f"{path.relative_to(root).as_posix()}: not listed in templates.json")
    return problems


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


def _check_plans(root: Path, listing: dict[str, Any], readme: str, ids: set[str]) -> list[str]:
    """Sonara Migration plan presets listed under ``plans`` (ids ``io.github.open-sonara.plan.<name>``)."""
    problems: list[str] = []
    items = listing.get("plans", [])
    if not isinstance(items, list):
        return ["templates.json: plans is a list"]
    files: set[str] = set()
    for n, item in enumerate(items):
        where = f"templates.json plans[{n}]"
        if not isinstance(item, dict):
            problems.append(f"{where}: an object")
            continue
        template_id, file = str(item.get("id", "")), str(item.get("file", ""))
        if (
            not ID.fullmatch(template_id)
            or not template_id.startswith("io.github.open-sonara.plan.")
            or len(template_id) > 64
        ):
            problems.append(f"{where}.id: io.github.open-sonara.plan.<name> (at most 64 characters)")
        if template_id in ids:
            problems.append(f"{where}.id: {template_id} is listed twice")
        ids.add(template_id)
        tags = item.get("tags", [])
        if not isinstance(tags, list) or len(tags) > 10 or any(not isinstance(t, str) or not 0 < len(t) <= 40
                                                               for t in tags):  # fmt: skip
            problems.append(f"{where}.tags: at most 10 tags of 1 to 40 characters")
        if not re.fullmatch(r"plans/[a-z0-9][a-z0-9-]*\.sonara-migration-plan\.json", file):
            problems.append(f"{where}.file: plans/<name>.sonara-migration-plan.json")
            continue
        files.add(file)
        try:
            plan = json.loads((root / file).read_text(encoding="utf-8"))
        except (OSError, ValueError):
            problems.append(f"{file}: missing or not valid JSON")
            continue
        problems += check_plan(file, plan)
        if file.removeprefix("plans/") not in readme:
            problems.append(f"README.md: list {file}")
    if (root / "plans").is_dir():
        for path in sorted((root / "plans").glob("*.json")):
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
    problems += _check_plans(root, listing, readme, ids)
    problems += _check_covers(root, listing, readme, ids)
    return problems


def main() -> int:
    problems = check_repository()
    for problem in problems:
        print(problem, file=sys.stderr)
    print(f"{len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
