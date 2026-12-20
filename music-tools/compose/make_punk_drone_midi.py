"""Em - Em6 - G - F#m, the punk-drone guitar shapes as block chords, 4 bars each (16 bars), velocity 46.
Exact guitar pitches (MIDI 40 = low E string; Ableton names it E1). Two versions: drone (low E under all) and fretted."""
import struct, os, sys
PPQ, BPM = 480, int(sys.argv[1]) if len(sys.argv) > 1 else 104
BAR, VEL = PPQ * 4, 46
VERSIONS = {
    "drone":   [("Em", [40, 55, 59, 64]), ("Em6", [40, 55, 61, 64]), ("G/E", [40, 55, 59, 62]), ("F#m/E", [40, 54, 57, 61])],
    "fretted": [("Em", [40, 55, 59, 64]), ("Em6", [40, 55, 61, 64]), ("G",   [43, 55, 59, 62]), ("F#m",   [42, 54, 57, 61])],
}
def vlq(x):
    out = [x & 0x7F]; x >>= 7
    while x: out.insert(0, (x & 0x7F) | 0x80); x >>= 7
    return bytes(out)
for ver, chords in VERSIONS.items():
    ev = []
    for i, (_, notes) in enumerate(chords):
        s = i * 4 * BAR
        for n in notes:
            ev.append((s, 1, bytes([0x90, n, VEL]))); ev.append((s + 4 * BAR, 0, bytes([0x80, n, 0])))
    ev.sort(key=lambda e: (e[0], e[1]))
    name = f"Punk drone {ver}".encode()
    trk = b"\x00\xFF\x03" + vlq(len(name)) + name
    trk += b"\x00\xFF\x51\x03" + struct.pack(">I", 60000000 // BPM)[1:] + b"\x00\xFF\x58\x04\x04\x02\x18\x08"
    prev = 0
    for t, _, d in ev:
        trk += vlq(t - prev) + d; prev = t
    trk += b"\x00\xFF\x2F\x00"
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), f"punk-drone-Em-Em6-G-Fsharpm-{BPM}bpm-{ver}.mid")
    with open(out, "wb") as f:
        f.write(b"MThd" + struct.pack(">IHHH", 6, 0, 1, PPQ) + b"MTrk" + struct.pack(">I", len(trk)) + trk)
    print(out)
