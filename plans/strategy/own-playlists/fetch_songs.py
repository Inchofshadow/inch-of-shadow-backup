#!/usr/bin/env python3
"""One Spotify Web API search per act (official API, client credentials, Development Mode).

Development Mode gives no popularity and top-tracks answers 403 (checked 17 Dec 2026), so the
song is taken from the track search: the first result by that act (Spotify's own order), or for
the year-titled lists the newest of the first ten results released in 2024 or later.
Writes songs.json next to this file. Sends only artist names to Spotify.
"""
import json, sys, time
from pathlib import Path
import requests

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
from stats.collectors import _spotify_token  # noqa: E402

YEAR_LISTS = {"new-darkwave", "witch-house"}
cand = json.load(open(HERE / "candidates.json"))
out_path = HERE / "songs.json"
done = json.load(open(out_path)) if out_path.exists() else {}
h = {"Authorization": "Bearer " + _spotify_token()}
calls = 0
for lst, rows in cand.items():
    for r in rows:
        key = r["act"]
        if key in done:
            continue
        resp = requests.get("https://api.spotify.com/v1/search", headers=h, timeout=15,
                            params={"q": f'artist:"{key}"', "type": "track", "limit": 10, "market": "DE"})
        calls += 1
        if resp.status_code != 200:
            done[key] = {"error": resp.status_code}
            print(key, resp.status_code); time.sleep(1); continue
        items = [t for t in resp.json().get("tracks", {}).get("items", [])
                 if any(a["name"].lower() == key.lower() for a in t["artists"])]
        tracks = [{"name": t["name"], "id": t["id"], "date": t["album"].get("release_date", ""),
                   "artists": [a["name"] for a in t["artists"]], "ms": t.get("duration_ms", 0)} for t in items]
        pick = tracks[0] if tracks else None
        if tracks and lst in YEAR_LISTS:
            recent = [t for t in tracks if t["date"][:4] >= "2024"]
            if recent:
                pick = max(recent, key=lambda t: t["date"])
        done[key] = {"pick": pick, "others": [t for t in tracks if t is not pick][:4]}
        time.sleep(0.2)
json.dump(done, open(out_path, "w"), ensure_ascii=False, indent=1)
print("calls", calls, "acts", len(done), "no match", sum(1 for v in done.values() if not v.get("pick")))
