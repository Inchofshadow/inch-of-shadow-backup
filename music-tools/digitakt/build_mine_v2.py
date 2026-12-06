"""Louder + start-trimmed copies of Amir's own Digitakt sounds (2026-12-01).

Source (untouched): SAMPLES MAC/Digitakt Backup 2026-12-01/{MY SAMPELS, My Drums}
Output: SAMPLES MAC/Digitakt MINE v2 2026-12-01/ (same folder names)
- Gain: raise peak to -1 dBFS. Files already at -1 dBFS or louder are not touched.
- Start: cut silence below -50 dBFS before the first sound, keep 1 ms, 1 ms fade-in.
  Loops/breaks (BRK, loop) are NOT trimmed, so their timing stays.
"""
import csv, sys, wave
from pathlib import Path
import numpy as np

SRC = Path.home() / "Desktop/SAMPLES MAC/Digitakt Backup 2026-12-01"
OUT = Path.home() / "Desktop/SAMPLES MAC/Digitakt MINE v2 2026-12-01"
TARGET, SIL, KEEP_MS, MIN_TRIM_MS = -1.0, -50.0, 1.0, 5.0

def is_loop(name):
    n = name.lower()
    return "brk" in n or "loop" in n

def main(run):
    if run and OUT.exists(): sys.exit("output exists, stop")
    log = []
    for f in sorted(SRC.rglob("*.wav")):
        rel = f.relative_to(SRC)
        with wave.open(str(f)) as w:
            p = w.getparams(); a = np.frombuffer(w.readframes(p.nframes), dtype="<i2").astype(np.float64) / 32768
        sr = p.framerate
        peak = np.abs(a).max(); pdb = 20 * np.log10(peak) if peak > 0 else -120
        gain_db = max(0.0, TARGET - pdb) if peak > 0 else 0.0
        idx = int(np.argmax(np.abs(a) > 10 ** (SIL / 20))) if peak > 10 ** (SIL / 20) else 0
        lead_ms = idx / sr * 1000
        trim = (not is_loop(f.name)) and lead_ms > MIN_TRIM_MS
        if trim:
            start = max(0, idx - int(sr * KEEP_MS / 1000)); a = a[start:].copy()
            n = min(len(a), int(sr * 0.001)); a[:n] *= np.linspace(0, 1, n)
        a = a * 10 ** (gain_db / 20)
        log.append([str(rel), round(pdb, 1), round(gain_db, 1), round(lead_ms, 1), "trimmed" if trim else ("loop kept" if is_loop(f.name) and lead_ms > MIN_TRIM_MS else "-")])
        if run:
            d = OUT / rel; d.parent.mkdir(parents=True, exist_ok=True)
            out = np.clip(np.round(a * 32768), -32768, 32767).astype("<i2")
            with wave.open(str(d), "wb") as w:
                w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(out.tobytes())
    for r in log: print(r)
    print("files", len(log), "| raised", sum(r[2] > 0 for r in log), "| trimmed", sum(r[4] == "trimmed" for r in log), "| loops kept", sum(r[4] == "loop kept" for r in log))
    if run:
        with open(OUT / "changes.csv", "w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh); w.writerow(["file", "old_peak_db", "gain_db", "old_start_silence_ms", "start"]); w.writerows(log)

if __name__ == "__main__":
    main("--run" in sys.argv)
