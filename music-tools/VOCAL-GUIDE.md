# 🎸 Vocal production guide (Amir's method) · v0.3 draft

Written 2026-12-01 from Amir's conclusions (12-01) and the test sessions of 11-13 to 11-19
("D minor 112 BPM voc rec", "Night F Dorian"). Draft: not final until Amir has read it
(and the 🟣 Fable gate).
Sources: `plans/handovers/studio/melodyne-prep.md`, `night-melodyne-prep.md`, `vocal-racks.md`,
`music-tools/research/melodyne-vocalign-manuals.md`.

## The big rule (Amir)
**Two separate sessions: one for singing, one for editing.** While recording, never stop to edit.
**The lead comes first.** Everything else (harmony guide, layers, VocAlign) follows the lead.

**Order (Amir, 12-01):**
record lead → 🎃 harmony guide → record layers → 🎃 rough Melodyne → print → comp → fine Melodyne → print → RX → VocAlign → mix.

## Who does what (🙋 Amir · 🎃 Claude)
Claude never changes anything in Live without Amir's go for that step. Nothing is saved, printed or deleted by Claude unless Amir says so.

| Step | 🙋 Amir | 🎃 Claude |
|---|---|---|
| A1 Setup | opens the template, keeps one rack, re-ticks Low Latency | nothing |
| A2 Lead | sings, loops, records | nothing |
| A3 Harmony guide | says "lead done" + which take, drags the MIDI in | **first step in**: runs harmony_guide.py, gives the 3rd + 5th MIDI in key |
| A4 Layers | sings with the guide in his ear | nothing |
| B1 Rough Melodyne | gives the go | the rough pass, steps below |
| B2 Print | says yes | Save As + Freeze + Flatten, only on his yes |
| B3 Comp | picks the words, consolidates | optional: a list of every take with its pitch score (read only) |
| B4 Fine Melodyne | **by hand himself** (Amir 12-01) | nothing |
| B5 Print | says yes | Save As + Freeze + Flatten, only on his yes |
| B6 RX | cleans in RX | nothing |
| B7 VocAlign | listens, approves | can set it up and run Capture on his go |
| B8 Mix | mixes | nothing |

---

## Session A · Recording

### A1. Before you sing (5 min)
- [ ] Open **Vocal Template - Apollo (In 1)** with File > Open (never double-click it in Live's browser).
- [ ] Set the song's key in Live (Key/Scale). Check the name: Dorian is not minor.
- [ ] On the Vocal group, **keep ONE rack and delete the rest**. A switched-off plug-in still adds its full delay.
- [ ] In the rack you keep, untick and re-tick Auto-Tune **"Use Low Latency"**. It doesn't survive a reload (measured 11-18: ~60 ms → 2.5 ms).
- [ ] Buffer 128 or lower. Arrangement View. Constant tempo (no tempo automation).
- [ ] Mics: SM7B = In 1, TLM 103 = In 2. If you record both on one part, they are ONE performance: edit them together later.

### A2. The lead
- Loop the section (verse, chorus) and sing it many times, in one long looped recording.
- Don't judge while singing. Words that go better or worse get picked later.
- Melodyne stays **bypassed** while recording.

### A3. 🎃 Harmony guide (Claude's first step in)
Goal: a synth in your headphones playing the line a 3rd and a 5th above the lead, so singing up is easy.
Tool: `music-tools/melodyne/harmony_guide.py` (built 12-01, tested on a Night lead take, not yet played in Live).
1. Lead done → Amir tells Claude which rough take (and which bars) to use. It doesn't need to be the final one.
2. Claude runs the tool on that take's wav, straight from the project's `Samples/Recorded` folder (read only):
   `python3 harmony_guide.py "TAKE.wav" --root F --scale dorian --bpm 119 --start S --end S`
   Other way in: Live's Convert Melody to New MIDI Track > Export MIDI Clip, then the tool on that .mid.
3. Out come 3 MIDI files: **-lead** (cleaned, snapped to the key), **-3rd** and **-5th**, all in the song's key.
   - "In key" = scale steps, not a fixed shift: a 3rd above is 3 or 4 semitones, a 5th above is 7 (6 only on one scale note). 5 semitones would be a 4th.
4. Drag -3rd and -5th onto the **GUIDE** track (a simple synth, headphones only, never recorded). Place them where the take's audio file starts (with --start: that many seconds later).
5. Sing Harm 3rd L with the 3rd line, Harm 5th L with the 5th line.

### A4. The layers
Harm 3rd L and Harm 5th L with the guide in your ear. Then Double L, Octave, BV Pads, Whisper, Adlib the same way as the lead.

---

## Session B · Editing

### B1. 🎃 Rough Melodyne (Claude, on Amir's go)
On every long looped take (lead first, then the layers). Exactly these steps, nothing more:
1. **Measure** the take from the saved set (read only, `music-tools/melodyne/pitch_measure.py`): is it flat, sharp or only scattered? Claude tells Amir the settings before touching Live.
2. Melodyne **first in the chain**, transfers folder inside the project, loop range only. Transfer button red, then play the loop once (Amir or Claude).
3. **Check the algorithm = Melodic.** The tests showed Percussive and Polyphonic Decay by mistake, and switching later throws away the edits.
4. **Check the scale** = the song's key (it showed G minor on an F Dorian song).
5. **Correct Pitch macro** with the measured values, **"Snap to Chord Scale" ticked** (without it, flat Bb's go down to A). Starting points from the tests:
   | Part | Center | Drift |
   |---|---|---|
   | Lead (flat side) | 50 % | 15 % |
   | Lead (normal) | 40-45 % | 12 % |
   | Layers, BV pads, adlibs | 45 % | 12 % |
   | Whisper | none | none |
   Direction can move this: Lana 30-50 / 0-20, Robert Smith 40-60 / 20-40, The Weeknd / Crystal Castles 80-100 / 50-70.
6. **No hand fixes, no polish** in the rough pass. Two mics on one part get the same macro.
7. Claude reports: track, algorithm, scale, values used.

### B2. Print the rough pass
Save As a copy first, then Freeze + Flatten each tuned track. Check the chain first: a Utility at +3 dB gets printed too.
Why: in Live 12, Melodyne is tied to the song position. After printing, the tuning is inside the audio, so the takes can be cut and moved freely.

### B3. Comp
- Pick the best words from the printed, roughly tuned takes, and consolidate (Cmd+J) into one line per part.
- Optional help: Claude lists every take with a pitch score (`music-tools/melodyne/take_measure.py`, about 20 s). Pitch only, nothing about feel or words.

### B4. Fine Melodyne (on the comped line)
🙋 Amir by hand (12-01). A new transfer on the consolidated comp, then:
1. Hand fixes: any note still more than ±25 ct off goes to ±10 ct. Leave slides, vibrato, cracks and breaths as sung. No Quantize Time on the lead.
2. Polish (optional): sibilants −20 % on a bright mic (TLM), breaths before phrases −6 dB, formant −10 ct on a double so the two stack wider.
3. Two mics on one part: **the same edits on both**, or they phase.
4. ⚠️ In Melodyne, **shift-click selects a whole RANGE**. Use cmd-click for single notes and check the selection before typing a value.

### B5. Print
Same as B2.

### B6. RX (after Melodyne, Amir 12-01)
- On the printed clip: Clip view > Edit > RX 11 > clean > Cmd+S, and Live reloads it.
- Clean mouth clicks (Mouth De-click), plosives (De-plosive), and noise if there is any. Go easy on breaths.
- Watch for clicks or breaths Melodyne pitch-shifted by mistake; RX usually fixes them.

### B7. VocAlign (the lead is the Guide)
- The template already has the sidechains set Pre FX. Double L, Harm 3rd, Harm 5th, Octave and Whisper follow Lead. BV Pad 2 follows BV Pad 1. Lead has no VocAlign.
- Choose the preset **before** Capture. Start loose: Flexibility Lowest/Low.
- Harmonies: timing only, or SmartPitch "Match Unison Only".
- Bypass the Guide's own delay/reverb during Capture. Print the result (Freeze + Flatten).

### B8. Mix handover
- One rack on the Vocal group (Bon Iver is a mixing rack only: ~204 ms).
- Effects on the FX Returns (100 % wet, the amount set by the send).
- High-pass on the 5 sub-groups (agreed, not built yet).

---

## Why the rough pass is printed before the comp (Amir's finding, 12-01)
- In Live 12, Melodyne works by **Transfer**: it records its own copy of the audio, fixed to the song position.
- Live's take lanes grow while you loop: a 15-second take can sit in a clip that stretches over 5 minutes. Once transferred, the Melodyne copy stays where it was, so you can't move or cut the audio any more.
- So: rough Melodyne, then print, and only then comp and cut freely.
- **Coming fix: Live 13** (public beta, announced 11-2026, release early 2027) adds **ARA 2**. Melodyne then lives inside the clip and moves with it. This order can change once you're on Live 13. Sources are news articles, not an official Ableton page yet. ❓ Upgrade price for an existing Live 12 owner not checked. ❓ Beta limits: Arrangement View only, one ARA plug-in per project.

## Open (for Amir)
- Harmony guide (A3): built; first real use on the next song (check the placement in Live).
- Vocal style per song (picker page): decides the rack and the Melodyne strength.
- RME template still has the old soothe2 + Abbey Road (only the Apollo one was fixed).
