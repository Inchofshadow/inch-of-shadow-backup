"""Mutuals by year (Amir 11-30: "i wanna see a list of people i follow and follow me by years i will remove some").
People Amir follows who also follow him (11-30 following list + the 12 follower lists), grouped by the year HE
followed them (All-time export 2026-10-10 following.json; engine tracker for later follows). Read-only on engine
files, no paid calls. Writes mutuals.json + plans/ig-sweep-3-mutuals-page/index.html. No suggestions: only his tap counts.
    .venv/bin/python plans/ig-sweep-3-2026-12/build_mutuals.py
"""
import base64, json, re, sys
from collections import Counter
from datetime import date, datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SI = ROOT / "scene_intelligence"
sys.path.insert(0, str(SI)); sys.path.insert(0, str(ROOT))
import ig_sweep as S  # noqa: E402
import ig_engagement as E  # noqa: E402

J = lambda p: json.loads(Path(p).read_text())
TODAY = date(2026, 12, 12)  # 12-12 refresh (Amir: "refresh the artifact", next sweep); was 11-30
EXP = ROOT / "data/instagram-inch_of_shadow-2026-10-10-HHMbmVAJ/connections/followers_and_following"


def stamps(path, key=None):
    j = J(path); rows = j[key] if key else j
    out = {}
    for r in rows:
        d = (r.get("string_list_data") or [{}])[0]
        h = S._h(r.get("title") or d.get("value") or (d.get("href") or "").rstrip("/").split("/")[-1])
        if h and d.get("timestamp"):
            out[h] = datetime.fromtimestamp(d["timestamp"]).date().isoformat()
    return out


i_followed = stamps(EXP / "following.json", "relationships_following")
they_followed = stamps(EXP / "followers_1.json")
ros = S.roster(TODAY)
following = J(SI / "own_lists" / ros["following_from"].split(" ")[0])["following"]
prot = S.protections()
cfg = E._import_config()
personal, pkeep = E.load_personal_network(cfg)
personal = {S._h(x) for x in personal} | {S._h(x) for x in pkeep}
tracker = {S._h(x["username"]): x for x in E.load_follow_tracker(cfg).get("active_follows", [])}
si_by_h = {E.contact_ig_handle(c): c for c in E.load_enriched_contacts(cfg) if E.contact_ig_handle(c)}
ob_handles = set(re.findall(r"instagram\.com/([a-z0-9._]+)", (ROOT / "plans/outreach-batches.json").read_text().lower()))
htn = S.htn_names(TODAY.isoformat())

rows, left_off = [], Counter()
SWEEP_DONE = {S._h(x) for x in J(HERE / "sweep_state.json").get("done", {})}
for u in following:
    h = S._h(u["username"])
    if h not in ros["followers"]:
        continue
    if h in S.PROTECTED:
        left_off["protected"] += 1; continue
    if h in SWEEP_DONE:  # 12-12: unfollowed by sweep 3 after the following list was fetched
        left_off["unfollowed in sweep 3"] += 1; continue
    when = i_followed.get(h) or str((tracker.get(h) or {}).get("followed_at") or "")[:10] or None
    tags = []
    if h in personal: tags.append("personal network")
    if h in tracker: tags.append("engine follow, followed back")
    if S.htn_hit(h, htn): tags.append("Half the Night send list")
    if h in ob_handles: tags.append("outreach contact")
    si = si_by_h.get(h)
    if si: tags.append("scene contact")
    if u.get("is_verified"): tags.append("verified")
    if u.get("is_private"): tags.append("private")
    meta = [f"you followed {when}" if when else "follow date not in the 10-10 export"]
    if they_followed.get(h): meta.append(f"follows you since {they_followed[h]}")
    pic = HERE / "pics" / f"{h}.jpg"
    img = ("data:image/jpeg;base64," + base64.b64encode(pic.read_bytes()).decode()) if pic.exists() else ""
    rows.append({"img": img, "id": str(u.get("pk") or u.get("id") or ""), "slug": h, "full": u.get("full_name", ""),
                 "g": when[:4] if when else "unknown", "f": 0, "when": when or "9999", "meta": " · ".join(meta),
                 "bio": "", "tags": tags, "n": 0, "s": None})
rows.sort(key=lambda r: (r["g"], r["when"], r["slug"]))
years = sorted({r["g"] for r in rows})
GROUPS = [(y, f"Followed in {y}" if y != "unknown" else "Follow date unknown (after 10 Oct 2026 or renamed)") for y in years]
(HERE / "mutuals.json").write_text(json.dumps({"built": TODAY.isoformat(), "following_from": ros["following_from"],
    "followers_seen": len(ros["followers"]), "left_off": left_off, "by_year": Counter(r["g"] for r in rows),
    "rows": [{k: v for k, v in r.items() if k not in ("img", "bio", "f", "n", "s")} for r in rows]}, indent=1, ensure_ascii=False) + "\n")


def esc_json(o):
    return (json.dumps(o, ensure_ascii=False).replace("<", "\\u003c").replace(">", "\\u003e")
            .replace("&", "\\u0026").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029"))


tpl = (HERE / "mutuals_template.html").read_text()
html = tpl.replace("__ROWS__", esc_json(rows)).replace("__GROUPS__", esc_json(GROUPS)).replace("__TOTAL__", str(len(rows)))
out = ROOT / "plans/ig-sweep-3-mutuals-page/index.html"; out.parent.mkdir(exist_ok=True); out.write_text(html)
print(len(rows), "mutuals |", dict(sorted(Counter(r["g"] for r in rows).items())), "| left off", dict(left_off),
      "| tags", Counter(t for r in rows for t in r["tags"]).most_common())
