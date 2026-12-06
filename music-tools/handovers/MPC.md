# MPC side chat: handover

Written 2026-11-04 from the Samples Audit chat, for the MPC side chat (a fork of Samples Audit).
Old chat: "MPC Live 2 to version 3+ upgrade analysis" (2026-10-22). Its transcript is
`~/.claude/projects/-Users-amir-Desktop-Inch-of-Shadow/0a255974-7f35-4855-8a2f-3b0be8b65257.jsonl`.

## Amir's setup
- MPC Live II, still on MPC 2.x (exact version unknown: Menu > Preferences > Info).
- It is his studio brain: everything runs through it, it sends MIDI notes and clock to other gear.
- Plays live with Next Sequence and mutes per sequence.

## What the old chat found (MPC 2.10 manual vs MPC 3.9 manual + 3.9 / 3.9.1 release notes)

**Risks for his setup (the reasons to stay on 2.x for now):**
1. Clip programs exist in 2.10 (37 mentions) and are not in the 3.9 manual at all.
2. Held notes cut off when the sequence changes: a known bug in 3.9 and 3.9.1 (Akai's own notes).
   Bad for long pads on external synths.
3. Incoming program change can switch Program, Sequence or Track on 2.x; only Sequence or Track on 3.9.
4. 3.9: audio recording is disabled while following external MIDI Clock (MTC needed instead).
5. Old projects get converted on import ("may not load with identical behavior"). Projects saved
   in 3.x do not open in 2.x. Firmware can be downgraded (Preferences > Info > Downgrade).
6. Users report a half-second skip when switching sequences in 3.6/3.7, worst on imported old
   projects. No official fix found. Other latency reports: 2-3 s lag switching drum tracks on a
   Live II (3.4 beta, maybe fixed); ~4-6 ms with insert effects is normal on 2.x too.
   Clock jitter: no source says 3.x is better or worse than 2.x.

**What stays the same or improves:**
- Next Sequence works the same (Next Bar / Sudden). Per-sequence mutes exist but must be switched on:
  Track Mute > settings > "Track Mute State Per Sequence". "Instant Track Mute" is replaced by an
  Event/Audio switch. Pad Mute only on drum tracks.
- MIDI out to synths, clock out, MMC, CV/Gate: all still there.
- New: arranger, knob macros / XY, MIDI knob mode, disk streaming. Clip launching on the Live II
  needs the paid Pro Pack (Akai's pages disagree on this).
- Live II limits unchanged: 8 plugin tracks, 64 voices.
- Corrected in the old chat: one track playing an internal sound AND external gear already works on
  2.x (MIDI Send / Send To), so it is not a reason to upgrade.

**Open questions the old chat left with Amir:** does he use clip programs? Do his synths hold long
notes across sequence changes? If either is yes, staying on 2.x is safer. He was also offered a
per-device check of his connected gear (not answered yet).

Sources: MPC 2.10 User Guide, MPC Standalone 3.9 User Guide, 3.9 and 3.9.1 Release Notes (cdn.inmusicbrands.com).

## From the Samples Audit chat (sample library side)
- `music-tools/STATUS.md` is the source of truth. Open item there: **MPC Live 2 `.xpm` programs,
  planning stalled at "too many programs"**.
- Ready one-shot sets that also suit the MPC (full quality, named by note):
  `SAMPLES MAC/CC Snares/` (64) and `SAMPLES MAC/Snares by Key/<note>/` (256).
  Digitakt copies (48k/16-bit mono) are in `SAMPLES MAC/Digitakt/`, not needed for the MPC.
- Vocal loops were kept whole on purpose: Amir slices them on the MPC.
- Intenso has an `MPC/` folder (Akai Scott Storch Presents packs).

## Rules that apply
- Never move/rename/delete his files without a yes per action; bulk jobs = dry run first.
- Verify before advising; say "user report" vs "Akai says".

## MPC side chat (🎸 Studio), from 2026-11-05
- Started 11-05 from the 🎸 Studio parent chat; replaces the old upgrade-analysis chat (left as is).
- 11-05: asked Amir the two open questions (clip programs? long held notes across sequence changes?)
  plus his exact 2.x version. Waiting for his answers. Nothing tested, nothing changed on the MPC.
- 11-05: PAUSED by Amir. Resume = he answers the two questions; nothing runs until then.
- 12-01: Amir: "Start now on 2.x" for 🎸 Studio 8 (WAVs + drum programs carry to 3.x per Akai; keygroups switch engine, so build those after any upgrade). 🎸 Studio 7 questions still open.

## Ticket updates (for ⚙️ System to merge)
| # | Ticket | State |
|---|---|---|
| 🎸 Studio 7 | MPC 3 upgrade decision: answer clip programs + long held notes, then test on a copy | open, waiting on Amir's two answers |
| 🎸 Studio 8 | MPC `.xpm` programs from the sorted sample sets, small scope restart | in progress 12-01: pilot built, waiting on Amir's load test |

## From 🎸 Samples (Digitakt project, 12-01): inputs for 🎸 Studio 8
Full log: `plans/handovers/studio/samples-audit.md`. Sources in `Desktop/SAMPLES MAC/`:
- `Digitakt MAC set 2026-12-01/MAC`: 777 WAV, mono 48k/16, peaks -6 dBFS, type folders, manifest.csv + level_scan.csv.
- `Digitakt MINE v2 2026-12-01`: Amir's own 78 (peaks -1 dBFS, starts trimmed). `Digitakt 3 folders 2026-12-01/PACKS`: 18 packs, 3,030 WAV. `Digitakt Backup 2026-12-01`: originals.
- Tools in `music-tools/digitakt/` (build_mac_set.py, level_scan.py, build_mine_v2.py): dry run first, then --run; `.venv/bin/python -I`.
- Lessons: ask which set a change applies to; Mac backup before deleting on a device; device transfers can leave 0-byte stubs, re-send only failures.
- Not checked yet: the MPC may want full-quality stereo sources (CC Snares / Snares by Key) rather than the 48k mono Digitakt copies. Hypothesis, decide when 🎸 Studio 8 starts.

## 🎸 Studio 8 pilot (12-01)
- Builder: `music-tools/mpc/build_xpm.py` (dry run, then --run). Template = a real Akai drum program
  (`/Volumes/Intenso/MPC/Akai Professional - Scott Storch Presents/HipHop-Kit-SS Ocean Drive Kit 88.xpm`, MPC 2.12 format).
  All 128 pads reset to the template's empty-pad defaults, inserts stripped, one sample on layer 1 per pad,
  SampleName = file name without .wav, SliceEnd = frame count. WAVs are COPIED next to the .xpm (originals untouched).
- Pilot: `~/Desktop/SAMPLES MAC/MPC Programs/CC Snares 1/` = `CC Snares 1.xpm` + 32 WAV copies (4.1 MB), pads A01-B16 in file-name order.
- NOT verified: only Amir loading it on the MPC and the pads playing counts (Ableton racks once loaded empty).
- Next after a pass: Amir picks which sets become programs (keep the list short; "too many programs" stalled it before).
