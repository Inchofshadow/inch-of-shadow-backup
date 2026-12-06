# Patchbay: Ambertone studio

Diagram (always kept in sync with this file): [patchbay-diagram.html](patchbay-diagram.html)

Source: Amir, point by point, 🎸 Studio patchbay chat 2026-12-03. Older routing history:
[patchbay-workflow-handover.md](../../../patchbay-workflow-handover.md) (GPT export, intended flow only).
❓ = not confirmed by Amir yet. Nothing here is guessed as fact.

## The bay
- Brand: Neutrik (logo on the front, photo 12-03). Model not needed (Amir 12-03).
- **24 points per row, 48 jacks** (photos 12-03). Row A (top) = OUT, row B (bottom) = IN.
- Tape labels on the front (Amir's handwriting, photos 12-03):
  - Top tape: "out" at the left · "RME out 3-4" · "RME out 5-6" · "Sherman FB" · "PCM70"
  - Bottom tape: "inputs" at the left · "RME 1-12" · "Sherman FB" · "PC[M70]"
- **Normalled** (Amir 12-03): with no front cable, top feeds bottom by itself (e.g. Polysix → RME In 6).
  Exception: Amir flipped the module inside on the Sherman (21-22) and PCM70 (23-24) points (12-03), so
  their outputs do not feed their own inputs (no loop).
  Half- or full-normalled not tested ❓ (only matters when splitting one signal to two places).
- Photos of the back cabling: not yet ❓

## Points

| # | Top (OUT, source) | Bottom (IN, destination) | Normal | Gear / interface channel | Notes |
|---|---|---|---|---|---|
| 1 | MPC Live II out L | RME In 1 (back) | normalled | MPC Live II, RME UFX II In 1 | MPC = "the brain of the studio" |
| 2 | MPC Live II out R | RME In 2 (back) | normalled | MPC Live II, RME In 2 | |
| 3 | JV-1010 out L | RME In 3 (back) | normalled | Roland JV-1010, RME In 3 | |
| 4 | JV-1010 out R | RME In 4 (back) | normalled | Roland JV-1010, RME In 4 | |
| 5 | Digitakt ❓ (via bay top 5 or a front cable) | RME In 5 (back) | normalled | Elektron Digitakt, RME In 5 | 12-03 Amir said empty; 12-04 scan: a machine answers MIDI on In 5, Amir: "Digitakt" |
| 6 | Polysix out | RME In 6 (back) | normalled | Korg Polysix (mono), RME In 6 | |
| 7 | TR-707 out | RME In 7 (back) | normalled | Roland TR-707, RME In 7 | Which 707 out (mix / single) ❓ |
| 8 | RE-303 out | RME In 8 (back) | normalled | Din Sync RE-303, RME In 8 | |
| 9 | Guitar (TRS) | RME In 9 (front) | normalled | Guitar, RME front In 9 | Guitar plugs into the bay at 9 ❓ front or back jack; a cable from the bay goes to the RME front input |
| 10 | empty | empty | – | – | Not in the bay: RME In 10 is used straight as an XLR input (condenser or ARP Odyssey), Amir 12-03 |
| 11 | Free (patch / print) | RME In 11 (front) | normalled | RME front In 11 | Used to patch and print things |
| 12 | Free (patch / print) | RME In 12 (front) | normalled | RME front In 12 | Used to patch and print things |
| 13 | RME Out 3 | empty | normalled | RME UFX II Out 3 | Send to outboard; bottom empty (Amir 12-03) |
| 14 | RME Out 4 | empty | normalled | RME UFX II Out 4 | Send to outboard; bottom empty |
| 15 | RME Out 5 | empty | normalled | RME UFX II Out 5 | Send to outboard; bottom empty |
| 16 | RME Out 6 | empty | normalled | RME UFX II Out 6 | Send to outboard; bottom empty |
| 17 | empty | empty | – | – | Nothing connected (Amir 12-03) |
| 18 | empty | empty | – | – | Nothing connected |
| 19 | empty | empty | – | – | Nothing connected |
| 20 | empty | empty | – | – | Nothing connected (pedals not wired here, Amir 12-03) |
| 21 | Sherman out (tape) | Sherman in (tape) | flipped (not normalled, isolated ❓) | Sherman Filterbank | Which Sherman jack per point ❓; back cables to be checked (Sherman problem) |
| 22 | Sherman out (tape) | Sherman in (tape) | flipped (not normalled, isolated ❓) | Sherman Filterbank | Same |
| 23 | PCM70 out L ❓ (tape: PCM70) | PCM70 in (mono) | flipped (not normalled, isolated ❓) | Lexicon PCM70 | Mono input sits on 23 |
| 24 | PCM70 out R ❓ (tape: PCM70) | empty | flipped (not normalled, isolated ❓) | Lexicon PCM70 | Tape shows PCM70 on 23-24, so "27" was 24. Bottom 24 empty (mono in on 23) |

## Front patch cables in the 12-03 photos (current state, not wiring)
- Brown plug in A23 and brown plug in B11; purple plug in A24 and purple plug in B12. Hypothesis
  (same colours): PCM70 out L/R → RME In 11/12, a reverb print.
- Red plug in A6 (Polysix out) and red plug in B23 (PCM70 in). Hypothesis: Polysix → PCM70.
  Several red cables in the rack, so ❓.
- Blue cable hangs loose next to B13, not plugged.
- Sherman front panel: blue in OUT 1 and red in MAIN OUT, run to the right side of the bay (end ❓);
  purple + orange in the Sherman's left input jacks, run behind the rack ❓.
- RME front inputs 9-12 are all cabled (green, grey/black XLR, grey, red), matching "bay back → RME front".
- Rack order seen (top to bottom): Sherman Filterbank, Lexicon PCM70, patchbay, RME UFX II.

## Gear not in the bay
- Elektron Analog Four: MIDI to the Polysix, CV to the ARP Odyssey. Rarely used now.
- "Doppler" (Amir: an arpeggiator, not a sequencer, not connected at all). Hypothesis: this is the
  Doepfer Dark Time from the January MIDI plan ❓
- UAD Apollo: not in the bay as far as stated ❓
- SQ-6: whether its outputs reach the bay ❓

## MIDI (all lines confirmed by Amir 12-03)

RME naming (UFX II user's guide v2.2, ch. 5.1): the **front** panel pair is **MIDI 2** I/O, the **rear** pair is
**MIDI I/O 1**. So "Out A / In A" below = MIDI 1 (rear), "Out B / In B" = MIDI 2 (front). Amir's "front = 2"
(12-04) is right. On the Mac the ports show as "USB MIDI Device Port 1 / Port 2" (the manual says the
Mac uses its own class-compliant MIDI driver, ch. 15.1). Scan 12-04: the Polysix (behind the Thru box) answered on **Port 1**, channel 1, so Port 1 = MIDI 1
(rear). Port 2 = MIDI 2 by elimination ❓ (nothing answered on it). Source: [RME manual PDF](https://www.rme-audio.de/downloads/fface_ufx2_e.pdf).

| From | To |
|---|---|
| Ableton via RME MIDI Out A | 4-way MIDI Thru ✅ (Amir 12-03) |
| 4-way MIDI Thru | ARP Odyssey, Digitakt, TR-707, Analog Four ✅ (Amir 12-03) |
| Digitakt Thru | RE-303 ✅ (Amir 12-03) |
| Ableton via RME MIDI Out B (= MIDI 2, front of the RME, Amir 12-04 + RME manual) | MPC Live II In A (In 1) ✅ (Amir 12-03, 12-04) |
| MPC Out A (Out 1) | RME MIDI 1 In, rear panel (Ableton capture) ✅ (Amir 12-03, 12-04) |
| MPC Out B (Out 2) | JV-1010 ✅ (Amir 12-03, 12-04). ⚠️ Works sometimes, sometimes not (Amir 12-04): to check |
| Analog Four MIDI **Thru** | Polysix ✅ (Amir 12-04: "for now") |
| Analog Four CV | ARP Odyssey ✅ (Amir 12-03, rarely used) |
| ~~Analog Four Thru → Dark Time → CV ARP~~ | ❌ Dark Time? not connected (Amir 12-03) |
| Polysix MIDI Out | RME MIDI 2 In, **front** panel. ✅ (Amir 12-03, 12-04). Use: he plays the Polysix, records the MIDI in Ableton to correct it and sends it back, or catches ideas fast |

Polysix path from Ableton (Amir 12-04): RME Out A → 4-way Thru → Analog Four In → Analog Four **Thru** →
Polysix. Older notes: [polysix-midi.md](polysix-midi.md).

To check (Amir 12-04): MPC → JV-1010 MIDI is unreliable; make sure the Polysix works over MIDI
("R policy" in his voice note = most likely the Polysix, Amir 12-04).

## How to use
- **Synth into the RME**: already wired (top 1-8 → bottom 1-8 = RME In 1-8). Arm the RME input in
  Ableton. No front cable needed (normalled).
- **Re-route**: a cable in the front of a bottom jack replaces what normally arrives there.
- **Something new into the RME**: patch its output into the front of 11 or 12 (bottom = RME In 11/12).
- **Send to outboard and print**: Ableton External Audio Effect out on RME Out 3/4 (points 13/14) →
  patch 13/14 top → outboard input (e.g. Sherman bottom 21/22) → outboard output (top 21/22) → 11/12
  bottom (RME In 11/12). Out 5/6 (15/16) is the second send pair.
- **Reverb (PCM70)**: patch a send (13 or 15) → bottom 23 (mono in) → top 23/24 ❓ → 11/12.

## Open items for Amir
- Normal mode per point.
- The brown/purple/red patch ends.
- Sherman problem (separate step, after the map).
- System refresh / upgrade ideas (options after the map is confirmed).
