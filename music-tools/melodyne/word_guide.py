"""Guide MIDI per sung WORD (staccato, like the singing): a note ends where the voice stops
(gap between words) or moves to another scale note; each note starts on its consonant
(up to 150 ms before the vowel), so a word sung on the one starts on the one.
Pitch = the word's sung note snapped to the key. Read-only on the wav.
Defaults: consonant lead-in 80 ms, at least 60 ms gap before the next note.
Usage: python3 word_guide.py TAKE.wav --root F --scale dorian --bpm 119 --clip-beat 48 --out OUT.mid
--clip-beat = beat where the clip starts in the song (bar 13 = beat 48), so the MIDI drops at bar 1.
"""
import argparse, os, sys
import numpy as np
from scipy.io import wavfile
from scipy.signal import resample_poly, medfilt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pitch_measure import yin
from harmony_guide import Scale, root_pc, write_mid, NOTES

ap = argparse.ArgumentParser()
ap.add_argument('wav'); ap.add_argument('--root', required=True); ap.add_argument('--scale', required=True)
ap.add_argument('--bpm', type=float, required=True); ap.add_argument('--clip-beat', type=float, default=0)
ap.add_argument('--min-ms', type=float, default=80); ap.add_argument('--lead-in-ms', type=float, default=80)
ap.add_argument('--gap-ms', type=float, default=60, help='silence kept before each next note (staccato)')
ap.add_argument('--out', required=True)
a = ap.parse_args()
sc = Scale(root_pc(a.root), a.scale)

sr, x = wavfile.read(a.wav); x = x.astype(float)
if x.ndim > 1: x = x.mean(1)
x /= (np.abs(x).max() or 1)
x4 = resample_poly(x, 1, 4); f0, rms = yin(x4, sr / 4); fh = 256 / (sr / 4)
db = 20 * np.log10(rms + 1e-5); floor = np.percentile(db, 30) + 6
note = np.full(len(f0), -1)
ok = (~np.isnan(f0)) & (db > floor)
for k in np.where(ok)[0]:
    note[k] = sc.snap(12 * np.log2(f0[k] / 440) + 69)
note = medfilt(note, 3).astype(int)                        # remove 1-frame glitches
segs, k = [], 0
while k < len(note):
    if note[k] < 0: k += 1; continue
    j = k
    while j + 1 < len(note) and note[j + 1] == note[k]: j += 1
    segs.append([k, j + 1, note[k]]); k = j + 1
segs = [s for s in segs if (s[1] - s[0]) * fh * 1000 >= a.min_ms]
out, prev_end = [], 0.0
for s0, s1, n in segs:
    t0, t1 = s0 * fh, s1 * fh                               # ends where the voice stops
    # consonant lead-in: walk back while the level stays above the floor
    b = s0
    while b > 0 and (s0 - b) * fh * 1000 < a.lead_in_ms and db[b - 1] > floor and note[b - 1] < 0: b -= 1
    t0 = max(prev_end + 0.01, b * fh)
    if not out and t0 < 0.6 and db[0] > floor: t0 = 0.0     # word already sounding at the clip start
    v = int(np.clip(60 + 2 * (db[s0:s1].max() - floor), 45, 115))
    out.append((t0, t1, n, v)); prev_end = t1
g = a.gap_ms / 1000
for i in range(len(out) - 1):                           # leave a breath before the next word
    t0, t1, n, v = out[i]
    out[i] = (t0, max(t0 + 0.08, min(t1, out[i + 1][0] - g)), n, v)
bpb = a.bpm / 60
notes = [(t0 * bpb + a.clip_beat, (t1 - t0) * bpb, n, v) for t0, t1, n, v in out]
write_mid(a.out, notes, a.bpm, os.path.splitext(os.path.basename(a.out))[0])
from collections import Counter
print(len(notes), 'notes;', Counter(NOTES[n % 12] for _, _, n, _ in notes))
for s, l, n, v in notes[:16]:
    print(f'  bar {s/4+1:6.2f}  {NOTES[n%12]}{n//12-2}  {l*60/a.bpm*1000:4.0f} ms')
