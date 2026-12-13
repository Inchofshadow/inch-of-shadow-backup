SC QUIET-MUTUAL SWEEP, RUN 8 of 8 (2026-12-11, 00:10 Berlin, the night after run 7, finish before the 10:00 SC session; moved one day by Amir 12-08 after run 5 failed on 12-07) for Inch of Shadow. Working directory: /Users/amir/Desktop/Inch of Shadow/Inchofshadowcode

WHAT THIS IS: on 2026-12-01 Amir said "go" to unfollowing 63 quiet mutuals (followed back 60+ days ago, never liked or reposted any of his tracks); runs 1-4 did 32 of them. On 2026-12-06 he said "Also sweep the 95": the 30 left of the 63 plus the quiet mutuals who followed back 30-60 days before 12-01, 124 accounts in all (one was already gone). Goal: SoundCloud ratio up before the Half the Night release on 12-11. Follows keep running at 20 a day; this run never follows. The list is plans/sc-sweep-2026-12/sweep-124-2026-12.json (read it with the Read tool). Today's accounts are the ones with "run_day": "2026-12-10" (the list was planned one day earlier; use that run_day) (31 accounts), plus any earlier-day accounts that still show "Following" (a missed one from an earlier run). Their tracker entries carry planned_sweep, so the logger records them as planned, NOT as churn. Today is a catch-up date in config UNFOLLOW_CATCHUP_DAYS: the 10:00 session skipped its unfollow lane, so THIS run does all of today's unfollows: first the regular due batch, then today's list. The day click stop is raised to 104 today so the 10:00 session + 20 regular + the list all fit (runs 3-4 ran out of clicks; that is fixed).

START PING: send ONE message with mcp__ccd_session_mgmt__send_message to session local_7386e70d-3d22-4df0-87c1-165bfd46b8a6 (the 🎬 Socials chat): "▶️ SoundCloud sweep 8/8 started HH:MM" (Berlin time). Load the tool with ToolSearch if deferred. A failed send never stops the run.

SHELL: if the shell does not start in /Users/amir/Desktop/Inch of Shadow/Inchofshadowcode, run ONE plain cd into it first (allowed).

GATES FIRST, one plain command:
    .venv/bin/python scene_intelligence/sc_engagement.py --check-gates
VERDICT: STOP -> no clicks, append "## 16:00 sweep run 8 of 8" + "gates said STOP, no clicks" to today's report scene_intelligence/sc_session_report_YYYYMMDD.md and tell Amir in one line. VERDICT GO -> continue. The catch-up line is expected today.
Then read docs/sc-agent-context.md and docs/sc-engagement-sop.md §3c, §4.2 rules 8a and 8b-i, and §6.3 COMPLETELY.

PASS 0, PINNED BROWSER: list_connected_browsers, then select_browser deviceId a9ab2708-3093-4af1-946d-6bceb13293ef (Inch of Shadow Chrome profile), in the same message as your next Chrome call. Never act in any other connection. Not connected -> STOP, append the note to today's report, tell Amir in one line, no clicks. If a Chrome call is refused because another chat holds the Chrome queue, wait and retry every few minutes for up to 45 minutes, then STOP with that reason. Open ONE tab and use it for the whole run. Navigate to https://soundcloud.com/you, confirm the redirect to /inch-of-shadow. Then run
    .venv/bin/python scene_intelligence/sc_engagement.py --front-tab <tabId>
and check document.visibilityState is "visible" with read-only javascript. Run --front-tab again at the start of each lane and before counting any dead click (was_active false = retry that click once; was_active true = real dead click, no retry). Window minimized or covered = Amir using his Mac: --front-tab again and continue. Stop only for a real takeover (the tab navigates somewhere you did not open, typing, clicks in the page).
DEAD CLICKS: two real dead clicks in a row end that lane. CHALLENGES: a verification slider is not a block; stop clicking, tell Amir, never solve it; never write cooldown_hours/cooldown_approved_by. Silent throttle (clicks stop registering, tab confirmed active) = end the run, report it with the count.

Before lane 1, read the live follower and following numbers on soundcloud.com/inch-of-shadow and write them down (for the ratio table).

LANE 1, REGULAR DUE UNFOLLOWS (SOP §6.3):
    .venv/bin/python scene_intelligence/sc_engagement.py --plan-unfollows 20
INBOX GUARD at soundcloud.com/messages: list every conversation partner; anyone in the batch OR in today's sweep list with a thread -> .venv/bin/python scene_intelligence/sc_engagement.py --mark-keep --user-id <id> --reason inbox_thread and do not unfollow. Unfollow each from its profile header (Following -> Follow, verify it flipped), 10-15 s apart, and log each click at once:
    .venv/bin/python scene_intelligence/sc_engagement.py --log-action --action-type sc_unfollow --user-id <id> --name "<name>"
A CHURN ALERT in lane 1 = stop all unfollowing and tell Amir. An empty batch is fine.
Then a real 3-4 minute break.

LANE 2, TODAY'S QUIET MUTUALS, up to 31 unfollows:
Go down today's accounts in file order. For each, open its url and read the profile header button:
- shows "Follow" (we no longer follow it) -> skip, no log, does not count.
- profile gone / page not found -> skip, note it, no log.
- shows "Following" -> click it to unfollow, verify it now shows "Follow", then log at once with the same --log-action --action-type sc_unfollow --user-id <user_id from the file> --name "<name>" command. The logger should NOT print a CHURN ALERT for these (planned_sweep). If it does print one for a list account, note it and carry on; for anyone NOT on the list, stop and tell Amir.
Pace 10-15 s between unfollows; a 1-2 minute pause after every 8. Stop at 31 logged unfollows from the list, or when the logger prints a STOP line. Never unfollow anyone who is not in that file or the regular batch. Never follow, like or message in this run.

RUN THEM PLAIN: only the .venv/bin/python sc_engagement.py and close_loops.py commands above, no pipes, no 2>&1, no ls, no sleep, no chained commands. Read files with the Read tool, write the report with the Write/Edit tools.

CLOSE:
1. Read the live follower and following numbers again.
2. Append to today's report scene_intelligence/sc_session_report_YYYYMMDD.md (keep the 10:00 text) a section "## 16:00 sweep run 8 of 8" with: lane 1 count and names, lane 2 count and names, skipped accounts and why, dead clicks, any challenge or throttle, followers/following before and after, and how many of the 124 are left. Never write the token SESSION_INCOMPLETE unless the run really stopped early.
3. .venv/bin/python scene_intelligence/close_loops.py --platform sc --rescore
4. Report: short bullets, few emojis, simple English: score line, lane 1 and lane 2 counts, followers / following / ratio table (before -> after, floor 1:1, targets 1.25 by Dec 31 and 1.4 by Mar 31), how many of the 124 are left. Send the same text with mcp__ccd_session_mgmt__send_message to local_7386e70d-3d22-4df0-87c1-165bfd46b8a6, first line "🏁 SoundCloud sweep 8/8 finished HH:MM" (or "🏁 SoundCloud sweep 8/8 stopped HH:MM: <reason>"). Do NOT git commit.
