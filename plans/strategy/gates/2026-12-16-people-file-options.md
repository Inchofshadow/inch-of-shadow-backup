# Opus gate: people file + pre-draft check options (2026-12-16)

Reader: Opus (one read-only reader started from the side chat, no Chrome, no API, no Gmail, engagement code not opened).
Written by: Fable 5.2, 15 Dec 2026, `plans/people-file-options-2026-12.md`, for ⚙️ System 116 and ⚙️ System 117.
Asked by Amir in the side chat on 15 Dec: "Opus read first".
This record was written down by Fable from the reader's report. Fable re-checked the corrections marked ✔ at the source before changing the file.

## Verdict

Approve with fixes. The picks hold: Option B (a person record plus a send log) and Option 2 (lists first,
Chrome only for the thread). The file was not build-ready as written. No redo.

## Claims checked by the reader

- Wrong: "59 different @handles" in `htn-dj-promo.md`. 8 were email domains. Real count 51. ✔
- Wrong: "0 on the booking cards". EP handles appear on the cards (for example `sharlese_m`, `counterterraism`). ✔
- Misleading: "the 14 Dec list pull failed", as if rare. `own_lists/` holds 2 complete pulls and 21 named `failed-` since 10 Nov. ✔ (Fable counts the following side complete in 18 of the 21; the reader said 19.)
- Partly: the promotion agent's "Outcome capture" writes the DJ pool and the master, not the promotion log. ✔
- Partly: "no DMs" in the backup. Everything under `scene_intelligence/` goes up encrypted; only real DM text never leaves the Mac. ✔
- Partly: `htn_dj_handle_check.py` is a one-off with 2 handles written in, not a reusable script. ✔
- Right: the table in section 1, the 29 wave drafts, DM exports ending 30 Aug, the "not followed = ask first" rule of 14 Dec, the empty `outcomes` in `releases/pinocchio-single.json`.

## Fixed in the file (marked "Gate")

1. A reply is a new line tied to its send. "Written onto the same line" contradicted add-only lines.
2. The check never pulls the Instagram lists itself. It reads that day's file, also a `failed-` one, when the following side is complete. Otherwise Chrome or Amir's word.
3. A fixed person id; handles in lower case; no handle on two people.
4. No email address in the people file; booking and label people link to his list by name; email replies only on Amir's word or an asked Gmail read.
5. Every reader of the old files is listed with what happens to it. The sweep's `cross_check.py` is handed to the 🎬 Instagram chat, not edited from a System chat.
6. The new file is `persons.json`, not a second `people.json`.
7. The tool writes to the main checkout only, refuses in a worktree, and commits its own two files. The other way (out of git, backup only) is left open for Amir.
8. No message text is stored, only labels and a short note in our own words.
9. `predraft verify` compares each stamp with the stored check; the stamp sits outside the message; the draft and stamp are shown in the main chat. The paste hook is an offer for later.
10. Freshness: thread at most 3 hours before the paste, follow state and handle at most 24 hours. Build defaults, Amir can change them.
11. Smaller: the Follow button is read, never clicked; the Chrome queue claim is released; the check covers some of the review's 7 cases, not all; the backfill is shown as a dry run first; per-handle HikerAPI calls need a stated count and his go.

## Rule conflicts the reader found

- `api-calls-be-calculated`: the check pulling the lists itself. Removed (fix 2).
- `no-email-search-without-ask`: "the chat that reads an inbox" was open-ended for email. Closed (fix 4).
- `dont-touch-engagement-code`: no conflict in the options; the sweep file goes to its own chat (fix 5).

## Not checked by the reader

- The review's figures (about 170, about 60, 7).
- Today's HikerAPI call count and the real schedule of the list pull.
- Whether the thread and the Follow button read cleanly in Chrome today.
- The outreach page ticks database.
