# 🎬 Socials: YouTube (side chat)

Written 2026-11-05 by the YouTube side chat (under the 🎬 Socials parent). First handover for this lane.

## Where things stand

- **Channel:** @InchofShadow (`UC44w8onw7I0uTWD4ykPwdLQ`), 11 official audio videos (published 2026-08-17 to 09-04). Topic channel carries Farewell and The Deceiver.
- **Numbers (last snapshot 2026-10-13):** 507 views (299 at the 09-14 baseline, +70% in 29 days), 0 subscribers gained from the catalog, 5 subs total. Top sources: related videos, subscribers, playlists, search. Next planned snapshot ~2026-11-13: `python3 tools/yt_snapshot.py --since stats/2026-10-13.json` (3 API reads; needs a valid login).
- **API login: EXPIRED.** The OAuth app is in Testing mode, so the login lasts 7 days. Last renewal 2026-10-21 (token file written 18:20), so it ran out around 2026-10-28. Any API work (yt_apply, yt_thumbnails, yt_snapshot) needs Amir to run the renewal first: `python3 tools/yt_auth.py` in `/Users/amir/Desktop/Inch of Shadow/youtube/`, then click Allow in the browser (on 10-21 the first click did not save, the second did). Publishing the app is not possible without a website of Amir's own.
- ~~**Pinocchio is paused** (Amir, 2026-11-02, no new date).~~ Superseded: Pinocchio shipped with Half the Night on 2026-12-11 (see the 12-11 entries below). The YouTube checklist in `releases/pinocchio-single.json` is untouched (no render, no metadata file, no upload). The planned 11-06 Premiere, and with it the open "does a Premiere accept a 4K file" question (PLAYBOOK §6 and §11), wait for the new date.
- **Last change on the channel:** 2026-10-21, Bandcamp campaign links (`?campaign=yt-desc`) on videos 06-11 (🎬 Socials 11 · YouTube descriptions Bandcamp link, done).

- **2026-12-10: Studio Profile biography filled** (was empty). Text = prose part of the approved channel bio (no links, no email), 469 chars; Amir approved and pasted it himself. Stored as `bios.youtube_profile` in `artist_profile.json`. Still names NaNa Disc (the "drop NaNa Disc everywhere?" question from Beatport 2026-07-11 stays open).

## Open decisions (Amir's call)

1. **When to renew the login.** Only needed right before API work; nothing is scheduled that needs it today. The next natural moment is the ~11-13 stats snapshot or Pinocchio's new date.
2. **Pinocchio's new date.** Decides when the YouTube release steps (render, metadata, Premiere, Shorts, end screen) start.

## Key files (all outside the repo unless noted)

- `/Users/amir/Desktop/Inch of Shadow/youtube/PLAYBOOK.md`: single source of truth (algorithm, runbook §5, formats §6, gotchas §10, open questions §11).
- `/Users/amir/Desktop/Inch of Shadow/youtube/PLAN.md`: original catalog plan.
- `youtube/tools/`: `yt_auth.py` (login renewal), `yt_apply.py` (metadata, playlists, publishAt; `PREMIERE: yes` mode), `yt_release.py <slug>` (prints the release steps, `--draft` writes a metadata file), `yt_thumbnails.py`, `yt_snapshot.py`, `render.py`, `gen_metadata.py`. Token: `youtube/tools/yt_token.json` (never print it).
- `youtube/metadata/NN-slug.txt` (one per video, 01-11), `youtube/backups/`, `youtube/stats/2026-09-14.json` + `2026-10-13.json`, `youtube/thumbnails/`.
- Repo: `releases/pinocchio-single.json` (YouTube checklist items `yt_*`), `plans/weekly-stats.md` (Monday summary, includes YouTube numbers).

## Linked tickets

| Ticket | Old id | Status |
|---|---|---|
| 🎬 Socials 2 · YouTube API login renewal | M-01 | waiting (login expired ~10-28; Amir clicks Allow) |
| 🎬 Socials 3 · YouTube stats snapshot vs 09-14 baseline | M-02 | done (10-13 run; next check ~11-13 noted in the ticket) |
| 🎬 Socials 11 · YouTube descriptions Bandcamp link | BC-03 | done (Bandcamp lane, touched YouTube) |

## Ticket updates (for ⚙️ System to merge into tickets.json)

- **M-01 (🎬 Socials 2):** `blocked_on` still says "next ~2026-10-20", which is stale. Suggested: `blocked_on` = "Login expired ~2026-10-28 (last renewal 10-21). Amir runs yt_auth.py and clicks Allow before the next API work." Add note: "2026-11-05: checked token file, expiry passed; not renewed, nothing scheduled needs it yet."

---

## 2026-12-08 · 🎬 Socials 43 · HTN YouTube 4K + Premiere (side chat of the 🎵 Release EP chat)

**Done (🎃)**
- Renders, 3840x2160, store cover (`Releases/Half the Night EP/Artwork & Designs/Half the ngiht EP.jpg`, the file Symphonic got), blurred-cover background as the 11. Audio decoded = bit-identical to the masters (24-bit PCM). Durations 5:28.8 / 6:09.5 = masters. Frames checked at 0:01 and late in each track.
  - Upload files: `youtube/renders/12 - Inch of Shadow - Half the Night (Official Audio).mov` (301 MB), `13 - Inch of Shadow - Pinocchio (Official Audio).mov` (338 MB). `.mkv` (FLAC) kept beside them.
  - Fallback: same names + ` 1080p.mov` (Premiere limit).
- `tools/manifest.json` entries 12 + 13 (backup of the old manifest was in the scratchpad only).
- Metadata: `youtube/metadata/12-half-the-night.txt`, `13-pinocchio.txt`. D2 word for word, `PREMIERE: yes`, playlist "Half the Night EP" (new, yt_apply creates it public + Full Catalog). Tags incl. BPM (127 / 126), no key anywhere, no em-dashes.
  - ONE gap: the "Listen:" line = `[TODO smart link ...]` (no HTN Hypeddit URL exists on disk). yt_apply refuses the file until it is filled or the line is dropped.
- Thumbnails (plain cover frame): `youtube/thumbnails/covers/12-half-the-night.jpg`, `13-pinocchio.jpg`.
- RM: `yt_render` ticked 12-08.

**Premiere + 4K (YouTube help, read 12-08):** only "output greater than 1080p isn't supported for Premieres". Whether a 4K file is refused or just plays 1080p during the Premiere is not stated; nor 4K afterwards; nor chat off. Plan (PLAYBOOK §6): upload the 4K .mov, try "Set as Premiere"; if Studio refuses, Amir picks 1080p Premiere or 4K without.

**Next steps, in order**
1. 🙋 Drag both 4K `.mov` files into Studio. No metadata, don't publish. Visibility > Schedule > Fri 11 Dec + time > tick "Set as Premiere". Suggested time 18:00 Berlin (Half the Night), 18:10 (Pinocchio, after HTN ends), before the 18:30 reel. NOTE: the release-day playbook row says 09:30; whichever he picks, that row follows.
2. 🙋 `cd "/Users/amir/Desktop/Inch of Shadow/youtube" && python3 tools/yt_auth.py` (login expired ~10-28; click Allow, maybe twice).
3. 🎃 with his go: `python3 tools/yt_apply.py 12 13` (dry run) → `python3 tools/yt_apply.py --apply 12 13` (title, D2, tags, made-for-kids false, playlists; never touches the schedule).
4. 🎃 with his go: add `12:"<id>",13:"<id>"` to IDS in `tools/yt_thumbnails.py`, `--dir thumbnails/covers` dry run → `--apply`.
5. 🙋 End screen: Import from video > The Cure > Save (both).

## Ticket updates (for ⚙️ System to merge into tickets.json)
- **🎬 Socials 43 · HTN YouTube 4K + Premiere:** status in progress. Note: "2026-12-08: both 4K renders + 1080p fallbacks done, D2 metadata files + cover thumbnails ready, RM yt_render ticked. Waiting: Amir uploads in Studio + sets Premiere time, renews YouTube login; smart link URL for the D2 'Listen:' line."
- **🎬 Socials 2 · YouTube API login renewal:** needed now for 🎬 Socials 43 (before Fri 11 Dec).

### 2026-12-11 update · 🎬 Socials 43
- ✅ Amir uploaded both 4K .mov files (private): Half the Night `VSlozAR-xcU`, Pinocchio `N-iMDe2pgbY`.
- ✅ yt_apply --apply 12 13: title, D2 text (the "Listen:" smart link line dropped, since no HTN smart link exists; Amir 12-10), 12 tags, made-for-kids false. New public playlist "Half the Night EP" `PLSL6vmqAtYvk` holds both (no duplicate); both added to Full Catalog. The first run hit a 409 "already exists" on the playlist insert right after creating it and stopped before #13; the re-run finished cleanly.
- ✅ Thumbnails set (plain cover frames). Side effect: yt_thumbnails.py loops over every id in IDS, so it also re-set the 11 catalog videos to the same cover files that have been live since 09-14 (same files, dated 09-14, so nothing visibly changed). Next time: limit the run to the new ids.
- RM: yt_uploaded, yt_metadata, yt_thumbnail ticked 12-11.
- ⏳ Open: Premiere/schedule (Amir in Studio; both still private with no publishAt), end screen (Amir), smart link into the description once it exists (edit the metadata files, re-run yt_apply 12 13).

## Ticket updates (for ⚙️ System)
- **🎬 Socials 43:** 2026-12-11: uploaded, metadata, playlists and thumbnails done. Left: Amir sets the Premiere time + end screen; smart link added when it exists.
- **🎬 Socials 2 · YouTube API login renewal:** renewed by Amir 2026-12-10 17:48 UTC; it expires again around 12-17.
- 2026-12-11 ~00:20: Amir: remove "Written and produced by Inch of Shadow." Done in both metadata files + re-applied. Credit line now "Mixed and mastered by Inch of Shadow at Ambertone Studios, Berlin." (Amir saw the full text; only this line changed.)
- ✅ Premieres set by me in Chrome (Studio Details page > Visibility > Schedule; the quick popover on the Content list kept Done grey because its default time 12:00 AM was already past). **4K answer: Studio accepts "Set as Premiere" on a 4K upload** (PLAYBOOK §11 can close this). Half the Night Fri 11 Dec 18:00, Pinocchio 18:15 (time list has 15-min steps only). API readback: public watch pages, scheduledStartTime 18:00 / 18:15. RM yt_premiere ticked.
- ⏳ Left: end screens (Amir), smart link line once it exists, live chat toggle not looked at.
- **Ticket update 🎬 Socials 43:** Premieres scheduled 18:00 / 18:15 on 12-11; only end screens + smart link left.

### Lessons from 🎬 Socials 43 (side chat closed 2026-12-11)
1. The brief called D2 "approved". Only its middle paragraph was (Amir 11-10). Amir caught the credit lines. Check what was approved before putting any text live.
2. `yt_thumbnails.py` loops over EVERY id in IDS, so it re-set the 11 catalog thumbnails (same files, no visible change). Limit the run to the new ids next time.
3. Studio's Visibility popover on the Content list keeps Done grey when its default time (12:00 AM) has already passed. Use the video's Details page > Visibility > Schedule and pick the time from the list (15-minute steps only).
4. **A 4K upload CAN be set as a Premiere** (Studio, 12-11). PLAYBOOK §11 question answered; no 1080p render needed next time.
5. The Chrome upload tool is capped at 10 MB, so video uploads stay Amir's drag.
6. Amir's "done" after a multi-step list meant only the login. Check every step on the live channel before ticking anything.
7. The first playlist insert right after creating a playlist returned 409 "already exists"; a re-run 20 s later was clean.
8. Credit name in track texts (Amir Miller instead of Inch of Shadow): asked, change list shown, then "nevermind". Rule unchanged; snapshots in youtube/backups/credit-line-before-20261211_001344.json and data/soundcloud/buy-links-before-20261211_001349.json.

**Left (not in this chat):** end screens on both videos (Amir, Studio); smart link line in the description once the link exists (edit metadata 12/13, then `yt_apply.py --apply 12 13`).
- 2026-12-11 ~00:25: ✅ End screens on both videos (Import from video > The Cure: Subscribe + Best for viewer, last 20 s), done by me in Chrome on Amir's ask after he freed the queue; Half the Night reopened to confirm. RM yt_end_screen ticked. Tip: the import picker's search box does not filter, so pick the tile by its name with find.
- 2026-12-11 ~00:50: Amir asked for BPM on YT, SC, Bandcamp. Line "Half the Night 127 BPM · Pinocchio 126 BPM" added under the music paragraph: YouTube both videos (metadata 12/13 + yt_apply), SC Half the Night + Pinocchio tracks (API, before/after checked), SC EP set via the website in Chrome (API playlist PUT returned 403, nothing changed by it; the web edit saved, API readback: line there, 2 tracks, private). Bandcamp album About = Amir pastes (no automation). Log: data/soundcloud/bpm-line-applied-*.json (not written: the script stopped at the 403 before logging).
- ⚠️ Near miss + fix: a scheduled Premiere reads as privacyStatus "public", so yt_apply took the "already public" path and wrote status (privacy public, made-for-kids false, embeddable) on both. API readback right after: still "upcoming" at 17:00Z / 17:15Z, so no harm. Fixed in youtube/tools/yt_apply.py (backup youtube/backups/yt_apply.py.bak.20261211): liveBroadcastContent "upcoming" now counts as not live, so the Premiere path writes text only; the dry run now prints the Premiere time.
- 2026-12-11 ~01:00: Bandcamp album About: I pasted the BPM line in Chrome (his 11-14 paste rule), Amir clicked Update Album; reload confirms the line saved and the pre-order still "in-progress" (release step stays at 09:00).
- 2026-12-11 15:23 (from the 🎵 Release main chat, on Amir's word, relayed by 🎬 Socials): **Premieres cancelled.** Both videos have been normal public videos since 15:21, checked logged out: Half the Night youtu.be/VSlozAR-xcU, Pinocchio youtu.be/N-iMDe2pgbY. Nothing waits for 18:00 / 18:15 any more. The 12-11 lines above about 18:00 / 18:15 Premieres are history. Not checked by this chat; RM `yt_premiere` tick not touched.
