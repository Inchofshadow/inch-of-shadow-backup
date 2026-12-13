#!/usr/bin/env python3
"""Build the six-month plan from one source.

plan.json (this folder) is the only file to edit. This script writes:
  - index.html                       the page that is published as a private artifact
  - ../six-months-2026-12.md         the same plan as a text file for the repo

Run:  python3 plans/strategy/six-month-plan/build.py
No network, no other files touched.
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PLAN = HERE / "plan.json"
TEMPLATE = HERE / "template.html"
PAGE = HERE / "index.html"
TEXT = HERE.parent / "six-months-2026-12.md"
MARK = "/*DATA*/{}"


def build_page(data):
    template = TEMPLATE.read_text(encoding="utf-8")
    if template.count(MARK) != 1:
        raise SystemExit("template.html must contain the data mark exactly once")
    blob = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")
    PAGE.write_text(template.replace(MARK, blob), encoding="utf-8")


def cell(text):
    return str(text).replace("|", "/").replace("\n", " ")


def build_text(d):
    m = d["meta"]
    out = []
    add = out.append
    add("# " + m["h1"] + ": " + m["eyebrow"])
    add("")
    add("Generated from `plans/strategy/six-month-plan/plan.json` by `build.py`. Edit the JSON, not this file.")
    add("Status: " + " · ".join(m["status"]))
    add("")
    add(m["lead"])
    add("")
    add("## The road and your decisions")
    add("")
    add(d["road_intro"])
    add("")
    calls = {c["id"]: c for c in d["calls"]}
    last = ""
    for st in d["road"]:
        ph = next(p for p in d["phases"] if p["no"] == st["phase"])
        if st["phase"] != last:
            last = st["phase"]
            add("### " + ph["no"] + " " + ph["name"] + " (" + ph["window"] + ")")
            add("")
        if st["name"]:
            add("**" + st["name"] + "** · " + st["when"] + (" · you are here" if st.get("current") else ""))
            add("")
        add(st["what"])
        add("")
        add("- Ends " + st["ends"])
        if st.get("watch"):
            add("- We watch " + st["watch"])
        for x in st["decisions"]:
            if x.get("call"):
                c = calls[x["call"]]
                add("- Decision: " + x["q"] + " Options: " + " / ".join(c["options"]) + " (call " + c["id"] + ")")
            else:
                add("- Decision: " + x["q"] + " " + x["how"])
        add("")
    add("## The work, in seven lines")
    add("")
    add(d["work_intro"])
    add("")
    for w in d["streams"]:
        n = len([t for t in d["tickets"] if t["stream"] == w["id"]])
        add("- **" + w["name"] + "**: " + w["what"] + " " + w["who"] + " · " + w["stage"] + " · " + str(n) + " tickets")
    add("")
    add("Everything below is detail, for later.")
    add("")
    add("## The phases in full")
    add("")
    add(d["phases_intro"])
    add("")
    add("Today: " + m["here"])
    add("")
    for p in d["phases"]:
        add("### " + p["no"] + " " + p["name"] + " (" + p["window"] + ")")
        add("")
        add(p["line"])
        add("")
        add("- Starts: " + p["starts"])
        add("- Ends: " + p["ends"])
        for pt in p["points"]:
            add("- " + pt)
        add("")
    y = d["year"]
    add("## " + y["title"])
    add("")
    add(y["intro"])
    add("")
    add("| Speed | Singles a year | Between singles | Add-ons | Big release |")
    add("|---|---|---|---|---|")
    for g in y["gears"]:
        add("| " + " | ".join(cell(g[k]) for k in ("name", "singles", "gap", "addons", "big")) + " |")
    add("")
    add("| From one song | New for Release Radar | Can be pitched | Note |")
    add("|---|---|---|---|")
    for x in y["types"]:
        add("| " + " | ".join(cell(x[k]) for k in ("type", "radar", "pitch", "note")) + " |")
    add("")
    for note in y["notes"]:
        add("- " + note)
    add("")
    w = d["week"]
    add("## " + w["title"])
    add("")
    add(w["intro"])
    add("")
    for day in w["days"]:
        add("- **" + day["d"] + "**: " + day["t"] + " (" + day["who"] + ")")
    add("")
    for note in w["notes"]:
        add("- " + note)
    add("")
    add("## What the council said")
    add("")
    for c in d["council"]:
        add("### " + c["h"])
        add("")
        for it in c["items"]:
            add("- " + it)
        add("")
    t = d["transformation"]
    add("## Phase 1 in detail: Transformation")
    add("")
    add(t["intro"])
    add("")
    for tr in t["tracks"]:
        add("### " + tr["title"])
        add("")
        if tr.get("intro"):
            add(tr["intro"])
            add("")
        for i, it in enumerate(tr["items"], 1):
            add(str(it.get("n") or i) + ". **" + it["t"] + "**" + (" " + it["d"] if it.get("d") else ""))
            for k in it.get("kv", []):
                add("   - " + k[0] + ": " + k[1])
            if it.get("src"):
                add("   - Source: " + it["src"])
        add("")
    n = d["name"]
    add("## One name, two lanes")
    add("")
    add(n["verdict"])
    add("")
    for b in n["blocks"]:
        add("### " + b["title"])
        add("")
        for it in b["items"]:
            tag = "[" + it["tag"] + "] " if it.get("tag") else ""
            add("- " + tag + it["t"] + (" (" + it["src"] + ")" if it.get("src") else ""))
        add("")
    add("## The September plan, carried over")
    add("")
    add(d["changes_intro"])
    add("")
    add("| September plan | State | In this plan |")
    add("|---|---|---|")
    for c in d["changes"]:
        add("| " + cell(c["old"]) + " | " + c["state"] + " | " + cell(c["now"]) + " |")
    add("")
    add("## Numbers next to the phases")
    add("")
    add(d["numbers_intro"])
    add("")
    add("| Number | Now | Read | What moves it | When it leads |")
    add("|---|---|---|---|---|")
    for x in d["numbers"]:
        add("| " + " | ".join(cell(x[k]) for k in ("name", "now", "read", "moves", "leads")) + " |")
    add("")
    for note in d["numbers_notes"]:
        add("- " + note)
    add("")
    add("## Checkpoints")
    add("")
    add(d["checkpoints_intro"])
    add("")
    for c in d["checkpoints"]:
        add("### " + c["day"] + " " + c["date"])
        add("")
        for it in c["items"]:
            add("- " + it)
        add("")
    add("## Tickets (the plan's own list)")
    add("")
    add(d["tickets_intro"])
    add("")
    names = {p["id"]: "phase " + p["no"] for p in d["phases"]}
    for st in d["streams"]:
        rows = [tk for tk in d["tickets"] if tk["stream"] == st["id"]]
        if not rows:
            continue
        add("### " + st["name"] + " (" + st["line"] + ")")
        add("")
        add("| Ticket | Who | When | Done means | Links |")
        add("|---|---|---|---|---|")
        for tk in rows:
            add("| " + cell(tk["area"] + " new · " + tk["id"] + " " + tk["title"]) + " | " + cell(tk["who"]) + " | "
                + cell(tk["when"] + ", " + names.get(tk["phase"], tk["phase"])) + " | " + cell(tk["done"]) + " | "
                + cell(tk.get("links") or "") + " |")
        add("")
    add("### Tickets already on the board that this plan touches")
    add("")
    add("| Ticket | Proposal | Why |")
    add("|---|---|---|")
    for x in d["touched"]:
        add("| " + cell(x["ticket"]) + " | " + cell(x["move"]) + " | " + cell(x["why"]) + " |")
    add("")
    add("## Your calls")
    add("")
    add(d["calls_intro"])
    add("")
    for c in d["calls"]:
        add("### " + c["id"] + ". " + c["q"])
        add("")
        add("- Files: " + c["files"])
        if c.get("read"):
            add("- My read: " + c["read"])
        if c.get("council"):
            add("- Council: " + c["council"])
        if c.get("options"):
            add("- Options: " + " / ".join(c["options"]))
        add("")
    add("## Who worked on it")
    add("")
    add("| Who | Called | Job | What came back |")
    add("|---|---|---|---|")
    for x in d["team"]:
        add("| " + cell(x["who"]) + " | " + ("yes" if x["called"] else "no") + " | " + cell(x["job"]) + " | " + cell(x["result"]) + " |")
    add("")
    for f in d["footer"]:
        add(f)
        add("")
    TEXT.write_text("\n".join(out).rstrip() + "\n", encoding="utf-8")


def main():
    data = json.loads(PLAN.read_text(encoding="utf-8"))
    ids = [t["id"] for t in data["tickets"]]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate ticket id in plan.json")
    phase_ids = {p["id"] for p in data["phases"]}
    for t in data["tickets"]:
        if t["phase"] not in phase_ids:
            raise SystemExit("ticket " + t["id"] + " names an unknown phase")
        if t["stream"] not in {s["id"] for s in data["streams"]}:
            raise SystemExit("ticket " + t["id"] + " names an unknown stream")
    call_ids = {c["id"] for c in data["calls"]}
    phase_nos = {p["no"] for p in data["phases"]}
    for st in data["road"]:
        if st["phase"] not in phase_nos:
            raise SystemExit("road step " + st["id"] + " names an unknown phase")
        for x in st["decisions"]:
            if x.get("call") and x["call"] not in call_ids:
                raise SystemExit("road step " + st["id"] + " names an unknown call")
            if not x.get("call") and not x.get("how"):
                raise SystemExit("road step " + st["id"] + " has a decision without a call or a how")
    build_page(data)
    build_text(data)
    print("built", PAGE.name, "and", TEXT.name, "-", len(ids), "tickets,", len(data["calls"]), "calls")


if __name__ == "__main__":
    main()
