# Gate: six-month plan facts sheet (2026-12-07)

Reviewer: Claude Opus 5.5, same chat, after Fable wrote the sheet (commit 2b4c9e5).
Under review: `plans/strategy/six-month-plan-facts-2026-12.md`.

## Verdict

**Approve with 6 fixes (all applied).** The numbers, the board counts and the dates are right at
the source. The fixes are about who decided what and how strong a claim is, not about wrong numbers.

## Checked at the source

| Claim | Source read | Result |
|---|---|---|
| IG 1,053 / 865, SC 592 / 495, YouTube 6 | `stats_snapshots/snapshot_2026-12-06T08-45-09.json` | Confirmed |
| 30 Nov values IG 1,043, SC 563 | snapshot 2026-11-30 | Confirmed |
| Spotify 71 followers, 91 monthly active, last read 11-23 | `stats_snapshots/spotify_s4a.json`, last week key 2026-11-21 | Confirmed |
| September values 64 / 201 / 925 | `next-six-months.md` line 80 | Confirmed |
| Rungs and the only 2027 rung (SC 1,000 by 03-31) | `plans/targets.json` | Confirmed |
| Light lane: no demos, no DJ waves, no premieres, one weekend, no Beatport | career strategy section 0, line 57 | Confirmed |
| No cold IG DMs, no paid playlists | `next-six-months.md` line 83 | Confirmed |
| Board: 83 open, 8 / 36 / 35 / 4 by bucket, 51 with who = amir, 60 last edited by 11-15 | `plans/tickets.json` + `plans/control-panel/tickets.json`, recounted | Confirmed |
| No November freeze | `stats_snapshots/gates/` missing | Confirmed |
| Day-28 read on 2027-01-08; 2 songs window 01-05 to 02-05 | arithmetic | Confirmed |

## Fixes (applied to the sheet)

1. **Light lane line.** It said "dead for this release" and gave a date range as if it measured the
   work. The change came from Amir's own 11-10 yes (DJ list, label exceptions), and no file measures
   the hours. Now marked "changed, by Amir's choice"; the date range is gone. Same fix in question 3.
2. **"No open ticket moves Spotify followers or the email list."** True of the `metric` field only.
   That field was filled in bulk on 11-06 (System handover line 100), and 🎵 Release 19 (pre-save with
   a follow ask) is the obvious ticket for followers, tagged "none" and on "Not now". Reworded in
   section 4 and in the "My read" of question 8.
3. **Label decision.** The sheet said the 27 Nov decision has no outcome. Also true that the board
   moved it to 📅 11 Dec (🎵 Release 26). Added. Label replies now dated "as of the 11-16 Gmail check".
4. **Quote marks.** "on Amir's word" (11-07) is the System handover's wording, not his. Quote marks
   no longer imply his words.
5. **Date rule.** The trial round "from 12-07" comes from the EP chat's handover, not from the board, a
   release JSON or Amir's dated words. Now labelled as that chat's plan (sections 3 and 6).
6. **"No ticket names a first song."** 🎬 Socials 33 and ⚙️ System 34 both mention the first song.
   Now: "No ticket names which song comes first".

## Not changed, noted

- The sheet does not cover gigs played since September; no file read holds a gig list. It says so in section 6.
- `plans/strategy/gates/QUEUE.md` belongs to the System chat; this gate is not added there.
- The chat summary of 2b4c9e5 said the light lane "did not hold". Corrected in the chat reply: it
  changed on Amir's 11-10 yes.
