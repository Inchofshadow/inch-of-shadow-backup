# 🎬 Socials: parent chat

Written 2026-11-05 by the 🎬 Socials parent chat. Covers Instagram, SoundCloud, YouTube, Bandcamp.

## How Socials works (Amir, 2026-11-05)

- Side chats, one per platform: 🎬 Instagram, 🎬 SoundCloud (main folder, live data), 🎬 YouTube, 🎬 Bandcamp (own worktrees). Handovers: `ig-agent.md`, `sc-agent.md`, `youtube.md`, `bandcamp.md`.
- Every ticket is named with its platform and topic, e.g. "🎬 Socials 29 · SoundCloud inbox replies", never a bare number.
- **Max 3 tickets in 🔥 Now for all of Socials.** Side chats bring up only their Now ticket, plus one line "+N parked". ⏭️ Next waits for a free Now slot. 🅿️ Parked comes back only when Amir asks. 🔁 Routine is run by automation or the calendar and is never listed.
- Every open ticket is flagged: **🙋 Amir decides** (the work waits on him) or **🎃 Claude goes** (Claude works on it until the named blocker, then asks).
- **🌐 = the work happens in Amir's Chrome** (Claude in Chrome, inch_of_shadow profile, or Amir clicking himself). Chrome is one shared browser: only one 🌐 job at a time, never during the automation windows below, and Chrome must be open and on screen. Tickets without 🌐 run on files and APIs (HikerAPI, SoundCloud API) and can run in parallel.
- **Chrome busy windows (automation, Berlin time):** SC session 10:00 (about 1 h), SC retry 13:00 (only if 10:00 did nothing), IG session 12:00 Mon-Sat, Sunday off (task fires ~12:14, about 30-50 min; 12:00 since 2026-12-16, commit 04e67ff), Spotify for Artists read Mon 08:00. Plan 🌐 tasks outside these.
- **Every evening, when the digest arrives, the parent chat draws the SoundCloud ratio graph under it** (Amir 11-06): followers / following per day from `stats_snapshots/snapshot_*.json` (soundcloud), since 2026-09-26, with the 1:1 floor (dashed) and the targets as FUTURE points, not a band over the past (Amir 11-06): x-axis runs to Dec 31, a dotted path from today's ratio to the Dec 31 target 1.2; the Aug 2027 target 1.4-1.6 shows as a card. The digest ends with the cue line "📈 SC ratio graph below".
- **Since 11-28 (Amir: "Yes, add it") the parent chat also draws the Instagram ratio graph** under the SC one: followers / following per day from the same snapshots (instagram, data since 2026-11-06), 1:1 floor dashed, dotted path from today to the Dec 5 check at 1.2 (>= 1.2 = follows back to 16); after Dec 5 the path runs to Dec 31. Cards: ratio now, the Dec 5 check, followers gained since 11-06.
- **Start pings** (Amir 11-06): the IG session, SC session, SC retry (only when it runs) tasks each post "▶️ <run> started HH:MM" into this chat right after their gates pass (START PING line in their SKILL.md; backups SKILL.md.bak-20261106). At the end they post "🏁 <run> finished HH:MM" plus their short report (FINISH REPORT line, Amir 11-06). New IG/SC session tasks get the same lines; SC sweeps get no ping (Amir 11-06).
- **Session relays show two numbers** (Amir 11-14): Score (loop-closer, execution vs plan) and Growth (follows done/planned + reason for a gap: supply / execution / blocked). Say when the scorer waived a check. Scorer fixes = engagement code, only via IG/SC chats with his yes.
- Daily digest at about 20:00 posts into the parent chat (`stats/socials_digest.py`, task `socials-daily-digest`). Format A, blank lines between lines, YouTube/Bandcamp only when something ran there, one goals line, one Now line.

## Priority list (Amir approved 2026-11-05)

_2026-11-11: Half the Night EP release is now **Fri 2026-12-11** (was Dec 4; Amir in the Symphonic chat). "Dec 4" below = Bandcamp Friday, unchanged. Content run-up dates moved +7 days in `htn-ep-content.md`._

_2026-11-11 (main EP chat, Amir): Symphonic does NOT deliver to SoundCloud (unticked). The only SoundCloud copies are our own uploads (half-the-night, pinocchio, sets/half-the-night), public Fri 12-11 09:00. SC stats, Amplify and the pinned track run on those, and no second "official" copy comes. Beatport via Symphonic ($10/mo): the EP is on Beatport from 12-11, so add it to link lists and the smart link._

| | Ticket | Who | 🌐 | Next step / blocker |
|---|---|---|---|---|
| 🔥 | 🎬 Socials 14 · Bandcamp Friday | 🙋 Amir |  | Claude drafts the catalogue message now; Amir decides send (Nov 6) or skip to Dec 4, and sends it himself |
| 🔥 | 🎬 Socials 29 · SoundCloud inbox replies | 🎃 Claude | 🌐 | Claude re-reads the 9 threads and writes fresh drafts; blocker: Amir picks which to send |
| 🔥 | 🎬 Socials 27 · Instagram like list refresh | 🎃 Claude |  | Claude checks the scene like targets and proposes a fresh list; blocker: Amir OKs the list before it goes into the engagement data |
| ⏭️ | 🎬 Socials 23 · Instagram scene-fit score | 🎃 Claude |  | Already approved; build it inside the 300/day HikerAPI cap; blocker: first scored batch shown to Amir |
| ⏭️ | 🎬 Socials 21 · Instagram profile checks 15 → 6 | 🎃 Claude |  | Already approved, the pool is 39 (30+ condition met); blocker: none, report the change |
| ⏭️ | 🎬 Socials 2 · YouTube login renewal | 🙋 Amir | 🌐 | Amir runs the login and clicks Allow, around Nov 13 before the stats snapshot |
| ⏭️ | 🎬 Socials 17 · Bandcamp discography bundle | 🙋 Amir | 🌐 | Amir decides when to switch it on (it notifies all followers); waits for the Half the Night date |
| 🅿️ | 🎬 Socials 1 · Instagram reciprocator review | 🙋 Amir |  | Decide whether the sweep keeps skipping reciprocators |
| 🅿️ | 🎬 Socials 4 · Instagram data export | 🙋 Amir | 🌐 | Amir pulls the All-time export |
| 🅿️ | 🎬 Socials 13 · Bandcamp page basics | 🎃 Claude | 🌐 | Claude writes the checklist; blocker: Amir applies it on Bandcamp |
| 🅿️ | 🎬 Socials 16 · Bandcamp outreach | 🎃 Claude |  | Claude researches labels/curators; blocker: Amir reviews the batch |
| 🅿️ | 🎬 Socials 18 · Bandcamp supporter names | 🙋 Amir | 🌐 | Amir reads names from 3-5 similar releases |
| 🅿️ | 🎬 Socials 28 · SoundCloud SOP rule | 🙋 Amir |  | Amir OKs the wording in `sc-agent.md` |
| 🔁 | 🎬 Socials 5 · SoundCloud maintenance | 🤖 auto |  | 1st/15th maintenance run |
| 🔁 | 🎬 Socials 6 · Instagram data refresh (120d) | 🤖 auto |  | Calendar |
| 🔁 | 🎬 Socials 7 · Instagram estate sweep | 🤖 auto |  | Quarterly |
| ✅ | 🎬 Socials 26 · Instagram unfollow checks | — |  | Closed 11-06 (Amir) |

## Ticket updates (for the System chat to merge)

Add two fields to every open 🎬 Socials ticket in `plans/tickets.json`, from the table above:
- `bucket`: `now` | `next` | `parked` | `routine`
- `who`: `amir` | `claude` | `auto`
- `next_step`: the "Next step / blocker" text
- `label`: the short platform + topic name from the Ticket column, without the number (e.g. "Bandcamp Friday", "SoundCloud inbox replies"); the digest and side chats show it

Values:
- 14 now/amir · 29 now/claude · 27 now/claude
- 23 next/claude · 21 next/claude · 2 next/amir · 17 next/amir
- 1 parked/amir · 4 parked/amir · 13 parked/claude · 16 parked/claude · 18 parked/amir · 28 parked/amir
- 5 routine/auto · 6 routine/auto · 7 routine/auto
- 26: **done** (Amir 2026-11-06 "Yes, close it"): IG part done 11-04 (7/7, visual check passed); SC part done 11-06 sweep 3/3, all 47 picks unfollowed + 8 regular. Set status done.

- `chrome`: `true` when the ticket's work happens in Amir's Chrome (the 🌐 column): 29, 2, 17, 4, 13, 18 are `true`; all others `false`

Also add `bucket`, `who`, `next_step`, `label`, `chrome` to the `fields` list, and the rule "max 3 `now` per area" to `area_rule` if the System chat agrees.

- NEW parked ticket (Amir 2026-11-08): "🎬 Socials · Reel lens tool" bucket parked, who amir, chrome false. Idea: when we build a future reel/effects tool, combine the Depth Of Field Simulator (jherr.github.io/depth-of-field, MIT) with the Shadow Archive (/archive) and Effects library (/effects): one lens line (focal length, f-stop, distance, sensor) per reference, effect and shoot. HyperFrames part: in camera first (shallow focus, focus pull e.g. salt lamp -> Amir, slow push-in; no face edits, no AI); in the edit via HyperFrames zooms, punch-ins, Ken Burns, blur keyframes; fake depth blur on existing footage = AI separation, per-image go, face untouched; later option: an RM page that turns a lens line into HyperFrames zoom/blur settings. No build now. Area may fit 🎵 Release or 🎸 Studio better; System decides.

- TARGETS (Amir 2026-11-09, option B): plans/targets.json `ig_followers` rungs -> 2026-11-30: 1030, 2026-12-31: 1110 (was 996 / 1026). Reason: 988 on 11-09, +22 since 11-02 (~3/day) with 4 sessions/week at 14-16 follows; follow-back 26% since HikerAPI (65 follows, 09-14..11-01) vs 21% before (291). Check the Nov cohort follow-back around 11-16. System writes targets.json.

- NEW parked ticket (Amir 2026-11-16, "add this as a ticket for system but we will not work on it right now"): "⚙️ System · Trial reel generator (our own)", bucket parked, who claude, chrome false. Idea: our own version of RAPVILLE's trial-reel-generator. In: one frame + one song. Out: a text zone (clear of the caption band and of his face), 3 cuts tied to the song (full, 12 s from 2 bars before the chorus, 7 s first chorus line), hook slots by type (confession / callout / before-after / reframe / challenge, lines written or approved by Amir in the main chat), our grades + fonts (Albertus Nova / Marcellus), framing (mirror, 1.2-1.6x crop, slow zoom), then a ranked export list rendered as 8-12 HyperFrames trial reels. Posting rule to decide with it: the 72 h winner rule. Out: ManyChat / comment-keyword end cards (10-11 decision). Source: `plans/ig-saved-posts-review-2026-11-16.md` section 8, option E. No build now.
  - UPDATE (Amir 2026-11-16, "this reel thing we already had in my mind and had some tickets about it, we need to merge it all to a bigger picture - its a note ... for planning"): this is a PLANNING NOTE, not a build ticket. System chat: merge it with the existing reel tickets into one bigger-picture reel plan (one planning ticket, the others become its parts or close into it). Related tickets found 11-16: G-20 content round one (experiment 5 = trial reel hook variants), G-21 brand kit update from the evidence, G-23 song teaser reel, G-69 Half the Night content run-up (clips, trial reels), Machine-02 frame.md wired into the tools, Machine-04 TikTok setup (beat-cut sync), and the parked "🎬 Socials · Reel lens tool" note above (11-08). Also feeds it: `plans/ig-saved-posts-review-2026-11-16.md` options B-D (9-angle shoot sheet, new formats, comment-reply variant). Bucket stays parked; nothing starts until Amir opens the planning.
