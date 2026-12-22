# Sonara templates

The official workflow templates of **Sonara Flow**, the automation engine of [Sonara](https://github.com/Open-Sonara/Sonara), the self-hosted music platform. Each template is a workflow file (`.sonara-flow.json`) to start from: using one in Sonara makes your own copy, switched off, so you can look it over, fill in what it asks for (a playlist, a Discord webhook…), then publish and turn it on.

## The templates

| Template | File | Scope | What it does |
|----------|------|-------|--------------|
| Organize new music | [`organize-new-music.sonara-flow.json`](workflows/organize-new-music.sonara-flow.json) | system | When a track arrives through the Inbox or a download: identify it, fill in its details, and file it into the library's folder layout (after you allow it to move files). Possible duplicates go to manual review instead. |
| Find missing originals | [`find-missing-originals.sonara-flow.json`](workflows/find-missing-originals.sonara-flow.json) | personal | When a cover, remix or nightcore version is imported without its original: search the music services and, after you approve, request the original from an authorized source. Also Sonara Collections' "Find Missing Originals" (for a whole collection, start from the action “Find missing originals”). |
| Add new tracks of a genre to a playlist | [`genre-playlist.sonara-flow.json`](workflows/genre-playlist.sonara-flow.json) | personal | New tracks with one of your genres or moods go to a playlist you choose. |
| Discoveries from your likes | [`discoveries-from-likes.sonara-flow.json`](workflows/discoveries-from-likes.sonara-flow.json) | personal | Each like adds five tracks like it from the library to your “Discoveries” playlist. |
| Review tracks you keep skipping | [`skipped-tracks-review.sonara-flow.json`](workflows/skipped-tracks-review.sonara-flow.json) | personal | The third skip makes Sonara recommend a track less and puts it in a playlist to review. |
| Pause downloads when disk space runs low | [`low-disk-space.sonara-flow.json`](workflows/low-disk-space.sonara-flow.json) | system | When storage runs low, pause the acquisition queue and alert the administrators. |
| Find the music video of tracks you like | [`music-video-on-like.sonara-flow.json`](workflows/music-video-on-like.sonara-flow.json) | personal | Liking a track without a video searches for its official video and, if you approve, downloads it from an authorized source. |
| Discord summary after a playlist sync | [`playlist-sync-discord.sonara-flow.json`](workflows/playlist-sync-discord.sonara-flow.json) | personal | When a monitored playlist syncs with changes, post a summary to a Discord webhook. |
| Weekly library maintenance | [`weekly-library-maintenance.sonara-flow.json`](workflows/weekly-library-maintenance.sonara-flow.json) | system | Every Sunday night: scan the libraries, check the files, send the administrators a report and alert them about problems. |
| Find the originals of new nightcore edits | [`originals-of-nightcore.sonara-flow.json`](workflows/originals-of-nightcore.sonara-flow.json) | system | When a nightcore, sped-up or slowed edit arrives without its original in the library, search the music services for the original and say what was found (Sonara 1.5.0 and later). Nothing is downloaded unless you add an acquisition step. |
| Send uncertain automatic links for review | [`review-uncertain-links.sonara-flow.json`](workflows/review-uncertain-links.sonara-flow.json) | system | When detection confirms a link between recordings on its own but is below 85 % sure, send it back to the versions review queue (Sonara 1.5.0 and later). Links people made or confirmed are never touched. |
| Hybrid Music Library | [`hybrid-music-library.sonara-flow.json`](workflows/hybrid-music-library.sonara-flow.json) | system | Music at home, a verified copy in the cloud: when a recording is imported, check it's eligible, skip it when an identical verified copy is already in the cloud, check the transfer allowance, make a streaming variant (optional), then upload, verify and register the copy. Network-aware routing then uses it for remote clients (Sonara 1.6.0 and later). |
| Cloud-hosted Favorites | [`cloud-hosted-favorites.sonara-flow.json`](workflows/cloud-hosted-favorites.sonara-flow.json) | system | Liked tracks without a cloud copy are copied to your cloud location as read replicas (Sonara 1.6.0 and later). |
| Cloud Bandwidth Saver | [`cloud-bandwidth-saver.sonara-flow.json`](workflows/cloud-bandwidth-saver.sonara-flow.json) | system | At 90 % of the monthly transfer allowance, replication, migration and cache warming wait for the next billing period and prefetching stops; playback isn't paused (Sonara 1.6.0 and later). |
| Remote Opus Streaming | [`remote-opus-streaming.sonara-flow.json`](workflows/remote-opus-streaming.sonara-flow.json) | system | Playing from outside the home network switches the person to Standard quality (Opus); at home back to Original (Sonara 1.6.0 and later). |
| Local Lossless Playback | [`local-lossless-playback.sonara-flow.json`](workflows/local-lossless-playback.sonara-flow.json) | system | Lossless recordings played on the home network play as the original file (Sonara 1.6.0 and later). |
| Overnight Cloud Replication | [`overnight-cloud-replication.sonara-flow.json`](workflows/overnight-cloud-replication.sonara-flow.json) | system | Every night at 01:00, copy what isn't in the cloud yet, audio and music videos; pair it with a transfer window (Sonara 1.6.0 and later). |
| Monthly Cloud Budget Protection | [`monthly-cloud-budget-protection.sonara-flow.json`](workflows/monthly-cloud-budget-protection.sonara-flow.json) | system | Warnings as the estimated cost approaches the budget; at 100 % background transfers pause until the next billing period. Estimates, never the provider's bill (Sonara 1.6.0 and later). |
| Automatic Provider Failover | [`automatic-provider-failover.sonara-flow.json`](workflows/automatic-provider-failover.sonara-flow.json) | system | When a storage provider stops answering, stream the copies on your backup location first and tell the administrators (Sonara 1.6.0 and later). |
| Cache Frequently Played Music | [`cache-frequently-played.sonara-flow.json`](workflows/cache-frequently-played.sonara-flow.json) | system | Remote tracks played at least 10 times are kept in the local cache (Sonara 1.6.0 and later). |
| Remote Video Restrictions | [`remote-video-restrictions.sonara-flow.json`](workflows/remote-video-restrictions.sonara-flow.json) | system | At 80 % of the day's transfer allowance, streaming from the cloud location with your music videos is suspended for 24 hours; audio keeps playing (Sonara 1.6.0 and later). |
| Multi-user Bandwidth Management | [`multi-user-bandwidth.sonara-flow.json`](workflows/multi-user-bandwidth.sonara-flow.json) | system | Someone who used up their transfer allowance switches to Data saver quality, and the administrators are told (Sonara 1.6.0 and later). |
| Complete Nearly Finished Albums | [`complete-nearly-finished-albums.sonara-flow.json`](workflows/complete-nearly-finished-albums.sonara-flow.json) | personal | When an album you collect reaches 80 % and only a few recordings are missing: preview completing it, then request the rest through the album's acquisition mode (Sonara 1.7.0 and later). |
| Monitor Favorite Artists | [`monitor-favorite-artists.sonara-flow.json`](workflows/monitor-favorite-artists.sonara-flow.json) | personal | Favorite Artist Monitor: an artist you add to your favorites is followed and monitored with the monitoring profile you choose, if the server's limits leave room (Sonara 1.9.0 and later; 1.0.0 of it needs 1.7.0). |
| Complete Favorite Albums | [`complete-favorite-albums.sonara-flow.json`](workflows/complete-favorite-albums.sonara-flow.json) | personal | An album you add to your favorites becomes a collection; its missing tracks are requested with approval (Sonara 1.7.0 and later). |
| Automatic Discography Completion | [`automatic-discography-completion.sonara-flow.json`](workflows/automatic-discography-completion.sonara-flow.json) | personal | When a monitored artist's discography grows, the missing recordings are requested within the Collections limits; otherwise you're told they wait (Sonara 1.7.0 and later). |
| New Release Day | [`new-release-day.sonara-flow.json`](workflows/new-release-day.sonara-flow.json) | personal | Automatic Release Day: when a release you follow or monitor comes out, Sonara tells you; when its recordings join your collection from the catalog, the collection's acquisition mode applies (Sonara 1.9.0 and later; 1.0.0 of it needs 1.7.0). |
| Hybrid Cloud Collection | [`hybrid-cloud-collection.sonara-flow.json`](workflows/hybrid-cloud-collection.sonara-flow.json) | system | When a collection's recording arrives (verified): keep the original, optionally make a streaming variant, and copy it to your cloud location for network-aware playback (Sonara 1.7.0 and later). |
| Collection Budget Protection | [`collection-budget-protection.sonara-flow.json`](workflows/collection-budget-protection.sonara-flow.json) | system | Monitoring Budget Protection: at 90 % of the estimated cloud budget, collection replication waits for the next billing period; when a Sonara Watch monitoring budget runs out, the administrators are told while low-priority checks wait for the next run (Sonara 1.9.0 and later; 1.0.0 of it needs 1.7.0). |
| Weekly Collection Report | [`weekly-collection-report.sonara-flow.json`](workflows/weekly-collection-report.sonara-flow.json) | personal | Weekly Music Digest: every Monday, your collections' week and Sonara Watch's (upcoming releases of the artists you follow or monitor, recent discoveries, reminders, monitoring activity) (Sonara 1.9.0 and later; 1.0.0 of it needs 1.7.0). |
| Missing Music Video Collection | [`missing-music-video-collection.sonara-flow.json`](workflows/missing-music-video-collection.sonara-flow.json) | personal | Music Video Radar: every Saturday, up to five recordings of a collection without a music video get their official video from an authorized source, within the workflow's own daily limit; and you're told when Sonara Watch finds an official video of an artist you monitor (your profile's video policy decides whether it's added) (Sonara 1.9.0 and later; 1.0.0 of it needs 1.7.0). |
| Automatic Quality Upgrades | [`automatic-quality-upgrades.sonara-flow.json`](workflows/automatic-quality-upgrades.sonara-flow.json) | personal | When a recording is imported: analyse it and, when it's below the quality its profile wants, ask Sonara Quality for a better version through the one upgrade watchlist, which replaces files only as the profile's replacement policy allows (Sonara 1.8.0 and later). |
| Flexible Lossless Collection | [`flexible-lossless-collection.sonara-flow.json`](workflows/flexible-lossless-collection.sonara-flow.json) | personal | Prefer verified lossless for your collections: a recording that arrives as a temporary lossy fallback stays owned and its quality monitoring is turned on; one below the minimum goes to the upgrade watchlist (Sonara 1.8.0 and later). |
| Strict Lossless Collection | [`strict-lossless-collection.sonara-flow.json`](workflows/strict-lossless-collection.sonara-flow.json) | system | Lossy candidates Sonara Quality finds are turned down; the recording keeps its file, its collection requirement stays unresolved and Quality keeps looking for lossless (Sonara 1.8.0 and later). |
| Preserve Original Audio | [`preserve-original-audio.sonara-flow.json`](workflows/preserve-original-audio.sonara-flow.json) | system | When a recording is imported: a verified copy of the original goes to your backup location and a separate streaming variant (the default Remote Opus 128 profile) is made; the original is never changed (Sonara 1.8.0 and later). |
| Safe Quality Replacement | [`safe-quality-replacement.sonara-flow.json`](workflows/safe-quality-replacement.sonara-flow.json) | system | After every quality upgrade, also one another workflow started, the promoted file is verified again; if it's damaged, the previous file comes back from its backup and the administrators are told, or told that it couldn't. Failed backups are reported (Sonara 1.8.0 and later). |
| Automatic Corruption Recovery | [`automatic-corruption-recovery.sonara-flow.json`](workflows/automatic-corruption-recovery.sonara-flow.json) | system | A file that fails its integrity check twice is restored from a verified backup, or (without one, or when the restore fails) a replacement is asked for from the sources its profile allows; storage outages never count (Sonara 1.8.0 and later). |
| Hybrid Quality Streaming | [`hybrid-quality-streaming.sonara-flow.json`](workflows/hybrid-quality-streaming.sonara-flow.json) | system | When a quality upgrade completes, also one another workflow started: a verified cloud copy of the recording with its variants (Sonara remakes them from the new file after every upgrade) for remote playback; the original stays at home (Sonara 1.8.0 and later). |
| Quality Budget Protection | [`quality-budget-protection.sonara-flow.json`](workflows/quality-budget-protection.sonara-flow.json) | system | At 90 % of the estimated budget or a transfer allowance, replication, audio backup and analysis transfers wait; a full backup quota is reported. Pausing all downloads is there, off (Sonara 1.8.0 and later). |
| Weekly Quality Report | [`weekly-quality-report.sonara-flow.json`](workflows/weekly-quality-report.sonara-flow.json) | personal | Every Monday: verified upgrades, upgrades found and failed, reviews waiting, integrity failures, suspected transcodes, fallbacks, backups and the library's compliance (Sonara 1.8.0 and later). |
| Backup Retention Manager | [`backup-retention-manager.sonara-flow.json`](workflows/backup-retention-manager.sonara-flow.json) | system | Backups about to expire are verified again and the administrators asked to review them; expired backups kept because cleanup is off are reported. It never deletes anything (Sonara 1.8.0 and later). |
| Release Radar | [`release-radar.sonara-flow.json`](workflows/release-radar.sonara-flow.json) | personal | Newly available recordings of the artists and releases you monitor go to a playlist you choose as they arrive in the library (Sonara 1.9.0 and later). |
| Upcoming Release Reminder | [`upcoming-release-reminder.sonara-flow.json`](workflows/upcoming-release-reminder.sonara-flow.json) | personal | A release of an artist you follow, announced with a confirmed day (or whose date becomes one), gets reminders a week and a day before (Sonara 1.9.0 and later). |
| Discover New Covers | [`discover-new-covers.sonara-flow.json`](workflows/discover-new-covers.sonara-flow.json) | personal | Liking a song watches it for new covers, acoustic and instrumental versions; what's found goes to your Discovery Inbox (Sonara 1.9.0 and later). |
| Post-Migration Quality Audit | [`post-migration-quality-audit.sonara-flow.json`](workflows/post-migration-quality-audit.sonara-flow.json) | personal | When a migration that brought in audio finishes, Sonara Quality analyzes the imported files in bounded batches and you're told how many were queued; nothing is replaced because of it (Sonara 1.10.0 and later). |
| Parallel Migration | [`parallel-migration.sonara-flow.json`](workflows/parallel-migration.sonara-flow.json) | personal | Every night an incremental sync from the server you're leaving, and every Monday a reminder to cut over when you're ready; cutover is always yours to mark (Sonara 1.10.0 and later). |
| Daily Database Protection | [`daily-database-protection.sonara-flow.json`](workflows/daily-database-protection.sonara-flow.json) | system | Every night: back up the database with the policy you choose and check that it restores; in the morning, a critical notice when no verified database point is less than a day old. (Sonara 1.12.0 and later). |
| Weekly Full Library Backup | [`weekly-full-library-backup.sonara-flow.json`](workflows/weekly-full-library-backup.sonara-flow.json) | system | Every Sunday: a full backup of the policy you choose, checked object by object, and the week's backup summary for the administrators. (Sonara 1.12.0 and later). |
| Incremental NAS Backup | [`incremental-nas-backup.sonara-flow.json`](workflows/incremental-nas-backup.sonara-flow.json) | system | Every six hours: an incremental backup to your NAS when it's reachable; otherwise the administrators are told it was skipped. (Sonara 1.12.0 and later). |
| Encrypted Off-site Backup | [`encrypted-offsite-backup.sonara-flow.json`](workflows/encrypted-offsite-backup.sonara-flow.json) | system | Every night: an encrypted backup to your off-site destination when it's reachable and within its limits, checked to decrypt; otherwise the administrators are told why it waits. (Sonara 1.12.0 and later). |
| 3-2-1 Protection | [`three-two-one-protection.sonara-flow.json`](workflows/three-two-one-protection.sonara-flow.json) | system | Every night: a backup to an on-site and an off-site destination when both are reachable, checked, with a critical notice when the recovery objectives still aren't met. (Sonara 1.12.0 and later). |
| Pre-update Recovery Point | [`pre-update-recovery-point.sonara-flow.json`](workflows/pre-update-recovery-point.sonara-flow.json) | system | Run it before an update: a full recovery point, checked that its database restores and kept for 30 days, then a notice that you can update. (Sonara 1.12.0 and later). |
| Pre-migration Protection | [`pre-migration-protection.sonara-flow.json`](workflows/pre-migration-protection.sonara-flow.json) | system | When a migration is approved, a recovery point of the database first; when one fails, what to roll back or restore. (Sonara 1.12.0 and later). |
| Safe Quality Upgrade | [`safe-quality-upgrade.sonara-flow.json`](workflows/safe-quality-upgrade.sonara-flow.json) | system | Before a quality upgrade is approved: make sure the current file has a backup off this server (back it up if not), then tell the library managers it can be approved safely. (Sonara 1.12.0 and later). |
| Bulk Deletion Protection | [`bulk-deletion-protection.sonara-flow.json`](workflows/bulk-deletion-protection.sonara-flow.json) | system | Every morning: check that purging tracks, deleting files and removing library folders still require a recovery point and that the destination protecting them is reachable. (Sonara 1.12.0 and later). |
| Monthly Disaster Recovery Drill | [`monthly-disaster-recovery-drill.sonara-flow.json`](workflows/monthly-disaster-recovery-drill.sonara-flow.json) | system | On the first of every month: a restore test of the newest verified point (database and a sample of media), then the restore test report. (Sonara 1.12.0 and later). |
| Backup Integrity Monitoring | [`backup-integrity-monitoring.sonara-flow.json`](workflows/backup-integrity-monitoring.sonara-flow.json) | system | Every completed backup is verified against its checksums; a failed verification is reported, and a broken backup chain starts a full backup at once. (Sonara 1.12.0 and later). |
| Backup Failure Notifications | [`backup-failure-notifications.sonara-flow.json`](workflows/backup-failure-notifications.sonara-flow.json) | system | Sends a webhook message when a backup fails for good, is overdue, or fails verification. (Sonara 1.12.0 and later). |
| Recycle Bin Retention | [`recycle-bin-retention.sonara-flow.json`](workflows/recycle-bin-retention.sonara-flow.json) | system | Recovery points made before deletions are kept 30 days longer once, so the recycle bin can still restore from them; every Monday, what retention will remove next. (Sonara 1.12.0 and later). |
| Cloud Backup Budget Protection | [`cloud-backup-budget-protection.sonara-flow.json`](workflows/cloud-backup-budget-protection.sonara-flow.json) | system | Every night: a cloud backup only when the destination's storage, transfer and cost limits allow it; a usage report and a notice when a limit stops one. (Sonara 1.12.0 and later). |
| Recovery Objective Monitoring | [`recovery-objective-monitoring.sonara-flow.json`](workflows/recovery-objective-monitoring.sonara-flow.json) | system | A missed recovery point objective starts a backup at once; a missed recovery time objective is explained; every morning, an early warning when a policy's objectives are at risk. (Sonara 1.12.0 and later). |
| Restore Test Reporting | [`restore-test-reporting.sonara-flow.json`](workflows/restore-test-reporting.sonara-flow.json) | system | Every Monday: a restore test when the policy is due for one, then the week's restore test report. (Sonara 1.12.0 and later). |
| Daily Memories | [`daily-memories.sonara-flow.json`](workflows/daily-memories.sonara-flow.json) | personal | When Time Machine finds music you played on today's date in earlier years, an On This Day collection of it, in your time zone (Sonara 1.13.0 and later). |
| Flashback Friday | [`flashback-friday.sonara-flow.json`](workflows/flashback-friday.sonara-flow.json) | personal | Every Friday, a soundtrack of a randomly chosen month of your listening history, and a notification when it's ready (Sonara 1.13.0 and later). |
| Forgotten Favorites | [`forgotten-favorites.sonara-flow.json`](workflows/forgotten-favorites.sonara-flow.json) | personal | On the 2nd of every month, look for recordings you used to play a lot and haven't played for a long time, and tell you when there are some to rediscover (Sonara 1.13.0 and later). |
| Ten Years Ago | [`ten-years-ago.sonara-flow.json`](workflows/ten-years-ago.sonara-flow.json) | personal | On the 2nd of every month, a soundtrack of what you played around this time ten years ago, when your history covers it (Sonara 1.13.0 and later). |
| Musical Anniversary | [`musical-anniversary.sonara-flow.json`](workflows/musical-anniversary.sonara-flow.json) | personal | A notification when your recent plays reach a listening milestone, and on the anniversaries of your milestones (your first known listen every year, the others every five years) (Sonara 1.13.0 and later). |
| Artist Anniversary | [`artist-anniversary.sonara-flow.json`](workflows/artist-anniversary.sonara-flow.json) | personal | On the 5th, 10th, 15th… anniversary of your first known listen to an artist you've played more than 50 times, a soundtrack of their journey through your history (Sonara 1.13.0 and later). |
| Monthly Time Capsule | [`monthly-time-capsule.sonara-flow.json`](workflows/monthly-time-capsule.sonara-flow.json) | personal | On the 2nd of every month, last month's representative soundtrack saved as a playlist, when your history covers it (Sonara 1.13.0 and later). |
| Annual Musical Era | [`annual-musical-era.sonara-flow.json`](workflows/annual-musical-era.sonara-flow.json) | personal | Every 2 January, a representative soundtrack of the year before, to keep as a playlist if you turn on “Save as a playlist” (Sonara 1.13.0 and later). |
| Restore My Memories | [`restore-my-memories.sonara-flow.json`](workflows/restore-my-memories.sonara-flow.json) | personal | When recordings you played are no longer playable in your library, tell you so you can review them in Time Machine; adding each one to your wishlist is there, off. Nothing is downloaded (Sonara 1.13.0 and later). |
| Then and Now | [`then-and-now.sonara-flow.json`](workflows/then-and-now.sonara-flow.json) | personal | When Sonara Watch sees a new release by an artist you follow or monitor and have played more than 50 times, a soundtrack of their journey through your history and a notification (Sonara 1.13.0 and later). |
| Historical Rewind | [`historical-rewind.sonara-flow.json`](workflows/historical-rewind.sonara-flow.json) | personal | After Sonara Migration imports listening history you authorized, a Rewind of the imported dates, saved half an hour later once Time Machine has counted them again (Sonara 1.13.0 and later). |
| When Everyone Likes a Discovery | [`blend-discovery-everyone-likes.sonara-flow.json`](workflows/blend-discovery-everyone-likes.sonara-flow.json) | personal | When everyone in one of your Blends likes a discovery: request it from an authorized source if it isn't in the library (a wishlist entry when you may not request downloads), wait up to two weeks for it, have Sonara Quality look at it, then put it into the Blend's shared favorites, or onto its watchlist when it didn't arrive or is below your quality profile, and tell the participants (Sonara 1.14.0 and later). |
| Refresh When Someone Joins | [`blend-refresh-on-join.sonara-flow.json`](workflows/blend-refresh-on-join.sonara-flow.json) | personal | When somebody joins one of your Blends, wait 15 minutes (so several people joining together count once) and make a new playlist with everyone's taste in it (Sonara 1.14.0 and later). |
| Weekly Blend Digest | [`blend-weekly-digest.sonara-flow.json`](workflows/blend-weekly-digest.sonara-flow.json) | personal | When a Blend you're in has a new playlist, tell everyone in it how many tracks it has, how many of them are new and how well your music fits together; at most once a week (Sonara 1.14.0 and later). |
| Archive a Blend When It Ends | [`blend-archive-at-the-end.sonara-flow.json`](workflows/blend-archive-at-the-end.sonara-flow.json) | personal | On the day you choose (after the party or the trip): keep the last playlist, make the Rewind of everything you listened to together, tell everyone and archive the Blend. The Blend and the day are chosen when you use it (Sonara 1.14.0 and later). |
| Ask for Missing Tracks | [`blend-ask-for-missing.sonara-flow.json`](workflows/blend-ask-for-missing.sonara-flow.json) | personal | When at least half of a Blend's participants, and at least two, like a new discovery that isn't in the library, request it from an authorized source (a wishlist entry when you may not request downloads) (Sonara 1.14.0 and later). |
| Monthly Storage Report | [`insights-monthly-storage-report.sonara-flow.json`](workflows/insights-monthly-storage-report.sonara-flow.json) | system | On the 15th of every month, a storage report with the estimated and projected cost of the billing period. When that is over the monthly allowance, the administrators get what could save space and are asked whether background transfers should pause until the next billing period; without a yes nothing changes (Sonara 1.15.0 and later). |
| Library Completeness Watch | [`insights-completeness-watch.sonara-flow.json`](workflows/insights-completeness-watch.sonara-flow.json) | system | When the library's completeness in Insights falls (artwork, genres, release dates and so on), scan the library folders and tell the library managers how far it fell and how many tracks are incomplete (Sonara 1.15.0 and later). |
| A Dashboard, Every Month | [`insights-dashboard-every-month.sonara-flow.json`](workflows/insights-dashboard-every-month.sonara-flow.json) | personal | On the first of every month, keep one of your dashboards as it is at that moment, to look back at later (Sonara 1.15.0 and later). |
| My Listening History as a File | [`insights-monthly-history-file.sonara-flow.json`](workflows/insights-monthly-history-file.sonara-flow.json) | personal | On the second of every month, last month's listening history as a file (JSON Lines) on your Exports page; nothing is sent anywhere (Sonara 1.15.0 and later). |
| A Playlist for Every New Genre | [`insights-new-genre-playlist.sonara-flow.json`](workflows/insights-new-genre-playlist.sonara-flow.json) | personal | The first time you play a genre, a playlist with that track and similar ones from the library. Nothing is downloaded (Sonara 1.15.0 and later). |
| A Playlist from Every Report | [`insights-playlist-from-report.sonara-flow.json`](workflows/insights-playlist-from-report.sonara-flow.json) | personal | When a report you choose is ready and lists at least ten tracks, fill a playlist of yours with them (Sonara 1.15.0 and later). |
| A Collection for a Playlist | [`visualizer-collection-for-a-playlist.sonara-flow.json`](workflows/visualizer-collection-for-a-playlist.sonara-flow.json) | personal | When a song of a playlist you choose starts while the Visualizer is open, the presets of a collection you choose take turns there (Sonara 1.16.0 and later). |
| Evening on the TV | [`visualizer-evening-on-the-tv.sonara-flow.json`](workflows/visualizer-evening-on-the-tv.sonara-flow.json) | personal | When you start music on a television after 22:00, the Visualizer opens there as a calm display (Aurora, at 30% brightness, in the colors of the cover); at most once in six hours (Sonara 1.16.0 and later). |
| Lights with the Music | [`visualizer-lights-with-music.sonara-flow.json`](workflows/visualizer-lights-with-music.sonara-flow.json) | personal | While music plays, the lights you may use move with it; when your queue ends they go back to how they were. Only with lights an administrator added (Sonara 1.16.0 and later). |
| Metal Is Intense | [`visualizer-metal-is-intense.sonara-flow.json`](workflows/visualizer-metal-is-intense.sonara-flow.json) | personal | When a metal song starts while the Visualizer is open, it changes to Pulse at full intensity (Sonara 1.16.0 and later). |
| Particles for Nightcore | [`visualizer-nightcore-particles.sonara-flow.json`](workflows/visualizer-nightcore-particles.sonara-flow.json) | personal | When a nightcore version starts while the Visualizer is open, it changes to Stardust (Sonara 1.16.0 and later). |
| Tell Me About Failed Presets | [`visualizer-failed-presets.sonara-flow.json`](workflows/visualizer-failed-presets.sonara-flow.json) | personal | A notification when a preset can't be drawn on one of your devices and a simpler picture took its place; at most once an hour (Sonara 1.16.0 and later). |

System templates are for people who manage Flow (`flow.manage`); for anyone else Sonara imports them as personal workflows when their steps allow it.

**Node types they use** (Sonara's node catalogue, `GET /api/v1/flow/nodes`):

| Template | Triggers | Logic | Actions |
|----------|----------|-------|---------|
| Organize new music | `trigger.track.imported` | `logic.if` | `action.library.identify`, `action.library.enrich`, `action.library.organize`, `action.notify.request_review` |
| Find missing originals | `trigger.track.original_missing` | `logic.if`, `logic.approval` | `action.discover.find_original`, `action.acquisition.queue`, `action.notify.in_app` |
| Genre playlist | `trigger.track.imported` | `logic.if` | `action.playlist.add_track` |
| Discoveries from your likes | `trigger.track.liked` | `logic.if`, `logic.foreach` | `action.discover.similar_tracks`, `action.playlist.create`, `action.playlist.add_track` |
| Skipped tracks | `trigger.playback.skipped` | `logic.if` | `action.system.discovery_feedback`, `action.playlist.add_track` |
| Low disk space | `trigger.storage.threshold_reached` | | `action.acquisition.pause_queue`, `action.notify.admin_alert` |
| Music video on like | `trigger.track.liked` | `logic.if`, `logic.approval` | `action.discover.find_videos`, `action.acquisition.queue` |
| Discord sync summary | `trigger.playlist.sync_completed` | | `action.notify.discord` |
| Weekly maintenance | `trigger.schedule` | `logic.if` | `action.library.scan`, `action.system.verify_integrity`, `action.system.library_report`, `action.notify.admin_alert` |
| Hybrid Music Library | `trigger.track.imported` | `logic.if` | `action.storage.generate_variant` (off until you turn it on), `action.storage.replicate`, `action.notify.admin_alert` |
| Cloud-hosted Favorites | `trigger.track.liked` | `logic.if` | `action.storage.replicate` |
| Cloud Bandwidth Saver | `trigger.storage.bandwidth_threshold_reached` | | `action.storage.pause_background`, `action.storage.disable_prefetching`, `action.notify.admin_alert` |
| Remote Opus Streaming | `trigger.playback.started` | `logic.if` | `action.storage.set_streaming_quality` |
| Local Lossless Playback | `trigger.playback.started` | `logic.if` | `action.storage.set_streaming_quality` |
| Overnight Cloud Replication | `trigger.schedule` | | `action.storage.replicate` (the entire library) |
| Monthly Cloud Budget Protection | `trigger.storage.budget_threshold_reached` | `logic.if` | `action.storage.pause_background`, `action.notify.admin_alert` |
| Automatic Provider Failover | `trigger.storage.provider_unavailable` | | `action.storage.prefer_location`, `action.notify.admin_alert` |
| Cache Frequently Played Music | `trigger.playback.completed` | `logic.if` | `action.storage.cache` |
| Remote Video Restrictions | `trigger.storage.bandwidth_threshold_reached` | | `action.storage.suspend_cloud_playback`, `action.notify.admin_alert` |
| Multi-user Bandwidth Management | `trigger.storage.user_quota_exhausted` | | `action.storage.set_streaming_quality`, `action.notify.admin_alert` |
| Complete Nearly Finished Albums | `trigger.collection.threshold_reached` | `logic.if` | `action.collection.preview`, `action.collection.complete`, `action.notify.in_app` |
| Monitor Favorite Artists | `trigger.artist.liked` | `logic.if` | `action.watch.follow_artist`, `action.notify.in_app` |
| Complete Favorite Albums | `trigger.album.liked` | `logic.if` | `action.collection.create`, `action.collection.scan`, `action.collection.find_missing`, `action.collection.complete`, `action.notify.in_app` |
| Automatic Discography Completion | `trigger.collection.requirement_discovered` | `logic.if` | `action.collection.complete`, `action.notify.in_app` |
| New Release Day | `trigger.watch.release_available`, `trigger.collection.requirement_discovered` | | `action.notify.in_app`, `action.collection.complete` |
| Hybrid Cloud Collection | `trigger.collection.requirement_satisfied` | `logic.if` | `action.storage.generate_variant` (off until you turn it on), `action.storage.replicate` |
| Collection Budget Protection | `trigger.storage.budget_threshold_reached`, `trigger.watch.quota_reached` | `logic.if` | `action.storage.pause_background`, `action.storage.pause_acquisitions` (off until you turn it on), `action.notify.admin_alert` |
| Weekly Collection Report | `trigger.schedule` | | `action.collection.report`, `action.watch.report`, `action.notify.in_app` |
| Missing Music Video Collection | `trigger.schedule`, `trigger.watch.music_video_discovered` | `logic.foreach`, `logic.if` | `action.collection.find_missing_videos`, `action.discover.find_videos`, `action.acquisition.queue`, `action.notify.in_app` |
| Automatic Quality Upgrades | `trigger.track.imported` | `logic.if` | `action.quality.analyze`, `action.quality.request_upgrade` |
| Flexible Lossless Collection | `trigger.collection.requirement_satisfied` | `logic.if` | `action.quality.analyze`, `action.quality.monitor`, `action.quality.request_upgrade` |
| Strict Lossless Collection | `trigger.quality.fallback_available`, `trigger.quality.upgrade_available` | `logic.if` | `action.quality.decide_candidate` |
| Preserve Original Audio | `trigger.track.imported` |  | `action.storage.replicate`, `action.storage.generate_variant` |
| Safe Quality Replacement | `trigger.quality.upgrade_completed`, `trigger.quality.backup_failed` | `logic.if` | `action.quality.verify`, `action.quality.restore`, `action.notify.admin_alert` |
| Automatic Corruption Recovery | `trigger.quality.integrity_failed` | `logic.if` | `action.quality.verify`, `action.quality.restore`, `action.quality.request_upgrade`, `action.notify.admin_alert` |
| Hybrid Quality Streaming | `trigger.quality.upgrade_completed` |  | `action.storage.replicate` |
| Quality Budget Protection | `trigger.storage.budget_threshold_reached`, `trigger.storage.bandwidth_threshold_reached`, `trigger.quality.backup_quota_reached` | `logic.if` | `action.storage.pause_background`, `action.storage.pause_acquisitions` (off until you turn it on), `action.notify.admin_alert` |
| Weekly Quality Report | `trigger.schedule` |  | `action.quality.report` |
| Backup Retention Manager | `trigger.quality.backup_expiring`, `trigger.quality.backup_expired` | `logic.foreach` | `action.quality.verify_backup`, `action.notify.admin_alert` |
| Release Radar | `trigger.collection.requirement_satisfied` | | `action.playlist.add_track` |
| Upcoming Release Reminder | `trigger.release.discovered`, `trigger.watch.release_date_changed` | `logic.if` | `action.watch.create_reminder` |
| Discover New Covers | `trigger.track.liked` | `logic.if` | `action.watch.monitor_composition` |
| Post-Migration Quality Audit | `trigger.migration.completed`, `trigger.migration.partially_completed` | `logic.if` | `action.migration.quality_analysis`, `action.migration.notify` |
| Parallel Migration | `trigger.schedule` (twice) | | `action.migration.sync`, `action.notify.in_app` |
| Daily Database Protection | `trigger.schedule` (twice) | `condition.vault.verified_backup` | `action.vault.create_backup`, `action.vault.verify`, `action.vault.notify` |
| Weekly Full Library Backup | `trigger.schedule` |  | `action.vault.create_backup`, `action.vault.verify`, `action.vault.report` |
| Incremental NAS Backup | `trigger.schedule` | `condition.vault.destination_available` | `action.vault.create_backup`, `action.vault.notify` |
| Encrypted Off-site Backup | `trigger.schedule` | `condition.vault.destination_available`, `condition.vault.quota_permits` | `action.vault.create_backup`, `action.vault.verify`, `action.vault.notify` |
| 3-2-1 Protection | `trigger.schedule` | `condition.vault.destination_available`, `condition.vault.objective_met` | `action.vault.create_backup`, `action.vault.verify`, `action.vault.notify` |
| Pre-update Recovery Point | `trigger.manual` |  | `action.vault.create_backup`, `action.vault.verify`, `action.vault.pin`, `action.vault.notify` |
| Pre-migration Protection | `trigger.migration.approved`, `trigger.migration.failed` |  | `action.vault.checkpoint`, `action.vault.notify` |
| Safe Quality Upgrade | `trigger.quality.approval_required` | `condition.vault.independent_backup` | `action.vault.create_backup`, `action.notify.admin_alert` |
| Bulk Deletion Protection | `trigger.schedule` | `condition.vault.operation_requires_point`, `condition.vault.destination_available` | `action.vault.notify` |
| Monthly Disaster Recovery Drill | `trigger.schedule` | `condition.vault.verified_backup` | `action.vault.restore_test`, `action.vault.report`, `action.vault.notify` |
| Backup Integrity Monitoring | `trigger.vault.backup_completed`, `trigger.vault.verification_failed` | `condition.vault.chain_valid` | `action.vault.verify`, `action.vault.notify`, `action.vault.create_backup` |
| Backup Failure Notifications | `trigger.vault.backup_failed`, `trigger.vault.backup_overdue`, `trigger.vault.verification_failed` |  | `action.notify.webhook` |
| Recycle Bin Retention | `trigger.vault.recovery_point_expiring`, `trigger.schedule` | `condition.vault.point_protected`, `logic.if` | `action.vault.pin`, `action.vault.review_expired` |
| Cloud Backup Budget Protection | `trigger.schedule`, `trigger.vault.backup_quota_reached` | `condition.vault.quota_permits` | `action.vault.create_backup`, `action.vault.notify`, `action.vault.report` |
| Recovery Objective Monitoring | `trigger.vault.recovery_objective_violated`, `trigger.schedule` | `logic.if`, `condition.vault.objective_met` | `action.vault.create_backup`, `action.vault.notify` |
| Restore Test Reporting | `trigger.schedule` | `condition.vault.restore_test_overdue`, `condition.vault.verified_backup` | `action.vault.restore_test`, `action.vault.report`, `action.vault.notify` |
| Daily Memories | `trigger.timemachine.memory_available` |  | `action.timemachine.on_this_day` |
| Flashback Friday | `trigger.schedule` | `condition.timemachine.notifications_allowed` | `action.timemachine.random_mix`, `action.timemachine.notify` |
| Forgotten Favorites | `trigger.schedule` | `logic.if`, `condition.timemachine.notifications_allowed` | `action.timemachine.discover_forgotten`, `action.timemachine.notify` |
| Ten Years Ago | `trigger.schedule` | `condition.timemachine.has_data`, `condition.timemachine.notifications_allowed` | `action.timemachine.generate_soundtrack`, `action.timemachine.notify` |
| Musical Anniversary | `trigger.timemachine.milestone_discovered`, `trigger.timemachine.anniversary_reached` | `condition.timemachine.notifications_allowed` | `action.timemachine.notify` |
| Artist Anniversary | `trigger.timemachine.anniversary_reached` | `condition.timemachine.artist_played`, `condition.timemachine.notifications_allowed` | `action.timemachine.generate_soundtrack`, `action.timemachine.notify` |
| Monthly Time Capsule | `trigger.schedule` | `condition.timemachine.has_data`, `condition.timemachine.notifications_allowed` | `action.timemachine.generate_soundtrack` (saved as a playlist), `action.timemachine.notify` |
| Annual Musical Era | `trigger.schedule` | `condition.timemachine.has_data`, `condition.timemachine.notifications_allowed` | `action.timemachine.generate_soundtrack`, `action.timemachine.notify` |
| Restore My Memories | `trigger.timemachine.historical_recording_missing` | `condition.timemachine.notifications_allowed`, `logic.foreach` (off until you turn it on) | `action.timemachine.notify`, `action.timemachine.add_to_wishlist` (off until you turn it on) |
| Then and Now | `trigger.watch.release_available` | `condition.timemachine.artist_played`, `condition.timemachine.notifications_allowed` | `action.timemachine.generate_soundtrack`, `action.timemachine.notify` |
| Historical Rewind | `trigger.timemachine.history_import_completed` | `logic.if`, `logic.wait`, `condition.timemachine.notifications_allowed` | `action.timemachine.rewind`, `action.timemachine.notify` |
| When Everyone Likes a Discovery | `trigger.blend.discovery_liked` | `logic.if`, `logic.wait_until` | `action.blend.request_acquisition`, `action.quality.analyze`, `action.blend.add_to_collection`, `action.blend.notify` |
| Refresh When Someone Joins | `trigger.blend.member_joined` | `logic.wait` | `action.blend.refresh` |
| Weekly Blend Digest | `trigger.blend.refreshed` |  | `action.blend.notify` |
| Archive a Blend When It Ends | `trigger.schedule` |  | `action.blend.create_snapshot`, `action.blend.recap`, `action.blend.notify`, `action.blend.archive` |
| Ask for Missing Tracks | `trigger.blend.discovery_liked` |  | `action.blend.request_acquisition` |
| Monthly Storage Report | `trigger.schedule` | `logic.if`, `logic.approval` | `action.storage.report`, `action.storage.suggestions`, `action.notify.admin_alert`, `action.storage.pause_background` |
| Library Completeness Watch | `trigger.insights.completeness_dropped` | `logic.if` | `action.library.scan`, `action.notify.admin_alert` |
| A Dashboard, Every Month | `trigger.schedule` |  | `action.insights.dashboard_snapshot` |
| My Listening History as a File | `trigger.schedule` |  | `action.insights.export` |
| A Playlist for Every New Genre | `trigger.insights.genre_discovered` | `logic.foreach` | `action.discover.similar_tracks`, `action.playlist.create`, `action.playlist.add_track` |
| A Playlist from Every Report | `trigger.insights.report_ready` | `logic.if`, `condition.insights.report_number` | `action.insights.playlist_from_report` |
| A Collection for a Playlist | `trigger.playback.started` | `logic.if` | `action.visualizer.collection` |
| Evening on the TV | `trigger.playback.started` |  | `action.visualizer.start`, `action.visualizer.look`, `action.visualizer.palette` |
| Lights with the Music | `trigger.playback.started`, `trigger.playback.queue_finished` |  | `action.visualizer.lights_on`, `action.visualizer.lights_off` |
| Metal Is Intense | `trigger.playback.started` |  | `action.visualizer.preset`, `action.visualizer.look` |
| Particles for Nightcore | `trigger.playback.started` |  | `action.visualizer.preset` |
| Tell Me About Failed Presets | `trigger.visualizer.error` |  | `action.notify.in_app` |

Condition fields: `track.genre`, `track.mood`, `track.has_duplicates`, `track.has_music_video`, `listening.skip_count`, `listening.play_count`, `track.exists_locally`, `track.cached`, `track.audio_quality`, `track.has_cloud_replica`, `system.remaining_bandwidth_bytes`, `playback.connection`, Sonara Collections' `collection.kind`, `collection.missing`, `collection.monitored`, `collection.acquisition_allowed`, `artist.monitored`, `album.complete`, Sonara Quality's `track.quality_compliance`, `track.integrity_status`, `track.has_verified_backup`, `quality_candidate.lossless`, Sonara Watch's `release.followed`, `release.monitored`, `release.upcoming`, `release.confirmed`, `release.date_precision`, Sonara Migration's `migration.media_mode`, Sonara Blend's `blend_track.available`, `blend_track.discovery_status`, `blend_track.quality_compliance`, Sonara Visualizer's `device.type`, `track.energy`, `track.danceability`, `track.loudness`, `user.theme`, `user.appearance`, `visualizer.preset`, `visualizer.mode`, `visualizer.backend`, and expressions on step outputs and event data (`expr:nodes.<id>.count`, `expr:trigger.percent`).

The bandwidth and cost templates (Sonara 1.6.0, Phase 34) never hold storage credentials or a location: the location each one copies to, prefers or suspends is listed in `needs_setup` and chosen when you use it. The events they start on (bandwidth, budget, quota) come from Sonara's allowances and estimated costs; streaming variants and suspending cloud playback need those features set up on the server.

The Sonara Collections templates (Sonara 1.7.0, Phase 35) never download on their own authority: requests go through the collection's acquisition mode (suggest, wishlist, approval or automatic), your permissions, the authorized sources, the Collections limits and the workflow's daily acquisitions. Collections, profiles and storage locations are chosen when you use them (`needs_setup`). Monitoring and automatic acquisition have to be turned on for the server (Collections → Settings).

The Sonara Quality templates (Sonara 1.8.0, Phase 36) never replace or delete audio on their own authority: upgrades go through Quality's one watchlist and the recording's quality profile (verification, backups, approvals and replacement strategy), restores keep the damaged file, and backups are removed only by Quality's retention settings. Searches spend Quality's own budget and upgrade downloads count against the shared automatic-acquisition limits. Storage locations and the person a system workflow acts for are chosen when you use them (`needs_setup`); the quality profile a collection uses is chosen in its collection profile. Quality jobs started by a step carry the workflow's origin, and upgrades never fire `track.imported`, so these can't start themselves again.

The Sonara Watch templates (Sonara 1.9.0, Phase 37: the eleven of the release spec, five of them new versions of Collections templates rather than near-copies) never download on their own authority either: a release coming out is news, and what's requested goes through the collection's or monitoring target's acquisition mode, your permissions and the server's limits. Automatic Release Day, Favorite Artist Monitor, Weekly Music Digest, Monitoring Budget Protection and Music Video Radar are New Release Day, Monitor Favorite Artists, Weekly Collection Report, Collection Budget Protection and Missing Music Video Collection (1.1.0); Progressive Album Completion, Flexible Quality Release and Hybrid Cloud Release are Automatic Discography Completion, Flexible Lossless Collection and Hybrid Cloud Collection as they are; Release Radar, Upcoming Release Reminder and Discover New Covers are new. Dates keep their precision: reminders and "days until" exist only for releases with a known day.

The Sonara Migration templates (Sonara 1.10.0, Phase 38) act only on migrations a person approved: a workflow can't approve one, and the audit only asks Sonara Quality to analyze (format names from the old server never count as verified quality, and nothing is replaced on its authority). Parallel Migration syncs a plan you choose when you use it (`needs_setup`); each sync runs under the plan's own automation policy, and cutover is marked by you in the Migration center.

The Sonara Vault templates (Sonara 1.12.0, Phase 40) never restore, delete or override anything: backups, verifications and restore tests run with the policies and destinations you choose when you use them (`needs_setup`), restore tests restore into a temporary database and folder, and the protection of destructive operations happens inside Sonara whatever starts them; a workflow can't override it. Destinations, credentials, keys, webhooks and policies are never part of a template.

The Sonara Time Machine templates (Sonara 1.13.0, Phase 41) are personal and act on your own listening history only. They need nothing chosen when you use them (no `needs_setup`), only Time Machine turned on, and its automation for the events of its daily run (memories of the day, anniversaries). Soundtracks, collections and Rewinds are made from plays Sonara knows of, and nothing is downloaded: Restore My Memories' wishlist step only adds to your wishlist, and it's off until you turn it on. Their notifications are Time Machine's own, behind “Person allows Time Machine notifications”: sent only when you've turned Time Machine notifications on, held during your quiet hours, never twice for the same thing, with dates and counts but no names of recordings or artists. Schedules are in UTC (the monthly ones run on the 2nd at 12:00 UTC, the 2nd everywhere); today, last month and last year are in your time zone.

The Sonara Blend templates (Sonara 1.14.0, Phase 42) are personal and act on Blends you're in. A step does only what your place in that Blend allows, checked when it runs (making a playlist, keeping one, suggesting, configuring or archiving), and a workflow can't change who is in a Blend, their roles or what they share. Requests for discoveries go through your permissions, the authorized sources, your limits and the workflow's daily acquisitions: without permission to request downloads they become wishlist entries, and one request is made whoever asks. Messages to a Blend's participants are Sonara Blend's own notifications (category Blend, which each person can turn off): sent once per key, also when several participants use the same template, at most ten a day to one Blend, and a message about a track only to people who may see it. Archive a Blend When It Ends asks for the Blend and the day when you use it (`needs_setup`); the others start from Blend events and need nothing chosen.

The Sonara Insights templates (Sonara 1.15.0, Phase 43) keep numbers, make playlists and tell you about changes; they never download, delete or share anything. Two steps reach further: Library Completeness Watch scans the library folders, and Monthly Storage Report pauses background transfers, but only after an administrator said yes. The personal ones act on your own dashboards, reports and listening history. A Dashboard, Every Month asks for the dashboard when you use it, and A Playlist from Every Report for the playlist (`needs_setup`): its tracks are replaced each time, and its variables say which report it is about and which of the report's widgets has the tracks. Library Completeness Watch starts when completeness falls by the number of points set in Settings → Insights, and the costs in Monthly Storage Report are Sonara's estimates, not the provider's bill. Schedules are in UTC; “last month” is in your time zone.

The Sonara Visualizer templates (Sonara 1.16.0, Phase 44) are personal and act on your own devices only: they open, close or change the Visualizer on the device that plays, over Sonara Connect, and a step fails (or lets the workflow go on, where it says so) when that device isn't connected or the Visualizer isn't open there. They never download, delete or share anything. What a step changes is checked when it runs: you may play music, the Visualizer is on for the server and for you, you can still see the preset or collection, and a preset that flashes strongly never starts by itself on a device where nobody accepted the warning. A Collection for a Playlist asks for the playlist and the collection when you use it (`needs_setup`); Lights with the Music needs lights an administrator added and `visualizer.use`. Times are in your time zone.

## Monitoring profiles

The official monitoring profiles of Sonara Watch (Sonara 1.9.0), as portable profile files (format `sonara-collection-profile`, the registry's template kind `collection_profile`). Sonara has them built in, read-only; these files let you share or start from them elsewhere (Collections → Profiles → Import, or `POST /api/v1/collection-profiles/import`: imported profiles never acquire automatically and need review first).

| Profile | File | What it does |
|---------|------|--------------|
| Casual Listener | [`casual-listener.sonara-collection-profile.json`](profiles/casual-listener.sonara-collection-profile.json) | New releases of the artists you follow are notified, with reminders; missing music is only suggested, nothing is acquired automatically. |
| Release Day Collector | [`release-day-collector.sonara-collection-profile.json`](profiles/release-day-collector.sonara-collection-profile.json) | Albums, EPs and singles are requested from authorized sources when they come out: automatically where the server allows it and you may request downloads, otherwise for approval or through your wishlist. Older releases found later are only shown. |
| Flexible Audiophile | [`audiophile.sonara-collection-profile.json`](profiles/audiophile.sonara-collection-profile.json) | Prefers verified lossless through Sonara Quality's Flexible Audiophile profile, accepting good lossy files as temporary fallbacks. |
| Discography Collector | [`discography-collector.sonara-collection-profile.json`](profiles/discography-collector.sonara-collection-profile.json) | New and newly found older albums, EPs and singles; acquisitions wait for your approval. |
| Nightcore Enthusiast | [`nightcore-enthusiast.sonara-collection-profile.json`](profiles/nightcore-enthusiast.sonara-collection-profile.json) | Covers and nightcore versions of the songs you choose and their missing originals, at most two versions of a song; only suggested. |
| Music Video Collector | [`music-video-collector.sonara-collection-profile.json`](profiles/music-video-collector.sonara-collection-profile.json) | Official music videos of the artists you follow, acquired from authorized sources under their own video policy where the server and your permissions allow (otherwise wishlisted); the audio is only suggested. |
| Independent Music Explorer | [`independent-explorer.sonara-collection-profile.json`](profiles/independent-explorer.sonara-collection-profile.json) | Independent artists' new releases and the records they're featured on or remix, shown to you; nothing acquired automatically. |
| Minimal Storage Listener | [`minimal-storage.sonara-collection-profile.json`](profiles/minimal-storage.sonara-collection-profile.json) | Discoveries are notified, never acquired automatically; within 5 GB, efficient formats, no extra editions, remasters or duplicate copies. |
| Hybrid Cloud Listener | [`cloud-streaming.sonara-collection-profile.json`](profiles/cloud-streaming.sonara-collection-profile.json) | Eligible releases go to your wishlist; originals stay on local storage and Sonara Storage's replication makes cloud copies and streaming variants. |

They're listed under `profiles` in [`templates.json`](templates.json) (ids `io.github.open-sonara.profile.<name>`) and checked by `scripts/check_templates.py`. Profile files never hold a storage location, a quality profile id or anything else of someone's server.

## Migration plans

Plan presets for Sonara Migration (Sonara 1.10.0, Phase 38), as files of their own (format `sonara-migration-plan`, the registry's template kind `migration_plan`): which kinds of data to bring, how to treat the audio (adopted in place, read-only, or references only), the metadata and playlist policies, and an automation policy that keeps workflows quiet during the import (`suppress`, or `defer` to review them afterwards). Using one (Templates in Sonara, or Migration center → New migration → Start from a template) makes a draft plan; you pick the source, path mappings and accounts in the wizard, and nothing is imported before you approve a preview.

| Preset | File | What it does |
|--------|------|--------------|
| Zero-Copy NAS Migration | [`zero-copy-nas-migration.sonara-migration-plan.json`](plans/zero-copy-nas-migration.sonara-migration-plan.json) | Adopts an existing music folder read-only where it is: nothing copied, moved, renamed or modified. |
| Plex to Sonara | [`plex-to-sonara.sonara-migration-plan.json`](plans/plex-to-sonara.sonara-migration-plan.json) | A Plex library adopted through verified path mappings, its playlists and smart playlists, and each mapped user's ratings, play counts and history. |
| Navidrome to Sonara | [`navidrome-to-sonara.sonara-migration-plan.json`](plans/navidrome-to-sonara.sonara-migration-plan.json) | Library metadata, playlists, ratings, favorites and play counts through the Subsonic API, the music folder adopted in place. |
| Spotify History Import | [`spotify-history-import.sonara-migration-plan.json`](plans/spotify-history-import.sonara-migration-plan.json) | Your Spotify data export's listening history, playlists, liked songs and followed artists, matched to recordings where possible. |
| Last.fm Historical Merge | [`lastfm-historical-merge.sonara-migration-plan.json`](plans/lastfm-historical-merge.sonara-migration-plan.json) | Scrobbles and loved tracks merged with conservative duplicate reconciliation; without a Last.fm API key whose owner has Pro, through ListenBrainz (the description explains). |
| Lidarr Collection Migration | [`lidarr-collection-migration.sonara-migration-plan.json`](plans/lidarr-collection-migration.sonara-migration-plan.json) | Monitored artists and releases into Collections and Watch, quality profiles into Sonara Quality, all paused for review; held-back automations offered afterwards. |
| Hybrid Cloud Migration | [`hybrid-cloud-migration.sonara-migration-plan.json`](plans/hybrid-cloud-migration.sonara-migration-plan.json) | Original audio adopted locally with storage references, so cloud copies follow the storage policies an administrator approves. |
| Portable Sonara Export | [`portable-sonara-export.sonara-migration-plan.json`](plans/portable-sonara-export.sonara-migration-plan.json) | Your data from another Sonara installation through a versioned migration bundle. |

They're listed under `plans` in [`templates.json`](templates.json) (ids `io.github.open-sonara.plan.<name>`) and checked by `scripts/check_templates.py` with the rules Sonara applies: known categories, modes and policies, and never a credential, an address, a path, an account or an id of someone's server.

## Cover designs

Cover designs for Sonara Blend (Sonara 1.14.0, Phase 42), the registry's template kind `blend_artwork`. Each file is a whole template, whose `content` is the design file Sonara reads (format `sonara.blend_artwork`, version 1): the layout, which pictures fill it (album covers, artist pictures or participants' initials), the colors behind them and how the Blend's name is written. A design is data only: no code, pictures, file names or addresses. Using one (Templates in Sonara; it needs `blend.use`) keeps it with your cover designs, to choose for a Blend's cover; a Blend that uses it keeps its own copy. Initials are only of people who show their name in the Blend; everyone else is counted.

| Design | File | What it looks like |
|--------|------|--------------------|
| Record shelf | [`record-shelf.json`](covers/record-shelf.json) | Six covers from the playlist side by side like records on a shelf (artist pictures when there are no covers), on dark colors, with the Blend's name across the top. |
| Round table | [`round-table.json`](covers/round-table.json) | A circle with the initials of everyone who shows their name in the Blend, in their colors (artist pictures or covers when there are none); everyone else is counted. |
| Gig poster | [`gig-poster.json`](covers/gig-poster.json) | The Blend's name in large letters on the colors of its main genre; no pictures. |

They're listed under `covers` in [`templates.json`](templates.json) (ids `io.github.open-sonara.cover.<name>`) and checked by `scripts/check_templates.py` with the rules Sonara applies to a template and its design (the layouts, sources, colors and text it knows, at most 16 pictures and 16 KB, no unknown fields), for Sonara 1.14.0 and later.

## Dashboards

Dashboards for Sonara Insights (Sonara 1.15.0, Phase 43), the registry's template kind `insights_dashboard`. Each file is a whole template, whose `content` is what Sonara writes when you export a dashboard (format `sonara-insights`, version 1): its sections and widgets, and what each widget asks. Using one (Templates in Sonara; it needs `insights.use`) makes a dashboard of your own, with your own numbers, to change as you like. These two ask about your own listening and devices only, so nobody needs any other permission for them.

| Dashboard | File | What it shows |
|-----------|------|---------------|
| Listening habits | [`listening-habits.json`](dashboards/listening-habits.json) | The last 90 days against the 90 before: how many sessions and how long, when they begin, your week hour by hour, what you hear to the end and what you skip, which devices and apps you use, what you start music from and what you play on repeat. |
| Devices and data | [`devices-and-data.json`](dashboards/devices-and-data.json) | The last 30 days against the 30 before: how much data your music takes at home and away, by device and by day, in what quality it arrives on each device, and where you listen. |

They're listed under `dashboards` in [`templates.json`](templates.json) (ids `io.github.open-sonara.dashboard.<name>`).

## Reports

Reports for Sonara Insights (Sonara 1.15.0, Phase 43), the registry's template kind `insights_report`: whole templates too, whose `content` is an exported report (the same format) with a suggested schedule. Using one (Templates in Sonara; it needs `insights.use`) makes a report of your own. It doesn't run by itself until you turn it on; the times are in your time zone.

| Report | File | Suggested | What it says |
|--------|------|-----------|--------------|
| My month in music | [`month-in-music.json`](reports/month-in-music.json) | on the 1st of every month | The month that just ended against the one before: time, plays and active days, the tracks, artists, albums and genres of the month, your sessions, and what you heard for the first time. |
| New and not yet heard | [`new-and-unheard.json`](reports/new-and-unheard.json) | every Friday | What came into the library in the last 30 days that you haven't played yet, by album, artist and genre, and what has been waiting for one to three months. |

They're listed under `reports` in [`templates.json`](templates.json) (ids `io.github.open-sonara.report.<name>`). With the workflow A Playlist from Every Report, My month in music also makes a playlist: the tracks are in its widget `tracks`.

## Card designs

Designs for the statistics cards of Sonara Insights (Sonara 1.15.0, Phase 43), the pictures you can share: your favorite track, your top artists, a month's listening time and so on. The registry's template kind is `insights_card`. Each file is a whole template, whose `content` is the design file Sonara reads (format `sonara.insights_card`, version 1): the shape, how words and pictures are placed, the colors, and whether the period and your name are shown. A design is data only: no code, pictures, file names or addresses. Using one (Templates in Sonara; it needs `insights.use`) keeps it with your card designs, where you can also change its shape. None of these shows your name unless you turn that on.

| Design | File | What it looks like |
|--------|------|--------------------|
| Postcard | [`postcard.json`](cards/postcard.json) | Dark brown on warm paper with brick-red bars, the artwork beside the words. Wide (1200 by 630), like the previews in chats and forums. |
| Neon night | [`neon-night.json`](cards/neon-night.json) | Large centered words on violet and midnight blue, with the artwork blurred behind them and cyan bars. Tall (1080 by 1920), for stories. |
| Liner notes | [`liner-notes.json`](cards/liner-notes.json) | Cream words on bottle green with mustard bars, like the inside of a record sleeve. Square (1080 by 1080). |

They're listed under `cards` in [`templates.json`](templates.json) (ids `io.github.open-sonara.card.<name>`).

`scripts/check_templates.py` checks all three kinds with the rules Sonara applies, for Sonara 1.15.0 and later: dashboards and reports never hold an id, a time zone or an address of someone's server, and a card's words and bars have to be readable on its background. What the widgets ask for only Sonara knows, so use a dashboard or a report on a server before you commit it.

## Visualizer presets

Presets for Sonara Visualizer (Sonara 1.16.0, Phase 44), the registry's template kind `visualizer_preset`. Each file is a whole template, whose `content` is a preset file as Sonara exports it (format `sonara.visualizer.preset`, version 1): layers, effects, colors, what the sound moves and the controls a listener sees. These three use only the layers and effects that come with Sonara, so they hold no shader code and no pictures, and they draw with WebGL 2 or without it. Using one (Templates in Sonara; it needs `visualizer.use`) adds it to your presets; a new version updates it and keeps your changes where they still fit.

| Preset | File | What it looks like | Flashing, motion |
|--------|------|--------------------|------------------|
| Night clock | [`night-clock.json`](visuals/night-clock.json) | The time and the date in large, thin numbers over slowly moving dark clouds, specks of light rising that glow brighter when the music is louder, and the song in a corner. Darker between 22 and 6 o'clock; for a television or a screen beside the bed. | none, low |
| Paper garden | [`paper-garden.json`](visuals/paper-garden.json) | Flowers of thin colored lines on warm paper, turning slowly in rings, with a ripple now and then; the bass lets them grow a little. Light colors for the daytime. | none, low |
| Rain on the window | [`rain-on-the-window.json`](visuals/rain-on-the-window.json) | The cover, blurred as if seen through a window, with rain running down in front of it and drops on the glass; the louder the music, the heavier the rain. The song at the bottom. | none, low |

They're listed under `visuals` in [`templates.json`](templates.json) (ids `io.github.open-sonara.visual.<name>`).

## Visualizer collections

A collection lets presets take turns (the kind `visualizer_collection`; format `sonara.visualizer.collection`, version 1): which ones, how often, when the next one comes and how it comes in. A collection file can bring presets of its own; this one only names presets that come with Sonara. Using it (it needs `visualizer.use`) makes a collection of your own.

| Collection | File | What it does |
|------------|------|--------------|
| Calm evening | [`calm-evening.json`](visual-collections/calm-evening.json) | Aurora, Ocean, Sakura, Nebula, Ambient and Orrery take turns, a new one with every song, in a random order with a slow crossfade. None of them flashes. |

They're listed under `visual_collections` in [`templates.json`](templates.json) (ids `io.github.open-sonara.visuals.<name>`).

## Timelines

A timeline (the kind `visualizer_timeline`; format `sonara.visualizer.timeline`, version 1) changes presets, colors and values at times of one recording, and names that recording (title and artist, ISRC or MusicBrainz id). There are no official ones: a timeline fits only the song it was made for, and its times can only be set by somebody who listened to that recording. The check knows the kind, so timelines can be added here under `timelines` (folder `timelines/`, ids `io.github.open-sonara.timeline.<name>`); they may only use presets that come with Sonara.

## Overlays

Overlays show the Visualizer and what plays in streaming software, as a browser source (the kind `visualizer_overlay`). The file's `content` is an overlay's options: its size, the preset it draws (one that comes with Sonara, or the one the player shows), its elements and what of the song it may show. It never names a device. Using one (it needs `visualizer.use`) makes a new overlay with an address of its own every time; it shows something only while the server and your privacy settings allow overlays.

| Overlay | File | What it shows |
|---------|------|---------------|
| Lower third | [`lower-third.json`](overlays/lower-third.json) | The cover, the title and the artist and how far the song is in the lower left corner, with the bars of the Minimal preset along the bottom edge, on a transparent page of 1920 by 1080. Nothing shows while nothing plays. |

They're listed under `overlays` in [`templates.json`](templates.json) (ids `io.github.open-sonara.overlay.<name>`).

`scripts/check_templates.py` checks the four kinds with the rules Sonara applies, for Sonara 1.16.0 and later, read strictly: no unknown fields, no text Sonara would change, at most 400 KB with pictures inside, and never an address or an id of someone's server. The layers, effects, parameters and limits come from `scripts/visualizer_catalog.json`, a copy of the engine's catalog in Sonara (`server/sonara/services/visualizer/catalog.json`; copy it again when Sonara's changes). How much a preset flashes and moves is worked out the way Sonara does it, from its layers, effects and what the sound moves, and a preset may say more, never less. Official presets are originals under AGPL-3.0-or-later (none converted from MilkDrop or based on another preset) and say how much they flash and move. What the check can't tell offline: what shader code draws, how the pictures inside a file look, whether an overlay's controls fit its preset, and whether a timeline's times fit its recording. Open a preset in Sonara before you commit it.

## How they reach Sonara

Sonara lists workflow templates from the [Sonara registry](https://github.com/Open-Sonara/Sonara-Registry) it reads (`SONARA_REGISTRY_URL`): Flow → New → Templates, or `GET /api/v1/flow/templates`. The registry's build script copies the templates listed in [`templates.json`](templates.json) from a checkout of this repository:

```bash
cd Sonara-Registry
python scripts/build_registry.py --workflows ../Sonara-Templates --key <official key>
```

Each file becomes the `content` of a registry template of kind `workflow` (its `tags` and the file's `requires` go into the registry entry), released for its `version` and signed with the official key, so Sonara shows it as official and checks its checksum and signature before anyone uses it. Changing a template means bumping its `version`: the build refuses a changed file with an old version. Monitoring profiles and migration plans come in the same way, as templates of kind `collection_profile` and `migration_plan`; the files of cover designs, dashboards, reports, card designs and the Visualizer's presets, collections, timelines and overlays already are whole templates (kinds `blend_artwork`, `insights_dashboard`, `insights_report`, `insights_card`, `visualizer_preset`, `visualizer_collection`, `visualizer_timeline` and `visualizer_overlay`), released and signed as they are.

You can also import a file directly: Flow → Import in Sonara, or `POST /api/v1/flow/import`. Imported workflows never run before you review, publish and turn them on.

## The file format

A workflow file is what Sonara exports (contract in [FLOW.md](https://github.com/Open-Sonara/Sonara-Docs/blob/main/FLOW.md)):

```json
{"format": "sonara-flow", "format_version": 1, "name": "…", "description": "…", "version": "1.0.0",
 "author": "…", "min_sonara": "1.2.0", "scope": "personal",
 "graph": {"schema": 1, "nodes": [], "edges": [], "groups": [], "notes": [], "variables": []},
 "options": {}, "requires": {"permissions": [], "modules": []},
 "needs_setup": [{"node_id": "add", "field": "playlist_id"}]}
```

`needs_setup` lists what the person has to choose when they use it. Templates never hold secrets or ids of someone's server (playlists, webhooks, people…): leave those fields empty and list them in `needs_setup`.

## Contributing

1. Build the workflow in Sonara, test it (Test run), and export it (the workflow's menu → Export).
2. Save it as `workflows/<name>.sonara-flow.json`, write a clear `description`, set `author`, and remove anything specific to your server.
3. Add it to [`templates.json`](templates.json) (`file`, `id` `io.github.open-sonara.flow.<name>`, `tags`) and to the tables above.
4. Check it:
   ```bash
   python scripts/check_templates.py
   cd ../Sonara/server && uv run python -m sonara.services.flow.portable ../../Sonara-Templates/workflows/<name>.sonara-flow.json
   ```
   The first checks the format and the graph's shape; the second checks the node types and settings against a Sonara checkout. Fields that still need choosing are reported as `setting` and are fine when they're listed in `needs_setup`.

Community workflow templates go to the registry as entries of their own (see its README); they're shown as community templates, not official ones.

## License

AGPL-3.0-or-later, like Sonara. See [LICENSE](LICENSE).
