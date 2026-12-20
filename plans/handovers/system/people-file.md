# ⚙️ System 116 + 117: people file and pre-draft check (handover)

Side chat of the ⚙️ System chat. Design and Amir's picks: `plans/people-file-options-2026-12.md`.
Gate records: `plans/strategy/gates/2026-12-16-people-file-options.md` (options) and
`plans/strategy/gates/2026-12-16-people-file-build.md` (build, once the second model has read it).

## Where it stands (2026-12-16)
- ✅ Amir: "Yes, all three" (Option B, EP fill-in b, check Option 2), then "Opus read first", then "y" to the System 116 build.
- ✅ Built: `tools/people.py` with tests in `tests/test_people.py`.
- ✅ Three scripts read the new file: `scene_intelligence/contact_index.py`, `scene_intelligence/promo_dj_shortlist.py`, `scene_intelligence/release_weekly_health.py`.
- ✅ Backup: `scene_intelligence/people/` is classed LOCKED (checked with `backup_snapshot.classify`); line added to `plans/cleanup/BACKUP-MAP.md`.
- ✅ Opus read of the build: approve with fixes, all applied (gate record above). 11 findings, the main ones in the first-fill list.
- ✅ First fill WRITTEN 12-16 on Amir's "Yes, write it": 82 people, 71 sends, 16 replies, all marked "from the log, not checked live" (tool commit `6453271`). List with the left-out cases: `scene_intelligence/people/batches/people-start-2026-12-dry-run.md`.
- ✅ Promotion agent rule points to the people tool (12-17, Amir: "yeah do it for the agent"). Fable read it: approve with fixes, all applied (gate record above).
- ⏭️ System 117 is not started.

## How to use it (any chat that holds a draft)
- Before drafting: `python3 tools/people.py show <who>` = the person and every send and reply.
- The moment Amir says "sent": `python3 tools/people.py sent <who>... --channel instagram --kind pitch --release <file name in releases/> --style <short label> --his-edit yes|no --draft <draft file>`.
- A reply: `python3 tools/people.py reply <who> --outcome thanks|will-listen|played|...`.
- Someone new: `python3 tools/people.py person add --name ... --role dj --lane electronic --ig <handle>`.
- A wrong handle: `python3 tools/people.py person set <who> --remove-ig <old> --add-ig <new>`. The id stays.
- `<who>` = id (p0001), handle (@name, ig:name, sc:name) or the exact name.
- Run it in the main checkout. It refuses in a worktree. It commits only its own two data files.
- It stores labels and a short note in our own words. Never message text, never an email address.

## What the build added beyond the options file (small, for the second model to check)
- Roles also allow: artist, promoter, press, other. Outcomes also allow: replied, featured, signed.
- Channels: instagram, soundcloud, email, form, other.
- A release must be the name of a file in `releases/` (the EP is `pinocchio-single`).
- The same send (person, day, channel, release, kind) is refused a second time unless `--again`.
- A second person with a name already on file is refused unless `--same-name`.
- `batch FILE` for many lines at once: dry run unless `--write`, all or nothing, a batch name is written once.
- An act with several accounts is one person with several handles.

## Readers of the old files
| Script | State |
|---|---|
| `scene_intelligence/contact_index.py` | ✅ reads the people file too (new `people` part per row) |
| `scene_intelligence/promo_dj_shortlist.py` | ✅ "already in the pool" = old pool + people file |
| `scene_intelligence/release_weekly_health.py` | ✅ counts from the send log when the old promotion log has no campaign for the release |
| `scene_intelligence/curator_check_adds.py` | stays on the old file, as planned |
| `plans/outreach-page/prior_contact.py`, `history.py` | ❌ not changed. They run on import, have no tests, read the DM exports and rewrite `plans/outreach-batches.json` (which holds another chat's uncommitted edits). Hand-over to the 🎧 Booking chat: read `people.load()` from `tools/people.py`. |
| `plans/ig-sweep-3-2026-12/cross_check.py` | ❌ not changed, as planned. Hand-over to the 🎬 Instagram chat before the next sweep. |

## Hand-overs (need Amir's OK to pass on)
- 🎬 Instagram chat: `cross_check.py` should also protect everyone in `scene_intelligence/people/persons.json` with a send on file.
- 🎬 Instagram chat + Amir, before the System 117 build: the per-handle HikerAPI call adds its own claim to the shared day ledger.
- 🎧 Booking chat: the two outreach page scripts above.

## Ticket updates (for the ⚙️ System chat to write)
- ⚙️ System 116: DONE 12-17. "Done means" wording: "a reply updates that line" becomes "a reply adds a line tied to that send".
- ⚙️ System 117: pick made (Option 2), build after System 116.

## Noticed, not fixed
- `tests/test_stats_collect_skip.py::test_readings_carry_provenance_and_skip_the_skipped_block` fails on main: it asks for a 30-day window that no longer reaches its 5 Nov test data. Not from this build.
- `releases/pinocchio-single.json` shows empty `outcomes`, while the review says they were filled on 15 Dec.

## Final summary (2026-12-17, chat closed)
- 🛠️ What it does: one file of everyone we wrote to, with every send and reply (`tools/people.py`).
- 🤔 Why we did it: the Half the Night review found sends only in prose, so wrong handles and repeat mistakes slipped through.
- 🎯 Serves: every DM, label and press pitch; the promotion agent reads and writes it.
- 📊 Result: 82 people, 71 sends, 16 replies from the EP logs; 3 scripts read it; 2 second-model reads (Opus on the build, Fable on the rule), 20 fixes applied; 1,809 tests pass.
- ➡️ Next: ⚙️ System 117 (pre-draft check); hand-overs to the 🎬 Instagram chat (sweep `cross_check.py`, HikerAPI day count) and 🎧 Booking chat (`prior_contact.py`, `history.py`).

## Lessons
- Saved to memory: `people-file-build-lessons.md` ("sent" needs every log; rule-file edits in their own call; type-check JSON input; second-model reads pay off for data; scratch files to the Trash, not `rm`).
