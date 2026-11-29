"""Sweep 2 candidate list (Amir option B, 11-22, IG chat). Read-only on all engine files.

Pool = who Amir follows now (newest complete following list, 11-22 09:31) minus:
anyone in a follower list of the last 12 days (ig_sweep.roster), engine-tracked follows,
protected / personal network / keep_following / blocked (ig_sweep.PROTECTED + protections()),
outreach contacts (outreach-batches.json, as in sweep 1 build_list.py), the HTN EP send list
until 12-21 (ig_sweep.htn_hit, the 7 held), and every sweep 1 result (sweep_state.json done).
cross_check.py (copied from sweep 1) then marks booking/DM contacts; build_page.py drops them.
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
TODAY = date(2026, 11, 22)

ros = S.roster(TODAY)
src = SI / "own_lists" / ros["following_from"].split(" ")[0]
following = J(src)["following"]
prot = S.protections()
s1 = J(S.STATE_FILE)
s1_done = set(s1.get("done", {})) | set(s1.get("aborted", {}))
cfg = E._import_config()
tracker = E.load_follow_tracker(cfg)
tracked = {S._h(x["username"]) for x in tracker.get("active_follows", [])}
contacts = E.load_enriched_contacts(cfg)
si_by_h = {E.contact_ig_handle(c): c for c in contacts if E.contact_ig_handle(c)}
ob = J(ROOT / "plans/outreach-batches.json")
ob_text = json.dumps(ob, ensure_ascii=False).lower()
ob_handles = set(re.findall(r"instagram\.com/([a-z0-9._]+)", ob_text))
ob_names = {norm(c.get("name")) for b in ob["batches"] for c in b.get("contacts", []) if len(norm(c.get("name"))) >= 4}
htn = S.htn_names(TODAY.isoformat())
s1_rows = {S._h(r["slug"]): r for r in S.page_rows()}
s1_picks = S.load_picks(S.picks_dir("2026-11-22"))

rows, out = [], {k: 0 for k in ("sweep1_done", "follows_you", "engine_tracked", "protected_personal_keep",
                                "blocked", "outreach", "htn_hold")}
for u in following:
    h = S._h(u["username"])
    if h in s1_done: out["sweep1_done"] += 1; continue
    if h in ros["followers"]: out["follows_you"] += 1; continue
    if h in tracked: out["engine_tracked"] += 1; continue
    if h in S.PROTECTED or h in prot["personal"] or h in prot["keep"]: out["protected_personal_keep"] += 1; continue
    if h in prot["blocked"]: out["blocked"] += 1; continue
    si = si_by_h.get(h) or {}
    if h in ob_handles or norm(u.get("full_name")) in ob_names or norm(si.get("name")) in ob_names or norm(h) in ob_names:
        out["outreach"] += 1; continue
    if S.htn_hit(h, htn): out["htn_hold"] += 1; continue
    r1 = s1_rows.get(h)
    s1_choice = None
    if r1:
        tap = s1_picks.get(str(r1.get("id")))
        s1_choice = f"sweep 1: {'your tap' if tap else 'suggestion'} {tap or r1.get('s') or 'none'}"
    rows.append({"username": h, "full_name": u.get("full_name", ""), "private": bool(u.get("is_private")),
                 "verified": bool(u.get("is_verified")), "user_id": str(u.get("pk") or u.get("id") or ""),
                 "si_name": si.get("name"), "si_category": si.get("category"),
                 "si_score": E.parse_score(si.get("match_score")) if si else None, "sweep1": s1_choice})
rows.sort(key=lambda r: (r["si_name"] is None, r["username"]))
res = {"built": TODAY.isoformat(), "following_from": ros["following_from"], "followers_seen": len(ros["followers"]),
       "following": len(following), "excluded": out, "candidates": rows}
(HERE / "candidates.json").write_text(json.dumps(res, indent=1, ensure_ascii=False) + "\n")
print(json.dumps({k: v for k, v in res.items() if k != "candidates"}), "candidates", len(rows),
      "| new (not on sweep 1 page)", sum(1 for r in rows if not r["sweep1"]))
