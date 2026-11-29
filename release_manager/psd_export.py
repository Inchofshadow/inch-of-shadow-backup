"""
release_manager/psd_export.py
-----------------------------
System 91 Plan A (plans/psd-export-plan-2026-11-24.md): "Save as PSD" on the Layout page.

The page paints every piece of the cover on its own see-through PNG (same maths as the picture it shows) and
posts them with a settings JSON. Here: check the upload (PNG only, known layer names, size cap, the layout
through playground._clean_layout), name the layers, work out each layer's opacity and blend from the layout
(the same numbers render() uses), let PhotoCraft build the PSD, write a JSON note beside it, and move the
scratch pieces to the Trash. Nothing existing is overwritten; his keeps, picks and art files never change.
"""

from __future__ import annotations

import json
import re
import shutil
import struct
from datetime import datetime
from io import BytesIO
from pathlib import Path

from release_manager import playground as _pg
from release_manager.tools import photocraft

# the pieces the page may send, bottom to top (the page's own drawing order); anything else is refused
PICTURE = ["bg", "hill", "moon", "owl", "newtree", "trees", "stars", "line", "fx0", "fx1", "fx2", "fx3", "fx4", "moonlight", "rim"]
TEXT_PIX = ["tshadow", "tgrain", "tpix"]
FINISH = ["corners", "cornersgrain", "grain"]
KEYS = PICTURE + TEXT_PIX + FINISH
NAMES = {"bg": "Background", "hill": "Hill", "moon": "Moon", "owl": "Owl", "newtree": "New tree", "trees": "Trees", "stars": "Stars",
         "line": "Line", "moonlight": "Moonlight", "rim": "Rim light", "tshadow": "Text shadow", "tgrain": "Text grain",
         "tpix": "Title + name as pixels", "corners": "Corners", "cornersgrain": "Corners grain", "grain": "Grain"}
WHERE = {"all": "whole picture", "trees": "trees", "moon": "moon + owl", "hill": "hill", "notmoon": "all but the moon"}
MAX_FILE = 80_000_000      # one 4000 px PNG of pure grain is about 50 MB
MAX_TOTAL = 700_000_000
TEXTCOL = {"cream": "#e9dfc9", "ivory": "#e2d6bc", "red": "#c12613", "gold": "#daaf60", "purple": "#44214c", "black": "#0b0a09"}   # the page's TEXTCOL
ARTIST = "Inch of Shadow"

# the page's title / name faces: macOS faces by their PostScript name (its local() names); the free files are read
SYSTEM_PS = {"futura": "Futura-CondensedExtraBold", "futuram": "Futura-CondensedMedium", "avenirc": "AvenirNextCondensed-Heavy",
             "helvc": "HelveticaNeue-CondensedBlack", "din": "DINCondensed-Bold", "impact": "Impact", "gillub": "GillSans-UltraBold",
             "rockwell": "Rockwell-Bold", "bodoni": "BodoniSvtyTwoITCTT-Bold", "futuramd": "Futura-Medium", "avenir": "AvenirNext-Medium",
             "gill": "GillSans", "optima": "Optima-Regular", "copper": "Copperplate", "didot": "Didot", "dinalt": "DINAlternate-Bold"}
NAME_FONT_FILES = {"marcellus": "release_manager/static/fonts/Marcellus-Regular.ttf"}


def ps_name_of_file(path: Path) -> str | None:
    """PostScript name (name id 6) of a .ttf / .otf, read from its name table. None if it cannot be read."""
    try:
        data = Path(path).read_bytes()
        base = 0
        if data[:4] == b"ttcf":
            base = struct.unpack(">I", data[12:16])[0]
        num = struct.unpack(">H", data[base + 4:base + 6])[0]
        for i in range(num):
            rec = base + 12 + 16 * i
            if data[rec:rec + 4] == b"name":
                off = struct.unpack(">I", data[rec + 8:rec + 12])[0]
                count, soff = struct.unpack(">HH", data[off + 2:off + 6])
                best = None
                for j in range(count):
                    pid, eid, lid, nid, ln, so = struct.unpack(">HHHHHH", data[off + 6 + 12 * j:off + 18 + 12 * j])
                    if nid != 6:
                        continue
                    raw = data[off + soff + so:off + soff + so + ln]
                    s = raw.decode("utf-16-be", "ignore") if pid in (0, 3) else raw.decode("latin-1", "ignore")
                    if s and (best is None or pid == 3):
                        best = s
                return best if best and re.fullmatch(r"[A-Za-z0-9-]{1,63}", best) else None
    except (OSError, struct.error, IndexError):
        return None
    return None


def font_ps(project_root: Path, key: str) -> str | None:
    if key in SYSTEM_PS:
        return SYSTEM_PS[key]
    p = _pg.layout_font_path(project_root, key)
    if p is None and key in NAME_FONT_FILES:
        p = project_root / NAME_FONT_FILES[key]
    return ps_name_of_file(p) if p is not None and p.is_file() else None


def release_dir(project_root: Path, slug: str) -> Path:
    """artwork/edits/<release>/: Half the Night keeps its htn-noir folder from the cover round."""
    if not _pg.SLUG.fullmatch(slug or ""):
        raise ValueError("bad slug")
    return project_root / "artwork" / "edits" / ("htn-noir" if slug == "pinocchio-single" else slug)


def mix_of(layout: dict, plain: bool) -> list:
    """The page's mixOf() on a cleaned layout: [(look, wet 0..100, where)], only effects with wet > 0."""
    out = []
    for t in [x for x in (layout.get("fxmix") or "").split(";") if x][:5]:
        a = t.split(":")
        w = max(0, min(100, int(a[1]) if len(a) > 1 and a[1].isdigit() else 0))
        where = a[2] if len(a) > 2 and a[2] in WHERE and not plain else "all"
        if a[0] and w > 0:
            out.append((a[0], w, where))
    return out


def fx_opacities(mix: list) -> list:
    """Layer opacity per effect. Over parts (any effect with a where): each at its Wet, as render() draws them.
    All over the whole picture: render() mixes picture and effects by shares (scaled down past 100%); stacked
    normal layers give the same picture when layer k has opacity w_k / (1 - sum of the shares above it)."""
    if any(m[2] != "all" for m in mix):
        return [m[1] / 100 for m in mix]
    w = [m[1] / 100 for m in mix]
    tot = sum(w)
    if tot > 1:
        w = [x / tot for x in w]
    ops, above = [0.0] * len(w), 0.0
    for i in range(len(w) - 1, -1, -1):
        ops[i] = min(1.0, w[i] / (1 - above)) if above < 1 else 1.0
        above += w[i]
    return ops


def _png(data: bytes, px: int):
    from PIL import Image
    if not data or len(data) > MAX_FILE or data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG")
    try:
        im = Image.open(BytesIO(data))
        im.verify()
        im = Image.open(BytesIO(data))
    except Exception:
        raise ValueError("not a PNG")
    if im.format != "PNG" or im.size != (px, px):
        raise ValueError("each layer must be a %d x %d px PNG" % (px, px))
    return im


def _text_nums(t, px: int, what: str) -> dict:
    if not isinstance(t, dict):
        raise ValueError("bad " + what)
    out = {}
    for k, lo, hi in (("x", -2 * px, 3 * px), ("y", -2 * px, 3 * px), ("size", 1, px), ("leading", 1, 2 * px)):
        if k == "leading" and what == "name":
            continue
        v = t.get(k)
        if not isinstance(v, (int, float)) or isinstance(v, bool) or v != v or not lo <= v <= hi:
            raise ValueError("bad %s %s" % (what, k))
        out[k] = float(v)
    return out


def check_upload(project_root: Path, slug: str, rel: dict, settings_raw: str, files: dict) -> dict:
    """Everything the page sent, checked. files = {key: bytes}. Returns the plan for the PSD; ValueError if anything is off."""
    try:
        s = json.loads(settings_raw or "")
    except (TypeError, ValueError):
        raise ValueError("bad settings")
    if not isinstance(s, dict):
        raise ValueError("bad settings")
    px = s.get("px")
    if px not in photocraft.SIZES:
        raise ValueError("size must be 3000 or 4000 px")
    layout = _pg._clean_layout(s.get("layout"))
    kid = s.get("keep")
    if kid is not None:
        if not isinstance(kid, int) or isinstance(kid, bool):
            raise ValueError("bad keep id")
        k = next((x for x in _pg.layouts_kept(project_root, slug) if x.get("id") == kid), None)
        if k is None or not _pg._same_layout(k, layout):
            raise ValueError("that keep is not the layout sent")
    unknown = sorted(set(files) - set(KEYS))
    if unknown:
        raise ValueError("unknown layer " + unknown[0])
    if sum(len(b) for b in files.values()) > MAX_TOTAL:
        raise ValueError("upload too big")
    plain = not _pg.colours_kept(project_root, slug)
    mix = mix_of(layout, plain)
    expect = {"fx%d" % i for i in range(len(mix))}
    allowed = {"bg", "tpix"} | expect | ({"hill", "moon", "owl", "newtree", "trees", "stars", "line"} if not plain else set())
    allowed |= {"moonlight"} if layout["hglow"] > 0 and not plain else set()
    allowed |= {"rim"} if layout["rim"] > 0 else set()
    allowed |= {"tshadow"} if layout["tshadow"] else set()
    allowed |= {"tgrain"} if layout["tgrain"] else set()
    allowed |= {"corners", "cornersgrain"} if layout["fcorner"] > 0 else set()
    allowed |= {"grain"} if layout["fgrain"] > 0 else set()
    extra = sorted(set(files) - allowed, key=KEYS.index)
    if extra:
        raise ValueError("layer %s does not fit these settings" % extra[0])
    need = {"bg", "tpix"} | expect
    need |= {"corners", "cornersgrain"} if layout["fcorner"] > 0 else set()
    need |= {"grain"} if layout["fgrain"] > 0 else set()
    need |= {"rim"} if layout["rim"] > 0 else set()
    need |= {"tshadow"} if layout["tshadow"] else set()
    need |= {"tgrain"} if layout["tgrain"] else set()
    missing = sorted(need - set(files), key=KEYS.index)
    if missing:
        raise ValueError("layer %s is missing" % missing[0])
    for k, b in files.items():
        _png(b, px)
    text = s.get("text") if isinstance(s.get("text"), dict) else {}
    title = _text_nums(text.get("title"), px, "title")
    lines = (text.get("title") or {}).get("lines")
    want = _pg.cover_title(rel)
    if not isinstance(lines, list) or not 1 <= len(lines) <= 3 or not all(isinstance(x, str) for x in lines) \
            or " ".join(" ".join(lines).split()) != " ".join(want.split()):
        raise ValueError("the title lines are not the cover title")
    name = _text_nums(text.get("name"), px, "name") if layout["name"] else None
    return {"px": px, "layout": layout, "keep": kid, "mix": mix, "plain": plain, "files": files,
            "title": dict(title, lines=lines), "name": name}


def recipe_for(project_root: Path, plan: dict, out_rel: str) -> tuple[dict, dict]:
    """The PhotoCraft recipe (bottom to top) and the fonts used. Picture group, Text group, the finish on top
    (grain and corners go over the text too, as on the page)."""
    lay, files, looks = plan["layout"], plan["files"], {x["key"]: x["name"] for x in _pg.looks()}
    ops = fx_opacities(plan["mix"])

    def pic(k, opacity=1.0, blend="normal", name=None, visible=True):
        return {"file": k + ".png", "name": name or NAMES[k], "opacity": round(opacity, 4), "blend": blend, "visible": visible}

    picture = []
    for k in PICTURE:
        if k not in files:
            continue
        if k.startswith("fx"):
            i = int(k[2:])
            look, w, where = plan["mix"][i]
            nm = "Effect %d %s %d%% %s" % (i + 1, re.sub(r"[^A-Za-z0-9 .,()&+-]", "", looks.get(look, look))[:30], w, WHERE[where])
            picture.append(pic(k, ops[i], name=nm))
        elif k == "moonlight":
            picture.append(pic(k, 1.0, "softlight"))
        elif k == "rim":
            picture.append(pic(k, lay["rim"], "screen"))
        else:
            picture.append(pic(k))
    fonts = {"title": font_ps(project_root, lay["font"]), "name": font_ps(project_root, lay["nfont"]) if plan["name"] else None}
    t = plan["title"]
    text = []
    if "tshadow" in files:
        text.append(pic("tshadow"))
    text.append({"text": "\r".join(t["lines"]), "name": "Title", "x": t["x"], "y": t["y"], "size": t["size"], "leading": t["leading"],
                 "font": fonts["title"], "color": TEXTCOL.get(lay["color"], TEXTCOL["cream"]), "tracking": round(lay["track"] * 1000, 2),
                 "align": lay["align"]})
    if plan["name"]:
        n = plan["name"]
        text.append({"text": ARTIST, "name": "Artist name", "x": n["x"], "y": n["y"], "size": n["size"], "font": fonts["name"],
                     "color": TEXTCOL.get(lay["ncolor"]) or TEXTCOL.get(lay["color"]) or TEXTCOL["cream"],
                     "tracking": round(lay["ntrack"] * 1000, 2), "align": "left"})
    if "tgrain" in files:
        text.append(pic("tgrain"))
    text.append(pic("tpix", visible=False))   # the safety copy: the text exactly as the page drew it, hidden
    finish = []
    if "corners" in files:
        finish += [pic("corners"), pic("cornersgrain", 0.7 * lay["fcorner"], "overlay")]
    if "grain" in files:
        finish.append(pic("grain", 0.6 * lay["fgrain"], "overlay"))
    blocks = [{"group": "Picture", "layers": picture}, {"group": "Text", "layers": text}]
    if finish:
        blocks.append({"group": None, "layers": finish})
    return {"out": out_rel, "px": plan["px"], "blocks": blocks}, fonts


def out_path(project_root: Path, slug: str, kid, day: str) -> Path:
    d = release_dir(project_root, slug) / "photocraft"
    stem = "%s-%s-%s" % (slug, ("keep%d" % kid) if kid else "now", day)
    p, n = d / (stem + ".psd"), 2
    while p.exists() or p.with_suffix(".json").exists():
        p, n = d / ("%s-%d.psd" % (stem, n)), n + 1
        if n > 99:
            raise ValueError("too many PSDs today")
    return p


def to_trash(path: Path, trash: Path | None = None) -> Path | None:
    """Scratch folder to the Trash (never rm)."""
    trash = Path(trash) if trash else Path.home() / ".Trash"
    if not Path(path).exists():
        return None
    dest, n = trash / Path(path).name, 2
    while dest.exists():
        dest, n = trash / ("%s-%d" % (Path(path).name, n)), n + 1
    shutil.move(str(path), str(dest))
    return dest


def save_psd(project_root: Path, slug: str, rel: dict, settings_raw: str, files: dict, now: datetime | None = None,
             cli: Path | None = None, trash: Path | None = None, timeout: int = photocraft.TIMEOUT) -> dict:
    """Check, build, note. Returns {"file", "note", "layers"} (paths relative to the project)."""
    root = Path(project_root)
    plan = check_upload(root, slug, rel, settings_raw, files)
    if not photocraft.available(cli):
        raise photocraft.PhotoCraftMissing("PhotoCraft not installed")
    now = now or datetime.now()
    out = out_path(root, slug, plan["keep"], now.strftime("%Y-%m-%d"))
    out.parent.mkdir(parents=True, exist_ok=True)
    scratch = out.parent / (".scratch-%s-%s" % (out.stem, now.strftime("%H%M%S")))
    scratch.mkdir()
    try:
        for k, b in files.items():
            (scratch / (k + ".png")).write_bytes(b)
        recipe, fonts = recipe_for(root, plan, str(out.relative_to(root)))
        made = photocraft.run(scratch, recipe, root, cli=cli, timeout=timeout)
    except photocraft.PhotoCraftError:
        to_trash(out, trash)   # a half-written file from a failed or timed-out run (no-op when there is none)
        raise
    finally:
        to_trash(scratch, trash)
    names = [ly["name"] for b in recipe["blocks"] for ly in b["layers"]]
    try:
        ver = photocraft.version(cli)
    except Exception:
        ver = "unknown"
    note = {"tool": "PhotoCraft", "version": ver, "made": now.isoformat(timespec="seconds"), "release": slug,
            "keep": plan["keep"], "px": plan["px"], "file": made.name, "groups": [b["group"] for b in recipe["blocks"] if b["group"]],
            "layers_bottom_to_top": names, "fonts": fonts, "live_text": {"Title": " / ".join(plan["title"]["lines"]), "Artist name": ARTIST if plan["name"] else None},
            "settings": plan["layout"], "plan": "plans/psd-export-plan-2026-11-24.md"}
    note_path = made.with_suffix(".json")
    note_path.write_text(json.dumps(note, indent=1, ensure_ascii=False))
    return {"file": str(made.relative_to(root)), "note": str(note_path.relative_to(root)), "layers": len(names)}
