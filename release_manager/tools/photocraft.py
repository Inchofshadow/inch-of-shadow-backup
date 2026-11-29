"""
release_manager/tools/photocraft.py
-----------------------------------
PhotoCraft connector (System 91 Plan A, plans/psd-export-plan-2026-11-24.md): builds a layered PSD from
PNG pieces with `photocraft-cli run --new ... --cmd ... --out ...`.

    run(input_dir, recipe) -> output_path

recipe = {
    "out": "artwork/edits/<release>/photocraft/<name>.psd",   # relative to the project, must not exist yet
    "px": 3000,                                               # square canvas
    "blocks": [                                               # bottom to top; a block with a name becomes a group
        {"group": "Picture", "layers": [
            {"file": "bg.png", "name": "Background", "opacity": 1.0, "blend": "normal", "visible": True},
            ...]},
        {"group": "Text", "layers": [
            {"text": "HALF\rTHE\rNIGHT", "name": "Title", "x": 1197.9, "y": 1129.6, "font": "BarlowCondensed-ExtraBold",
             "size": 255.3, "color": "#e2d6bc", "tracking": 0, "leading": 260.1, "align": "left"},
            ...]},
        {"group": None, "layers": [...]},                     # loose layers on top (the finish)
    ],
}

Fixed argument list, never a shell, 120 s time limit, every path checked to sit inside the project.
No AI command is ever sent (only place / rename / props / select / group / type).
"""

from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path

APP = Path("/Applications/PhotoCraft.app")
CLI = APP / "Contents" / "MacOS" / "photocraft-cli"
TIMEOUT = 120
SIZES = (3000, 4000)
MAX_LAYERS = 40
BLENDS = {"normal": "Normal", "softlight": "Soft Light", "screen": "Screen", "overlay": "Overlay"}
ALIGNS = ("left", "center", "right")
_NAME = re.compile(r"[A-Za-z0-9 .,:%+()'&-]{1,80}")
_FILE = re.compile(r"[a-z0-9_-]{1,40}\.png")
_FONT = re.compile(r"[A-Za-z0-9-]{1,63}")
_COLOR = re.compile(r"#[0-9a-f]{6}")


class PhotoCraftError(RuntimeError):
    """PhotoCraft ran but did not give a file (bad exit, time limit, no output)."""


class PhotoCraftMissing(PhotoCraftError):
    """The app (its command line tool) is not on this Mac."""


def cli_path(cli: Path | None = None) -> Path | None:
    p = Path(cli) if cli else CLI
    return p if p.is_file() else None


def available(cli: Path | None = None) -> bool:
    return cli_path(cli) is not None


def version(cli: Path | None = None, timeout: int = 10) -> str:
    p = cli_path(cli)
    if p is None:
        raise PhotoCraftMissing("PhotoCraft not installed")
    r = subprocess.run([str(p), "--version"], capture_output=True, text=True, timeout=timeout)
    return (r.stdout or "").strip()[:80]


def _inside(path: Path, root: Path) -> Path:
    """The resolved path, if it sits inside root (no .., no symlink out); else ValueError."""
    rp, rr = Path(path).resolve(), Path(root).resolve()
    if rp != rr and rr not in rp.parents:
        raise ValueError("path outside the project: %s" % path)
    return rp


def _num(v, lo, hi, what):
    if not isinstance(v, (int, float)) or isinstance(v, bool) or not lo <= v <= hi or v != v:
        raise ValueError("bad " + what)
    return round(float(v), 3)


def _j(d: dict) -> str:
    return json.dumps(d, ensure_ascii=False, separators=(",", ":"))


def build_argv(input_dir: Path, recipe: dict, project_root: Path, cli: Path | None = None) -> tuple[list, Path]:
    """The exact argument list for photocraft-cli, and the output path. Checks every value; ValueError when one is bad."""
    root = Path(project_root).resolve()
    ind = _inside(input_dir, root)
    if not ind.is_dir():
        raise ValueError("no input folder")
    px = recipe.get("px")
    if px not in SIZES:
        raise ValueError("bad size")
    out_rel = str(recipe.get("out") or "")
    out = _inside(root / out_rel, root / "artwork")
    if out.suffix != ".psd" or out.exists():
        raise ValueError("bad output file (must be a new .psd under artwork/)")
    blocks = recipe.get("blocks")
    if not isinstance(blocks, list) or not blocks:
        raise ValueError("no layers")
    exe = cli_path(cli)
    if exe is None:
        raise PhotoCraftMissing("PhotoCraft not installed")
    argv = [str(exe), "run", "--new", _j({"width": px, "height": px, "background": "transparent", "resolution": 72, "name": out.stem[:60]})]
    names, n, first = set(), 0, True

    def cmd(cid, params):
        argv.extend(["--cmd", cid, "--params", _j(params)])

    for b in blocks:
        layers = b.get("layers") if isinstance(b, dict) else None
        if not isinstance(layers, list) or not layers:
            raise ValueError("empty block")
        group = b.get("group")
        if group is not None and (not isinstance(group, str) or not _NAME.fullmatch(group) or group in names):
            raise ValueError("bad group name")
        block_names = []
        for ly in layers:
            if not isinstance(ly, dict):
                raise ValueError("bad layer")
            name = ly.get("name")
            if not isinstance(name, str) or not _NAME.fullmatch(name) or name in names or name == "Layer 1":
                raise ValueError("bad layer name")
            names.add(name)
            n += 1
            if n > MAX_LAYERS:
                raise ValueError("too many layers")
            if "file" in ly:
                fn = ly.get("file")
                if not isinstance(fn, str) or not _FILE.fullmatch(fn):
                    raise ValueError("bad layer file")
                fp = _inside(ind / fn, ind)
                if not fp.is_file():
                    raise ValueError("missing layer file " + fn)
                blend = BLENDS.get(ly.get("blend", "normal"))
                if blend is None:
                    raise ValueError("bad blend")
                props = {"name": name, "opacity": _num(ly.get("opacity", 1.0), 0.0, 1.0, "opacity"), "blend": blend,
                         "visible": bool(ly.get("visible", True))}
                cmd("file.placeEmbedded", {"path": str(fp), "smartObject": False, "scale": 100})
                cmd("layer.setProps", props)
                if first:   # a new transparent document starts with an empty "Layer 1": the first piece replaces it
                    cmd("layer.select", {"name": "Layer 1"})
                    cmd("layer.delete", {})
                    cmd("layer.select", {"name": name})
                    first = False
            elif "text" in ly:
                if first:
                    raise ValueError("the bottom layer must be a picture")
                text = ly.get("text")
                if not isinstance(text, str) or not 0 < len(text) <= 200 or any(ord(ch) < 32 and ch != "\r" for ch in text):
                    raise ValueError("bad text")
                font, color, align = ly.get("font"), ly.get("color"), ly.get("align", "left")
                if font is not None and (not isinstance(font, str) or not _FONT.fullmatch(font)):
                    raise ValueError("bad font")
                if not isinstance(color, str) or not _COLOR.fullmatch(color) or align not in ALIGNS:
                    raise ValueError("bad text style")
                p = {"x": _num(ly.get("x"), -2 * px, 3 * px, "text x"), "y": _num(ly.get("y"), -2 * px, 3 * px, "text y"),
                     "text": text, "name": name, "align": align, "size": _num(ly.get("size"), 1, px, "text size"), "color": color,
                     "tracking": _num(ly.get("tracking", 0), -1000, 2000, "tracking")}
                if font:
                    p["font"] = font
                if ly.get("leading") is not None:
                    p["leading"] = _num(ly.get("leading"), 1, 2 * px, "leading")
                cmd("type.create", p)
                if ly.get("visible") is False:
                    cmd("layer.setProps", {"visible": False})
            else:
                raise ValueError("bad layer")
            block_names.append(name)
        if group:
            cmd("layer.select", {"name": block_names[0]})
            if len(block_names) > 1:
                cmd("layer.select", {"name": block_names[-1], "mode": "range"})
            cmd("layer.groupLayers", {"name": group})
            names.add(group)
    argv.extend(["--out", str(out)])
    return argv, out


def run(input_dir: Path, recipe: dict, project_root: Path | None = None, cli: Path | None = None, timeout: int = TIMEOUT) -> Path:
    """Build the PSD. Returns its path; PhotoCraftMissing / PhotoCraftError / ValueError otherwise."""
    if project_root is None:
        from release_manager.paths import repo_root
        project_root = repo_root()
    argv, out = build_argv(Path(input_dir), recipe, Path(project_root), cli)
    out.parent.mkdir(parents=True, exist_ok=True)
    try:
        r = subprocess.run(argv, capture_output=True, text=True, timeout=timeout, cwd=str(Path(input_dir).resolve()))
    except subprocess.TimeoutExpired:
        raise PhotoCraftError("PhotoCraft took longer than %d s" % timeout)
    except OSError as exc:
        raise PhotoCraftMissing("PhotoCraft could not start: %s" % exc)
    if r.returncode != 0 or not out.is_file():
        tail = "\n".join(((r.stderr or "") + (r.stdout or "")).strip().splitlines()[-4:])
        raise PhotoCraftError("PhotoCraft failed: " + tail[:400])
    return out
