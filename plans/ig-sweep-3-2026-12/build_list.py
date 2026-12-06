"""Sweep 3 candidate list (Amir 11-30 "A and B / both"; B = sweep 3). Read-only on all engine files.

Pool = who Amir follows now (newest complete following list) minus, in this order:
anyone in a follower list of the last 12 days (ig_sweep.roster; HikerAPI lists, approved by Amir
11-30 "Hiker and i will do another export if needed"), engine-tracked follows, personal network,
protected / keep_following, blocked, outreach contacts (outreach-batches.json), the HTN EP send
list until 12-21 (ig_sweep.htn_hit), and every sweep 1 + sweep 2 result (done / aborted).
Each candidate carries `sweep2`: what happened to it on the sweep 2 picks page (None = new).
cross_check.py then marks booking/DM contacts; build_page.py drops them (as in sweep 2).
    .venv/bin/python plans/ig-sweep-3-2026-12/build_list.py
"""
import json, re, sys
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SI = ROOT / "scene_intelligence"
sys.path.insert(0, str(SI)); sys.path.insert(0, str(ROOT))
import ig_sweep as S  # noqa: E402
import ig_engagement as E  # noqa: E402

norm = lambda s: re.sub(r"[^a-z0-9]", "", (s or "").lower())
J = lambda p: json.loads(Path(p).read_text())
TODAY = date(2026, 11, 30)
S1 = ROOT / "plans/ig-sweep-2026-11"
S2 = ROOT / "plans/ig-sweep-2-2026-11"

ros = S.roster(TODAY)
src = SI / "own_lists" / ros["following_from"].split(" ")[0]
following = J(src)["following"]
prot = S.protections()
cfg = E._import_config()
personal, pkeep = E.load_personal_network(cfg)
personal, pkeep = {S._h(x) for x in personal}, {S._h(x) for x in pkeep}
done = {}
for n, d in ((1, S1), (2, S2)):
    st = J(d / "sweep_state.json")
    for k in ("done", "aborted"):
        for h in st.get(k, {}):
            done[S._h(h)] = n
tracker = E.load_follow_tracker(cfg)
tracked = {S._h(x["username"]) for x in tracker.get("active_follows", [])}
contacts = E.load_enriched_contacts(cfg)
si_by_h = {E.contact_ig_handle(c): c for c in contacts if E.contact_ig_handle(c)}
ob = J(ROOT / "plans/outreach-batches.json")
ob_text = json.dumps(ob, ensure_ascii=False).lower()
ob_handles = set(re.findall(r"instagram\.com/([a-z0-9._]+)", ob_text))
ob_names = {norm(c.get("name")) for b in ob["batches"] for c in b.get("contacts", []) if len(norm(c.get("name"))) >= 4}
htn = S.htn_names(TODAY.isoformat())

# Sweep 2: what Amir saw. Page rows = shown to him; cross_check contacts and held names were not.
s2_rows = {S._h(r["slug"]): r for r in S.page_rows(ROOT / "plans/ig-sweep-2-page/index.html")}
s2_picks = S.load_picks(S.picks_dir("2026-11-28", S2 / "picks_live"))
s2_cands = {r["username"] for r in J(S2 / "candidates.json")["candidates"]}


def sweep2_mark(h):
    r = s2_rows.get(h)
    if not r:
        return {"seen": False, "note": "in sweep 2 list, not shown (contact)"} if h in s2_cands else None
    tap = s2_picks.get(str(r.get("id")))
    return {"seen": True, "tap": tap, "suggestion": r.get("s"),
            "note": "you tapped Keep" if tap == "keep" else f"no tap, suggestion {r.get('s') or 'none'}"}


rows, held_htn = [], []
out = {k: 0 for k in ("follows_you", "engine_tracked", "personal_network", "protected_keep", "blocked",
                      "outreach", "htn_hold", "sweep_done_but_followed")}
not_following_back = 0
for u in following:
    h = S._h(u["username"])
    if h in ros["followers"]: out["follows_you"] += 1; continue
    not_following_back += 1
    if h in tracked: out["engine_tracked"] += 1; continue
    if h in personal or h in pkeep or h in prot["personal"]: out["personal_network"] += 1; continue
    if h in S.PROTECTED or h in prot["keep"]: out["protected_keep"] += 1; continue
    if h in prot["blocked"]: out["blocked"] += 1; continue
    si = si_by_h.get(h) or {}
    if h in ob_handles or norm(u.get("full_name")) in ob_names or norm(si.get("name")) in ob_names or norm(h) in ob_names:
        out["outreach"] += 1; continue
    if S.htn_hit(h, htn): out["htn_hold"] += 1; held_htn.append(h); continue
    if h in done: out["sweep_done_but_followed"] += 1; continue
    rows.append({"username": h, "full_name": u.get("full_name", ""), "private": bool(u.get("is_private")),
                 "verified": bool(u.get("is_verified")), "user_id": str(u.get("pk") or u.get("id") or ""),
                 "si_name": si.get("name"), "si_category": si.get("category"),
                 "si_score": E.parse_score(si.get("match_score")) if si else None, "sweep2": sweep2_mark(h)})
rows.sort(key=lambda r: (bool(r["sweep2"]), r["si_name"] is None, r["username"]))
prof = J(src).get("profile") or {}
res = {"built": TODAY.isoformat(), "following_from": ros["following_from"], "follower_lists": len(ros["lists"]),
       "followers_seen": len(ros["followers"]), "profile_followers": prof.get("follower_count"),
       "profile_following": prof.get("following_count"), "following": len(following),
       "not_following_back": not_following_back, "excluded": out, "htn_hold_names": sorted(held_htn),
       "sweep_done_total": len(done), "candidates": rows}
(HERE / "candidates.json").write_text(json.dumps(res, indent=1, ensure_ascii=False) + "\n")
seen = sum(1 for r in rows if r["sweep2"] and r["sweep2"]["seen"])
hidden = sum(1 for r in rows if r["sweep2"] and not r["sweep2"]["seen"])
print(json.dumps({k: v for k, v in res.items() if k not in ("candidates", "htn_hold_names")}))
print("candidates", len(rows), "| new", len(rows) - seen - hidden, "| seen on sweep 2 page", seen,
      "| in sweep 2 list but not shown", hidden, "| SI contacts", sum(1 for r in rows if r["si_name"]))
