"""Download the Tone folders chains from TONE3000 into ~/Music/Tone Library.

Reads the chains from candidates.html (the Tone folders page source) and the
TONE3000_SECRET_KEY from Inchofshadowcode/.env. One folder per chain:
  <Guitar|Bass>/<Band>/<Album> - <Sound>/<NN Slot - Gear>/<model files>
Each slot folder loads in the TONE3000 plugin with "Load Folder".

Usage: .venv/bin/python music-tools/tone-library/download_chains.py [--dry-run]
"""
import json
import re
import sys
import time
from pathlib import Path

import requests

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]  # Inchofshadowcode
TARGET = Path.home() / "Music" / "Tone Library"
API = "https://www.tone3000.com/api/v1"
Q = r"(?:\"[^\"]*\"|'(?:[^'\\]|\\.)*')"


def key():
    for line in (ROOT / ".env").read_text().splitlines():
        if line.startswith("TONE3000_SECRET_KEY="):
            k = line.split("=", 1)[1].strip()
            if k:
                return k
    sys.exit("TONE3000_SECRET_KEY missing in .env")


def unq(x):
    return x[1:-1].replace("\\'", "'")


def safe(name):
    name = re.sub(r'[/:\\*?"<>|]+', "-", name).strip(" .")
    return re.sub(r"\s+", " ", name)[:90]


def slot_list(text, field):
    m = re.search(field + r":\[(" + Q + r"),(" + Q + r")", text)
    return (unq(m.group(1)), unq(m.group(2))) if m else None


def chains():
    s = (HERE / "candidates.html").read_text()
    out = []
    for fm in re.finditer(r"\{f:'([^']+)',r:'(\w+)',ps:\[(.*?)\]\}(?=\s*,\s*\{f:|\s*\];)", s, re.S):
        band, role, body = fm.groups()
        for pm in re.finditer(r"\{id:'([^']+)',alb:(" + Q + r"),snd:(" + Q + r")(.*?)(?=\n \{id:|\Z)", body, re.S):
            pid, alb, snd, rest = pm.group(1), unq(pm.group(2)), unq(pm.group(3)), pm.group(4)
            peds, amps, irs = [], [], []
            for field, bucket in (("ped", peds), ("amp", amps), ("ir", irs)):
                v = slot_list(rest, field)
                if v:
                    bucket.append(v)
            xm = re.search(r"'" + re.escape(pid) + r"':\{([^\n]*)", s)
            if xm:
                xl = xm.group(1)
                v = slot_list(xl, "amp2")
                if v:
                    amps.append(v)
                p2 = re.search(r"ped2:\[(.*?)\]\]", xl)
                if p2:
                    for m in re.finditer(r"\[(" + Q + r"),(" + Q + r")", p2.group(1) + "]"):
                        peds.append((unq(m.group(1)), unq(m.group(2))))
            album = re.sub(r"\s*\(.*?\)", "", alb).split(" · ")[0].strip()
            slots = []
            for i, (n, sl) in enumerate(peds):
                slots.append(("Pedal" + (f" {i+1}" if len(peds) > 1 else ""), n, sl))
            for i, (n, sl) in enumerate(amps):
                slots.append(("Amp" + (f" {i+1}" if len(amps) > 1 else ""), n, sl))
            for n, sl in irs:
                slots.append(("Cab IR", n, sl))
            folder = Path(role.title()) / safe(band) / safe(f"{album} - {snd}")
            out.append((pid, folder, slots))
    return out


def main():
    dry = "--dry-run" in sys.argv
    h = {"Authorization": "Bearer " + key()}
    plan = chains()
    cache = {}  # slug -> list of (filename, bytes)
    written = 0
    for pid, folder, slots in plan:
        for idx, (label, gear, slug) in enumerate(slots, 1):
            sub = TARGET / folder / safe(f"{idx:02d} {label} - {gear}")
            if dry:
                print(sub)
                continue
            if slug not in cache:
                tid = int(slug.rsplit("-", 1)[1])
                r = requests.get(f"{API}/models", params={"tone_id": tid, "page_size": 100}, headers=h, timeout=30)
                r.raise_for_status()
                files, seen = [], set()
                for m in r.json().get("data", []):
                    url = m["model_url"]
                    ext = url.split("?")[0].rsplit(".", 1)[-1].lower()
                    fn = safe(m["name"]) or str(m["id"])
                    if fn.lower() in seen:
                        fn = f"{fn} ({m['id']})"
                    seen.add(fn.lower())
                    time.sleep(0.7)
                    d = requests.get(url, headers=h, timeout=60)
                    d.raise_for_status()
                    if ext == "nam":
                        json.loads(d.content)  # a .nam file is JSON; fail loudly if not
                    elif not d.content[:4] == b"RIFF":
                        raise ValueError(f"{slug}: {fn} is not a WAV file")
                    files.append((f"{fn}.{ext}", d.content))
                cache[slug] = files
                print(f"fetched {slug}: {len(files)} files", flush=True)
            sub.mkdir(parents=True, exist_ok=True)
            for fn, data in cache[slug]:
                (sub / fn).write_bytes(data)
                written += 1
    if not dry:
        print(f"done: {len(plan)} chains, {len(cache)} captures, {written} files -> {TARGET}")


if __name__ == "__main__":
    main()
