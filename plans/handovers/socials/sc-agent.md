# 🎬 Socials: SoundCloud agent (SC hub chat)

Written 2026-11-05 06:00 by the SC hub chat. This chat runs all SoundCloud work: the daily automation, discovery supply, sweeps and the SC inbox. The IG agent is the other 🎬 Socials chat.

## Where things stand

**Account (live, end of 11-04):** 469 followers, 457 following, ratio 1.03:1. Floor 1:1, target 1.4-1.6:1. Goals: Nov 30 510 followers, Dec 31 600 at 1.2:1, Aug 2027 1000 at 1.4-1.6:1. The Oct 31 mark of 420 was reached; the 1.1 ratio was missed.

**Daily automation (all running, all local Berlin time):**

| Task | When | What |
|---|---|---|
| SC refresh 1/3, 2/3, 3/3 | 06:30, 07:30, 08:30 | Discovery crawl, about 30 candidates each. SoundCloud allows 100 API reads per hour, so it is split into three runs. Run 3 sends the daily health report and commits data. |
| Sc engagement | 10:00 | Up to 20 unfollows (10-day window), 20 warm-up likes + 20 follows, PASS C maintenance likes, hard stop 60 actions. |
| SC 13:00 retry | 13:00 | Runs only when the 10:00 run logged nothing (`--retry-gate`), closes with `--rescore`. |
| Sc monthly maintenance | 1st + 15th, 12:00 | `sc_maintenance.py` + `hygiene_check.py`. |
| Sc weekly release stats | Fri 18:00 | Release track stats. |

**Manual-follow sweep (in progress, Amir's request 11-03):**
- Amir ticked 47 accounts he followed himself (not automation follows) for unfollow, on a private picks page: https://claude.ai/artifact/TYi8tzqJzpdgYinP3rsGyG (db collection `picks`). Final list: `plans/sc-sweep-picks-2026-11-03.json`.
- Done: 16 on 11-03 at 21:00 (run by hand in this chat), 16 on 11-04 at 16:15 (sweep run 1, plus 12 regular unfollows). Remaining: 15 (file positions 33-47).
- Runs left: **Thu 11-05 16:15** (sweep 2/3: the remaining 15 + regular due batch), **Fri 11-06 16:15** (sweep 3/3: regular due batch + any leftover). One-time tasks `sc-sweep-run-2-1105`, `sc-sweep-run-3-1106`; they disable themselves after running.
- On 11-04..11-06 the config `UNFOLLOW_CATCHUP_DAYS` raises the day caps, so the 10:00 session skips its own unfollow lane and the 16:15 run does those unfollows. After 11-06 everything returns to normal by itself (dated entries).
- Contact info of all 76 non-following own follows (emails, links, booking lines, full bios) was saved BEFORE any unfollow: `plans/sc-follow-contacts-2026-11-03.md` + `.json`.
- The swept accounts go on `permanently_unfollowed` in the tracker, so the automation never re-follows them.

## Decisions made (recent)

- **Follow cap 10/day extended to 11-23 (Amir "go" 11-15).** 11-15: 506 / 412 = 1.23:1 (11-10 was 1.11). Goal ~376 following; back to 20 on 11-24 by itself (ea12f0a).

- **Retry days scored on volume (Amir "Yes, fix it" 11-15, finding from the System Fable gate).** close_loops: with a "## 13:00 retry run" section + logged actions, only that section decides "truncated externally"; a retry with no Chrome keeps the old path. 11-14 rechecked read-only: still 10/10 on volume.

- **oren greenberg (or-g, id 9999750) rejected, 11-27 (Amir "Skip him", via 🎬 Socials).** No profile location, unsure on the blocked-country rule. Rejected with --mark-rejected; no longer on --eligible-candidates. ELAGATO. (tracker name still "Manuela Haerle", id 25773994): the 11-25 PASS C like was logged without --user-id and the name had changed, so last_engaged stayed 10-06. 11-30 (Amir "Yes, set it"): last_engaged set to 2026-11-25 (one-line change, backup scene_intelligence/backups/sc_follow_tracker.before-elagato-2026-11-30.json), so the 30-day PASS C gap counts from the real like.
- **k.meower (/kathibanan, id 73617865) and DJ HYCATA (/dj_hycata, id 1288313491) marked as ghosts, 11-16 (Amir "Yes, mark both").** Both SC profiles are gone ("We can't find that user"). Tracker: no_longer_following + no_longer_engage + marked_dead_at 2026-11-16, same as mono.archive. No unfollow logged. Checked: neither shows up in --plan-unfollows or --pass-c-targets anymore. Backup: scene_intelligence/backups/sc_follow_tracker.before-ghosts-2026-11-16.json.
- **Will Bloøm (willfuckingbloom, id 1069431259) dropped, 11-13 (Amir "Unfollow, drop from list").** Profile says Jerusalem, Israel (SOP 4.3 rule 13). On ig_blocked_accounts.json (c9ce914), tracker no_longer_engage, unfollowed in Chrome 12:25 (verified Following -> Follow back) and logged. Not on permanently_unfollowed (the logger skips that for this path), but the blocked list keeps discovery from ever re-adding him.

- **Half the Night EP on SC (11-11, from the main EP chat).** Release Fri 2026-12-11 (was 12-04). Symphonic does NOT deliver to SoundCloud: our own uploads (half-the-night, pinocchio, sets/half-the-night) go public 12-11 09:00 and are the only SC copies; stats, Amplify and the pinned track run on them. Beatport via Symphonic from 12-11. On 12-11: the EP link goes to TheTallMan and Owo Barry (promised in the 11-06 replies).

- **11-10 end-step stall fixed (Amir "y" via Socials).** 11-08 and 11-10 runs both stalled on `cd .../scene_intelligence && ls -t sc_session_report_2026110*.md ... | head -3` (not approved, so the scheduled run waited and ended). 11-10 closed from the log: 42 actions, close_loops 10/10. sc-engagement SKILL.md got an "END STEP, NO IMPROVISED SHELL" paragraph after the report line: prev report via the Read/Glob tools, report via Write, Bash only for close_loops / sc_engagement.py. Backup: ~/.claude/scheduled-tasks/sc-engagement/SKILL.md.bak-2026-11-10. Check tomorrow's run writes its report itself.

- **11-08 session closed after the fact (Amir "Yes, close it" via Socials).** The 10:00 run logged 40 actions (12U, 10F, 18L), then stopped about 11:21 at a Bash tool-approval prompt right after its Chrome follower read (the transcript shows only "Request interrupted by user for tool use", not the command). Report written from the log; close_loops 10/10 ("session truncated externally"). Watch: if this repeats, find the un-allowlisted command in the run's last step.

- **Follow cap 10/day 11-07..11-16 (Amir "B", 11-06).** Following stayed ~457 because 20 follows/day refilled what unfollows removed. Goal: following ~376 (476/376 = 1.27:1) by ~11-16. Config FOLLOW_CAP_DAYS, was 20; back to 20 on 11-17 by itself. Check the daily following count against the path (~-6 to -10/day).

- **Anyone in the outreach list stays followed** (Amir 11-03, "if we approach someone i dont wanna remove the follow"), any status including passed. 9 such accounts were removed from the sweep. Personal-network accounts and anyone with an SC inbox thread are also never swept.
- **G-03 option A (10-24):** a reciprocator who stops following back becomes a normal unfollow candidate (`FOLLOWBACK_LOST_UNFOLLOW = True`).
- **PASS C re-check pause (11-03):** targets with no track in the last 90 days are marked with `--mark-passc-checked` and stay off the list for 14 days. It worked at once: 8 PASS C likes on 11-04 against 2 the day before.
- **Discovery:** seed rotation (least recently crawled first); techno is fine, numbers matter most (10-07); new seeds Moravie_, Local Suicide, Blank Wave/Shia LaBiff, CURSES; three refresh runs a day because of the 100 reads/hour limit (10-25).
- **13:00 retry** when the 10:00 run did nothing (10-25).
- **Dennis vd Berg: never unfollow** (keep_following).
- **Sweep runs at 16:15** (Amir moved them from 18:30, then 16:00), a few hours after the 10:00 session, so no single sitting goes far past 60 clicks.
- **Temporary Files Rule (10-24):** research saves text only, scratch downloads go to the Trash; `fetch_text.py` + `hygiene_check.py`.
- **Inbox:** drafts are always shown to Amir first; "send yourself" covers only the drafts named in that exchange.

## Open decisions (Amir's call)

1. **SC inbox replies (🎬 Socials 29).** 2026-11-06: all 29 threads read (context in plans/sc-inbox-context-2026-11-06.md), 10 need a reply, drafts below under "Unsent drafts"; Amir picks which to send. Nothing sent.
2. **Dated follow cap of 15 ("soften")** to lift the ratio faster. Offered twice, not taken; not needed once the sweep ends.
3. **The 37 early tracker follows** (7-9 days old, no follow-back) were offered for the sweep and not chosen; nothing pending unless Amir asks.

## Key files

- Code: `scene_intelligence/sc_engagement.py`, `sc_engagement_config.py` (THE LAW for caps), `sc_weekly_health.py` (refresh + health), `close_loops.py` (scorer).
- State: `scene_intelligence/sc_follow_tracker.json` (read `stats.active_follows`, never subtract), `discovery_candidates_<date>.json`, `sc_rejected_candidates.json`, `sc_seed_rotation.json`, `engagement_log.json`, `sc_session_report_<date>.md`.
- Docs: `docs/sc-engagement-sop.md`, `docs/sc-agent-context.md`.
- Sweep: `plans/sc-sweep-picks-2026-11-03.json`, `plans/sc-sweep-2026-11-03.json` (live pull), `plans/sc-follow-contacts-2026-11-03.md`, `plans/sc-sweep-page/index.html`.
- Scheduled task prompts: `~/.claude/scheduled-tasks/<task>/SKILL.md`.
- Commits this stretch (local only): 458a432 PASS C pause, 2a85877 + 359564a sweep allowances, 18f1520 travel notes removed.

## Linked tickets

| Ticket | Status | Note |
|---|---|---|
| 🎬 Socials 1 | waiting | Reciprocator-skip review |
| 🎬 Socials 4 | waiting | IG data export pull (also feeds the SC manual-follows intake) |
| 🎬 Socials 5 | waiting | Oct 1 SC maintenance: archive session_reports.json + nina files |
| 🎬 Socials 8 | done | SC tracker: notice when a reciprocator stops following back (G-03) |
| 🎬 Socials 18 | in progress | Supporter notes by hand, names matched to IG/SC |
| 🎬 Socials 26 | in progress | Unfollow sweep verified from the follower list |

## Not merged anywhere else (lives only in this chat)

- The 10-21 inbox reply drafts are now copied in full below under "Unsent drafts" (they were only in the chat transcript before 11-05).
- The outreach-stays-followed rule is below as a proposed SOP line and in Claude's memory file `sc-manual-follow-sweep-2026-11.md`; `docs/sc-engagement-sop.md` itself is not edited yet.
- Uncommitted SC data (normal; the 08:30 refresh run commits it): tracker, rejected candidates, 11-03/11-04 session reports, loop-close reports.

## SC inbox read 2026-11-30 (read only, nothing sent or liked)
New since 11-06: Raw Signal + Dan Vaxx (both followed back 11-19/20, thank-you notes; Dan Vaxx shared a Bandcamp track), Andre Heil (new trade track "John BeeR zum Abend" 11-21, not liked yet), KSNXSGT/HARUN closed ("thanks mate"), Owo Barry (11-08 "send them my way" = 📅 11 Dec EP send already planned), Daribone (Amir sent the EP 11-13, no reply yet). Skip: ZEMANDAN (promo push), Chachxii (label favour ask), Katur (EP share, we unfollowed 11-04), Amelia Brooks (review offer = promo seller), Noah Wilson (bot). Amir "Yes, send 1-3": sent 11-30 to Raw Signal ("Thank you for the follow back :) Happy to connect!"), Dan Vaxx ("Thank you so much :) Will give it a listen!"), Andre Heil ("John BeeR zum Abend is super cool, danke :)", after a muted play + like, logged sc_like). All verified in the thread.

## Quiet-mutual sweep 63, 12-02..12-05 (Amir "go" 12-01) + goal ladder re-set
- Goals (46c75d7): 1,000 followers by Mar 31 2027 (was Aug 2027), ratio 1.25 by Dec 31, 1.4 by Mar 31. Config GOAL_*, SOP §3b table, RM ratio graph, monthly-maintenance task text.
- Dry run 12-01 (30 SC reads): live 506 following / 573 followers. 253 quiet mutuals (follow back, never liked/reposted any of our 11 tracks); protected: 61 engaged, 6 outreach, 1 inbox, 5 keeps; 29 of his own non-mutual follows left alone (his 11-03 keeps). Files: plans/sc-sweep-2026-12/ (live-lists, engaged-with-our-tracks, quiet-mutuals-dryrun).
- Approved: the 63 who followed back 60+ days ago -> plans/sc-sweep-2026-12/sweep-63-2026-12.json (run_day 16/16/16/15). Tracker entries tagged planned_sweep (backup backups/sc_follow_tracker.before-quiet-mutual-tag-2026-12-01.json); the logger skips the CHURN ALERT for tagged entries only (test in tests/test_sc_followings_floor.py). UNFOLLOW_CATCHUP_DAYS 12-02..12-05 = 16/16/16/15 (10:00 sessions skip U2; the 16:00 runs do regular batch + list). One-time tasks sc-quiet-mutual-sweep-1-1202 .. -4-1205, prompts plans/sc-sweep-2026-12/run-N.md.
- Old data: 13 of 80 mutuals we unfollowed left (16%). Stage 2 (95 who followed back 30-60 days ago) only if churn stays low and Amir says so.
- Amir: "ask me in 5 days how i feel about it". Task sc-quiet-mutual-sweep-checkin-1206 (12-06 11:00) posts the check-in with numbers to the 🎬 Socials chat; when its notice reaches this chat, ask him here too.
- 12-06 status: runs 1-4 did 32 of the 63, 1 kept (Ab Wilson, inbox), 30 left. Runs 3-4 hit the day click stop (76/75) because the 10:00 session (43-49 clicks) + 20 regular unfollows count toward the same stop.
- 12-06 Amir (via 🎬 Socials) "Also sweep the 95": plans/sc-sweep-2026-12/sweep-124-2026-12.json = 30 leftovers + 94 who followed back 30-60 days before 12-01 (DJ HYCATA already gone), 31 a day 12-07..12-10. Outreach/keep/gone re-checked; inbox guard runs live each run. 94 tracker entries tagged planned_sweep "quiet-mutual 2026-12-06 (Amir go)" (backup backups/sc_follow_tracker.before-quiet-mutual-tag-2026-12-06.json). UNFOLLOW_CATCHUP_DAYS 12-07..12-10 = 44 each (click stop 104, unfollow cap 64; config backup backups/sc_engagement_config.before-sweep124-2026-12-06.py). One-time tasks sc-quiet-mutual-sweep-5-1207 .. -8-1210 at 16:00, prompts run-5..8.md (template run-prompt-template-2.md). Tasks were saved WITHOUT Auto mode (created from a session-relayed turn): runs may pause on permission prompts.
- Unrelated: tests/test_stats_collect_skip.py fails (fixed 11-05 date fell out of the 30-day window); IG stats, not SC.

## Unfollow wait 10 -> 6 days, 2026-12-01 (Amir "6 days")
Why: ratio 1.26 (11-24) -> 1.11 (11-30). 20 follows/day but only 5-9 unfollows/day, because the 10-day wait left few accounts due (follows from 11-20..11-23 were capped at 10/day). Since 10-01, 88% of follow-backs came by day 4, 95% by day 6. Change: UNFOLLOW_AFTER_DAYS = 6 (config backup scene_intelligence/backups/sc_engagement_config.before-unfollow6-2026-12-01.py); planner uses followed_at + 6 for older follows too. 12-01 check: 57 due now (20 in batch, 37 deferred), so ~20 unfollows/day until the backlog clears (~12-03). Goal: ratio up before the 12-11 Half the Night release; estimate ~1.25 on 12-11 with 20 follows/day (hypothesis). Set back to 10 only on Amir's word.

## Seeds, 2026-11-30 (Amir "1 + 2")
1. Every candidate + follow now saves seed_id / seed_name / seed_kind (list or reciprocator) (3ddfb50). Measure follow-back per seed ~12-15, then drop weak seeds.
2. New hand-picked seeds from our own data (rekordbox, IG mutuals, scene genre), Amir removed identified_patient, Quadratschulz, __rapha____; live check 11-30 (12 SC reads) dropped following < 200: Innershades 4, r.missing 13, Younger Than Me 114, Randolph & Mortimer 157. Added 8 at the top of DISCOVERY_SEEDS: Mr TC, Luccaleeloo, A-Tweed, zaatar___, discopastors, Raderkraft, Mushrooms Project, Potochkine. _assemble_seeds now puts never-crawled list seeds first, inside the 20 label slots (35/20 split kept). Real-data check: tomorrow's first 8 seeds are exactly these. Config backup: scene_intelligence/backups/sc_engagement_config.before-seeds-2026-11-30.py.

## Followings floor in discovery, 2026-11-30 (Amir "A: follows filter")
Why: follow-back flat at 21-31%/week since Oct and flat by follower band (100-200 25%, 200-300 22%, 300-600 22%, 600-1000 31%, follows 10-01..11-22); discovery never checked how many accounts a profile follows (UTOP1A: 214 followers, follows 1). Change: DISCOVERY_MIN_FOLLOWINGS = 30 in sc_engagement_config.py; discovery skips followings_count < 30 (missing field = keep); candidates carry "followings"; sc_follow logging copies it to the tracker entry ("followings"). Tests: tests/test_sc_followings_floor.py (3), SC suite 227 passed. Takes effect at the next morning refresh; candidates already in older files have no followings value and are not filtered. Measure: follow-back by followings band once the 12-01+ cohort matures (~12-15).

## 11-30 missed session, re-run 13:20 (Amir "Yes, run it")
10:00 stopped at PASS 0 (pinned Chrome not connected). The 13:00 retry then skipped because MY inbox like (Andre Heil, ~12:55) was the 1 logged action; --retry-gate cannot tell an inbox like from a session. Re-ran sc-engagement by hand 13:20 once the Chrome queue was free (run local_3357633c). Lesson: on a day the 10:00 run logged nothing, do inbox likes AFTER 13:00 or tell Amir the retry will skip. Possible gate fix (count only session lanes, or ignore likes tagged inbox) needs Amir's yes; engagement code.

## SC inbox replies SENT 2026-11-06 ~13:30-13:45 (Amir "Yes, send 1-10")

All 10 below went out word for word, each checked in the thread after sending. Before the "liked" lines: Herzblut played muted 28 s + liked + logged; Stories 021, LEMNISCATE and A Body Without Witness were already liked (checked). Slip: Stories 021 was already liked and my first click UNLIKED it; re-liked at once and verified (54, "Unlike"). Rule since: check the like state before clicking. Next: watch for answers; the EP goes to TheTallMan + Owo Barry when out (promised).

### The sent texts

Full per-thread context: `plans/sc-inbox-context-2026-11-06.md`. Amir 11-06: "u dont need to push links by force", answer like a human; a track only where the thread is a track trade. Amir picks; nothing goes out unasked.

1. Unseen-Kollektiv (needs muted 20-30 s play + like first; he writes very short): "Hey hey :) Stories 021 is so good, very nice selection! Thanks for sharing"
2. TheTallMan (writes "Hello mate !!", signs "Take care,"): "Hello mate !! Thank you so much, really happy you liked it :) Yes, an EP is coming, two new tracks. I'll send it to you as soon as it's out. Take care!"
3. Owo Barry (❓ sound line): "Thank you so much :) The new ones go a bit more to the dancefloor, acid with a darker edge. Will send them when they're out!"
4. Andre Heil (needs muted play + like of Herzblut first; trade thread, track optional: Insomnia set): "Herzblut für die Niederlande is super cool, love the energy and the bass :)"
5. IKALEE (verify the like on "Sequel to Empty Rooms" first; writes cryptic + 🖤; trade thread, track optional: Farewell): "Sequel to Empty Rooms is beautiful, I liked it a lot 🖤"
6. HARUN (like logged 10-26, verify it shows before sending): "Hi, how are you? :) Thank you so much! A Body Without Witness is super cool, I really liked it."
7. DJ Slowbridge: "Hi :) my pleasure! Greetings from Berlin"
8. erhan__music: "Thank you! 🖤"
9. WORSTFØLD: "Welcome back! :)"
10. Noah Wilson: "Hey, how are you? :)"

## Proposed SOP line (not in the SOP yet)

For `docs/sc-engagement-sop.md` §6.3 (unfollows), proposed wording, for Amir's OK before anyone edits the SOP:

> **Outreach contacts stay followed (Amir, 2026-11-03).** Never unfollow an account that appears in `plans/outreach-batches.json`, whatever its status (proposed, drafted, needs rewrite, passed, sent). Match on the SoundCloud URL, an email in the bio, or the contact name. The same holds for the personal network list and anyone with a SoundCloud inbox thread. Before any sweep, re-run this check against the current outreach file and drop every match from the batch.

## ⚙️ System 69 · SC tasks on the project venv: DONE

Already moved 2026-11-11 21:05-21:20 by the System 69 side chat (Amir "do it now"); details + undo in plans/strategy/system-69-python-switch-2026-11-08.md. Checked 11-15: all 7 SC tasks call .venv/bin/python (backups SKILL.md.bak-2026-11-11-python), the .venv allow rules exist, and every run since 11-12 worked (sessions 11-12..11-15, maintenance + weekly report 11-15).

## Ticket updates (for the System chat to merge)

- 🎬 Socials 36 · SC status counts: done 11-08 on Amir's go, commit 27f2b76 (get_status counts active follows only: 397, was 1328). Display only. RM restart left to System (its server, pid started 00:47).

- M4 state-file rotation (Batch 4): Amir 11-07 "Yes, as you say" = CHANGE: yes to .bak 14 days -> Trash + .gitignore; no to splitting engagement_log.json for now. enrich_soundcloud.py may move to archive/si-discovery/. Sent to System; System does the moves with dry run + undo.

- 🎬 Socials 26 · unfollow sweep (SC part): sweep run 3/3 on 11-06 16:15 finished; all 47 of Amir's picks are now unfollowed (0 left), plus 8 regular unfollows. 16:15 end: 476 followers / 457 following = 1.04:1. Amir 11-06: keep it open.
- RM /sc-automation (System D17): SC chat answered (b) read-only status view, no run button, no test-auth (11-06).

- 🎬 Socials 29 · SoundCloud inbox replies: 2026-11-06 all 29 threads read, who-is-who in plans/sc-inbox-context-2026-11-06.md, 10 replies sent on Amir's go (no forced links, tracks liked before any "liked" line). Done; close.

- 🎬 Socials 26 (M-13): add note "2026-11-03..06: manual-follow sweep of 47 own follows Amir ticked (picks page, live follower pull, outreach/personal/inbox excluded, contacts saved first). 32 done by 11-04, last 15 on 11-05 16:15." Close it after the 11-06 run if Amir agrees.
- New ticket, 🎬 Socials (next free number): "SC SOP: write the 'outreach contacts stay followed' rule into docs/sc-engagement-sop.md §6.3 and the sweep planner" (P3, S).
- New ticket, 🎬 Socials (next free number): "SC inbox: reply drafts for TheTallMan, HARUN, erhan__music, Noah Wilson, DJ Slowbridge, Owo Barry, Andre Heil, WORSTFØLD, Ika Lee" (P2, S, waiting on Amir).

## Proposed fact fixes from ⚙️ System (2026-11-05)

Not applied: `docs/sc-agent-context.md` sits next to the engagement automation, so nobody edits it from the System chat. Source: `plans/strategy/review-2026-11-05-fixlist.md`. Truth: songs are the main line since 2026-09-13 (not public); next electronic release Half the Night EP (Half the Night + Pinocchio), date open, as early as possible; no 3 EPs.

- Row 11, `docs/sc-agent-context.md:29-31`. Now: "The 2026 release plan. Three EPs across different styles." Proposed: Release plan: songs are the main line (not public). Next electronic release: Half the Night EP, date open.
- Row 12, `docs/sc-agent-context.md:33-39`. Now: "EP | Genre | Targeting flavor ... flexes with the EP". Proposed: rename the table to "Genre framings for targeting"; framing flexes per release, not per EP.
- Row 13, `docs/sc-agent-context.md:41`. Now: "as of 2026-08-27 the most recent release is The Deceiver". Proposed: add: next is the Half the Night EP (Half the Night + Pinocchio), date open, as early as possible.
- Row 14, `docs/sc-agent-context.md:138`. Now: "Currently: farewell-single." Proposed: Currently: none active (check the file).
- Row 15, `docs/sc-agent-context.md:139`. Now: "Currently: Farewell, EBM/Acid, May 15." Proposed: read the file; next release is the Half the Night EP, date open.
- Row 16, `docs/sc-agent-context.md:147`. Now: "Currently active campaign: farewell-single -- targets being pre-warmed include". Proposed: remove the line, or: no active campaign; verify in `promotion_log.json`.

## Proposed from ⚙️ System (2026-11-06): platform jobs

Not applied: `docs/sc-agent-context.md` and `docs/sc-engagement-sop.md` sit next to the engagement automation, so nobody edits them from the System chat. Source: `plans/strategy/platform-plan-songs-2026-11-05.md` (approved by Amir 2026-11-06, D5). Exact lines to add, for the SC chat to place:

- `docs/sc-agent-context.md`, in the release plan block (rows 11-13 above touch the same lines), add:
  > **SoundCloud's job (approved 2026-11-06):** home of the electronic lane, and a side door for the songs. Electronic releases run as today (Half the Night EP next, date open). Songs get one follower-only early drop per single (Artist Pro), then public and Amplify inside 14 days, uploaded direct and not via the distributor, so Amplify applies.
- `docs/sc-agent-context.md`, same block, the measures line:
  > **What we measure for this job:** electronic, plays in the first 14 days, Amplify result, likes and reposts; songs, follows gained from the gated drop. Still a guess: whether a gated track becomes Amplify-eligible when made public; test on a non-key track first.
- `docs/sc-engagement-sop.md`, under the goal, one line:
  > Engagement serves SoundCloud's one job, the electronic home: seeds and cadence stay electronic, the songs lane does not change SC cadence. Full plan: `plans/strategy/platform-plan-songs-2026-11-05.md`.


## Proposed from ⚙️ System (2026-11-06): state file rotation (M4, Batch 4)

Not applied; the engagement state is yours. Facts today: `scene_intelligence/engagement_log.json` is 1.7 MB and
grows every session; the SC tracker health refresh writes a 500 KB `.bak` three times a day (55 untracked
`.bak.*` files in `scene_intelligence/` now). Proposal, for your yes and your dry run:
- `engagement_log.json` keeps the current month; older months move to `scene_intelligence/archive/engagement_log-YYYY-MM.json.gz` by a small script you own, run on the 1st; every reader that scans history reads the archive too (list the readers first).
- `.bak.*` files: keep 14 days, then Trash (never rm), and add `scene_intelligence/*.bak.*` to `.gitignore` so they never enter git (the 23 files under `backups/sweep-20260831/` stay as they are).
- Test: one session after the rotation must log, score and report exactly as before.
Reply in your handover's "Ticket updates" with yes / change / no.
## 12-06 10:00 session stall (fixed 21:57)
- 10:00 run logged 20 unfollows, then a like log without --contact-key failed; it ran a piped grep, sat on a permission prompt 10:08-10:56 and died (no report). 13:00 retry skipped by design (20 actions logged).
- Fixes (Amir "make the fixes and run it now"): sc-engagement SKILL.md now carries the exact sc_like command (--contact-key = artist slug) and a never-grep line (backup SKILL.md.bak-2026-12-06; the retry task reads the same file). Missed marshall like logged 21:57. Session re-run via Run now at 21:57 (local_532d417f).
- Sweep tasks 5-8: Auto mode set by Amir 12-06 ("i did 2 already").
- 12-07 02:07: SC pause cleared on Amir's "Yes, resume" (pause was cap violation sc_unfollow 21 > 20 from the 12-06 21:58 re-run, score 7/10). Gates for 12-07: cooldown CLEAR, pauses none, catch-up cap 64 (10:00 skips U2), VERDICT GO.
- Finding, no change without Amir's go (engagement code): --plan-unfollows hands out a full batch of N without subtracting unfollows already logged that day, so a same-day re-run can exceed the cap. Possible fix: plan min(N, day cap - today's logged unfollows).
- 12-07 Amir "Yes, fix it": --plan-unfollows now plans min(N, day cap - unfollows already logged today) via unfollow_plan_limit(); prints "0 candidates: cap already reached" when nothing is left. Checked on the real log: 12-06 -> 0 (21/20 logged), 12-07 -> 20 of cap 64, leaving 44 for sweep run 5's 31. Tests tests/test_sc_plan_unfollows_daycap.py. Backup backups/sc_engagement.before-planner-daycap-2026-12-07.py.
- 12-07 16:00 sweep run 5 failed at 16:24 (network ENOTFOUND), 0 unfollows on 12-07. Amir 12-08 "Run 5 now, shift 6-8": task 5 re-armed for 12-08 03:50 (run_day 2026-12-07 accounts; 12-08 is a catch-up day, cap 64). Task 6 -> 12-09 16:00, task 7 -> 12-10 16:00 (prompts keep their planned run_day). UNFOLLOW_CATCHUP_DAYS + "2026-12-11": 44 (backup backups/sc_engagement_config.before-shift-2026-12-08.py). run-6..8.md re-dated.
- Task 8 moved by Amir's ask to 12-11 00:10, the night after run 7 (before the 10:00 session; 12-11 cap 64 already set).

## SC inbox: Half the Night release messages 2026-12-11 (from the 🎵 EP chat brief, Amir go in this chat)
Live inbox read 14:24, drafts + send log in plans/sc-inbox-htn-release-2026-12-11.md. Sent 14:31-14:37: 14 messages (link = HTN track inside the EP set, Pinocchio plays next, checked) + 🔥 comments on Andre Heil and DJ Jedi Master tracks. Kurt Kjergaard excluded (Amir answered him on IG). Minus RF Star, Mtrex, Neurish sent ~14:40 on his yes (17 in all). Chrome queue: the hook knows this chat as session bd15e6e3-a4ea-4eeb-ac1e-b7887414f629, claim with that id.

### SC show-host DMs, Half the Night (2026-12-11 ~17:25-17:32)
- Source: plans/htn-show-hosts-post-release-2026-12-11.md (approved by Amir in the 🎵 EP chat ~16:05), relayed by the EP chat.
- Pre-check: the full SC inbox (36 threads) had no earlier thread with any of the 4, so all were new conversations.
- Sent word for word via the profile Message form, with the recipient chip checked before each send:
  - Dynamic D (Dennis) /dennis-vd-berg
  - Pierre Rubin // DJ Gerhardt /bengerhardt
  - GANGHAUS /ganghaus1
  - Hypnotic Groove /hypno_groove
- Verified: all 4 sit at the top of the inbox, once each. My tab is closed; Chrome is released. The 13 IG message tabs were not touched.
- Seen: Dan Vaxx replied ~1h earlier ("The Cream Caramel track is available for any label..."). No reply sent.

### SC DM Jouan Reid, Half the Night DJ wave (2026-12-12 18:59)
- Text relayed by the 🎵 EP chat (approved there 12-12). The first send was blocked by the permission check because the approval was relayed; Amir then said "Yes, send it" in this chat.
- Pre-check: none of the 40 inbox threads was with him. Sent word for word via the profile Message form (recipient "jouan reid" checked first); it shows once at the top of the inbox. Chrome released.
- Seen: DJ Slowbridge replied "True!" ~1h earlier. No reply sent.

### SC prefill for Amir to send (2026-12-12 ~19:15)
- Filled in 6 tabs in his Chrome, NOT sent (Amir sends):
  - Replies: TheTallMan (thanks + Bandcamp code 5z3m-xeus, the 4th code; log it in htn-dj-promo.md once sent), Curioxas ("I'll give it a listen"), erhan__music ("Congrats on the new track!", no repost promise).
  - DJ wave new threads (texts from plans/htn-dj-wave-2026-12-14.md): Vox Sinistra, Innershades, Tassilo Vanhöfen. None had an earlier inbox thread (41 threads checked).
- Checked, no reply needed: DJ Slowbridge (Amir already wrote "True!"), KSNXSGT ("<3"), Dan Vaxx (said he'd like the track + a label note about his own track).
- 19:20 Amir: "exclude replies for now". The 3 reply boxes were emptied (TheTallMan, Curioxas, erhan__music); code 5z3m-xeus stays unused. Only the 3 DJ-wave forms stay filled.
- ~19:30 Amir got "Unable to send message. Please retry." on Innershades. Inbox check: none of the 3 DJ-wave messages (Vox Sinistra, Innershades, Tassilo) went out; last sent = Jouan Reid 18:59. Cause unknown (hypothesis: SoundCloud limit on new conversations per day, 5 new ones 12-11/12-12). Chrome released.
- Amir: Innershades line = "I've really liked your music for years and play it often in my sets!" (not prefilled; Chrome released, send was failing).
- ✅ Amir sent Vox Sinistra + Tassilo Vanhöfen himself (both seen at the top of the inbox, 12-12 evening). Innershades DROPPED by Amir ("dont work"). SC DJ wave list is now done (Quadratschulz + Pagliara excluded 12-12).

## SC pool fix A, 2026-12-14 (Amir "A: both fixes", asked via 🎬 Socials "fix SC pool")
- Why: the 12-14 session opened 68 to find 20 follows (34 rejected). The pool size was fine (106 in the file, 52 eligible); the quality was not. 12-12..12-14: 374/374 candidates came from reciprocator seeds, because the 100 reads/hour stop hits before the curated list. Since 11-15: reciprocator seeds 40% of opened rejected vs list seeds 10%; follow-back 22% vs 23%. Rejects (273): house 136, EDM 34, progressive 29, trance 27, pop 22, ambient 20, dnb 16.
- Change 1: _assemble_seeds interleaves list seed, reciprocator, list, ... (35/20 split kept over the full 55). Real-data check: tomorrow's first seeds = Pinkman, Jason Ellis, iptamenosdiscos, Unseen-Kollektiv, periodicarecords...
- Change 2: _tracks_mostly_offscene(recent) skips a candidate when at least half of the named primary track genres are off-scene (config DISCOVERY_OFFSCENE_TRACK_GENRES; allowed first: DISCOVERY_ONSCENE_TRACK_GENRES = acid house, tech house, techno trance, synth pop, dark disco, italo, ebm, new wave). No extra API call.
- Tests: tests/test_sc_pool_quality.py (10) + the reciprocator-first test rewritten to the new order. SC suite 290 passed; full suite 1745 passed, 1 failing (test_stats_collect_skip) fails without this change too.
- Backups: scene_intelligence/backups/sc_engagement.before-pool-fix-2026-12-14.py and sc_engagement_config.before-pool-fix-2026-12-14.py.
- Live from the 12-15 06:30 refresh. Measure: reject share in the 12-15..12-17 sessions (target well under 40%), candidates per refresh, follow-back of the cohort ~12-25.
- 12-14 evening, release raise: Amir asked to raise the automation for release week. Checked: 60-click stop is per sitting (clicks died at 42 on 09-07/09-18; the ~96-click days 12-08..12-11 were two sittings); only FOLLOW_CAP_DAYS is dated; warm-up likes / like cap 32 / stop 60 are fixed. Old release_boost 4% = 26 follows on 05-15..05-17 at big accounts (median ~1,500 followers), not The Deceiver. Expected gain of +10 follows/day for 4 days = ~9 followers. Amir: "keep it as is, check the pool tomorrow". Caps unchanged (20/20/20). One-time task sc-pool-check-1215 (12-15 12:30) writes plans/sc-pool-check-2026-12-15.md. If the reject share is clearly better, a lasting 25 follows/day is the option to put to him.
- 12-15 pool check (12:30, read-only, plans/sc-pool-check-2026-12-15.md): 57 candidates (8 list, 49 reciprocator), 35 eligible after the session; session 20/20/20; rejects 2 (1 house from a reciprocator seed, 1 EDM/trap from a list seed) vs 34 on 12-14; reject share rejects/(rejects+follows) = 9% (2 of 22) vs 63% (34 of 54) on 12-14 and the "about 40%" noted before; 19 of 20 follows from reciprocator seeds, 6 of 8 list-seed candidates not touched.
- 12-15 ~12:50 inbox read (Amir asked): no new incoming message since 12-12 (41 threads, top = Vox Sinistra, Tassilo, jouan reid, all without a reply). Still unanswered: TheTallMan (will put Pinocchio in a mix), Curioxas (his mix, asks like/repost), erhan__music (asks a repost). Code 5z3m-xeus went to Moran 12-14 (EP chat), so TheTallMan's code = 5th, btv6-j3al, NOT sent yet. 3 reply drafts shown to Amir, waiting for his yes. Chrome released.
- 12-15 12:49 ✅ TheTallMan reply SENT (Amir: "ahhh ok give him the code"): thanks + code btv6-j3al offered "if you don't have Half the Night yet" + yum link. Verified in the thread and at the top of the inbox. Code logged in htn-dj-promo.md (next free = 6th). Curioxas + erhan__music drafts still not approved, not sent. Chrome released.
- 12-15 12:55 Amir: "for the others do what they ask for and ask the same". Done from his account: Curioxas "Different Wavy Mix" liked + reposted; erhan__music "SYNK" reposted (both confirmed by the "You reposted" dialog). No comment written. Reply texts (reposted + ask a repost of Half the Night) shown to Amir, NOT sent, waiting for his yes. Note: SoundCloud track pages now render inside iframe.webiIframe (buttons found by label Like / Repost in its contentDocument). Chrome released.
- 12-15 13:04 ✅ Amir: "commet firre emji on thier tarcks somewhere and send". Commented 🔥 on Curioxas "Different Wavy Mix" and erhan__music "SYNK" (both show as "You ... 🔥" at the top of the comments). Replies SENT: Curioxas "Hello :) Done, liked and reposted! If you like Half the Night, a comment and a repost would help me a lot too :)"; erhan__music "Done, reposted! 🖤 If you like Half the Night, a comment and a repost would help me a lot too :)". Both verified at the top of the inbox, no send error. SC inbox now has no unanswered thread. Method note: the comment input in the new track page needs real typing (computer click + type); the JS value setter leaves Post disabled. Chrome released.

## Quiet-mutual sweep 30, 2026-12-18 night (Amir 12-18 00:10 "yes and than we can unfollow 30 but please check if we been in touch with someone or he is important for the future")
- Fresh check 12-18 00:20 (47 SC reads): live 660 followers / 399 following; 13 tracks; 268 mutuals, 182 quiet, 166 in the tracker without keep; 52 followed back 30+ days ago. Files: plans/sc-sweep-2026-12/live-lists-2026-12-18.json, engaged-with-our-tracks-2026-12-18.json, sweep-30-2026-12-18.json (accounts, kept_out, ripe_not_in_this_30).
- Screen: SC inbox (43 threads, none of the 52), plans + people file + booking list + releases text search. Kept out (6): ELSI (outreach list + Berlin promoter, Renate), Nagellack, manque, Yamu (Berlin), SinKhOle Underground (collective), Star Seeds Report (show/series). 16 ripe ones not in this 30 (STASIC ... Stark) wait for a next round.
- Run 00:33-00:49, one sitting, same method as runs 5-8: UNFOLLOW_CATCHUP_DAYS["2026-12-18"] = 44 (config backup backups/sc_engagement_config.before-sweep30-2026-12-18.py), 30 tracker entries tagged planned_sweep "quiet-mutual 2026-12-18 (Amir go)" (backup backups/sc_follow_tracker.before-quiet-mutual-tag-2026-12-18.json). Lane 1 regular due batch 14/14, lane 2 quiet mutuals 30/30, every click verified on the profile header (regular: Follow; mutuals: "Follow back") and logged; no CHURN ALERT, no dead click, no challenge. Logger after: unfollows 44/64, clicks 44/104. Today's 10:00 session skips its unfollow lane (gates print the catch-up line). close_loops --rescore NOT run by me (the 10:00 session closes the day); no session report section written.
- Live after: 661 followers / 356 following = 1.86 (before 660 / 399 = 1.65).
- TOKEN: the SC API returned 401 at 00:18. .sc_user_token.json was rewritten 12-17 08:45 by stats/collectors.py _sc_refresh_token(), which saves the token WITHOUT obtained_at; the engine then never refreshes (get_user_token needs obtained_at) and its own _refresh_token got HTTP 400 invalid_request. Fixed for now: refreshed once through the collector's function and stamped obtained_at (verify_auth OK). The cause is still there: the next collector refresh drops the stamp again. Fix proposed to Amir, not done.
- Method notes: profile pages are still the old layout (.userInfoBar button.sc-button-follow, aria-label Unfollow -> Follow / Follow back); track pages are the new iframe layout. A 4-profile browser batch lost its connection once; state was confirmed with GET /me/followings/<id> (404 = not following) before logging. Batches of 3 ran clean.
- Seen in the inbox, not opened: new activity at the top from KSNXSGT and ZEMANDAN. One SoundCloud messages tab of mine dropped out of my tab group and stays open in his Chrome.
- TOKEN FIX 12-18 01:10 (Amir "Yes, fix it"). Real cause found: the engine's _refresh_token sent the client keys only as a Basic header and SoundCloud answers HTTP 400 invalid_request (reproduced twice); with the keys in the form body the same URL returns 200. The collector's missing obtained_at was the second half. Changed: sc_engagement._refresh_token (keys in the body, no Basic header; backup backups/sc_engagement.before-token-fix-2026-12-18.py) and stats/collectors._sc_refresh_token (stamps obtained_at, keeps the refresh token when the reply omits it, file mode 600). tests/test_sc_token_refresh.py (4). Live: engine refresh OK, verify_auth OK. SC + stats tests 340 passed, 1 failing = the known test_stats_collect_skip. Not checked: what the dead token cost on 12-17 (follow-back detection after 08:45), and since when the Basic form fails.
