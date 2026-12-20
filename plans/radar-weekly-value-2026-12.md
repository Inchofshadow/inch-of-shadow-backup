# Radar weekly list: value per profile (read 2026-12-18)

For 💶 Income 5 "Radar weekly run". A read of the reports on disk. No radar run, no API call, no config change.
Keep / trim / unclear is Claude's suggestion. The pick is Amir's.

## The picture
- 💶 Cost is small: a full weekly run of all 7 profiles cost $1.31 (11-21) and $1.39 (12-13). Per profile $0.13 to $0.34 per run. The only big item is the monthly crowding check on producer-tools ($5.95 on 12-06). So the question is value, not money.
- 🔁 The three runs say mostly the same thing. Reddit has been off since 11-21 (log: "Reddit closed its public RSS feeds on 2026-11-13"), so every Inch of Shadow profile now reads only YouTube comments under the same search phrases. The top finding of 6 of the 7 profiles is the same in all three runs.
- 📭 No file on disk records a use of any 11-21, 12-06 or 12-13 report. The one planned use, the Half the Night tags brief (11-16, built on the 11-06 music-seo report), was never started and its 20 Nov cut-off passed (`plans/handovers/income/income-500.md`, line 469).

## What was read
- Weekly list = `gap_radar/schedule.json`, "weekly": 7 profiles.
- Runs that wrote reports for all 7: 2026-11-21 (one-off, Amir's yes), 2026-12-06 (monthly run, includes the weekly list), 2026-12-13 (weekly run). 21 reports.
- Runs that wrote nothing: 11-11, 11-15, 11-29 (radar cap reached), 11-22 (5-day guard). Source: `~/Library/Logs/InchOfShadow/gap-radar-launchd.log`.
- Reading depth: every finding's title, strength, post count and "Use" line in all 21 reports; scene-outreach 11-21 in full. Cost and post counts are from each report's first line.
- Reports: 6 profiles in `gap_radar/reports/<profile>/`, money-back in `/Users/amir/apartmentcode/radar/reports/money-back/`.
- Older build-day reports (11-05 to 11-07) exist too; they are not weekly runs and are not counted here.

## Table

| Profile | What it searches | Runs read | Cost per run (Claude) | Posts per run | What it found | Used anywhere? | Suggestion |
|---|---|---|---|---|---|---|---|
| producer-tools | Tools, plugins and workflows producers ask for or complain about. Sources now: App Store, Stack Exchange, YouTube, GitHub | 3 (11-21, 12-06, 12-13) | $0.20 / $0.19 / $0.21. Plus $5.95 crowding check on 12-06 | 186 / 180 / 178 | Same 10 themes each run (EBM and acid rack packs, Max for Live utilities, lost work, MIDI clock sync, plugin state, Elektron kits, mobile sketch). 12-06 crowding check: 1 open (all-in-one Max for Live meter with key detection, "price ceiling is low"), 1 unclear (groovebox loops into finished songs), 8 crowded | not on disk | ✂️ trim to monthly. The crowding check that decides an idea runs monthly anyway, and the themes did not change week to week |
| song-ideas | Feelings, scenes and stories darkwave, post-punk and coldwave listeners describe. Source now: YouTube comments | 3 | $0.17 / $0.19 / $0.18 | 284 / 349 / 299 | "Dancing through the sadness" is finding 1 in all three (5/5). Also in all three: the song as lifeline, solitude, concrete ruins, borrowed nostalgia, the dark club at midnight, commute and routine. Each finding has one lyric prompt. New per run: night driving (12-06), dystopian film scene and after-club calm (12-13) | not on disk. Whether Amir reads these for his writing is not on disk | ❓ unclear. Themes repeat, so weekly adds little, but only Amir knows if the prompts help the songs |
| brand-marketing | What listeners of dark electronic and post-punk acts love or hate about how artists show up. Source now: YouTube comments | 3 | $0.13 / $0.15 / $0.16 | 131 / 161 / 170 | Same six in all three: full live sets with timestamps, steady release rhythm, film homage in videos, one recurring surreal motif, the singer's face on camera, "return to the dark core". Also demand for extended and club edits. Search phrases are Boy Harsher videos (log 12-13), so it is mostly one act's fans | not on disk | ✂️ trim to monthly. Same findings three times, narrow sample |
| ig-hooks | Questions and words that repeat in comments on dark disco, EBM, coldwave posts. Source now: YouTube comments only (no Instagram data in these runs) | 3 | $0.16 / $0.19 / $0.21 | 224 / 317 / 318 | Finding 1 in all three: track ID asked by timestamp (5/5). Also in all three: "come to my city", nostalgia with age stamps, where and when people listen, release requests. New on 12-13: viewers want to see the room and no host talking; nobody asks about gear. Each finding carries a sample caption line (draft only, his voice rule applies) | not on disk | ✂️ trim to monthly. Same hooks three times; the name says Instagram but the data is YouTube |
| music-seo | Words people use to search for and describe this sound. Source now: YouTube titles and comments | 3 | $0.34 / $0.32 / $0.32 (the most expensive) | 441 / 479 / 454 | Stable in all three: bare "dark disco" is taken by a pop song, always pair it (5/5); slash stacks "Dark Techno / EBM / Industrial"; "dark dance" as lead term; both spellings Darkwave and Dark Wave; EBM read as EDM trap; mood words (melancholic, cinematic); comparison acts (Kompromat, Miss Kittin, I-F); goth and vampire words; track ID and where-to-buy requests | Planned once: `plans/handovers/release/htn-tags-from-radar-brief.md` (11-16, on the 11-06 report). Never started. Reports from 11-21 on: not on disk | ✂️ trim to monthly, or on demand before a release. Search words did not move in three weeks; worth acting on at tag time, not weekly |
| scene-outreach | Blogs, radios, playlists, channels, labels and parties that fans recommend. Source now: YouTube comments | 3 | $0.17 / $0.18 / $0.15 | 205 / 265 / 194 | Book Club Radio is finding 1 in all three (Brooklyn, USA). Also repeated: VAMPIRA'S FRIDAY PLAYLIST, Márian mix series, NTS. New names each run: Tinzo + Jojo, Detriti Records (12-06); ELECTRONATION, Toldem, SECTION. (12-13). Also: listeners reward "human-made, no AI". Weak point: almost every "Use" line is "check the outlet's own page", so no route in. Already in our files: Book Club Radio (`plans/ig-follow-contacts-2026-11.md`), Detriti (label research). The others: not in our files | not on disk. Overlaps with 🎵 Release 28 "YouTube channel finder" | ✅ keep. The only profile that brought new names every run, and the cheapest. Each name still needs its route checked before it is a target |
| money-back | Where people in Germany got money back and how. Sources: Stack Exchange, YouTube, GitHub (12-13 log: Stack Exchange 0, GitHub 0, so YouTube only) | 3 | $0.14 / $0.16 / $0.16 | 48 / 69 / 73 | Same in all three: file the tax return free in ELSTER; claim §35a household services from the Nebenkostenabrechnung; check the Steuerbescheid. Mietpreisbremse claim appears 12-06 and 12-13 (big but slow, helper keeps about 25%). All three reports end with the same line: no usable data on train, flight, deposit, GEZ or contract refunds | not on disk | ✂️ trim to monthly. Smallest sample, same three tax tips each week, and its own reports say the sources miss most of the question |

## Counts
- ✅ keep: 1 (scene-outreach)
- ✂️ trim: 5 (producer-tools, brand-marketing, ig-hooks, music-seo, money-back). Trim here means move from "weekly" to "monthly" in `gap_radar/schedule.json`, not delete.
- ❓ unclear: 1 (song-ideas)

## Not on disk
- Whether Amir read any of the 21 reports.
- Any use of a weekly report in a caption, tag, lyric, outreach list or tax action.
- Whether the Instagram source (HikerAPI leftover) ever ran for ig-hooks or brand-marketing in these runs: the logs show YouTube only.

## Sources
- `gap_radar/schedule.json`, `gap_radar/schedule_state.json` (last run 2026-12-13)
- `~/Library/Logs/InchOfShadow/gap-radar-launchd.log`
- `stats_snapshots/claude_spend.json` (radar in December so far: $9.39 at the 12-13 run)
- `plans/tickets.json` (Income 5, Income 6 Reddit, Release 28)
