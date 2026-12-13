"""One-off SI -> Master Database sheet refresh (Amir 2026-12-07 "yeah i still
wanna do it", after the 66-handle fill). Uses the parked archive/si-sheet/
push_to_sheets.py but NEVER writes enriched_contacts.json, never pulls sheet
edits back, never prunes backups, never writes label_tiers.json.

  check  read-only: full copy of every tab to scene_intelligence/backups/
         (gitignored) + dry sync-back on a COPY of the contacts = human edits
         in the sheet that the push would wipe
  push   clear + rewrite the tabs from SI, then update the push snapshot
"""
import copy, json, sys
from datetime import datetime
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(REPO / "scene_intelligence"), str(REPO / "archive/si-sheet")]
import push_to_sheets as P
from dotenv import load_dotenv
import os

load_dotenv(REPO / ".env")
P.BASE_DIR = REPO
P.ENRICHED_FILE = REPO / "scene_intelligence/enriched_contacts.json"
P.RAW_FILE = REPO / "scene_intelligence/raw_contacts.json"
P.PROMO_LOG = REPO / "scene_intelligence/promotion_log.json"
P.ENGAGE_LOG = REPO / "scene_intelligence/engagement_log.json"
P.SHEET_ID = os.getenv("GOOGLE_SHEETS_ID")
P.CREDS_FILE = REPO / os.getenv("GOOGLE_CREDENTIALS_FILE", "credentials.json")
P.SNAPSHOT_FILE = REPO / "scene_intelligence/sheet_push_snapshot.json"

_real_write = P.atomic_write_json
def _guarded(path, data, **kw):
    if Path(path).resolve() == P.ENRICHED_FILE.resolve():
        print("  [guard] write to enriched_contacts.json blocked"); return
    _real_write(path, data, **kw)
P.atomic_write_json = _guarded
P._generate_label_tiers = lambda rows: None

# 2026-12-08 Amir "Yes, add column": two Instagram columns appended at the END
# of every contact tab, so no existing column (or its link/sync index) moves.
# "IG Handle" holds the profile URL (clickable); the sync-back never reads it.
import ig_engagement as E
IG_HEADERS = ["IG Handle", "IG Followers"]
IG_WIDTHS = [230, 90]


def _ig_cells(row):
    h = E.contact_ig_handle(row)
    if not h or row.get("ig_handle_dead") is True:
        return ["", ""]
    f = row.get("ig_followers")
    return [f"https://www.instagram.com/{h}/", "" if f is None else str(f)]


def _with_ig(cfg):
    headers, widths, fn, links = cfg
    n = len(headers)
    return (headers + IG_HEADERS, widths + IG_WIDTHS,
            lambda r, fn=fn: fn(r) + _ig_cells(r), links + [n])


_default = (P.HEADERS, P.STANDARD_WIDTHS, P.to_sheet_row, [15, 16, 17, 22])
P._TAB_CONFIG = {k: _with_ig(v) for k, v in P._TAB_CONFIG.items()}
for _t in ("Distributors", "Platforms", "All Contacts"):
    P._TAB_CONFIG[_t] = _with_ig(_default)

_real_ws = P._get_or_create_ws
def _ws_wide_enough(ss, title, col_count):
    ws = _real_ws(ss, title, col_count)
    if ws.col_count < col_count:
        P._rate_limit(); ws.add_cols(col_count - ws.col_count)
    return ws
P._get_or_create_ws = _ws_wide_enough


def contacts_in_memory():
    rows, _ = P.load_contacts()
    P.inject_promo_engagement(rows)  # in memory only (write is guarded)
    return rows


def check():
    ss = P.get_client().open_by_key(P.SHEET_ID)
    dump = {}
    for ws in ss.worksheets():
        P._rate_limit(); dump[ws.title] = ws.get_all_values()
    out = REPO / "scene_intelligence/backups" / f"sheet-before-push-{datetime.now():%Y%m%d_%H%M}.json"
    out.write_text(json.dumps(dump, ensure_ascii=False))
    print("sheet copy:", out, {k: len(v) for k, v in dump.items()})
    rows = copy.deepcopy(contacts_in_memory())
    edits, deletes = P.sync_from_sheet(ss, rows, prune_missing=False)
    print(f"human edits in the sheet that a push would wipe: {edits} (delete flags {deletes})")


def push():
    rows = contacts_in_memory()
    ss = P.get_client().open_by_key(P.SHEET_ID)
    tabs = [("Labels", lambda r: r.get("category") == "label"),
            ("DJs", lambda r: r.get("category") in ("dj", "artist", "personal")),
            ("Venues", lambda r: r.get("category") == "venue"),
            ("Media", lambda r: r.get("category") == "media"),
            ("Promoters", lambda r: r.get("category") == "promoter"),
            ("Distributors", lambda r: r.get("category") == "distributor"),
            ("Platforms", lambda r: r.get("category") == "platform"),
            ("All Contacts", lambda r: True)]
    print("A&R Targets", P.write_ar_tab(ss, rows))
    for title, fn in tabs:
        f = [r for r in rows if fn(r)]
        n = P.write_tab(ss, title, f)
        if title == "Labels":
            order = {"big": 0, "mid": 1, "small": 2}
            s = sorted(f, key=lambda r: (order.get(P._label_size(r), 2), -r.get("relevance_score", 0), r.get("name", "").lower()))
            h = P._TAB_CONFIG[title][0]
            P._color_label_rows(ss, P._get_or_create_ws(ss, title, len(h)).id, s, len(h))
        if title == "DJs":
            s = sorted(f, key=lambda r: (-r.get("relevance_score", 0), r.get("name", "").lower()))
            h = P._TAB_CONFIG["DJs"][0]
            P._color_dj_boss_rows(ss, P._get_or_create_ws(ss, title, len(h)).id, s, len(h))
        print(title, n)
    P.write_push_snapshot(rows)
    print("done:", ss.title)


if __name__ == "__main__":
    {"check": check, "push": push}[sys.argv[1]]()
