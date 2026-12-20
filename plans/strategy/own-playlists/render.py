#!/usr/bin/env python3
"""Write the song-list text file and the phone tick page from lists.json (no network)."""
import json, html
from pathlib import Path

HERE = Path(__file__).resolve().parent
D = json.load(open(HERE / "lists.json"))
TITLES = {"dark-dream-pop": "Dark Dream Pop",
          "new-darkwave": "New Darkwave · Dark Synthpop 2027",
          "witch-house": "Witch House · Crystal Castles sound 2027"}
FROM = {"dark-dream-pop": "Opens with Ruby Haunt and The Radio Dept., then the acts next to them on the heard playlists",
        "new-darkwave": "Opens with R. Missing and The Cure, then the acts next to them (Insomnia left out: your X)",
        "witch-house": "Opens with Crystal Castles, Sidewalks and Skeletons and WEB, then the acts next to them"}

PL = json.load(open(HERE.parent / "playlist-acts-2026-12.json"))["playlists"]
TK = json.load(open(HERE / "ticks.json"))
def why(r):
    if r.get("ref"):
        return ""
    names = [PL[p]["name"] + (" (your V)" if TK.get(p) == "V" else "") for p in r["lists"]]
    names.sort(key=lambda n: (not n.endswith("(your V)"), n.lower()))
    return "next to your bands on " + ", ".join(names[:3]) + (f" +{len(names)-3}" if len(names) > 3 else "")

md = ["# Own playlists: draft song lists (step 2, rebuilt 18 Dec 2026)", "",
      "Status: DRAFT for Amir to listen and cut (step 3). Titles are working titles. Nothing is on Spotify.",
      "Phone page with pictures and V/X ticks: https://claude.ai/artifact/8k5PnxXgB6hGrfLGrB5T15", "",
      "## How the songs were picked (rebuild, Amir 18 Dec: \"rebuild, use the 7 neighbourhood names\")", "",
      "- Each list opens with its neighbourhood names from `docs/brand/positioning.md`: Dark Dream Pop = Ruby Haunt, The Radio Dept.; New Darkwave = R. Missing, The Cure; Witch House = Crystal Castles, Sidewalks and Skeletons, WEB.",
      "- Then acts ranked by closeness: on how many of the 76 heard playlists they sit next to that list's bands, weighted by Amir's ticks (V 3, positive note 2, other 1, crossed or \"not me\" 0). An act must also sit on at least one playlist of the list's side. Each act goes to one list only. Depeche Mode and Molchat Doma moved to New Darkwave by hand (Claude's call).",
      "- Songs: Spotify Web API search, one call per act (official API; 17 and 18 Dec, 348 calls in all, only artist names and track ids sent). No play counts in Development Mode, so the song is the first clean result in Spotify's order; on the two 2027 lists the newest clean song from 2024 on (not for the neighbourhood bands). Clean = the act is the first artist, no slowed, remix, rework, holiday or live version.",
      "- Mix: three smaller acts, then one known name (★). Who counts as known is Claude's judgement, not data.",
      "- Not checked: listener counts (the API hides them), whether each song fits by ear. That is Amir's listen.",
      "- Genre words in titles are working words for search, not tags of the acts.", ""]
for lst, rows in D["lists"].items():
    md += [f"## {TITLES[lst]} ({len(rows)} songs)", "", f"{FROM[lst]}.", "",
           "| # | Act | Song | Year | Why here |", "|---|---|---|---|---|"]
    for i, r in enumerate(rows, 1):
        md.append(f"| {i} | {'◆ ' if r.get('ref') else ''}{'★ ' if r['known'] else ''}{r['act']} | [{r['song']}](https://open.spotify.com/track/{r['id']}) | {r['year']} | {why(r)} |")
    res = D["reserve"].get(lst, [])
    if res:
        md += ["", "Reserve (not in the 60): " + ", ".join(f"{r['act']} - {r['song']}" for r in res) + "."]
    md.append("")
md += ["## Known weak spots", "",
       "- The Radio Dept. and Ruby Haunt sit on only 2 and 3 of the heard playlists, so the Dark Dream Pop list leans on few lists; it still carries some bright indie.",
       "- New Darkwave holds R. Missing's softer, ethereal neighbours (Ethel Cain, yeule, Midwife) from IRL ANGEL and All New Indie, next to classic darkwave.",
       "- A few dates are reissue dates. Kavinsky \"Nightcall\" is the 2024 version with Angèle and Phoenix.",
       "- Acts with no clean song by them as first artist were left out: see the build output in `own-playlists/build_lists.py`."]
(HERE.parent / "own-playlists-song-lists-2026-12.md").write_text("\n".join(md) + "\n")

rows = []
for lst, rs in D["lists"].items():
    for i, r in enumerate(rs, 1):
        rows.append([lst, i, r["act"], r["song"], r["year"], r["id"], 1 if r["known"] else 0, 1 if r.get("ref") else 0, why(r)])
data = json.dumps({"titles": TITLES, "rows": rows}, ensure_ascii=False).replace("<", "\\u003c")
page = (HERE / "page_template.html").read_text().replace("/*DATA*/null", data)
(HERE / "index.html").write_text(page)
print("rows", len(rows))
