# Sherman Filterbank 2 (rack): panel map + Amir's default

Source: the official FB2 manual (French, "Manual FB2 Frans", 60 pages), read in full 2026-12-05.
No photo of Amir's own unit on disk. The panel map below comes from the manual's figures (fig. 3, p42, p49).
The PDF was a scratch download and went to the Trash.

## Panel map (left to right, as the manual draws it)
| Block | Controls | Notes |
|---|---|---|
| Input | INPUT level, switch OFF / OVER / NORMAL, HI BOOST / HI CUT, SENSITRIG / LIMIT | Raise level until both trigger LEDs react. More = drive. Too much hides the resonance |
| Filter 1 | FREQ 1, RESO 1, L-B-H balance, correction -B / 0 / -B+LH, ADSR depth +/- | Always on Out 1 |
| Harmonics | FREE / SYNC 1, 1.5, 2, 3, 4, 5, 6, 7, 8, 9, 16 (blue LED = sync) | SYNC: Filter 1 sets Filter 2. FREQ 2 and ADSR 2 then do nothing |
| Pitch | +QUINT / +OCTAVE, TRACK / TRACK LOW (white LED = locked) | Needs FM opened a little. Mono sources only |
| Filter 2 | FREQ 2, RESO 2, L-B-H balance, correction, ADSR depth +/- | Feeds Main. Also the internal AM source |
| LFO | SPEED (past the middle click = audio rate), DEPTH (left of zero = Filter 1 opposite way), saw / AR-retrigger switch | |
| Mod | FM (moves BOTH filters), AM (VCA of Out 1 + Main) | A jack in FM In or AM In replaces the internal source |
| ADSR | A, D, S, R, switch ADSR / envelope follower (A SENS R) | Decay does nothing in follower mode |
| AR | A, R, AR TRIG | Also opens the Out 1 + Main VCAs. A and R at minimum = gate |
| Out | PAR <> SER, BYP <> EFF | No power switch |

- Knobs are numbered **1-10**. Colours: blue = frequency, orange = resonance, yellow = ADSR, green = volume, white = balance, red = correction.
- Centre-click knobs (zero in the middle): LFO speed, LFO depth, input, sustain, PAR/SER, BYP/EFF, both balances, both corrections, both ADSR depths.
- PAR <> SER at minimum = parallel: each filter is a separate output. Fully right with Out 1 unplugged = serial, F1 into F2, 24 dB.
- Correction: leave it at 0 (middle). -B with balance on B = silence. -B+LH = notch.

## Amir's default (stereo split, parallel)
- Cables: Out 1 (Filter 1, LP) → RME In 11 (L), Main (Filter 2, HP) → RME In 12 (R).
- PAR <> SER: 1 (parallel). BYP <> EFF: 10.
- INPUT switch: NORMAL. Level: both trigger LEDs flicker.
- Filter 1 = LP (changed 12-05): white balance fully left (L), correction middle, RESO 1 about 3, FREQ 1 by ear.
- Filter 2 = HP: white balance fully right (H), correction middle, RESO 2 about 3, FREQ 2 by ear.
- Mono note: this is the manual's notch pair. In mono, FREQ 2 above FREQ 1 leaves a hole between them.
- Kept 12-05 (Amir): LP left / HP right, same as a DJ mixer filter (left = LP). Bass: record In 11 alone (LP, mono). Pads: 11/12 stereo.
- HARMONICS: FREE. In SYNC the FREQ 2 knob is dead and Filter 2 sits at a ratio above Filter 1.
- Zero these: LFO depth (middle), both ADSR depths (middle), FM 1, AM 1.
  - AM is set to 1 because, with no jack in AM In, it uses Filter 2 as its source.
- AR: A 1, R 10 so the VCA stays open. Hypothesis: the manual only says A and R at minimum gate the sound.

## Ideas from the manual worth trying
- **Notch / phaser:** parallel, Filter 1 LP + Filter 2 HP, FREQ 2 above FREQ 1, plus a little LFO (the p58 "Phasing 1" sheet).
- **Subharmonic FM:** Main → FM In, take only Out 1, both RESO at max. Mind the speakers.
- **Expander:** ADSR out → AM In, with the ADSR switch on envelope follower.
- **Second LFO:** LINK OUT → ADSR in, FREQ 1 at 0, ADSR 1 depth negative, sustain max.
- **Ducking from a drum loop:** the drum loop goes into the ADSR trigger input (follower mode), then set the filter ADSR depths.
- **MIDI** (receives on channel 16 at power-on):
  - Pitch bend = FREQ 1. Mod wheel = FREQ 2; at 127 in SYNC it jumps the whole unit an octave.
  - CC5/16/17/18/19 = envelope times (default 63; 0 = up to 4x faster).
  - Notes: C#4 / D#4 block the audio triggers, F#4 fires the ADSR, A#4 fires the AR.
- **Faults:** 99% are bad pots. FM/AM/FREQ = 20K, A D R A R + RESO = 1M, centre-click ones = 100K dual.

## Triggers (agreed 12-05)
- Default: TR-707 individual out (kick) → TRIGGER ADSR, direct cable, no RME. Optional: hat out → TRIGGER AR.
- LFO switch on AR-trigger so it restarts on each hit (the Sherman has no tempo clock; MIDI is CCs + trigger notes only).
- Analog Four CV/gate → trigger input for melodic or irregular patterns. No MIDI to the Sherman is needed for sync.
- Trigger sources are not heard through the Sherman; route them to the RME separately if wanted.
- Patchbay 21/22 carries SIGNAL IN + FM IN only; AM IN and the trigger inputs need direct cables (jack names from the manual, not yet checked on the unit).
