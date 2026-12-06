"""Verify found Instagram handles with one HikerAPI profile read each, then
fill them into scene_intelligence/enriched_contacts.json.
Amir "Go A + B" 2026-12-04 (about 120 calls from leftover budget).

  verify   one provider call per new handle -> verify.json (resumable, ledger claim + settle)
  apply    --dry-run prints counts; without it: backup, then atomic write

Sources: A = handles already in our files (named per row), B = the Instagram
link on the contact's own SoundCloud profile (sc_webprofiles.json).
A handle is written only when the Instagram profile exists AND its username or
full name matches the contact name; the rest goes to "review" (not written).
"""
import argparse, difflib, json, os, re, sys, tempfile
from datetime import date, datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
SI = REPO / "scene_intelligence"
sys.path.insert(0, str(SI))
import ig_engagement as E
import ig_engagement_config as cfg

CONTACTS = SI / "enriched_contacts.json"
SC = HERE / "sc_webprofiles.json"
VERIFY = HERE / "verify.json"
SCRIPT = "si_fill_ig_handles"

SOURCE_A = [  # contact name, handle, file that holds it
    ("aufnahme + wiedergabe", "aufnahmeundwiedergabe", "booking_targets.json:instagram"),
    ("D3LMAT", "delmat_sound", "own_lists/own-lists-2026-11-10.json"),
    ("Mundo D", "mundo_d.music", "own_lists/own-lists-2026-11-10.json"),
    ("Mannequin Records", "mannequinrecords", "ig_export_2026-10-10:following"),
    ("ballacid", "ballacid", "ig_export_2026-10-10:following"),
]
norm = lambda s: re.sub(r"[^a-z0-9]", "", str(s or "").lower())


def candidates(contacts):
    """-> list of (contact, handle, source). One handle per contact, never a
    handle another contact already holds, never blocked/personal."""
    taken = {E.contact_ig_handle(c) for c in contacts if E.contact_ig_handle(c)}
    blocked = E.load_blocked_accounts(cfg); personal, _ = E.load_personal_network(cfg)
    by_name = {}
    for c in contacts:
        if not E.contact_ig_handle(c) and not c.get("ig_username_cleared"):
            by_name.setdefault(c["name"], c)
    out, seen, skipped = [], set(), []
    rows = [(n, h, s) for n, h, s in SOURCE_A]
    if SC.exists():
        for rec in json.loads(SC.read_text()).values():
            if len(rec["ig"]) == 1:
                rows.append((rec["name"], rec["ig"][0], "soundcloud_web_profile"))
            elif len(rec["ig"]) > 1:
                skipped.append((rec["name"], rec["ig"], "two_instagram_links"))
    for name, h, src in rows:
        h = E.normalise_handle(h); c = by_name.get(name)
        if not c: skipped.append((name, h, "contact_not_found_or_has_handle")); continue
        if h in taken or h in seen: skipped.append((name, h, "handle_already_on_another_contact")); continue
        if h in blocked or h in personal: skipped.append((name, h, "blocked_or_personal")); continue
        if id(c) in {id(x[0]) for x in out}: continue
        seen.add(h); out.append((c, h, src))
    return out, skipped


# Name check below 0.85 that a human read of the verified profile settles
# (evidence = the profile text itself, stored in verify.json):
MANUAL_ACCEPT = {
    "francescofarfaofficial": "contact name is a misspelling of Francesco Farfa; link on his own SoundCloud",
    "yan_wagner_slash_the_populists": "IG full name 'Yan Wagner (aka The Populists)'",
    "tobinu": "IG bio lists 'MR TC'",
}


def name_ok(contact_name, prof):
    if E.normalise_handle(prof.get("username")) in MANUAL_ACCEPT:
        return True
    a = norm(contact_name)
    for b in (norm(prof.get("username")), norm(prof.get("full_name"))):
        if not a or not b: continue
        if a in b or b in a or difflib.SequenceMatcher(None, a, b).ratio() >= 0.85:
            return True
    return False


def cmd_verify(args):
    import ig_daily_ledger as ledger
    from ig_data_provider import Provider, ProviderError
    contacts = json.loads(CONTACTS.read_text())
    cands, _ = candidates(contacts)
    done = json.loads(VERIFY.read_text()) if VERIFY.exists() else {}
    todo = [(c, h, s) for c, h, s in cands if h not in done][: args.max]
    print(f"candidates {len(cands)}, already verified {len(done)}, this run {len(todo)}")
    if not todo or args.dry_run: return 0
    day = date.today().isoformat()
    ledger.check_and_claim(SCRIPT, kind="provider", est_calls=len(todo), endpoint="provider_profile")
    prov = Provider(sleep=0.3); errs = 0
    try:
        for c, h, s in todo:
            try:
                p = prov.profile(h)
            except ProviderError as exc:
                print("  provider error", h, exc); errs += 1
                if errs >= 5: print("5 errors: stop"); break
                continue
            done[h] = {"name": c["name"], "source": s, "found": bool(p), "profile": p,
                       "checked_at": datetime.now(timezone.utc).isoformat()}
            VERIFY.write_text(json.dumps(done, indent=1, ensure_ascii=False))
            print(f"  @{h}: {'%s followers' % p['follower_count'] if p else 'not found'}")
    finally:
        freed = ledger.settle_provider_claim(SCRIPT, day, prov.calls)
        print(f"provider calls made: {prov.calls} (claim settled, {freed} given back)")
    return 0


def cmd_apply(args):
    blob = json.loads(CONTACTS.read_text())
    cands, skipped = candidates(blob)
    ver = json.loads(VERIFY.read_text()) if VERIFY.exists() else {}
    write, review, missing, unverified = [], [], [], []
    for c, h, s in cands:
        v = ver.get(h)
        if not v: unverified.append((c["name"], h)); continue
        if not v["found"]: missing.append((c["name"], h)); continue
        (write if name_ok(c["name"], v["profile"]) else review).append((c, h, s, v))
    print(f"to write {len(write)} | review (name mismatch, NOT written) {len(review)} | "
          f"not found on Instagram {len(missing)} | not verified yet {len(unverified)} | skipped {len(skipped)}")
    for c, h, s, v in review: print(f"  review: {c['name']} -> @{h} ({v['profile'].get('full_name')!r}) [{s}]")
    for n, h in missing: print(f"  not found: {n} -> @{h}")
    for row in skipped: print("  skipped:", row)
    if args.dry_run:
        for c, h, s, v in write: print(f"  would write: {c['name']} -> @{h} {v['profile']['follower_count']} [{s}]")
        print("[DRY-RUN] nothing written."); return 0
    bdir = SI / "backups" / f"pre-handle-fill-{date.today().isoformat()}"
    bdir.mkdir(parents=True, exist_ok=True)
    (bdir / "enriched_contacts.json").write_text(CONTACTS.read_text(encoding="utf-8"), encoding="utf-8")
    for c, h, s, v in write:
        p = v["profile"]
        c["ig_username"] = h
        c["ig_source"] = s
        c["ig_handle_source"] = f"{s} (handle fill {date.today().isoformat()})"
        c["ig_full_name"] = p.get("full_name"); c["ig_followers"] = p.get("follower_count")
        c["ig_following"] = p.get("following_count"); c["ig_posts"] = p.get("media_count")
        c["ig_bio"] = p.get("biography"); c["ig_is_private"] = p.get("is_private")
        c["ig_is_verified"] = p.get("is_verified"); c["ig_external_url"] = p.get("external_url")
        c["ig_category"] = p.get("category_name") or None
        c["ig_enriched_at"] = v["checked_at"]
    fd, tmp = tempfile.mkstemp(dir=str(SI), prefix=".ec_tmp")
    with os.fdopen(fd, "w", encoding="utf-8") as fh:
        json.dump(blob, fh, indent=2, ensure_ascii=False); fh.write("\n")
    os.replace(tmp, CONTACTS)
    (HERE / "written.json").write_text(json.dumps(
        [{"name": c["name"], "handle": h, "source": s, "followers": v["profile"]["follower_count"]} for c, h, s, v in write],
        indent=1, ensure_ascii=False))
    print(f"[OK] wrote {len(write)} handles. Backup: {bdir}")
    return 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["verify", "apply"])
    ap.add_argument("--dry-run", action="store_true"); ap.add_argument("--max", type=int, default=150)
    a = ap.parse_args()
    raise SystemExit(cmd_verify(a) if a.cmd == "verify" else cmd_apply(a))
