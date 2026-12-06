"""Read-only scan of the MAC set: peak level and leading silence per file."""
import csv, sys, wave
from pathlib import Path
import numpy as np

SET = Path.home() / "Desktop/SAMPLES MAC/Digitakt MAC set 2026-12-01/MAC"
OUT = SET.parent / "level_scan.csv"
SIL_DB = -50.0  # below this counts as silence before the hit

rows = []
for f in sorted(SET.rglob("*.wav")):
    with wave.open(str(f)) as w:
        a = np.frombuffer(w.readframes(w.getnframes()), dtype="<i2").astype(np.float32) / 32768
        sr = w.getframerate()
    peak = float(np.max(np.abs(a))) if a.size else 0.0
    pdb = 20 * np.log10(peak) if peak > 0 else -120
    thr = 10 ** (SIL_DB / 20)
    idx = np.argmax(np.abs(a) > thr) if peak > thr else len(a)
    lead_ms = idx / sr * 1000
    rows.append((str(f.relative_to(SET)), round(pdb, 1), round(lead_ms, 1), round(len(a) / sr, 2)))

with open(OUT, "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh); w.writerow(["file", "peak_dbfs", "lead_silence_ms", "length_s"]); w.writerows(rows)

pk = np.array([r[1] for r in rows]); ld = np.array([r[2] for r in rows])
print("files", len(rows))
for lo, hi in [(-1, 1), (-3, -1), (-6, -3), (-12, -6), (-120, -12)]:
    print(f"peak {lo}..{hi} dB: {int(((pk > lo) & (pk <= hi)).sum())}")
for t in [5, 10, 20, 50]:
    print(f"lead silence > {t} ms: {int((ld > t).sum())}")
print("--- quietest 15")
for r in sorted(rows, key=lambda r: r[1])[:15]: print(r)
print("--- longest lead silence 15")
for r in sorted(rows, key=lambda r: -r[2])[:15]: print(r)
by = {}
for r in rows:
    top = r[0].split("/")[0]; by.setdefault(top, []).append(r)
print("--- per folder: n, median peak, quieter than -6dB, lead>10ms")
for k, v in by.items():
    p = [x[1] for x in v]; print(k, len(v), round(float(np.median(p)), 1), sum(x < -6 for x in p), sum(x[2] > 10 for x in v))
