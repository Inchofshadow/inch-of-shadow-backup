#!/usr/bin/env python3
"""Cover pictures for the rows of lists.json: one /v1/tracks call per 50 songs (official API),
then each 300 px album image is shrunk in memory to 112 px JPEG in covers/. No raw download is kept."""
import io, json, sys, time
from pathlib import Path
import requests
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
from stats.collectors import _spotify_token  # noqa: E402

d = json.load(open(HERE / "lists.json"))
ids = list(dict.fromkeys(p["id"] for rows in d["lists"].values() for p in rows))
out = HERE / "covers"; out.mkdir(exist_ok=True)
need = [i for i in ids if not (out / f"{i}.jpg").exists()]
h = {"Authorization": "Bearer " + _spotify_token()}
calls = got = 0
for k in range(0, len(need), 50):
    r = requests.get("https://api.spotify.com/v1/tracks", headers=h, timeout=15,
                     params={"ids": ",".join(need[k:k + 50]), "market": "DE"})
    calls += 1
    if not r.ok:
        print("tracks", r.status_code); break
    for t in r.json()["tracks"]:
        imgs = sorted((t or {}).get("album", {}).get("images", []), key=lambda i: i.get("width") or 0)
        img = next((i for i in imgs if (i.get("width") or 0) >= 200), imgs[-1] if imgs else None)
        if not img or not img["url"].startswith("https://i.scdn.co/"):
            continue
        b = requests.get(img["url"], timeout=15).content
        im = Image.open(io.BytesIO(b)).convert("RGB"); im.thumbnail((112, 112))
        im.save(out / f"{t['id']}.jpg", "JPEG", quality=80); got += 1
    time.sleep(0.3)
print("api calls", calls, "covers saved", got, "of", len(need))
