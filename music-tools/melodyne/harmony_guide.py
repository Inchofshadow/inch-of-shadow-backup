"""Harmony guide: from a rough lead take, make MIDI lines a 3rd and a 5th above, IN KEY.

The lines go on the template's GUIDE track with a simple synth, into the headphones only,
so the harmonies are easier to sing. Read-only on the input; writes 3 .mid files next to it
(or into --out): <name>-lead.mid (cleaned), <name>-3rd.mid, <name>-5th.mid.

Input, one of:
  a) a .mid file: the melody Live made (right-click the take > Convert Melody to New MIDI Track,
     then right-click the new clip > Export MIDI Clip). Timing stays in beats, so it lines up
     when dropped back at the same bar.
  b) a .wav file: the take itself (e.g. from the project's Samples/Recorded folder). Needs --bpm.
     Bar 1 of the MIDI = the start of the wav (or --start). Drop the clip where that audio starts.

Usage:
  python3 harmony_guide.py TAKE.wav --root F --scale dorian --bpm 119 [--start S --end S]
  python3 harmony_guide.py MELODY.mid --root F --scale dorian

"In key" = scale steps, not fixed semitones: a 3rd above is 3 or 4 semitones, a 5th above
is 6 or 7 (7 on almost every note), depending on where the note sits in the scale.
"""
import argparse
import os
import struct
import sys

NOTES = ['C', 'C#', 'D', 'Eb', 'E', 'F', 'F#', 'G', 'Ab', 'A', 'Bb', 'B']
ALIASES = {'DB': 'C#', 'D#': 'Eb', 'GB': 'F#', 'G#': 'Ab', 'A#': 'Bb', 'CB': 'B', 'E#': 'F', 'B#': 'C', 'FB': 'E'}
SCALES = {
    'major': [0, 2, 4, 5, 7, 9, 11], 'minor': [0, 2, 3, 5, 7, 8, 10],
    'dorian': [0, 2, 3, 5, 7, 9, 10], 'phrygian': [0, 1, 3, 5, 7, 8, 10],
    'lydian': [0, 2, 4, 6, 7, 9, 11], 'mixolydian': [0, 2, 4, 5, 7, 9, 10],
    'harmonic_minor': [0, 2, 3, 5, 7, 8, 11],
}
TPQ = 480


def root_pc(name):
    n = name.strip()
    key = n[0].upper() + n[1:].lower() if len(n) > 1 else n.upper()
    key = ALIASES.get(key.upper(), key)
    for i, nn in enumerate(NOTES):
        if nn.upper() == key.upper():
            return i
    sys.exit(f'unknown root: {name}')


class Scale:
    def __init__(self, root, mode):
        if mode not in SCALES:
            sys.exit(f'unknown scale: {mode} (use one of {", ".join(SCALES)})')
        self.root = root
        self.steps = SCALES[mode]

    def degree(self, midi):
        """(octave, step index) for a note already in the scale."""
        rel = midi - self.root
        octv, pc = divmod(rel, 12)
        return octv, self.steps.index(pc)

    def snap(self, midi_float):
        """Nearest scale tone to a (fractional) MIDI pitch."""
        best = None
        base = int(round(midi_float))
        for cand in range(base - 2, base + 3):
            if (cand - self.root) % 12 in self.steps:
                d = abs(cand - midi_float)
                if best is None or d < best[0]:
                    best = (d, cand)
        return best[1]

    def up(self, midi, steps):
        octv, i = self.degree(midi)
        j = i + steps
        octv += j // len(self.steps)
        j %= len(self.steps)
        return self.root + octv * 12 + self.steps[j]


# ---------- MIDI read / write (no dependencies) ----------
def vlq(n):
    out = [n & 0x7F]
    n >>= 7
    while n:
        out.insert(0, (n & 0x7F) | 0x80)
        n >>= 7
    return bytes(out)


def write_mid(path, notes, bpm, name):
    """notes: list of (start_beat, length_beat, midi, velocity)."""
    ev = []
    for s, l, n, v in notes:
        a = int(round(s * TPQ))
        b = max(a + 1, int(round((s + l) * TPQ)))
        ev.append((a, 1, bytes([0x90, n, v])))
        ev.append((b, 0, bytes([0x80, n, 0])))
    ev.sort(key=lambda e: (e[0], e[1]))
    trk = bytearray()
    trk += vlq(0) + b'\xff\x03' + vlq(len(name.encode())) + name.encode()
    trk += vlq(0) + b'\xff\x51\x03' + int(60_000_000 / bpm).to_bytes(3, 'big')
    trk += vlq(0) + b'\xff\x58\x04\x04\x02\x18\x08'
    last = 0
    for t, _, d in ev:
        trk += vlq(t - last) + d
        last = t
    trk += vlq(0) + b'\xff\x2f\x00'
    with open(path, 'wb') as f:
        f.write(b'MThd' + struct.pack('>IHHH', 6, 0, 1, TPQ))
        f.write(b'MTrk' + struct.pack('>I', len(trk)) + bytes(trk))


def read_mid(path):
    """Return (notes in beats, bpm or None). Merges all tracks; channel ignored."""
    d = open(path, 'rb').read()
    if d[:4] != b'MThd':
        sys.exit('not a MIDI file')
    _, _, ntrk, div = struct.unpack('>IHHH', d[4:14])
    if div & 0x8000:
        sys.exit('SMPTE-timed MIDI is not supported')
    i = 14
    notes, bpm = [], None
    for _ in range(ntrk):
        if d[i:i + 4] != b'MTrk':
            break
        ln = struct.unpack('>I', d[i + 4:i + 8])[0]
        j, end, t, status = i + 8, i + 8 + ln, 0, 0
        on = {}
        while j < end:
            n = 0
            while True:
                b = d[j]; j += 1
                n = (n << 7) | (b & 0x7F)
                if b < 0x80:
                    break
            t += n
            b = d[j]
            if b == 0xFF:
                typ, j = d[j + 1], j + 2
                m = 0
                while True:
                    c = d[j]; j += 1
                    m = (m << 7) | (c & 0x7F)
                    if c < 0x80:
                        break
                if typ == 0x51 and bpm is None:
                    bpm = 60_000_000 / int.from_bytes(d[j:j + 3], 'big')
                j += m
                continue
            if b in (0xF0, 0xF7):
                j += 1
                m = 0
                while True:
                    c = d[j]; j += 1
                    m = (m << 7) | (c & 0x7F)
                    if c < 0x80:
                        break
                j += m
                continue
            if b & 0x80:
                status, j = b, j + 1
            hi = status & 0xF0
            if hi in (0xC0, 0xD0):
                j += 1
                continue
            a1, a2 = d[j], d[j + 1]
            j += 2
            if hi == 0x90 and a2 > 0:
                on[a1] = (t, a2)
            elif hi in (0x80, 0x90) and a1 in on:
                s, v = on.pop(a1)
                notes.append((s / div, (t - s) / div, a1, v))
        i = end
    notes.sort()
    return notes, bpm


# ---------- audio -> notes ----------
def notes_from_wav(path, bpm, start, end, min_ms):
    import numpy as np
    from scipy.io import wavfile
    from scipy.signal import resample_poly
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from pitch_measure import yin

    sr, x = wavfile.read(path)
    s0 = int(start * sr)
    s1 = int(end * sr) if end else len(x)
    x = np.asarray(x[s0:s1], dtype=np.float64)
    if x.ndim > 1:
        x = x.mean(1)
    x /= (np.abs(x).max() or 1)
    x = resample_poly(x, 1, 4)
    sr2 = sr / 4
    f0, rms = yin(x, sr2)
    hop_s = 256 / sr2
    gate = rms > max(0.02, np.percentile(rms, 60) * 0.5)
    pitch = 12 * np.log2(f0 / 440.0) + 69
    pitch[~gate] = np.nan

    raw, cur, t0 = [], [], 0
    for k, v in enumerate(pitch):
        if np.isnan(v) or (cur and abs(v - np.median(cur[-5:])) > 0.6):
            if len(cur) * hop_s * 1000 >= min_ms:
                c = np.array(cur)
                core = c[len(c) // 5: len(c) - len(c) // 5] if len(c) >= 10 else c
                raw.append((t0 * hop_s, len(c) * hop_s, float(np.median(core)), float(rms[t0:k].mean())))
            cur = []
            if np.isnan(v):
                continue
        if not cur:
            t0 = k
        cur.append(v)
    if len(cur) * hop_s * 1000 >= min_ms:
        c = np.array(cur)
        raw.append((t0 * hop_s, len(c) * hop_s, float(np.median(c)), float(rms[t0:].mean())))
    loud = max((r[3] for r in raw), default=1) or 1
    beat = 60.0 / bpm
    return [(s / beat, l / beat, p, int(60 + 50 * min(1.0, e / loud))) for s, l, p, e in raw]


def clean(notes, scale, merge_gap_beats):
    """Snap to the scale and merge repeats of the same note with a tiny gap (a slide or a breath)."""
    out = []
    for s, l, p, v in notes:
        n = scale.snap(p)
        if out and out[-1][2] == n and s - (out[-1][0] + out[-1][1]) <= merge_gap_beats:
            ps, pl, pn, pv = out[-1]
            out[-1] = (ps, s + l - ps, pn, max(pv, v))
        else:
            out.append((s, l, n, v))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('input', help='.wav take or .mid melody')
    ap.add_argument('--root', required=True, help='key root, e.g. F, Bb, C#')
    ap.add_argument('--scale', required=True, help='major, minor, dorian, phrygian, lydian, mixolydian, harmonic_minor')
    ap.add_argument('--bpm', type=float, help='song tempo (needed for .wav)')
    ap.add_argument('--start', type=float, default=0, help='wav: start second')
    ap.add_argument('--end', type=float, default=None, help='wav: end second')
    ap.add_argument('--min-ms', type=float, default=120, help='wav: shortest note kept (ms)')
    ap.add_argument('--out', help='output folder (default: next to the input)')
    a = ap.parse_args()

    scale = Scale(root_pc(a.root), a.scale.lower())
    ext = os.path.splitext(a.input)[1].lower()
    if ext == '.wav':
        if not a.bpm:
            sys.exit('--bpm is needed for a .wav take')
        bpm = a.bpm
        notes = notes_from_wav(a.input, bpm, a.start, a.end, a.min_ms)
    elif ext in ('.mid', '.midi'):
        notes, file_bpm = read_mid(a.input)
        bpm = a.bpm or file_bpm or 120
    else:
        sys.exit('input must be .wav or .mid')
    if not notes:
        sys.exit('no notes found')

    lead = clean(notes, scale, merge_gap_beats=0.125)
    third = [(s, l, scale.up(n, 2), v) for s, l, n, v in lead]
    fifth = [(s, l, scale.up(n, 4), v) for s, l, n, v in lead]

    out_dir = a.out or os.path.dirname(os.path.abspath(a.input))
    os.makedirs(out_dir, exist_ok=True)
    base = os.path.splitext(os.path.basename(a.input))[0]
    for tag, line in (('lead', lead), ('3rd', third), ('5th', fifth)):
        path = os.path.join(out_dir, f'{base}-{tag}.mid')
        write_mid(path, line, bpm, f'{base} {tag}')
        print(path)

    def nm(n):
        return f'{NOTES[n % 12]}{n // 12 - 2}'  # Ableton names: MIDI 60 = C3
    print(f'{len(lead)} notes, key {NOTES[scale.root]} {a.scale}, {bpm:g} BPM')
    lo, hi = min(n for _, _, n, _ in lead), max(n for _, _, n, _ in lead)
    print(f'lead range {nm(lo)}-{nm(hi)} | 3rd up to {nm(max(n for _, _, n, _ in third))} | 5th up to {nm(max(n for _, _, n, _ in fifth))}')
    print('first notes (beat: lead / 3rd / 5th, semitones up):')
    for (s, _, n, _), (_, _, t, _), (_, _, f, _) in list(zip(lead, third, fifth))[:8]:
        print(f'  {s:7.2f}: {nm(n):>4} / {nm(t):>4} (+{t - n}) / {nm(f):>4} (+{f - n})')


if __name__ == '__main__':
    main()
