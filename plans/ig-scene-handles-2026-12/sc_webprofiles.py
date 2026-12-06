"""Read the Instagram link from each SoundCloud profile (web-profiles) for
scene contacts that have no Instagram handle. Read-only on SoundCloud, writes
only plans/ig-scene-handles-2026-12/sc_webprofiles.json (resumable).
Amir "Go A + B" 2026-12-04. Pace: PER_HOUR reads an hour, stop on a 429.
Run: .venv/bin/python plans/ig-scene-handles-2026-12/sc_webprofiles.py [--limit N]
"""
import argparse, base64, json, os, re, sys, time
from datetime import datetime
from pathlib import Path
import requests
from dotenv import load_dotenv

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scene_intelligence"))
import ig_engagement as E  # read-only helpers

OUT = Path(__file__).with_name("sc_webprofiles.json")
load_dotenv(REPO / ".env")
PER_HOUR = 80
QUIET = ((19, 40), (20, 20))  # evening reports read SoundCloud at 19:55


def tier_if(c):
    cat = str(c.get("category", "")).lower(); s = E.parse_score(c.get("match_score"))
    if cat in ("dj", "artist") and s >= 4: return "T1"
    if cat == "label" and s >= 4: return "T2"
    if cat in ("media", "promoter") and s >= 4: return "T2x"
    if cat in ("dj", "artist") and s in (2, 3): return "T3"
    if cat == "label" and s in (2, 3): return "T4"
    return None


def token():
    cred = base64.b64encode(f"{os.getenv('SOUNDCLOUD_CLIENT_ID','')}:{os.getenv('SOUNDCLOUD_CLIENT_SECRET','')}".encode()).decode()
    r = requests.post("https://secure.soundcloud.com/oauth/token", data={"grant_type": "client_credentials"},
                      headers={"Authorization": f"Basic {cred}"}, timeout=15)
    r.raise_for_status()
    return r.json()["access_token"]


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--limit", type=int, default=10_000)
    a = ap.parse_args()
    contacts = json.loads((REPO / "scene_intelligence/enriched_contacts.json").read_text())
    todo = [c for c in contacts if not E.contact_ig_handle(c) and tier_if(c) and c.get("soundcloud_user_id")]
    order = {"T1": 0, "T2": 1, "T2x": 2, "T3": 3, "T4": 4}
    todo.sort(key=lambda c: (order[tier_if(c)], -E.parse_score(c.get("match_score"))))
    done = json.loads(OUT.read_text()) if OUT.exists() else {}
    tok = token(); n = 0
    for c in todo:
        uid = str(c["soundcloud_user_id"])
        if uid in done: continue
        if n >= a.limit: break
        now = datetime.now()
        while QUIET[0] <= (now.hour, now.minute) <= QUIET[1]:
            time.sleep(60); now = datetime.now()
        r = requests.get(f"https://api.soundcloud.com/users/{uid}/web-profiles",
                         headers={"Authorization": f"OAuth {tok}", "Accept": "application/json"}, timeout=15)
        n += 1
        if r.status_code == 429:
            print("429: stopping, nothing lost", flush=True); break
        if r.status_code == 401:
            tok = token(); continue
        rec = {"name": c["name"], "tier": tier_if(c), "sc_url": c.get("soundcloud_url"), "http": r.status_code, "ig": [], "links": []}
        if r.status_code == 200:
            for p in r.json() or []:
                url = str(p.get("url") or "")
                rec["links"].append(url)
                m = re.search(r"instagram\.com/([A-Za-z0-9_.]+)", url, re.I)
                if m and m.group(1).lower() not in ("p", "explore", "reel"):
                    rec["ig"].append(m.group(1).lower().rstrip("."))
        done[uid] = rec
        OUT.write_text(json.dumps(done, indent=1, ensure_ascii=False))
        print(f"[{n}] {rec['tier']} {rec['name']}: {rec['http']} ig={rec['ig']}", flush=True)
        time.sleep(0.5 if a.limit <= 5 else 3600 / PER_HOUR)
    got = [v for v in done.values() if v["ig"]]
    print(f"done {len(done)}/{len(todo)}; with Instagram link: {len(got)}")


if __name__ == "__main__":
    main()
