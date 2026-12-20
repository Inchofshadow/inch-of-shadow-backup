#!/usr/bin/env python3
"""Rebuild (18 Dec, Amir: "rebuild, use the 7 neighbourhood names").

Each list opens with its references (docs/brand/positioning.md, Neighbourhood). Then acts are
ranked by closeness: on how many heard playlists they sit next to that list's references,
weighted by Amir's ticks (V 3, positive note 2, other 1, crossed or "not me" 0).
An act must also sit on at least one playlist of the list's side, so a broad list such as
All New Indie cannot fill the darkwave list with indie acts. Each act goes to one list only.
Files on disk only, no network.
"""
import json, sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import pick_acts as pa  # noqa: E402  (reuses side codes, ticks and weights; its own run writes candidates.json)

REFS = {"dark-dream-pop": ["Ruby Haunt", "The Radio Dept."],
        "new-darkwave": ["R. Missing", "The Cure"],
        "witch-house": ["Crystal Castles", "Sidewalks and Skeletons", "WEB"]}
ALLREFS = {r for v in REFS.values() for r in v}
MOVE = {"Depeche Mode": "new-darkwave", "Molchat Doma": "new-darkwave"}  # Claude's call: darkwave acts that the Cyberpunk Vibes V pulled to witch house

close = defaultdict(lambda: defaultdict(float))
why = defaultdict(lambda: defaultdict(list))
for pid, pl in pa.ACTS.items():
    w = pa.weight(pid)
    if not w:
        continue
    acts = set(pl["acts"])
    for lst, refs in REFS.items():
        n = sum(1 for r in refs if r in acts)
        if not n:
            continue
        for a in acts - ALLREFS - pa.SKIP:
            close[a][lst] += w * n
            why[a][lst].append(pid)

out = {}
for lst, refs in REFS.items():
    def home(a):
        if a in MOVE:
            return MOVE[a]
        return max(REFS, key=lambda l: (close[a].get(l, 0) if pa.score[a].get(l, 0) > 0 else -1, pa.score[a].get(l, 0)))
    mine = [a for a in close if (pa.score[a].get(lst, 0) > 0 or MOVE.get(a) == lst) and home(a) == lst]
    mine.sort(key=lambda a: (-close[a][lst], -pa.score[a][lst], a.lower()))
    rows = [{"act": r, "ref": True, "score": 0, "lists": []} for r in refs]
    rows += [{"act": a, "ref": False, "score": close[a][lst], "lists": sorted(why[a][lst])} for a in mine[:75]]
    out[lst] = rows
json.dump(out, open(HERE / "candidates.json", "w"), ensure_ascii=False, indent=1)
for lst, rows in out.items():
    print("==", lst, len(rows))
    print(", ".join(f'{r["act"]} {r["score"]:g}' for r in rows[:45]))
