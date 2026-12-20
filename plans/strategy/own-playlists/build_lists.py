#!/usr/bin/env python3
"""Turn candidates.json + songs.json into three draft song lists (no network).

Rules: the act must be the first artist; no slowed/reverb/remix/rework/mashup/holiday/version
titles when a clean one exists; one song per act; no song twice across the lists.
Order: a known name every 4th place (KNOWN = Claude's judgement of well-known acts, not data).
"""
import json, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
cand = json.load(open(HERE / "candidates.json"))
songs = json.load(open(HERE / "songs.json"))
YEAR_LISTS = {"new-darkwave", "witch-house"}
BAD = re.compile(r"slowed|reverb|remix|re-?work|mashup|christmas|holiday|version|sped up|speed up|\bver\b|live|demo|edit\b", re.I)
DROP = {"mikeeysmind", "Synthwave Goose", "FrankJavCee", "sunset blvd"}  # off-sound or wrong act matched (Claude's judgement)
KNOWN = {"Men I Trust", "Beach Fossils", "Beach House", "Alvvays", "boy pablo", "Clairo", "Faye Webster",
         "Wild Nothing", "DIIV", "Grouper", "Turnover", "George Clanton",
         "Boy Harsher", "She Past Away", "Lebanon Hanover", "Molchat Doma", "Cold Cave", "Drab Majesty",
         "The Cure", "Depeche Mode", "Sisters of Mercy", "Joy Division", "Clan of Xymox", "TR/ST", "Sextile",
         "Crystal Castles", "MGMT", "Grimes", "Lykke Li", "Imogen Heap", "Kavinsky", "Clams Casino", "HEALTH",
         "M83", "Phantogram", "TV Girl", "Cocteau Twins", "Com Truise", "Flume", "Tame Impala", "The Weeknd",
         "Deftones", "Future Islands", "Mr.Kitty", "Machine Girl", "Snow Strippers", "Eyedress", "Sidewalks and Skeletons",
         "Cigarettes After Sex", "Japanese Breakfast", "Real Estate", "Washed Out", "The Marías", "my bloody valentine",
         "Deerhunter", "Siouxsie and the Banshees", "Ethel Cain", "Best Coast", "Blonde Redhead", "Crumb", "Still Corners",
         "Cults", "trentemøller", "yeule", "Lower Dens", "Molchat Doma", "Bauhaus", "New Order", "Chelsea Wolfe",
         "Perturbator", "Isabel LaRosa"}

def choose(act, lst, ref=False):
    d = songs.get(act, {})
    pool = [t for t in [d.get("pick")] + d.get("others", []) if t]
    own = [t for t in pool if t["artists"] and t["artists"][0].lower() == act.lower()]
    clean = [t for t in own if not BAD.search(t["name"])]
    if not clean:
        return None
    if lst in YEAR_LISTS and not ref:
        recent = [t for t in clean if t["date"][:4] >= "2024"]
        if recent:
            return max(recent, key=lambda t: t["date"])
    return clean[0]

used, out, missing, reserve = set(), {}, {}, {}
for lst, rows in cand.items():
    picked = []
    for r in rows:
        if r["act"] in DROP:
            continue
        t = choose(r["act"], lst, r.get("ref", False))
        if not t or t["id"] in used:
            missing.setdefault(lst, []).append(r["act"]); continue
        used.add(t["id"])
        picked.append({"act": r["act"], "song": t["name"], "year": t["date"][:4], "id": t["id"],
                       "known": r["act"] in KNOWN, "ref": r.get("ref", False), "score": r["score"], "lists": r["lists"]})
    refs = [p for p in picked if p["ref"]]
    small = [p for p in picked if not p["known"] and not p["ref"]]
    known = [p for p in picked if p["known"] and not p["ref"]]
    order = list(refs)
    while small and len(order) < 60:
        for _ in range(3):
            if small and len(order) < 60: order.append(small.pop(0))
        if known and len(order) < 60: order.append(known.pop(0))
    out[lst] = order
    reserve[lst] = known + small  # left over: known names past the 1-in-4 mix, and small acts past 60
json.dump({"lists": out, "reserve": reserve}, open(HERE / "lists.json", "w"), ensure_ascii=False, indent=1)
for lst in out:
    print(lst, len(out[lst]), "known", sum(p["known"] for p in out[lst]), "reserve", len(reserve[lst]), "| missing:", ", ".join(missing.get(lst, [])))
