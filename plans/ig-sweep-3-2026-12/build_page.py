"""Sweep 3 copy: write plans/ig-sweep-3-page/index.html from candidates.json + profiles.json.
profiles.json starts as the sweep 2 profiles of the same accounts (no new HikerAPI calls); pictures are read
from this folder, then sweep 2, then sweep 1. New names (not on the sweep 2 page) sort first and carry n=1.
Names Amir tapped Keep in sweep 2 get NO suggestion (his earlier Keep is shown as a tag, the pick is open).
Booking/DM contacts (cross_check.json) are left off the page (they stay followed).
Groups by IG account type (from HikerAPI profiles), sorted by size inside each group."""
import base64, json, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
# Re-run the contact cross-check first: new profiles add "linked to @contact" matches.
import subprocess, sys
subprocess.run([sys.executable, str(HERE / "cross_check.py")], check=True, stdout=subprocess.DEVNULL)
ROOT = HERE.parents[1]
cands = json.loads((HERE / "candidates.json").read_text())["candidates"]
profs = json.loads((HERE / "profiles.json").read_text()) if (HERE / "profiles.json").exists() else {}

GROUPS = [("contact", "Never shown before: a DM thread exists, no booking file"), ("music", "DJs and artists"), ("label", "Labels and record shops"), ("venue", "Clubs, events, collectives"),
          ("media", "Media and radio"), ("big", "Big accounts (10k+ or verified)"), ("brand", "Brands and other businesses"),
          ("personal", "Personal or no type"), ("gone", "Gone or private"), ("pending", "Not loaded yet")]
CAT = [("music", r"musician|band|artist|dj|producer|singer|composer|music"), ("label", r"record label|music store|record|label"),
       ("venue", r"club|bar|event|party|community|cultural|venue|festival|entertainment|concert|nightlife|arts"),
       ("media", r"media|news|magazine|radio|broadcast|publisher|blog|podcast|journal")]
BIO = [("music", r"\bdj\b|producer|live act|musician|singer|band\b|booking"), ("label", r"records|recordings|\blabel\b|vinyl"),
       ("venue", r"\bclub\b|festival|party|parties|rave|collective|events"), ("media", r"radio|magazine|zine|podcast")]


def group(r, p):
    if not p: return "pending"
    if p.get("status") != "ok" or p.get("private"): return "gone"
    cat = (p.get("category") or "").lower()
    for g, rx in CAT:
        if cat and re.search(rx, cat): return g
    if p.get("verified") or (p.get("followers") or 0) >= 10000: return "big"
    if cat: return "brand"
    t = (p.get("bio") or "") + " " + r["full_name"]
    for g, rx in BIO:
        if re.search(rx, t, re.I): return g
    return "personal"


SONG = re.compile(r"post.?punk|new.?wave|dark.?wave|cold.?wave|goth|synth.?pop|shoegaze|indie|minimal wave|singer|songwriter", re.I)


def suggest(r, p):
    """Amir's middle rule (11-12 "Yes, pre-mark"): keep songs lane/bands + small scene (score 4-5); cut the rest."""
    if not p: return None
    if p.get("status") != "ok" or p.get("private"): return "unfollow"
    cat = p.get("category") or ""
    t = " ".join([p.get("bio") or "", cat, r["full_name"]]); f = p.get("followers") or 0
    if SONG.search(t) or (cat.lower() == "musician/band" and f < 20000): return "keep"
    if p.get("verified") or f >= 10000: return "unfollow"
    musicish = bool(re.search(r"musician|band|artist|\bdj\b|record|label", cat + " " + t, re.I)) or r["si_name"]
    if musicish and (r["si_score"] or 0) >= 4: return "keep"
    return "unfollow"


xc = {}
if (HERE / "cross_check.json").exists():
    xc = {x["username"]: x["why"] for x in json.loads((HERE / "cross_check.json").read_text())}

# Shadow Archive refs (Amir 11-14: "mark ppl that we used from archive"): tag only, suggestion unchanged.
ARCH = {}
for f in sorted((ROOT / "docs/brand/shadow-archive/refs").glob("R-*.md")):
    txt = f.read_text(errors="replace").lower()
    for h in set(re.findall(r"instagram\.com/([a-z0-9._]+)", txt)) | set(re.findall(r"@([a-z0-9._]{3,30})", txt)):
        ARCH.setdefault(h.rstrip("."), f.stem)

rows = []
for r in cands:
    why = xc.get(r["username"])
    # Amir 11-30 "yes put the 19 on the page": contacts held back ONLY for a DM thread or a bio link are shown
    # (group "contact", no suggestion). Anyone named in a booking / outreach / promo file stays off.
    dm_only = bool(why) and all(w.startswith(("DM thread", "linked to")) for w in why)
    if why and not dm_only:
        continue
    p = profs.get(r["username"])
    g = "contact" if dm_only else group(r, p)
    tags = [w for w in xc.get(r["username"], [])]
    if r["si_name"]: tags.append(f"scene contact{' · score ' + str(r['si_score']) if r['si_score'] else ''}")
    if p and p.get("status") == "ok":
        if p.get("category"): tags.append(p["category"])
        if p.get("verified"): tags.append("verified")
        if not p.get("posts"): tags.append("no posts")
    s2 = r.get("sweep2") or {}
    new = not s2.get("seen")
    tags.insert(0, ("never shown before" if dm_only else "new, not on the sweep 2 page") if new else ("sweep 2: " + s2["note"]))
    if r["username"] in ARCH: tags.insert(0, f"Shadow Archive {ARCH[r['username']]}")
    meta = []
    if p and p.get("status") == "ok":
        meta.append(f"{(p.get('followers') or 0):,} followers · {(p.get('posts') or 0):,} posts")
        if p.get("city"): meta.append(p["city"])
    pic = next((d / "pics" / f"{r['username']}.jpg" for d in (HERE, ROOT / "plans/ig-sweep-2-2026-11", ROOT / "plans/ig-sweep-2026-11")
                if (d / "pics" / f"{r['username']}.jpg").exists()), None)
    img = ("data:image/jpeg;base64," + base64.b64encode(pic.read_bytes()).decode()) if pic else ""
    rows.append({"img": img, "id": r["user_id"], "slug": r["username"], "full": r["full_name"], "g": g,
                 "f": (p or {}).get("followers") or 0, "meta": " · ".join(meta),
                 "bio": ((p or {}).get("bio") or "")[:140], "tags": tags, "n": int(new),
                 "s": None if (s2.get("tap") == "keep" or dm_only) else suggest(r, p)})
order = {g: i for i, (g, _) in enumerate(GROUPS)}
rows.sort(key=lambda x: (order[x["g"]], -x["n"], -x["f"], x["slug"]))
labels = {g: l for g, l in GROUPS}


def esc_json(o):
    # Names/bios come from other people's IG profiles: never let them close the script tag.
    return (json.dumps(o, ensure_ascii=False).replace("<", "\\u003c").replace(">", "\\u003e")
            .replace("&", "\\u0026").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029"))


loaded = sum(1 for r in cands if r["username"] in profs and r["username"] not in xc)
tpl = (HERE / "page_template.html").read_text()
html = (tpl.replace("__ROWS__", esc_json(rows)).replace("__GROUPS__", esc_json(GROUPS))
        .replace("__TOTAL__", str(len(rows))).replace("__NEW__", str(sum(r["n"] for r in rows))).replace("__LOADED__", str(loaded)))
out = ROOT / "plans/ig-sweep-3-page/index.html"; out.parent.mkdir(exist_ok=True); out.write_text(html)
from collections import Counter
print(len(rows), "new", sum(r["n"] for r in rows), "suggest", Counter(r["s"] for r in rows), "loaded", loaded, Counter(r["g"] for r in rows))
