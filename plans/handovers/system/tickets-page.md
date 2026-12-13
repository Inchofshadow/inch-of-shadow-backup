# ⚙️ System 113: master tickets page (handover, 2026-12-08)

## What it is
- One private claude.ai page with every open ticket of both boards, its detail and who takes care of it.
- Link: https://claude.ai/artifact/RK2WVDtEGhpkzroK5hkrVD (slug `c4dfa530-ec7d-45bc-90f2-bc5b67244280`, private to Amir; sharing is his own action).
- It is a view. `plans/tickets.json` and `plans/control-panel/tickets.json` stay the only boards. Nobody edits tickets on the page.
- Amir approved the look on 2026-12-08 ("looks good") after one change: no endless scroll, groups closed except 🔥 now, "more info ›" on every row.

## Files
- `tools/tickets_page.py`: reads both boards, the handovers and the status forms; writes `plans/tickets-page/index.html`.
- `plans/tickets-page/template.html`: the page. Edit this, never the built `index.html` (not in git).
- `plans/tickets-page/status/<area>.json`: one status form per area, filled in by that area's parent chat.
- `tests/test_tickets_page.py`: 10 tests.

## Update rule (agreed with Amir 2026-12-08: way A, republish on write)
After every write to either board, the chat that wrote it (the ⚙️ System chat) does three steps:
1. `python3 tools/tickets_page.py` (build; a board that fails the validator builds nothing).
2. Publish `plans/tickets-page/index.html` with the artifact server's `publish_files`: the slug above, `as: index.html`, `base_version` = the live version from `get_artifact`.
3. `python3 tools/tickets_page.py --published` (records that the published page matches the boards).

The ticket text never passes through the model, so a republish costs one script run and one tool call.

## Chat reports ("Ask chats for status", Amir 2026-12-08)
- Each parent chat keeps its form in `plans/tickets-page/status/` current: per ticket `still_right`, `chat` ("parent" or the side chat's title) and one `change` line. First round: all six answered on 2026-12-08, 85 of 85 tickets, 12 changes.
- The page shows this as "Held by the side chat" and "Chat says", marked as a report. A "change" line is a Ticket update: the ⚙️ System chat merges it into the board, then the form row goes back to `still_right: true` with an empty `change`.
- A new ticket gets a row when the form is rebuilt: delete the area's form only after its changes are merged, then run `--status-forms`.

## When the page is stale
- The page shows "Data from <day, time>" at the top and a warning line when the copy is 3 days old or more.
- `python3 tools/tickets_page.py --check` exits 1 and says whether the built file or the published page is behind the boards. Fix: the three steps above.
- The check also counts the status forms and which handover files name a ticket, so a filled form or a new handover makes the page "behind" too (seen 12-08: this file itself named the ticket).

## What is cut on purpose
- Email addresses, phone numbers and key-shaped strings are replaced by "[left out]" in every text field. Only the 3 newest notes of a ticket are carried.
- No engagement data, nothing from `plans/passwords-2fa/`.

## Status (2026-12-08)
- The three steps after every board write are in the ⚙️ System chat's routine (plans/handovers/system/system.md).
- Safety net, Amir 2026-12-08 "go": system-daily-brief-2 runs the three steps as Part 2, after the brief is posted, and ends with "🎫 Tickets page republished." or "⚠️ Tickets page not republished: <reason>". Steps tested once from the ⚙️ System chat (build, publish, --published, --check all OK). A real scheduled run is not tested yet: the first one is the 20:00 run.
- Risk for that first run: no approval rule covers tools/tickets_page.py or the claude-artifacts tools, so it may stop on approval windows. Approval rules are Amir's own click.

## Not done
- A `chat` field on the board would replace the status forms as the source for "which chat holds it".
- Opus read (Fable gate) done 2026-12-08. Two fixes: a chat report older than the board's last update of the ticket no longer shows the red "chat reports a change" flag (it says the board may already include it); old ids in "waits on" (Formats-04, G-20 ...) are shown as area labels.
