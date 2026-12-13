# Gate: six-month plan, draft 5, the short layout (2026-12-10)

- **Written by:** Fable 5.2. **Read by:** Opus (fresh reader, read-only, started from the plan chat).
- **Why:** Amir, 2026-12-10, on draft 4: the tickets are "too detailed for now, we need to keep it at
  high level", the page "is still too long", and he did not see "the big phases and where are the
  big decision taken". Draft 5 put one road first (3 phases, 5 steps), the big decisions under the
  step where each is taken, the work in seven lines, and folded everything else. The content of the
  plan was read on 2026-12-08; this read covers the layout and the new decision map.
- **Verdict: approve with fixes.** 4 must-fix, 12 should-fix. Confirmed at source by Fable; all 4
  must and 11 should applied in draft 6 (page version `1796870141-22da`).

## Must fix (all applied)

1. **Phone overflow in the decision rows.** A long saved answer ("Decide when the first master
   exists") pushed out of the card. The row now wraps; tested at 375 px with three long answers.
2. **The label path and Heat.** If a label takes the song, the dates are not his to name. The release
   date decision now says so.
3. **Call 9 (guitar or wordless take in January)** was under the smaller questions but is needed
   before January and gates Shoot C. Moved to Prepare, next to call 15.
4. **Warm started in December in the detail** (21 Dec checkpoint: "step 2 opens"). The checkpoint now
   says step 2 opens with week sheet 1 in the first week of January.

## Should fix

1. Prepare said "You do the first small shoots"; only Shoot A is December work and it is optional.
   Now "Optional for you: one hands shoot". Applied.
2. Add-ons decision in Heat vs T36 "when the first single is named". T36 now runs at the start of
   the 8 dated weeks. Applied.
3. Heat listed teaser and pre-save without the call 15 condition. Applied.
4. "We watch 0.77x" in Warm states the answer to the open call 7. Labelled "as drafted". Applied.
5. Call 2 (the electronic lane) moved to Warm; call 4 (the cover) named inside "which song first". Applied.
6. Rhythm dropped "our own 4-week rule" and "8 songs give 8". Back in. Applied.
7. "Nothing here has a deadline" was not true next to T5 (14 Dec). The line is gone; T5 has no date
   now and sits on the road in Prepare as "the order of the weekly content". Applied.
8. Simple English: "Ends when it does not end" and "yardstick". Reworded on the road. Applied.
9. Deep links to a ticket or a step found nothing on load. `openHash` now runs after the first
   draw; tested with `#tk-T14`. Applied.
10. Dark mode: the rail and the band started in the page colour. Lighter start in dark mode. Applied.
11. On phones the band hides the phase windows. Accepted as is: the road headers carry them.
12. After a snapshot arrives while he types, chips stay stale until the next snapshot. NOT applied:
    a redraw on blur can swallow the tap that caused the blur.

## Checked and fine (by the reader)

Ticket and stream counts; each tappable call rendered once; answers keyed by call id with the option
text (call 1 "Triggers only" still matches); every id the script needs exists; open decisions
survive a redraw; the built script parses; no em-dashes, no short form of the name; the release
date at the start of Heat; call 15 in Prepare; "which song first" does not chase the songs; the
switch on release day matches positioning.md and the guide.

## Not checked

The live page with the database; the web sources behind the year figures.

## After the fixes

13 decisions on the road, 6 of them tappable (calls 13, 15, 9, 14, 3, 2); 9 smaller questions; 34 tickets.
