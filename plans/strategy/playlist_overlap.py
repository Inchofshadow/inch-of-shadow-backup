#!/usr/bin/env python3
"""Playlist overlap check (board ticket Release 29, 2026-12-16).

Reads the acts of every playlist on the listening page from Spotify's PUBLIC
embed pages (text only, no API, no account), and works out how much of each
playlist Amir already heard on the lists he approved.

  python3 playlist_overlap.py fetch          read acts -> playlist-acts-2026-12.json
  python3 playlist_overlap.py page           put the acts into the phone page (between the ACTS marks)
  python3 playlist_overlap.py seed T.json    ticks {"row-id": "V" or "X"} -> playlist-approved-acts-2026-12.md
                                             and the overlap table on screen

Limits: the public page shows only the first 100 songs of a playlist.
Cut-offs live in two places and must match: SKIP and SOME here, and in the page script.
"""
import json, re, subprocess, sys, time, datetime, os

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = os.path.join(HERE, "playlist-listening-page-2026-12.html")
ACTS = os.path.join(HERE, "playlist-acts-2026-12.json")
SEED = os.path.join(HERE, "playlist-approved-acts-2026-12.md")
SKIP, SOME = 40, 20   # per cent of a playlist's acts already heard on approved lists (set 2026-12-16 from the real overlap: the largest pair is 48%)
SEP = ", "       # Spotify joins several acts of one song with comma + no-break space


def page_rows():
    html = open(PAGE, encoding="utf-8").read()
    block = html[html.index("const rows=["):]
    block = block[:block.index("\n];")]
    rows = []
    for line in block.split("\n")[1:]:
        line = line.strip().rstrip(",")
        if line.startswith("["):
            r = json.loads(line)
            rows.append({"id": r[1], "group": r[0], "name": r[2], "owner": r[3], "playlist_id": r[4]})
    return rows


def read_playlist(pid):
    if not re.fullmatch(r"[A-Za-z0-9]{22}", pid):
        raise ValueError("bad playlist id")
    out = subprocess.run(["curl", "-s", "-L", "-m", "30", "-A", "Mozilla/5.0",
                          "https://open.spotify.com/embed/playlist/" + pid], capture_output=True).stdout
    html = out.decode("utf-8", "replace")
    m = re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', html, re.S)
    if not m:
        return None
    props = json.loads(m.group(1)).get("props", {}).get("pageProps", {})
    ent = (props.get("state") or {}).get("data", {}).get("entity")
    if not ent:
        return None
    acts, songs = [], 0
    for t in ent.get("trackList", []):
        songs += 1
        for a in (t.get("subtitle") or "").split(SEP):
            a = a.strip()
            if a and a not in acts:
                acts.append(a)
    return {"songs_read": songs, "acts": acts}


def fetch():
    data = {"read": datetime.date.today().isoformat(),
            "source": "open.spotify.com/embed/playlist/<id>, public page, first 100 songs only",
            "playlists": {}}
    for r in page_rows():
        got = None
        for _ in range(2):
            got = read_playlist(r["playlist_id"])
            if got:
                break
            time.sleep(2)
        entry = dict(r)
        entry.update(got or {"songs_read": 0, "acts": [], "error": "page gave no track list"})
        data["playlists"][r["id"]] = entry
        print(r["id"], entry["songs_read"], "songs,", len(entry["acts"]), "acts", "" if got else "FAILED")
        time.sleep(0.4)
    json.dump(data, open(ACTS, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def key(a):
    return a.casefold().strip()


def overlap(ticks):
    """Return (approved acts {key: [name, [list ids]]}, rows for every unticked playlist)."""
    pl = json.load(open(ACTS, encoding="utf-8"))["playlists"]
    heard, crossed = {}, set()
    for pid, v in ticks.items():
        if pid not in pl:
            continue
        for a in pl[pid]["acts"]:
            if v == "V":
                heard.setdefault(key(a), [a, []])[1].append(pid)
            elif v == "X":
                crossed.add(key(a))
    rows = []
    for pid, p in pl.items():
        if ticks.get(pid) in ("V", "X") or not p["acts"]:
            continue
        known = [a for a in p["acts"] if key(a) in heard]
        new = [a for a in p["acts"] if key(a) not in heard]
        x = [a for a in p["acts"] if key(a) in crossed]
        n = len(p["acts"])
        rows.append({"id": pid, "name": p["name"], "acts": n, "known": len(known),
                     "share": int(100 * len(known) / n + 0.5), "x_share": int(100 * len(x) / n + 0.5), "new": new})
    return heard, rows


def seed(ticks_file):
    ticks = json.load(open(ticks_file, encoding="utf-8"))
    pl = json.load(open(ACTS, encoding="utf-8"))["playlists"]
    heard, rows = overlap(ticks)
    ok = [p for p, v in ticks.items() if v == "V" and p in pl]
    lines = ["# Approved acts from the playlist listening page", "",
             "Written by `playlist_overlap.py seed` on %s. Source: Amir's V ticks on the phone page" % datetime.date.today().isoformat(),
             "and the acts read from Spotify's public playlist pages (first 100 songs of each list).",
             "An act is here because it sits on a playlist Amir approved. He did not approve each act one by one.",
             "No genre tag is given here: the acts carry no tag of ours and no Spotify tag was read.", "",
             "Approved playlists: %d. Acts: %d." % (len(ok), len(heard)), ""]
    for p in ok:
        lines.append("- %s (%s)" % (pl[p]["name"], p))
    if heard:
        lines += ["", "| Act | On approved lists | Which |", "|---|---|---|"]
        for k, (name, ids) in sorted(heard.items(), key=lambda kv: (-len(kv[1][1]), kv[0])):
            lines.append("| %s | %d | %s |" % (name.replace("|", "/"), len(ids), ", ".join(ids)))
    else:
        lines += ["", "No playlist is approved yet, so there is no act to list."]
    open(SEED, "w", encoding="utf-8").write("\n".join(lines) + "\n")
    for r in sorted(rows, key=lambda r: -r["share"]):
        tag = "SKIP" if r["share"] >= SKIP else ("NEW ONLY" if r["share"] >= SOME else "")
        print("%3d%%  x%3d%%  %-8s %s (%d of %d acts) | new: %s" % (
            r["share"], r["x_share"], tag, r["name"][:44], r["known"], r["acts"], ", ".join(r["new"][:5])))


def page():
    pl = json.load(open(ACTS, encoding="utf-8"))
    names, idx, per = [], {}, {}
    for pid, p in pl["playlists"].items():
        ids = []
        for a in p["acts"]:
            k = key(a)
            if k not in idx:
                idx[k] = len(names)
                names.append(a)
            ids.append(idx[k])
        per[pid] = ids
    block = "/*ACTS-START*/\nconst ACT=%s;\nconst PA=%s;\nconst ACTS_READ=%s;\n/*ACTS-END*/" % (
        json.dumps(names, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/"),
        json.dumps(per, separators=(",", ":")), json.dumps(pl["read"]))
    html = open(PAGE, encoding="utf-8").read()
    a, b = html.index("/*ACTS-START*/"), html.index("/*ACTS-END*/") + len("/*ACTS-END*/")
    open(PAGE, "w", encoding="utf-8").write(html[:a] + block + html[b:])
    print("acts in page:", len(names), "playlists:", len(per))


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "fetch":
        fetch()
    elif cmd == "page":
        page()
    elif cmd == "seed" and len(sys.argv) > 2:
        seed(sys.argv[2])
    else:
        print(__doc__)
