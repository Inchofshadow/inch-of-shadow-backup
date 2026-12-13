# 🎸 Daily vocal routine · v1 (2026-12-08)

Built from the lessons of [2026-06-24](lessons/2026-06-24-lesson.md), [2026-07-08](lessons/2026-07-08-notes.md) and [2026-12-08](lessons/2026-12-08-lesson.md).
About **22 minutes**. Same order every day. Pain or strain = stop the exercise (Jess: "not much").

Baseline on 12-08 (in tune = within ±25 ct): **73 %** overall, **47 %** on the top steps (1-5-1 on F).
Goal: get the top steps up to the middle's level (~83 %).

## Setup (once)
- **Ready-made set:** [Vocal Routine.als](../vocal-warmup/Vocal%20Routine%20Project/Vocal%20Routine.als): one track per step in this order, a locator per step, 100 BPM, plus a "Mic (record here)" track with a Tuner. Rebuild: `python3 make_routine_set.py`.
- Ableton: one MIDI track with a plain piano, **100 BPM**, 4/4.
- Files in `music-tools/vocal-warmup/`:
  - `warmup-151-guide.mid`: chord, then the piano plays root-5th-root softly with you. Start here.
  - `warmup-151-chords.mid`: chord only, you sing alone. Use it once the guide version is easy.
  - `warmup-135-*.mid`: the older 1-3-5 version, for variety.
- 1-5-1 file: roots C2 → D3 and back (Ableton names; real C3 → D4). Top note = A3 in Ableton (real A4). 29 steps, about 2:20.
  Higher or lower: `python3 make_warmup.py --pattern 151 --low C2 --high Eb3`.
- Phone or a mic close to you, piano further away (same as the lesson).

## The 22 minutes

| # | Min | Exercise | How | Watch |
|---|---|---|---|---|
| 1 | 3 | **Sirens** | Lip trill or "ng", low → high → low, smooth. Also the lower octave. | No break, no push. |
| 2 | 2 | **Jaw drop** | Mirror. Let the jaw fall loose (not wide) and breathe in through it. Then 5 slow "ah"s on one easy note. | Jaw loose, no holding. |
| 3 | 3 | **Twang, cartoon voice** (Jess, July) | Speak a line in a comic/cartoon voice ("hey, how are you doing?"), resonance very forward, nasal is fine. Then sing the same line on its notes in that voice, then normally, keeping the forward feel. | High notes louder **without** pressure. Throat tight = too much push. |
| 4 | 5 | **1-5-1 with guide** | `warmup-151-guide.mid`, on "ah". Jaw down **before** each top 5th, twang on the top steps. | From step ~Eb up (real Eb4 → A4): the flat zone. |
| 5 | 3 | **Held "ooh", start on the note** | Play the chord, then the note (you miss first notes without a chord, June), hear it, then sing it 3-4 s. Do 5 notes in the middle, 3 near the top. | No scoop from below. The first moment counts. |
| 6 | 4 | **Breath plan, one song line** | One of your own songs at its BPM (~110). Mark the breaths on the lyric sheet. Deep breath before the chorus, small catch breaths inside it. | Shoulders down. At 110 BPM a 4-bar line = 8.7 s. |
| 7 | 2 | **Cool down** | Sirens down, soft hum. | |

Once a week, swap #4 for `warmup-151-chords.mid` (no guide) to check you hold the notes alone.

## Weekly check (Sunday, 3 min)
- Record #4 (1-5-1 with guide) once on the phone, close to you.
- Drop it in `~/Downloads` and tell Claude: it measures the in-tune % with the same method as the 12-08 baseline and adds one line to the log below.

| Date | Overall in tune | Top steps in tune | Note |
|---|---|---|---|
| 2026-06-24 | 76 % | 50 % | June lesson: arpeggio warm-up; top = full run of "Perfect" (other exercise, rough) |
| 2026-12-08 | 73 % | 47 % | baseline from the lesson (Berlin 94, 1-5-1 on F) |

## Link to the songs
- Songs are 100-120 BPM new wave / post-punk ([VOCAL-GUIDE.md](../VOCAL-GUIDE.md)). Step 6 uses your own lines, so the routine trains the real thing.
- Straight tone is fine for this style. The goal is less slow drift on held notes, not more vibrato.
