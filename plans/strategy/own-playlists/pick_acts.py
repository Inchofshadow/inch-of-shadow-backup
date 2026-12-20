#!/usr/bin/env python3
"""Step 2 of the own-playlist network plan: score acts per list from files on disk only.

Inputs: playlist-acts-2026-12.json (acts of 76 lists), the side codes in
playlist-listening-page-2026-12.html, Amir's ticks (ticks.json, copied from the page db).
Weights: V list 3, list with a positive note 2, other list on the side 1, X list 0.
An act is scored on each of the three lists; it goes to the list where it scores highest.
"""
import json, re, sys
from pathlib import Path
from collections import defaultdict

HERE = Path(__file__).resolve().parent
ACTS = json.load(open(HERE.parent / "playlist-acts-2026-12.json"))["playlists"]
PAGE = (HERE.parent / "playlist-listening-page-2026-12.html").read_text()
TICKS = json.load(open(HERE / "ticks.json"))

side = {}
for m in re.finditer(r'^\["[AB]","([a-z0-9-]+)",.*,"([a-z,]+)"\],?$', PAGE, re.M):
    side[m.group(1)] = set(m.group(2).split(","))

# Which page sides feed which of the three lists (Claude's sorting, not a fact about the lists)
FEEDS = {
    "dark-dream-pop": {"rh"},
    "new-darkwave": {"rm"},
    "witch-house": {"cc", "ss", "web"},
}
EXTRA = {"dark-dream-pop": {"irl-angel"}}  # dreamy R. Missing list, bridge side
NEG = {"insomnia", "indie-brandneu", "fresh-finds-gsa", "off-pop", "end-of-a-movie"}  # X or his "not me" notes
POS = {"2dcat-new-darkwave", "blade-runner-2049", "darkest-hour", "goth-warehouse-rave",
       "new-synthpop", "night-pop", "angelcore", "irl-angel", "post-punk-dream", "lofi-indie-bedroompop"}
SKIP = {"Inch of Shadow"}

def weight(pid):
    v = TICKS.get(pid, "")
    if v == "X" or pid in NEG:
        return 0
    if v == "V":
        return 3
    return 2 if pid in POS else 1

score = defaultdict(lambda: defaultdict(float))
where = defaultdict(lambda: defaultdict(list))
for lst, sides in FEEDS.items():
    pids = {p for p, s in side.items() if s & sides} | EXTRA.get(lst, set())
    for pid in pids:
        w = weight(pid)
        if not w:
            continue
        for a in set(ACTS[pid]["acts"]):
            if a in SKIP:
                continue
            score[a][lst] += w
            where[a][lst].append(pid)

N = int(sys.argv[1]) if len(sys.argv) > 1 else 65
out = {}
for lst in FEEDS:
    mine = [a for a in score if max(score[a], key=score[a].get) == lst]
    mine.sort(key=lambda a: (-score[a][lst], a.lower()))
    out[lst] = [{"act": a, "score": score[a][lst], "lists": sorted(where[a][lst])} for a in mine[:N]]
json.dump(out, open(HERE / "candidates.json", "w"), ensure_ascii=False, indent=1)
for lst, rows in out.items():
    print("==", lst, len(rows))
    print(", ".join(f'{r["act"]} {r["score"]:g}' for r in rows))
