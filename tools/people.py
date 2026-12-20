#!/usr/bin/env python3
"""People file + send log (ticket System 116, G-108).

One place for everyone we have written to, and one line per send or reply.
Design and Amir's picks: plans/people-file-options-2026-12.md (Option B).

Data, in scene_intelligence/people/ (or --dir):
  persons.json   one record per person: fixed id, name, handles, role, lane, links
  sends.jsonl    one line per send or reply. Lines are only ever added.
                 A reply is a new line that points to its send.

Rules the tool holds:
  - A handle is stored in lower case without the @. A handle another person
    already has is refused. A handle change keeps the person's id.
  - No email address is stored, anywhere. Booking people link to their entry in
    scene_intelligence/booking_targets.json by exact name; his list wins.
  - No message text is stored: only a short style label, a pointer to the draft
    and a short note in our own words (length caps below).
  - Every change runs under a lock on the data folder. persons.json is written
    tmp + os.replace; sends.jsonl is appended and flushed.
  - It refuses to run inside a git worktree. In the main checkout it commits
    only its own two files after each write.

Commands:
  person add --name N --role R --lane L [--ig H]... [--sc H]... [--city C --country K]
             [--greeting G --greeting-source S] [--booking "exact name"] [--rule T]... [--note T]
             [--same-name]   (a name already on file is refused without it)
  person set WHO [--name N] [--role R] [--lane L] [--add-ig H] [--remove-ig H] [--add-sc H]
             [--remove-sc H] [--city C] [--country K] [--greeting G] [--greeting-source S]
             [--booking "exact name"] [--add-rule T] [--note T]
  sent WHO [WHO...] --channel C --kind K [--release SLUG = a file name in releases/] [--style LABEL] [--his-edit yes|no]
             [--draft POINTER] [--by amir|claude] [--code CODE] [--date YYYY-MM-DD] [--note T] [--from-log] [--again]
                    one line per person, the moment Amir says "sent"
  reply WHO --outcome O [--send s0001] [--date YYYY-MM-DD] [--note T] [--from-log]
                    a new line tied to the person's latest send, or to the named one
  show WHO          the person and every send and reply
  find TEXT         people whose name or handle contains TEXT
  list [--release SLUG] [--channel C] [--no-reply]
  batch FILE [--write]   many people and lines from one JSON file. Dry run unless --write.
                    All or nothing; the same batch name is never written twice.

WHO is a person id (p0001), a handle (@name, ig:name, sc:name) or the exact name.

Python 3.9, stdlib only (plus scene_intelligence/json_io.py from this repo).
"""
from __future__ import annotations

import argparse
import contextlib
import fcntl
import json
import os
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from typing import Iterator, List, Optional
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scene_intelligence.json_io import CorruptStateFile, atomic_write_json, load_json_checked  # noqa: E402

DEFAULT_DIR = ROOT / "scene_intelligence" / "people"
DEFAULT_BOOKING = ROOT / "scene_intelligence" / "booking_targets.json"
DEFAULT_RELEASES = ROOT / "releases"

ROLES = ("dj", "host", "artist", "label", "curator", "uploader", "venue", "promoter", "press", "friend",
         "other")
LANES = ("electronic", "songs", "both")
HANDLE_CHANNELS = ("instagram", "soundcloud")
CHANNELS = ("instagram", "soundcloud", "email", "form", "other")
KINDS = ("pitch", "release-day", "thank-you", "code", "booking", "other")
# "replied" = they answered, and no other label fits
OUTCOMES = ("none", "replied", "thanks", "will-listen", "played", "added", "featured", "signed", "promise",
            "gig-lead", "pass")
SENDERS = ("amir", "claude")
SOURCE_LIVE = "live"
SOURCE_LOG = "from the log, not checked live"

MAX_NAME = 80
MAX_NOTE = 200   # a note in our own words, never message text
MAX_RULE = 200
MAX_STYLE = 40   # a label such as "short-personal", never the text itself
MAX_DRAFT = 200  # a pointer to the draft file, never the draft
MAX_CODE = 40

_IG_RE = re.compile(r"^[a-z0-9._]{1,30}$")
_SC_RE = re.compile(r"^[a-z0-9_-]{1,60}$")
_ID_RE = re.compile(r"^p\d{4,}$")
_EMAIL_RE = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
_RELEASE_RE = re.compile(r"^[a-z0-9][a-z0-9-]{0,59}$")
_PERSON_KEYS = {"name", "role", "lane", "ig", "sc", "city", "country", "greeting", "greeting_source",
                "booking", "rules", "note", "same_name"}
_SEND_KEYS = {"who", "date", "channel", "kind", "release", "style", "his_edit", "draft", "by", "code",
              "note", "reply"}
_REPLY_KEYS = {"date", "outcome", "note"}


class PeopleError(Exception):
    """A command that cannot be done (printed as REFUSED, exit 1)."""


# --- normalisers (pure) -------------------------------------------------------

def norm_handle(channel: str, value: str) -> str:
    """'@Foo' / a profile link -> 'foo'. An email address or junk is refused."""
    v = (value or "").strip().lower()
    host = "instagram.com" if channel == "instagram" else "soundcloud.com"
    if host in v:
        path = urlparse(v if "://" in v else "https://" + v).path
        parts = [p for p in path.split("/") if p]
        v = parts[0] if parts else ""
    v = v.lstrip("@")
    if "@" in v:
        raise PeopleError("'%s' looks like an email address. No email address is stored here." % value)
    if not (_IG_RE if channel == "instagram" else _SC_RE).match(v):
        raise PeopleError("'%s' is not a %s handle" % (value, channel))
    return v


def clean_text(value: Optional[str], what: str, limit: int) -> str:
    """Free text: trimmed, capped, and never an email address."""
    if value is not None and not isinstance(value, str):
        raise PeopleError("%s must be text" % what)
    v = " ".join((value or "").split())
    if _EMAIL_RE.search(v):
        raise PeopleError("%s holds an email address. No email address is stored here." % what)
    if len(v) > limit:
        raise PeopleError("%s is %d characters, the limit is %d. Keep it a short note in our own words."
                          % (what, len(v), limit))
    return v


def _texts(value, what: str) -> List[str]:
    """A list of texts (a batch file can hold anything)."""
    if value is None:
        return []
    if not isinstance(value, list) or not all(isinstance(x, str) for x in value):
        raise PeopleError("%s must be a list of texts" % what)
    return value


def _choice(value: str, allowed, what: str) -> str:
    if value is not None and not isinstance(value, str):
        raise PeopleError("%s must be text" % what)
    v = (value or "").strip().lower()
    if v not in allowed:
        raise PeopleError("unknown %s '%s'. Use one of: %s" % (what, value, ", ".join(allowed)))
    return v


# --- the store ----------------------------------------------------------------

class Store:
    def __init__(self, data_dir=None, booking_file=None, now: Optional[str] = None, releases_dir=None):
        self.dir = Path(data_dir) if data_dir else DEFAULT_DIR
        self.persons_path = self.dir / "persons.json"
        self.sends_path = self.dir / "sends.jsonl"
        self.booking_file = Path(booking_file) if booking_file else DEFAULT_BOOKING
        self.releases_dir = Path(releases_dir) if releases_dir else DEFAULT_RELEASES
        self._now = now

    def now(self) -> str:
        return self._now or datetime.now().isoformat(timespec="seconds")

    @contextlib.contextmanager
    def locked(self) -> Iterator[None]:
        """One writer at a time: an fcntl lock on the data folder itself."""
        self.dir.mkdir(parents=True, exist_ok=True)
        fd = os.open(str(self.dir), os.O_RDONLY)
        try:
            fcntl.flock(fd, fcntl.LOCK_EX)
            yield
        finally:
            fcntl.flock(fd, fcntl.LOCK_UN)
            os.close(fd)

    # persons
    def load_persons(self) -> List[dict]:
        doc = load_json_checked(self.persons_path, {"version": 1, "persons": []}, "people file")
        return doc["persons"]

    def save_persons(self, persons: List[dict]) -> None:
        self.dir.mkdir(parents=True, exist_ok=True)
        atomic_write_json(self.persons_path, {"version": 1, "persons": persons})

    # sends and replies: one JSON object per line, lines are only ever added
    def load_events(self) -> List[dict]:
        if not self.sends_path.exists():
            return []
        events = []
        with open(self.sends_path, encoding="utf-8") as f:
            for n, line in enumerate(f, 1):
                if not line.strip():
                    continue
                try:
                    events.append(json.loads(line))
                except ValueError as exc:
                    raise CorruptStateFile(
                        "[CORRUPT STATE] %s line %d cannot be parsed (%s).\n"
                        "Refusing to continue. Repair or restore the file from git, then retry."
                        % (self.sends_path, n, exc))
        return events

    def append_events(self, new: List[dict]) -> None:
        if not new:
            return
        self.dir.mkdir(parents=True, exist_ok=True)
        text = "".join(json.dumps(e, ensure_ascii=False) + "\n" for e in new)
        with open(self.sends_path, "a", encoding="utf-8") as f:
            f.write(text)
            f.flush()
            os.fsync(f.fileno())

    # git: main checkout only, and only our own two files
    def repo(self):
        """(repo root, True when it is a linked worktree) or (None, False) outside git."""
        here = self.dir.resolve()
        for folder in [here] + list(here.parents):
            marker = folder / ".git"
            if marker.is_dir():
                return folder, False
            if marker.is_file():
                return folder, True
        return None, False

    def refuse_in_worktree(self) -> None:
        root, worktree = self.repo()
        if worktree:
            raise PeopleError("this is a git worktree (%s). The people file lives in the main checkout only: "
                              "run tools/people.py there." % root)

    def commit(self, message: str, out) -> None:
        """Commit only persons.json and sends.jsonl. A failed commit never loses the write."""
        root, _ = self.repo()
        if root is None:
            return
        rel = [str(p.resolve().relative_to(root)) for p in (self.persons_path, self.sends_path) if p.exists()]
        if not rel:
            return
        try:
            def git(*args):
                return subprocess.run(["git", "-C", str(root)] + list(args), capture_output=True, text=True)
            if not git("status", "--porcelain", "--", *rel).stdout.strip():
                return
            added = git("add", "--", *rel)
            done = git("commit", "-q", "-m", "people: " + message, "--", *rel) if added.returncode == 0 else added
            if done.returncode != 0:
                reason = (done.stderr or done.stdout).strip().splitlines()[:1]
                print("WARN: written, not committed (%s). The next write commits it."
                      % (reason[0] if reason else "git failed"), file=out)
        except OSError as exc:
            print("WARN: written, not committed (%s)." % exc, file=out)

    def check_release(self, value: Optional[str]) -> str:
        """'' or the slug of a file in releases/ (the key the other scripts match on)."""
        if value is not None and not isinstance(value, str):
            raise PeopleError("release must be text")
        slug = (value or "").strip().lower()
        if not slug:
            return ""
        if not _RELEASE_RE.match(slug):
            raise PeopleError("release '%s' is not a release slug" % value)
        if self.releases_dir.is_dir():
            known = sorted(p.stem for p in self.releases_dir.glob("*.json") if ".bak" not in p.name)
            if slug not in known:
                raise PeopleError("release '%s' has no file in releases/. Known: %s" % (value, ", ".join(known)))
        return slug

    # his booking list (read only)
    def booking(self) -> dict:
        try:
            return json.loads(self.booking_file.read_text(encoding="utf-8"))
        except (FileNotFoundError, ValueError):
            return {}

    def check_booking_name(self, name: str) -> str:
        names = [t.get("name") for t in self.booking().get("targets", [])]
        if name not in names:
            raise PeopleError("'%s' is not an exact name in %s" % (name, self.booking_file.name))
        return name


# --- persons ------------------------------------------------------------------

def _handle_owner(persons: List[dict], channel: str, handle: str) -> Optional[dict]:
    for p in persons:
        if handle in p.get("handles", {}).get(channel, []):
            return p
    return None


def _add_handle(persons: List[dict], person: dict, channel: str, raw: str) -> None:
    h = norm_handle(channel, raw)
    owner = _handle_owner(persons, channel, h)
    if owner is not None and owner is not person:
        raise PeopleError("%s handle '%s' already belongs to %s (%s)" % (channel, h, owner["id"], owner["name"]))
    handles = person.setdefault("handles", {}).setdefault(channel, [])
    if h not in handles:
        handles.append(h)


def _remove_handle(person: dict, channel: str, raw: str) -> None:
    h = norm_handle(channel, raw)
    handles = person.get("handles", {}).get(channel, [])
    if h not in handles:
        raise PeopleError("%s (%s) has no %s handle '%s'" % (person["id"], person["name"], channel, h))
    handles.remove(h)


def _next_id(persons: List[dict]) -> str:
    top = max([int(p["id"][1:]) for p in persons] or [0])
    return "p%04d" % (top + 1)


def resolve(persons: List[dict], who: str) -> dict:
    """WHO -> one person. None or several is an error that names the candidates."""
    if who is not None and not isinstance(who, str):
        raise PeopleError("who must be text")
    w = (who or "").strip()
    low = w.lower()
    if _ID_RE.match(low):
        found = [p for p in persons if p["id"] == low]
    else:
        channels = HANDLE_CHANNELS
        token = low
        if low.startswith("ig:"):
            channels, token = ("instagram",), low[3:]
        elif low.startswith("sc:"):
            channels, token = ("soundcloud",), low[3:]
        token = token.lstrip("@")
        found = [p for p in persons
                 if any(token in p.get("handles", {}).get(c, []) for c in channels)]
        if not (low.startswith(("ig:", "sc:", "@"))):
            for p in persons:
                if p["name"].lower() == low and p not in found:
                    found.append(p)
    if not found:
        raise PeopleError("no person '%s'. Add the record first: person add" % who)
    if len(found) > 1:
        raise PeopleError("'%s' fits several people, use the id: %s"
                          % (who, ", ".join("%s (%s)" % (p["id"], _handles_text(p) or p["name"]) for p in found)))
    return found[0]


def _handles_text(p: dict) -> str:
    bits = []
    for c, short in (("instagram", "ig"), ("soundcloud", "sc")):
        bits += ["%s:%s" % (short, h) for h in p.get("handles", {}).get(c, [])]
    return " ".join(bits)


def new_person(store: Store, persons: List[dict], f: dict) -> dict:
    """Validate one person (fields as in a batch file), add it to `persons`, return it."""
    unknown = set(f) - _PERSON_KEYS
    if unknown:
        raise PeopleError("unknown person field: %s" % ", ".join(sorted(unknown)))
    person = {
        "id": _next_id(persons),
        "name": clean_text(f.get("name"), "name", MAX_NAME),
        "greeting": {"name": clean_text(f.get("greeting"), "greeting name", MAX_NAME),
                     "source": clean_text(f.get("greeting_source"), "greeting source", MAX_NOTE)},
        "handles": {},
        "role": _choice(f.get("role"), ROLES, "role"),
        "lane": _choice(f.get("lane"), LANES, "lane"),
        "city": clean_text(f.get("city"), "city", MAX_NAME),
        "country": clean_text(f.get("country"), "country", MAX_NAME),
        "booking_target": store.check_booking_name(f["booking"]) if f.get("booking") else None,
        "rules": [clean_text(r, "rule", MAX_RULE) for r in _texts(f.get("rules"), "rules")],
        "note": clean_text(f.get("note"), "note", MAX_NOTE),
        "created": store.now(),
        "updated": store.now(),
    }
    if not person["name"]:
        raise PeopleError("a person needs a name")
    twin = next((p for p in persons if p["name"].lower() == person["name"].lower()), None)
    if twin is not None and f.get("same_name") is not True:
        raise PeopleError("a person named '%s' is already on file as %s (%s). The same person: add the handle "
                          "with person set. A different person: --same-name"
                          % (person["name"], twin["id"], _handles_text(twin) or "no handle"))
    for raw in _texts(f.get("ig"), "ig"):
        _add_handle(persons, person, "instagram", raw)
    for raw in _texts(f.get("sc"), "sc"):
        _add_handle(persons, person, "soundcloud", raw)
    persons.append(person)
    return person


def cmd_person_add(store: Store, a, out) -> None:
    with store.locked():
        persons = store.load_persons()
        person = new_person(store, persons, {
            "name": a.name, "role": a.role, "lane": a.lane, "ig": a.ig, "sc": a.sc, "city": a.city,
            "country": a.country, "greeting": a.greeting, "greeting_source": a.greeting_source,
            "booking": a.booking, "rules": a.rule, "note": a.note, "same_name": a.same_name})
        store.save_persons(persons)
        store.commit("add %s" % person["id"], out)
    print("added %s  %s  %s" % (person["id"], person["name"], _handles_text(person)), file=out)


def cmd_person_set(store: Store, a, out) -> None:
    with store.locked():
        persons = store.load_persons()
        p = resolve(persons, a.who)
        if a.name is not None:
            p["name"] = clean_text(a.name, "name", MAX_NAME)
        if a.role is not None:
            p["role"] = _choice(a.role, ROLES, "role")
        if a.lane is not None:
            p["lane"] = _choice(a.lane, LANES, "lane")
        if a.city is not None:
            p["city"] = clean_text(a.city, "city", MAX_NAME)
        if a.country is not None:
            p["country"] = clean_text(a.country, "country", MAX_NAME)
        if a.greeting is not None:
            p["greeting"]["name"] = clean_text(a.greeting, "greeting name", MAX_NAME)
        if a.greeting_source is not None:
            p["greeting"]["source"] = clean_text(a.greeting_source, "greeting source", MAX_NOTE)
        if a.booking is not None:
            p["booking_target"] = store.check_booking_name(a.booking)
        if a.note is not None:
            p["note"] = clean_text(a.note, "note", MAX_NOTE)
        for r in a.add_rule or []:
            p["rules"].append(clean_text(r, "rule", MAX_RULE))
        for raw in a.remove_ig or []:
            _remove_handle(p, "instagram", raw)
        for raw in a.remove_sc or []:
            _remove_handle(p, "soundcloud", raw)
        for raw in a.add_ig or []:
            _add_handle(persons, p, "instagram", raw)
        for raw in a.add_sc or []:
            _add_handle(persons, p, "soundcloud", raw)
        p["updated"] = store.now()
        store.save_persons(persons)
        store.commit("update %s" % p["id"], out)
    print("updated %s  %s  %s" % (p["id"], p["name"], _handles_text(p)), file=out)


def cmd_show(store: Store, a, out) -> None:
    p = resolve(store.load_persons(), a.who)
    print("%s  %s  [%s, %s]" % (p["id"], p["name"], p["role"], p["lane"]), file=out)
    if _handles_text(p):
        print("  handles: %s" % _handles_text(p), file=out)
    if p["greeting"]["name"]:
        print("  greeting: %s (%s)" % (p["greeting"]["name"], p["greeting"]["source"] or "no source"), file=out)
    if p["city"] or p["country"]:
        print("  where: %s" % ", ".join(x for x in (p["city"], p["country"]) if x), file=out)
    if p["booking_target"]:
        data = store.booking()
        target = next((t for t in data.get("targets", []) if t.get("name") == p["booking_target"]), None)
        excluded = next((e for e in data.get("excluded", []) if e.get("name") == p["booking_target"]), None)
        state = "status %s" % target.get("status", "?") if target else "NOT on his list any more"
        if excluded:
            state += ", EXCLUDED: %s" % excluded.get("reason", "")
        print("  booking list: %s (%s)" % (p["booking_target"], state), file=out)
    for r in p["rules"]:
        print("  rule: %s" % r, file=out)
    if p["note"]:
        print("  note: %s" % p["note"], file=out)
    events = store.load_events()
    for e in events:
        if e["type"] == "send" and e["person"] == p["id"]:
            print("  " + _send_text(e, None), file=out)
            for r in replies_to(events, e["id"]):
                print("      reply %s %s: %s%s" % (r["id"], r["date"], r["outcome"],
                                                  " (%s)" % r["note"] if r["note"] else ""), file=out)


# --- sends and replies --------------------------------------------------------

def _date(value: Optional[str], store: Store) -> str:
    if value is not None and not isinstance(value, str):
        raise PeopleError("date must be text, YYYY-MM-DD")
    v = (value or "").strip() or store.now()[:10]
    try:
        datetime.strptime(v, "%Y-%m-%d")
    except ValueError:
        raise PeopleError("date '%s' is not YYYY-MM-DD" % value)
    return v


def _next_event_id(events: List[dict], kind: str) -> str:
    letter = "s" if kind == "send" else "r"
    top = max([int(e["id"][1:]) for e in events if e["type"] == kind] or [0])
    return "%s%04d" % (letter, top + 1)


def replies_to(events: List[dict], send_id: str) -> List[dict]:
    return [e for e in events if e["type"] == "reply" and e["send"] == send_id]


def new_send(store: Store, persons: List[dict], events: List[dict], f: dict,
             source: str = SOURCE_LIVE, batch: Optional[str] = None, again: bool = False) -> dict:
    """Validate one send (fields as in a batch file), add its line to `events`, return it.

    A second line for the same person, day, channel, release and kind is refused
    unless `again` is set: two chats logging one send must not double it.
    """
    unknown = set(f) - _SEND_KEYS
    if unknown:
        raise PeopleError("unknown send field: %s" % ", ".join(sorted(unknown)))
    person = resolve(persons, f.get("who") or "")
    release = store.check_release(f.get("release"))
    his_edit = f.get("his_edit")
    if his_edit not in (True, False, None):
        raise PeopleError("his_edit is yes, no or left out")
    line = {
        "type": "send",
        "id": _next_event_id(events, "send"),
        "person": person["id"],
        "date": _date(f.get("date"), store),
        "channel": _choice(f.get("channel"), CHANNELS, "channel"),
        "release": release,
        "kind": _choice(f.get("kind"), KINDS, "kind"),
        "style": clean_text(f.get("style"), "style label", MAX_STYLE),
        "his_edit": his_edit,
        "draft": clean_text(f.get("draft"), "draft pointer", MAX_DRAFT),
        "sent_by": _choice(f.get("by") or "amir", SENDERS, "sender"),
        "code": clean_text(f.get("code"), "code", MAX_CODE),
        "note": clean_text(f.get("note"), "note", MAX_NOTE),
        "source": source,
        "logged": store.now(),
    }
    if batch:
        line["batch"] = batch
    same = ("person", "date", "channel", "release", "kind")
    twin = next((e for e in events if e["type"] == "send" and all(e[k] == line[k] for k in same)), None)
    if twin is not None and not again:
        raise PeopleError("%s (%s) already has this send on file as %s. A real second send that day: --again"
                          % (person["id"], person["name"], twin["id"]))
    events.append(line)
    return line


def new_reply(store: Store, persons: List[dict], events: List[dict], who: str, f: dict,
              send_id: Optional[str] = None, source: str = SOURCE_LIVE, batch: Optional[str] = None) -> dict:
    """A reply is a new line that points to its send: the named one, or the person's latest."""
    unknown = set(f) - _REPLY_KEYS
    if unknown:
        raise PeopleError("unknown reply field: %s" % ", ".join(sorted(unknown)))
    person = resolve(persons, who)
    theirs = [e for e in events if e["type"] == "send" and e["person"] == person["id"]]
    if send_id:
        send = next((e for e in theirs if e["id"] == send_id.strip().lower()), None)
        if send is None:
            raise PeopleError("%s is not a send to %s (%s)" % (send_id, person["id"], person["name"]))
    elif theirs:
        send = max(theirs, key=lambda e: (e["date"], e["id"]))
    else:
        raise PeopleError("%s (%s) has no send to tie a reply to" % (person["id"], person["name"]))
    line = {
        "type": "reply",
        "id": _next_event_id(events, "reply"),
        "send": send["id"],
        "person": person["id"],
        "date": _date(f.get("date"), store),
        "outcome": _choice(f.get("outcome"), OUTCOMES, "outcome"),
        "note": clean_text(f.get("note"), "note", MAX_NOTE),
        "source": source,
        "logged": store.now(),
    }
    if batch:
        line["batch"] = batch
    events.append(line)
    return line


def _send_text(e: dict, name: Optional[str]) -> str:
    bits = [e["id"], e["date"]] + ([name] if name else []) + [e["channel"], e["kind"]]
    bits += [x for x in (e["release"], e["style"]) if x]
    if e["code"]:
        bits.append("code %s" % e["code"])
    if e["source"] != SOURCE_LIVE:
        bits.append("[%s]" % e["source"])
    return "  ".join(bits)


def cmd_sent(store: Store, a, out) -> None:
    if a.code and len(a.who) > 1:
        raise PeopleError("a code belongs to one person: one 'sent' command per code")
    his_edit = None if a.his_edit is None else (_choice(a.his_edit, ("yes", "no"), "his-edit") == "yes")
    with store.locked():
        persons = store.load_persons()
        events = store.load_events()
        new = [new_send(store, persons, events, {
            "who": who, "date": a.date, "channel": a.channel, "kind": a.kind, "release": a.release,
            "style": a.style, "his_edit": his_edit, "draft": a.draft, "by": a.by, "code": a.code,
            "note": a.note}, source=SOURCE_LOG if a.from_log else SOURCE_LIVE, again=a.again)
            for who in a.who]
        store.append_events(new)
        store.commit("send %s" % " ".join(e["id"] for e in new), out)
    names = {p["id"]: p["name"] for p in persons}
    for e in new:
        print("logged " + _send_text(e, names[e["person"]]), file=out)


def cmd_reply(store: Store, a, out) -> None:
    with store.locked():
        persons = store.load_persons()
        events = store.load_events()
        line = new_reply(store, persons, events, a.who, {"date": a.date, "outcome": a.outcome, "note": a.note},
                         send_id=a.send, source=SOURCE_LOG if a.from_log else SOURCE_LIVE)
        store.append_events([line])
        store.commit("reply %s" % line["id"], out)
    print("logged reply %s to %s: %s" % (line["id"], line["send"], line["outcome"]), file=out)


def cmd_list(store: Store, a, out) -> None:
    persons, events = store.load_persons(), store.load_events()
    names = {p["id"]: p["name"] for p in persons}
    shown = 0
    for e in events:
        if e["type"] != "send":
            continue
        if a.release and e["release"] != a.release.strip().lower():
            continue
        if a.channel and e["channel"] != a.channel.strip().lower():
            continue
        replies = [r for r in replies_to(events, e["id"]) if r["outcome"] != "none"]
        if a.no_reply and replies:
            continue
        tail = "  ->  %s" % replies[-1]["outcome"] if replies else ""
        print(_send_text(e, names.get(e["person"], e["person"])) + tail, file=out)
        shown += 1
    print("%d sends" % shown, file=out)


# --- batch: many people and lines at once, dry run first ------------------------

def _existing_for(persons: List[dict], f: dict) -> Optional[dict]:
    """The person a batch entry means, when one is already on file (by handle, else by exact name)."""
    owners = []
    name = clean_text(f.get("name"), "name", MAX_NAME)
    for channel, key in (("instagram", "ig"), ("soundcloud", "sc")):
        for raw in _texts(f.get(key), key):
            owner = _handle_owner(persons, channel, norm_handle(channel, raw))
            if owner is not None and owner not in owners:
                owners.append(owner)
    if len(owners) > 1:
        raise PeopleError("the handles of '%s' belong to different people: %s"
                          % (name, ", ".join(p["id"] for p in owners)))
    if owners:
        return owners[0]
    if not (f.get("ig") or f.get("sc")):
        same = [p for p in persons if p["name"].lower() == name.lower()]
        if len(same) == 1:
            return same[0]
    return None


def cmd_batch(store: Store, a, out) -> None:
    try:
        doc = json.loads(Path(a.file).read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise PeopleError("cannot read batch file %s (%s)" % (a.file, exc))
    name = clean_text(doc.get("batch"), "batch name", MAX_NAME)
    if not name:
        raise PeopleError("the batch file needs a 'batch' name")
    source = clean_text(doc.get("source"), "source", MAX_NAME) or SOURCE_LIVE
    with store.locked():
        persons = store.load_persons()
        events = store.load_events()
        if any(e.get("batch") == name for e in events):
            raise PeopleError("batch '%s' is already in the send log. Nothing written." % name)
        first_new = len(events)
        report, problems = [], []
        for n, f in enumerate(doc.get("persons") or [], 1):
            try:
                if not isinstance(f, dict):
                    raise PeopleError("a person entry must be an object")
                old = _existing_for(persons, f)
                if old is not None:
                    unknown = set(f) - _PERSON_KEYS
                    if unknown:
                        raise PeopleError("unknown person field: %s" % ", ".join(sorted(unknown)))
                    for channel, key in (("instagram", "ig"), ("soundcloud", "sc")):
                        for raw in _texts(f.get(key), key):
                            _add_handle(persons, old, channel, raw)
                    flag = ""
                    note = clean_text(f.get("note"), "note", MAX_NOTE)
                    if note and note not in old["note"]:
                        joined = (old["note"] + " " + note).strip()
                        if len(joined) <= MAX_NOTE:
                            old["note"] = joined
                        else:
                            flag = "  (note not added: no room)"
                    for r in _texts(f.get("rules"), "rules"):
                        r = clean_text(r, "rule", MAX_RULE)
                        if r not in old["rules"]:
                            old["rules"].append(r)
                    old["updated"] = store.now()
                    report.append("  exists %s  %s  %s%s" % (old["id"], old["name"], _handles_text(old), flag))
                else:
                    p = new_person(store, persons, f)
                    report.append("  new    %s  %s  %s" % (p["id"], p["name"], _handles_text(p)))
            except PeopleError as exc:
                problems.append("person %d (%s): %s" % (n, f.get("name") if isinstance(f, dict) else "?", exc))
        names = {p["id"]: p["name"] for p in persons}
        for n, f in enumerate(doc.get("sends") or [], 1):
            try:
                if not isinstance(f, dict) or not isinstance(f.get("reply") or {}, dict):
                    raise PeopleError("a send entry and its reply must be objects")
                send = new_send(store, persons, events, {k: v for k, v in f.items() if k != "reply"},
                                source=source, batch=name)
                text = "  " + _send_text(send, names[send["person"]])
                if f.get("reply"):
                    reply = new_reply(store, persons, events, send["person"], f["reply"], send_id=send["id"],
                                      source=source, batch=name)
                    text += "  ->  %s" % reply["outcome"]
                report.append(text)
            except PeopleError as exc:
                problems.append("send %d (%s): %s" % (n, f.get("who") if isinstance(f, dict) else "?", exc))
        if problems:
            raise PeopleError("batch '%s' has %d problem(s), nothing written:\n  %s"
                              % (name, len(problems), "\n  ".join(problems)))
        new = events[first_new:]
        head = "batch '%s': %d people entries, %d lines" % (name, len(doc.get("persons") or []), len(new))
        if a.write:
            store.save_persons(persons)
            store.append_events(new)
            store.commit("batch %s (%d lines)" % (name, len(new)), out)
            print("WRITTEN " + head, file=out)
        else:
            print("DRY RUN, nothing written. " + head, file=out)
    for line in report:
        print(line, file=out)
    if not a.write:
        print("Write it with --write.", file=out)


def load(data_dir=None):
    """For other scripts: (persons, lines), read only. A missing folder is ([], [])."""
    store = Store(data_dir)
    return store.load_persons(), store.load_events()


def cmd_find(store: Store, a, out) -> None:
    text = a.text.strip().lower().lstrip("@")
    hits = [p for p in store.load_persons()
            if text in p["name"].lower() or any(text in h for hs in p["handles"].values() for h in hs)]
    for p in hits:
        print("%s  %s  %s" % (p["id"], p["name"], _handles_text(p)), file=out)
    if not hits:
        print("no person matches '%s'" % a.text, file=out)


# --- command line -------------------------------------------------------------

def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(prog="people.py", description="People file + send log (System 116).")
    ap.add_argument("--dir", help="data folder (default scene_intelligence/people)")
    ap.add_argument("--booking-file", help="his booking list (default scene_intelligence/booking_targets.json)")
    ap.add_argument("--releases-dir", help="release files (default releases/)")
    ap.add_argument("--now", help="timestamp to write (tests)")
    sub = ap.add_subparsers(dest="cmd", required=True)

    person = sub.add_parser("person").add_subparsers(dest="person_cmd", required=True)
    add = person.add_parser("add")
    add.add_argument("--name", required=True)
    add.add_argument("--role", required=True)
    add.add_argument("--lane", required=True)
    add.add_argument("--ig", action="append")
    add.add_argument("--sc", action="append")
    add.add_argument("--city")
    add.add_argument("--country")
    add.add_argument("--greeting")
    add.add_argument("--greeting-source")
    add.add_argument("--booking")
    add.add_argument("--rule", action="append")
    add.add_argument("--note")
    add.add_argument("--same-name", action="store_true")
    add.set_defaults(func=cmd_person_add)

    st = person.add_parser("set")
    st.add_argument("who")
    for flag in ("--name", "--role", "--lane", "--city", "--country", "--greeting",
                 "--greeting-source", "--booking", "--note"):
        st.add_argument(flag)
    for flag in ("--add-ig", "--remove-ig", "--add-sc", "--remove-sc", "--add-rule"):
        st.add_argument(flag, action="append")
    st.set_defaults(func=cmd_person_set)

    show = sub.add_parser("show")
    show.add_argument("who")
    show.set_defaults(func=cmd_show)

    find = sub.add_parser("find")
    find.add_argument("text")
    find.set_defaults(func=cmd_find)

    sent = sub.add_parser("sent")
    sent.add_argument("who", nargs="+")
    sent.add_argument("--channel", required=True)
    sent.add_argument("--kind", required=True)
    for flag in ("--release", "--style", "--his-edit", "--draft", "--by", "--code", "--date", "--note"):
        sent.add_argument(flag)
    sent.add_argument("--from-log", action="store_true")
    sent.add_argument("--again", action="store_true")
    sent.set_defaults(func=cmd_sent)

    reply = sub.add_parser("reply")
    reply.add_argument("who")
    reply.add_argument("--outcome", required=True)
    for flag in ("--send", "--date", "--note"):
        reply.add_argument(flag)
    reply.add_argument("--from-log", action="store_true")
    reply.set_defaults(func=cmd_reply)

    lst = sub.add_parser("list")
    lst.add_argument("--release")
    lst.add_argument("--channel")
    lst.add_argument("--no-reply", action="store_true")
    lst.set_defaults(func=cmd_list)

    batch = sub.add_parser("batch")
    batch.add_argument("file")
    batch.add_argument("--write", action="store_true")
    batch.set_defaults(func=cmd_batch)
    return ap


def main(argv: Optional[List[str]] = None, out=None) -> int:
    out = out or sys.stdout
    a = build_parser().parse_args(argv)
    store = Store(a.dir, a.booking_file, a.now, a.releases_dir)
    try:
        store.refuse_in_worktree()
        a.func(store, a, out)
    except PeopleError as exc:
        print("REFUSED: %s" % exc, file=out)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
