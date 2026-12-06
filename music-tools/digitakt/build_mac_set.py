"""Build the MAC set for the Digitakt (2026-12-01).

Copies only (originals in SAMPLES MAC/Digitakt are never touched).
Drops: Snares by Key, the 67 unnamed Eitan kicks (Clean / Kick Colored),
and exact duplicates (byte-identical), keeping the better-named copy.
Writes manifest.csv next to the set.
"""
import csv, hashlib, re, shutil, sys
from pathlib import Path

SRC = Path.home() / "Desktop/SAMPLES MAC/Digitakt"
OUT = Path.home() / "Desktop/SAMPLES MAC/Digitakt MAC set 2026-12-01"
SET = OUT / "MAC"

MAP = [  # (source folder, destination folder inside MAC)
    ("Kicks Eitan", "Kicks/Eitan"),
    ("Machines/Kicks", "Kicks/Machines"),
    ("CC Snares", "Snares Claps/CC Snares"),
    ("Machines/Snares", "Snares Claps/Machines Snares"),
    ("Machines/Claps", "Snares Claps/Machines Claps"),
    ("Machines/HiHats", "Hats Cymbals/Machines HiHats"),
    ("Machines/OpenHats", "Hats Cymbals/Machines OpenHats"),
    ("Machines/Cymbals", "Hats Cymbals/Machines Cymbals"),
    ("Crash", "Hats Cymbals/Crash"),
    ("Rides", "Hats Cymbals/Rides"),
    ("Bells", "Perc/Bells"),
    ("Hand Perc", "Perc/Hand Perc"),
    ("Shakers", "Perc/Shakers"),
    ("Tambourines", "Perc/Tambourines"),
    ("Wood & Clicks", "Perc/Wood Clicks"),
    ("Machines/Percs", "Perc/Machines Percs"),
    ("Machines/Toms", "Perc/Machines Toms"),
    ("FX", "FX"),
    ("Vocals", "Vocals"),
    ("Witch House", "Witch House"),
]

def unnamed_eitan(p):
    return p.parts[0] == "Kicks Eitan" and (" Clean" in p.name or "Kick Colored" in p.name)

def rank(rel):
    """Lower = keep. CC Snares first, then Kicks Picked, then named over numbered."""
    s = str(rel)
    if s.startswith("CC Snares/"): return (0, 0)
    if "Kicks Picked/" in s: return (1, 0)
    if s.startswith("Vocals/CC_VOX"): return (1, 0)
    stem = re.sub(r"\b(Kick|Snare|Clap|WH|[A-G]#?)\b", "", Path(s).stem)
    generic = re.search(r"\b(LOW|DEFAULT|TIGHT|WAVE)\b", stem)
    named = bool(re.search(r"[A-Za-z]{3,}", stem)) and not generic
    return (2, 0 if named else 1)

def main(dry):
    items = []
    for src, dst in MAP:
        for f in sorted((SRC / src).rglob("*")):
            if f.suffix.lower() != ".wav": continue
            rel = f.relative_to(SRC)
            if unnamed_eitan(rel): continue
            items.append((rel, Path(dst) / f.relative_to(SRC / src)))
    groups = {}
    for rel, dst in items:
        h = hashlib.md5((SRC / rel).read_bytes()).hexdigest()
        groups.setdefault(h, []).append((rel, dst))
    keep, dropped = [], []
    for g in groups.values():
        g.sort(key=lambda x: (rank(x[0]), str(x[0])))
        keep.append(g[0]); dropped += [(r, d, g[0][0]) for r, d in g[1:]]
    keep.sort(key=lambda x: str(x[1]))
    size = sum((SRC / r).stat().st_size for r, _ in keep)
    print(f"keep {len(keep)} files, {size/1e6:.1f} MB; dropped duplicates {len(dropped)}")
    for r, d, k in dropped: print(f"  DUP dropped: {r}  (kept {k})")
    if dry: return
    if SET.exists(): sys.exit("MAC set already exists, stop")
    for r, d in keep:
        (SET / d).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(SRC / r, SET / d)
    with open(OUT / "manifest.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh); w.writerow(["source", "mac_set_path", "status"])
        for r, d in keep: w.writerow([r, d, "copied"])
        for r, d, k in dropped: w.writerow([r, d, f"duplicate of {k}"])

if __name__ == "__main__":
    main("--run" not in sys.argv)
