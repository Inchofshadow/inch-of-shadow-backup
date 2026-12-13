"""Writes the capo-6 Midwest-tuning progression as soft piano MIDI (no dependencies).
B♭sus2 - Fm7/E♭ - A♭maj9 - B♭sus2 - A♭add9/E♭ - A♭maj9, 1 bar each, 4/4, 105 BPM.
Soft touch: rolled chords, low velocities, small human timing, sustain pedal per bar."""
import random, struct, os
random.seed(7)
import sys
HIT = "hit" in sys.argv
PPQ, BPM, BAR = 480, int(sys.argv[1]) if len(sys.argv) > 1 else 105, 480 * 4
# (name, left hand, right hand) as MIDI notes, C4 = 60
CHORDS = [
    ("Bbsus2",    [34, 46], [58, 60, 65]),
    ("Fm7/Eb",    [39, 51], [56, 60, 65]),
    ("Abmaj9",    [32, 44], [55, 58, 60, 63]),
    ("Bbsus2",    [34, 46], [58, 60, 65]),
    ("Abadd9/Eb", [39, 51], [56, 58, 60]),
    ("Abmaj9",    [32, 44], [55, 58, 60, 63]),
]
ev = []  # (tick, order, bytes)
def note(t, n, vel, length):
    ev.append((t, 1, bytes([0x90, n, vel]))); ev.append((t + length, 0, bytes([0x80, n, 0])))
for i, (name, lh, rh) in enumerate(CHORDS):
    start = i * BAR
    last = i == len(CHORDS) - 1
    length = BAR * (2 if last else 1) - 30
    if not HIT:
        ev.append((start + 15, 2, bytes([0xB0, 64, 0])))  # pedal up, then down
        ev.append((start + 25, 3, bytes([0xB0, 64, 100])))
    if HIT:                                               # one soft block chord on beat 1, held for the bar
        for n in lh + rh:
            note(start, n, random.randint(44, 50), length)
        continue
    t = start + random.randint(0, 6)
    for k, n in enumerate(lh):                            # bass first, octave a touch softer
        note(t + k * 40, n, random.randint(46, 52) - k * 8, length - k * 40)
    roll = t + 70
    for k, n in enumerate(rh):                            # gentle roll upward
        note(roll + k * 28 + random.randint(-4, 4), n, random.randint(36, 46) + (4 if k == len(rh) - 1 else 0), length - 70 - k * 28)
end = len(CHORDS) * BAR + BAR
ev.append((end - 10, 0, bytes([0xB0, 64, 0])))
ev.sort(key=lambda e: (e[0], e[1]))
def vlq(x):
    out = [x & 0x7F]; x >>= 7
    while x: out.insert(0, (x & 0x7F) | 0x80); x >>= 7
    return bytes(out)
trk = b"\x00\xFF\x03" + vlq(len(b"Soft Piano")) + b"Soft Piano"
trk += b"\x00\xFF\x51\x03" + struct.pack(">I", 60000000 // BPM)[1:]
trk += b"\x00\xFF\x58\x04\x04\x02\x18\x08" + b"\x00\xC0\x00"
prev = 0
for t, _, data in ev:
    trk += vlq(t - prev) + data; prev = t
trk += b"\x00\xFF\x2F\x00"
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), f"emo-capo6-Cminor-{BPM}bpm-soft-piano{'-hit' if HIT else ''}.mid")
with open(out, "wb") as f:
    f.write(b"MThd" + struct.pack(">IHHH", 6, 0, 1, PPQ) + b"MTrk" + struct.pack(">I", len(trk)) + trk)
print(out)
