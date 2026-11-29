"""IG queue-builder seed pool (fix C, Amir "Yes, all five" 2026-11-28).

Why: from 11-21 the dispatcher crawled the same 8 seeds every day. A crawl
reads each seed's first 200 followers, which barely change day to day, so the
queue grew 1,602 -> 1,606 and the unchecked backlog fell 210 -> 15.

What (zero API calls, local data only):
  - The active seed list lives in ig_seed_pool.json (`active`), with retired
    seeds and their reason in `retired`. The builder's DEFAULT_SEEDS stay the
    fallback when the file is missing.
  - Fresh seeds come from Scene Intelligence: music contacts (DJ / label /
    artist / radio / curator / promoter) with match score 4-5 and 1k-10k IG
    followers, public, alive, not verified, not blocked/personal/own. Ranked:
    accounts that follow Inch of Shadow back first (the follow-back peers),
    then score 5 before 4, then smaller accounts first.
  - After every builder run the dispatcher calls `after_builder_run`: a seed
    whose crawl added fewer than EXHAUSTED_BELOW new names is retired, and the
    active list is topped up from the SI picks so a run never lacks seeds.

  python3 scene_intelligence/ig_seed_pool.py            # show what would change
  python3 scene_intelligence/ig_seed_pool.py --apply    # write ig_seed_pool.json
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import tempfile
from datetime import date
from pathlib import Path

SI_DIR = Path(__file__).resolve().parent
POOL_FILE = SI_DIR / "ig_seed_pool.json"
CONTACTS_FILE = SI_DIR / "enriched_contacts.json"
BLOCKED_FILE = SI_DIR / "ig_blocked_accounts.json"
PERSONAL_FILE = SI_DIR / "ig_personal_network.json"

MUSIC_CATEGORIES = ("dj", "label", "artist", "radio", "curator", "promoter", "selector")
SCORE_OK = (4, 5)
MIN_FOLLOWERS, MAX_FOLLOWERS = 1000, 10000
EXHAUSTED_BELOW = 3       # new names from one crawl below this = retired
NO_DATA_STRIKES = 3       # crawls returning 0 followers before a seed is retired
TARGET_ACTIVE = 24        # active seeds kept on hand (3 builder runs of 8)
OWN_ACCOUNTS = {"inch_of_shadow", "mm.discos"}   # his own profile + label

# The 8 seeds crawled every day 11-21..11-28 for 0-3 new names a run
# (dispatch-log.md). Retired by the 11-28 refresh.
EXHAUSTED_2026_11_28 = ("dka_records", "cocktaildamore", "schwefelgelb",
                        "ladystarlightnyc", "urbau.music", "galaxianmusic",
                        "discopastors", "__dopplereffekt__")


def _h(x) -> str:
    return str(x or "").strip().lstrip("@").lower()


def _score(c: dict) -> int | None:
    try:
        return int(str(c.get("match_score")).strip())
    except (TypeError, ValueError):
        return None


def _is_music(c: dict) -> bool:
    cat = str(c.get("category") or "").lower()
    return any(m in cat for m in MUSIC_CATEGORIES)


def _load(path: Path, default):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return default


def _handles(raw) -> set:
    items = raw.get("accounts", []) if isinstance(raw, dict) else (raw or [])
    return {_h(e if isinstance(e, str) else (e or {}).get("username")) for e in items} - {""}


def _blocked_locations() -> list:
    try:
        sys.path.insert(0, str(SI_DIR))
        import ig_engagement_config as cfg  # type: ignore
        return [str(x).lower() for x in getattr(cfg, "BLOCKED_LOCATIONS", [])]
    except Exception:
        return ["tel aviv", "jerusalem", "haifa", "israel"]


def _blocked_place(c: dict) -> bool:
    """Blocked-country signals in location, SoundCloud country/city or bio
    (same list as the reach filter; a seed's followers share its place)."""
    place = " ".join(str(c.get(k) or "") for k in
                     ("location", "soundcloud_country", "soundcloud_city", "discogs_country"))
    if any(0x0590 <= ord(ch) <= 0x05FF for ch in place + str(c.get("ig_bio") or "")):
        return True
    low = f" {place.lower()} "  # places only: " il " would hit Italian bios
    return any(loc in low for loc in _blocked_locations())


def fresh_seed_candidates(contacts: list, exclude: set) -> list[str]:
    """SI contacts matching the fresh-seed profile, best first."""
    rows = []
    for c in contacts:
        h = _h(c.get("ig_username"))
        if not h or h in exclude or h in OWN_ACCOUNTS:
            continue
        if _score(c) not in SCORE_OK or not _is_music(c):
            continue
        f = c.get("ig_followers")
        if not isinstance(f, (int, float)) or not (MIN_FOLLOWERS <= f <= MAX_FOLLOWERS):
            continue
        if c.get("ig_handle_dead") or c.get("ig_is_private") or c.get("ig_is_verified"):
            continue
        if _blocked_place(c):
            continue
        rows.append((not bool(c.get("ig_follows_me")), -(_score(c) or 0), int(f), h))
    rows.sort()
    out: list[str] = []
    for *_k, h in rows:
        if h not in out:
            out.append(h)
    return out


def load_pool() -> dict | None:
    blob = _load(POOL_FILE, None)
    return blob if isinstance(blob, dict) and isinstance(blob.get("active"), list) else None


def active_seeds(default: list) -> list:
    """The builder's seed list: the pool's active seeds; `default` only when
    there is no pool file. An EMPTY pool stays empty (the default list holds
    the retired seeds; crawling them again was the 11-21..11-28 problem)."""
    pool = load_pool()
    return list(pool["active"]) if pool is not None else list(default)


def retired_seeds() -> set:
    pool = load_pool()
    return set((pool or {}).get("retired", {}))


def _save(pool: dict) -> None:
    fd, tmp = tempfile.mkstemp(dir=str(POOL_FILE.parent), prefix=".seedpool_tmp")
    with os.fdopen(fd, "w", encoding="utf-8") as fh:
        json.dump(pool, fh, indent=2, ensure_ascii=False)
    os.replace(tmp, POOL_FILE)


def top_up(pool: dict, contacts: list, blocked: set, personal: set,
           target: int = TARGET_ACTIVE, today: str | None = None) -> list[str]:
    """Add SI picks until `active` holds `target` seeds. -> the added handles."""
    today = today or date.today().isoformat()
    exclude = set(pool["active"]) | set(pool.get("retired", {})) | blocked | personal
    added = []
    for h in fresh_seed_candidates(contacts, exclude):
        if len(pool["active"]) >= target:
            break
        pool["active"].append(h)
        pool.setdefault("added", {})[h] = today
        added.append(h)
    return added


def retire(pool: dict, handle: str, reason: str, today: str | None = None) -> bool:
    h = _h(handle)
    if h not in pool["active"]:
        return False
    pool["active"].remove(h)
    pool.setdefault("retired", {})[h] = {"date": today or date.today().isoformat(), "reason": reason}
    return True


def refresh(default: list, contacts: list, blocked: set, personal: set,
            today: str | None = None) -> tuple[dict, list, list]:
    """The 11-28 refresh: start from the current list, retire the 8 exhausted
    seeds, top up with SI picks. -> (pool, retired, added)."""
    today = today or date.today().isoformat()
    pool = load_pool() or {"active": [_h(s) for s in default], "retired": {}, "added": {}}
    gone = [h for h in EXHAUSTED_2026_11_28
            if retire(pool, h, "exhausted: crawled daily 11-21..11-28, 0-3 new names a run", today)]
    # Every SI pick that fits is added, on top of the old seeds left.
    added = top_up(pool, contacts, blocked, personal, target=10**6, today=today)
    pool["_meta"] = {"updated": today,
                     "rule": "fix C 2026-11-28: active = builder seeds; a crawl adding "
                             f"< {EXHAUSTED_BELOW} new names retires the seed; top-up from SI "
                             "(music, score 4-5, 1k-10k followers, follow-back peers first)"}
    return pool, gone, added


def after_builder_run(new_by_seed: dict, crawled: list, today: str | None = None,
                      dry_run: bool = False, fetched_by_seed: dict | None = None) -> dict:
    """Retire seeds whose crawl added < EXHAUSTED_BELOW names, then top up.
    A seed that returned NO followers (provider error, outage) is not
    exhausted: it gets a strike and is retired only after NO_DATA_STRIKES.
    No pool file = nothing to do (the builder is on DEFAULT_SEEDS)."""
    pool = load_pool()
    if pool is None:
        return {"retired": [], "added": []}
    today = today or date.today().isoformat()
    gone = []
    strikes = pool.setdefault("no_data", {})
    changed = False
    for sd in crawled:
        h = _h(sd)
        if h not in pool["active"]:
            continue
        if fetched_by_seed is not None and int(fetched_by_seed.get(h, 0)) == 0:
            strikes[h] = int(strikes.get(h, 0)) + 1
            changed = True
            if strikes[h] >= NO_DATA_STRIKES and retire(
                    pool, h, f"no followers returned on {strikes[h]} runs (last {today})", today):
                gone.append(sd)
            continue
        if strikes.pop(h, None) is not None:
            changed = True
        n = int(new_by_seed.get(h, 0))
        if n < EXHAUSTED_BELOW and retire(pool, sd, f"exhausted: {n} new names on {today}", today):
            gone.append(sd)
    contacts = _load(CONTACTS_FILE, [])
    contacts = contacts if isinstance(contacts, list) else contacts.get("contacts", [])
    added = top_up(pool, contacts, _handles(_load(BLOCKED_FILE, [])),
                   _handles(_load(PERSONAL_FILE, {})), today=today)
    if not dry_run and (gone or added or changed):
        _save(pool)
    return {"retired": gone, "added": added}


def main() -> int:
    ap = argparse.ArgumentParser(description="Refresh the IG builder seed pool (zero API)")
    ap.add_argument("--apply", action="store_true", help="write ig_seed_pool.json (default: show only)")
    a = ap.parse_args()
    sys.path.insert(0, str(SI_DIR))
    from ig_queue_builder import DEFAULT_SEEDS
    contacts = _load(CONTACTS_FILE, [])
    contacts = contacts if isinstance(contacts, list) else contacts.get("contacts", [])
    pool, gone, added = refresh(list(DEFAULT_SEEDS), contacts,
                                _handles(_load(BLOCKED_FILE, [])), _handles(_load(PERSONAL_FILE, {})))
    print(f"[SEEDS] retired {len(gone)}: {', '.join(gone) or '-'}")
    print(f"[SEEDS] added {len(added)}: {', '.join(added) or '-'}")
    print(f"[SEEDS] active {len(pool['active'])}")
    if a.apply:
        _save(pool)
        print(f"[SEEDS] saved {POOL_FILE.name}")
    else:
        print("[SEEDS] dry run, nothing written")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
