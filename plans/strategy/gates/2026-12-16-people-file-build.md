# Gate record: System 116 build (people file + send log), 2026-12-16

- What was read: `tools/people.py`, `tests/test_people.py`, the three reader changes (`scene_intelligence/contact_index.py`, `promo_dj_shortlist.py`, `release_weekly_health.py`) and the first-fill batch in `scene_intelligence/people/batches/`.
- Written by: Fable. Read by: Opus (one read-only reader started from the side chat; no Chrome, no API, no Gmail, engagement code not opened).
- Verdict: **approve with fixes**. Fixes applied the same day; the main corrections were re-checked at the source by Fable.

## What the reader ran and saw hold
- Add-only lines, a reply as a new line, handle rules, the length caps, no email address through any text field.
- The lock: 12 adds and 12 sends at once gave unique ids; 6 copies of one send gave 1 line and 5 refusals.
- Git: the commit holds only the two data files, other staged work stays staged; with a locked index the write is kept and a warning is printed; refused in a worktree.
- Corrupt files stop the tool. A crash between the two writes of a batch is repaired by running the same batch again.
- Python 3.9 compiles it. The four test files passed (59 at the time of the read).

## Findings and what was done
| # | Finding | Done |
|---|---|---|
| 1 | Batch missed two code sends the release handover marks as sent (Ilayda 12 Dec, Moran 14 Dec); the dry run wrongly said "not sent" | Added, checked at `plans/handovers/release/half-the-night-ep.md` lines 349 and 369 |
| 2 | Batch missed five replies seen on 14 Dec (Moran, Prinze, Heinrich, Notausgang, Favio) | Added, with a note that the content is not in the log |
| 3 | TheTallMan's reply dated 15 Dec, the log says 12 Dec | Fixed |
| 4 | One curator DM marked SENT (Antoine Hader, 12 Dec) was missing without a word | Added; Indie Dance Collective, Gustavo Dante and cigdem named under "Not in the list" |
| 5 | A batch with a text where a list belongs stored it letter by letter (an email address could get in that way) | Refused now, test added |
| 6 | A number in a batch text field crashed instead of REFUSED | Refused now, test added |
| 7 | A batch entry for a person already on file dropped its note silently | The note is added, or the list says "note not added: no room"; test added |
| 8 | A second person with the same name went in quietly | Refused without `--same-name` (batch: `same_name`), tests added |
| 9 | Small data points: Alberto Melloni's unchecked handle not listed; "Handle as in the pool" wrong for two people | Listed; phrase removed |
| 10 | Notes: a full legal name; dated events stored as "rules" | Name removed; events moved into the note |
| 11 | Weekly health counted lines, not people, and took the last reply in file order | Counts people now, latest reply by date; test added |

## Not changed, on purpose
- Belaria's 12 Dec send stays kind "pitch" (it went out the day after release day).
- `promo_dj_shortlist.pool_names` fails loudly, not cleanly, on a broken `persons.json`.
- Importing `contact_index` puts `tools/` on the module path for the process; no name clash today.

## Not checked by the reader
- The 29 pool handles against `dj_promo_targets.json` itself; any live Instagram or SoundCloud state; the full test suite (Fable ran it: 1 old failure, `tests/test_stats_collect_skip.py`, a date window, not from this build).
- Whether the old pool's "Farewell: sent" history should become send lines (it has no dates; not written).
- `plans/outreach-page/prior_contact.py`, `history.py` and the sweep's `cross_check.py`: not part of this build (hand-overs).

## After the gate
- First fill written 12-16 on Amir's "Yes, write it".

## Rule change: promotion agent "Outcome capture" (2026-12-17)
- Amir: "yeah do it for the agent". Written by Opus, read by Fable (one read-only reader; ran every command in a scratch folder).
- Verdict: **approve with fixes**. All 9 applied:
  - Boundaries and Output no longer tell the agent to write the old pool or the status fields.
  - Label and press target steps also drop anyone already on `tools/people.py list --release <slug>` (the two shortlist scripts dedupe only against the promotion log; changing them is not part of this).
  - "Read first" and DJ step 1 take who got a release from the people file.
  - `person add` is named with its required flags in all three channels; `--release` is the slug without `.json`.
  - `last_engaged` is named next to `promo_latest_status` as history; curators are named as the exception.
  - The email sentence now says the address stays in the contact files.
- Known consequence (not a text fault): `prior_contact.py`, `history.py` and the sweep's `cross_check.py` still read only the old files, so newly pitched people do not show on booking cards and are not protected in the next unfollow sweep until those hand-overs land.
