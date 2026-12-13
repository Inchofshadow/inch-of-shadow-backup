"""Build the master tickets page (System 113, Amir 2026-12-08).

The page is a private claude.ai artifact that shows every open ticket of both boards
(plans/tickets.json and plans/control-panel/tickets.json), its detail and who takes
care of it. The boards stay the only source of truth: this script only reads them,
and the page is a view that nobody edits.

    python3 tools/tickets_page.py              # build plans/tickets-page/index.html
    python3 tools/tickets_page.py --check      # exit 1 when the built or published page is behind the boards
    python3 tools/tickets_page.py --published  # record that the built file was just published
    python3 tools/tickets_page.py --status-forms  # write one status form per area for the area chats to fill in

Update rule (plans/handovers/system/tickets-page.md): after every board write, run the
build, publish plans/tickets-page/index.html to the artifact below with the artifact
server's publish_files tool (slug + the live base_version), then run --published.

Left out on purpose: email addresses, phone numbers and anything shaped like a key or
token are cut from every text field; only the newest notes of a ticket are carried.
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import json
import re
import sys
from datetime import datetime
from pathlib import Path
from typing import Optional

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from release_manager import tickets as rm_tickets  # noqa: E402

BOARD = ROOT / "plans" / "tickets.json"
CP_BOARD = ROOT / "plans" / "control-panel" / "tickets.json"
HANDOVERS = ROOT / "plans" / "handovers"
PAGE_DIR = ROOT / "plans" / "tickets-page"
TEMPLATE = PAGE_DIR / "template.html"
OUT = PAGE_DIR / "index.html"
PUBLISHED = PAGE_DIR / "published.json"
STATUS_DIR = PAGE_DIR / "status"          # one form per area, filled in by that area's parent chat (Amir 2026-12-08)

ARTIFACT_SLUG = "c4dfa530-ec7d-45bc-90f2-bc5b67244280"
ARTIFACT_URL = "https://claude.ai/artifact/RK2WVDtEGhpkzroK5hkrVD"

NOTES_KEPT = 3
BUCKET_ORDER = ("now", "next", "routine", "parked")
# plans/AREAS.md, "Chats and handovers": one parent chat per area. Release's parent is the EP chat.
PARENT_CHAT = {"Release": "Half the Night EP"}
FONTS = (
    ("Marcellus", "400", "truetype", ROOT / "release_manager" / "static" / "fonts" / "Marcellus-Regular.ttf"),
    ("Inter", "400 700", "woff2", ROOT / "release_manager" / "static" / "fonts" / "Inter-Latin.woff2"),
)

CUT = "[left out]"
_EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
_PHONE = re.compile(r"(?<![\w-])\+?\d[\d ()/.-]{8,}\d(?![\w-])")
_ISO_DAYS = re.compile(r"^[\d\s./:-]*\d{4}-\d{2}-\d{2}[\d\s./:-]*$")
_KEY_PREFIX = re.compile(r"\b(?:sk|pk|rk)-[A-Za-z0-9_-]{16,}|\b(?:ghp|gho|ghs|github_pat|xox[abprs])[_-][A-Za-z0-9_-]{16,}|\bAKIA[A-Z0-9]{12,}|\bBearer\s+\S{16,}")
_LONG = re.compile(r"\b[A-Za-z0-9+/=]{32,}\b")


def scrub(text: str) -> str:
    """Cut email addresses, phone numbers and key-shaped strings out of a text."""
    if not isinstance(text, str) or not text:
        return text or ""
    text = _EMAIL.sub(CUT, text)
    text = _KEY_PREFIX.sub(CUT, text)

    def _long(m):
        s = m.group(0)
        mixed = any(c.isdigit() for c in s) and any(c.isalpha() for c in s)
        return CUT if mixed else s

    text = _LONG.sub(_long, text)

    def _phone(m):
        s = m.group(0)
        if _ISO_DAYS.match(s):            # dates and date ranges are not phone numbers
            return s
        phone_start = s.startswith("+") or s.startswith("0")      # a bare long number (a UPC, a count) is not a phone
        return CUT if phone_start and sum(c.isdigit() for c in s) >= 9 else s

    return _PHONE.sub(_phone, text)


def handover_mentions(open_cards: list, folder: Path = HANDOVERS) -> dict:
    """{card id: [{"file", "title"}]}: handover files of the ticket's OWN area that name it.

    open_cards: the slim page tickets (keys id, area, no).
    A file names a ticket by its area label and number ("Socials 40") or by its id ("G-105").
    Only the area's own folder counts, so a passing mention in another area is not ownership.
    """
    out: dict = {}
    by_area: dict = {}
    for c in open_cards:
        by_area.setdefault(str(c.get("area", "")).lower(), []).append(c)
    for area, cards in by_area.items():
        area_dir = folder / area
        if not area or not area_dir.is_dir():
            continue
        for f in sorted(area_dir.glob("*.md")):
            try:
                text = f.read_text(encoding="utf-8")
            except OSError:
                continue
            first = text.lstrip().splitlines()[0] if text.strip() else f.name
            title = scrub(first.lstrip("# ").strip())[:90] or f.name
            for c in cards:
                label = re.compile(r"\b%s\s+%s\b(?!\s*[-./]\d)" % (re.escape(str(c["area"])), re.escape(str(c["no"]))))
                tid = re.compile(r"(?<![\w-])%s(?![\w-])" % re.escape(str(c["id"])))
                if label.search(text) or tid.search(text):
                    out.setdefault(c["id"], []).append({"file": "%s/%s" % (area, f.name), "title": title})
    return out


FORM_HOW = (
    "Filled in by this area's parent chat for the master tickets page (System 113). For every ticket set "
    "still_right to true or false (are the board's status, who, bucket and next step still right today), "
    "chat to 'parent' or to the title of the side chat that holds the ticket, and change to one short line "
    "on what is different now (empty when nothing is). Set answered_by and answered_at. Change nothing else: "
    "this is a report. Only the System chat writes the boards."
)


def write_status_forms(payload: dict, folder: Path = STATUS_DIR, today: str = "") -> list:
    """Write one empty status form per area. A form that exists is never overwritten. Returns the new paths."""
    folder.mkdir(parents=True, exist_ok=True)
    written = []
    for a in payload["areas"]:
        path = folder / ("%s.json" % a["key"].lower())
        if path.exists():
            continue
        rows = [{"ticket": "%s %s" % (t["area"], t["no"]), "label": t["label"], "board_status": t["status"],
                 "board_who": t["who"], "board_bucket": t["bucket"], "board_next_step": t["next"],
                 "still_right": None, "chat": "", "change": ""}
                for t in payload["tickets"] if t["area"] == a["key"]]
        form = {"area": a["key"], "asked": today, "answered_by": "", "answered_at": "", "how": FORM_HOW, "tickets": rows}
        path.write_text(json.dumps(form, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        written.append(path)
    return written


def read_status(folder: Path = STATUS_DIR) -> dict:
    """{"Socials 40": {"still_right", "chat", "change", "at"}} for every answered row of every form."""
    out: dict = {}
    if not folder.is_dir():
        return out
    for path in sorted(folder.glob("*.json")):
        try:
            form = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        at = str(form.get("answered_at", "") or "")[:10]
        for row in form.get("tickets") or []:
            if not isinstance(row, dict) or not isinstance(row.get("still_right"), bool):
                continue                                    # not answered yet
            out[str(row.get("ticket", ""))] = {
                "still_right": row["still_right"],
                "chat": scrub(str(row.get("chat", "") or "").strip())[:90],
                "change": scrub(str(row.get("change", "") or "").strip())[:400],
                "at": at,
            }
    return out


def _slim(c: dict, areas: dict, board: str) -> dict:
    notes = [scrub(n) for n in (c.get("notes") or []) if isinstance(n, str)]
    area = c.get("area", "") or ""
    return {
        "id": c["id"],
        "board": board,
        "area": area,
        "no": c.get("area_no", ""),
        "shown": rm_tickets.area_label(c, areas),
        "label": scrub(c.get("label", "")),
        "title": scrub(c.get("title", "")),
        "why": scrub(c.get("why", "")),
        "helps": scrub(c.get("helps", "")),
        "status": c.get("status", ""),
        "bucket": c.get("bucket", "") or "",
        "who": c.get("who", "") or "",
        "next": scrub(c.get("next_step", "")),
        "done": scrub(c.get("done_means", "")),
        "due": c.get("due", "") or "",
        "chrome": bool(c.get("chrome", False)),
        "waits": scrub(c.get("blocked_on", "")),
        "updated": c.get("updated", "") or "",
        "notes": list(reversed(notes[-NOTES_KEPT:])),        # newest first
        "older_notes": max(0, len(notes) - NOTES_KEPT),
    }


def _sort_key(t: dict):
    bucket = t["bucket"] if t["bucket"] in BUCKET_ORDER else "parked"
    no = t["no"] if isinstance(t["no"], int) else 10 ** 6
    return (BUCKET_ORDER.index(bucket), t["due"] == "", t["due"], no, t["id"])


def build_data(board: Path = BOARD, cp_board: Path = CP_BOARD, handovers: Path = HANDOVERS,
               now: Optional[datetime] = None, status: Optional[Path] = None) -> dict:
    """Everything the page shows, from the two board files and the handover folder."""
    data = rm_tickets.load_tickets(board)                      # validates; a broken board raises
    areas = data.get("areas") or {}
    cards = [dict(rm_tickets._card(t)) for t in data["tickets"] if t.get("status") != "done"]
    main = [_slim(c, areas, "tickets") for c in cards]

    cp_updated = ""
    cp = []
    if cp_board.is_file():
        cp_data = json.loads(cp_board.read_text(encoding="utf-8"))
        cp_updated = cp_data.get("updated", "") or ""
        cp = [_slim(c, areas, "control-panel") for c in rm_tickets.control_panel_cards(cp_data)]

    tickets = main + cp
    # Old ids are never shown to Amir (plans/AREAS.md): "waits on Formats-04" becomes "waits on ⚙️ System 29".
    shown_by_id = {}
    for t in list(data["tickets"]) + (list(cp_data.get("tickets", [])) if cp_board.is_file() else []):
        if isinstance(t, dict) and t.get("id") and t.get("area") and t.get("area_no") not in ("", None):
            shown_by_id[str(t["id"])] = "%s %s" % (areas.get(t["area"], t["area"]), t["area_no"])
    if shown_by_id:
        old_id = re.compile(r"(?<![\w-])(%s)(?![\w-])" % "|".join(re.escape(i) for i in sorted(shown_by_id, key=len, reverse=True)))
        for t in tickets:
            t["waits"] = old_id.sub(lambda m: shown_by_id[m.group(1)], t["waits"])
    mentions = handover_mentions(tickets, handovers)
    reports = read_status(status if status is not None else STATUS_DIR)
    for t in tickets:
        t["chat"] = PARENT_CHAT.get(t["area"], t["area"])
        t["handovers"] = mentions.get(t["id"], [])
        rp = reports.get("%s %s" % (t["area"], t["no"]))                # what the area chat reported, or None
        if rp:
            # A report older than the board's last update of the ticket is history, not a live flag
            # (Opus gate 2026-12-08: once the System chat merges a change, the red flag must not stay).
            rp = dict(rp, older=bool(rp["at"] and t["updated"] and t["updated"] > rp["at"]))
        t["report"] = rp

    order = sorted(areas, key=lambda a: a != "System")          # System first, as on the Release Manager
    area_list = [{"key": a, "name": areas[a], "chat": PARENT_CHAT.get(a, a)} for a in order
                 if any(t["area"] == a for t in tickets)]
    tickets.sort(key=lambda t: (order.index(t["area"]) if t["area"] in order else len(order),) + _sort_key(t))

    payload = {
        "areas": area_list,
        "tickets": tickets,
        "board_updated": data.get("updated", "") or "",
        "cp_updated": cp_updated,
        "notes_kept": NOTES_KEPT,
    }
    blob = json.dumps(payload, ensure_ascii=False, sort_keys=True).encode("utf-8")
    payload["source_hash"] = hashlib.sha256(blob).hexdigest()[:16]
    payload["built_at"] = (now or datetime.now().astimezone()).isoformat(timespec="minutes")
    return payload


def _font_css() -> str:
    """The board's two faces, inlined so the page asks no outside server for them."""
    rules = []
    for family, weight, fmt, path in FONTS:
        if not path.is_file():
            continue
        mime = "font/woff2" if fmt == "woff2" else "font/ttf"
        b64 = base64.b64encode(path.read_bytes()).decode("ascii")
        rules.append("@font-face{font-family:'%s';font-weight:%s;font-style:normal;font-display:swap;"
                     "src:url(data:%s;base64,%s) format('%s');}" % (family, weight, mime, b64, fmt))
    return "\n".join(rules)


def render(payload: dict, template: str) -> str:
    blob = json.dumps(payload, ensure_ascii=False).replace("<", "\\u003c")
    if "/*__FONTS__*/" not in template or "__DATA__" not in template:
        raise ValueError("template.html lost its /*__FONTS__*/ or __DATA__ marker")
    return template.replace("/*__FONTS__*/", _font_css()).replace("__DATA__", blob)


def built_hash(path: Path = OUT) -> str:
    """The source_hash inside a built page, or '' when there is none."""
    try:
        m = re.search(r'"source_hash": ?"([0-9a-f]{16})"', path.read_text(encoding="utf-8"))
    except OSError:
        return ""
    return m.group(1) if m else ""


def check(payload: dict, out: Path = OUT, published: Path = PUBLISHED) -> list:
    """Reasons the page is behind the boards; an empty list means current."""
    problems = []
    if built_hash(out) != payload["source_hash"]:
        problems.append("the built page is behind the boards: run the build")
    try:
        pub = json.loads(published.read_text(encoding="utf-8")).get("source_hash", "")
    except (OSError, ValueError):
        pub = ""
    if pub != payload["source_hash"]:
        problems.append("the published page is behind the boards: build, publish, then --published")
    return problems


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Build the master tickets page from the two boards.")
    ap.add_argument("--check", action="store_true", help="exit 1 when the built or published page is behind the boards")
    ap.add_argument("--published", action="store_true", help="record that the built file was just published")
    ap.add_argument("--status-forms", action="store_true", help="write one status form per area (existing forms stay)")
    args = ap.parse_args(argv)

    try:
        payload = build_data()
    except rm_tickets.TicketsError as e:
        print("The board is not valid, nothing built:\n%s" % e)
        return 2

    if args.status_forms:
        new = write_status_forms(payload, today=payload["built_at"][:10])
        print("Status forms written: %s" % (", ".join(p.name for p in new) or "none, all exist already"))
        return 0

    if args.check:
        problems = check(payload)
        for p in problems:
            print("STALE: " + p)
        if not problems:
            print("Current: the published page matches the boards (%s)." % payload["source_hash"])
        return 1 if problems else 0

    if args.published:
        h = built_hash()
        if not h or h != payload["source_hash"]:
            print("Not recorded: the built page is behind the boards. Build and publish first.")
            return 1
        PUBLISHED.write_text(json.dumps({"source_hash": h, "published_at": payload["built_at"],
                                         "slug": ARTIFACT_SLUG, "url": ARTIFACT_URL}, indent=1) + "\n", encoding="utf-8")
        print("Recorded: published page = boards (%s)." % h)
        return 0

    OUT.write_text(render(payload, TEMPLATE.read_text(encoding="utf-8")), encoding="utf-8")
    n = len(payload["tickets"])
    print("Built %s: %d open tickets, data %s." % (OUT.relative_to(ROOT), n, payload["source_hash"]))
    print("Publish it: publish_files, slug %s, as index.html, with the live base_version. Then --published." % ARTIFACT_SLUG)
    return 0


if __name__ == "__main__":
    sys.exit(main())
