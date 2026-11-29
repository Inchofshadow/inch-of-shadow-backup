"""System 91 Plan A: Save as PSD on the Layout page (plans/psd-export-plan-2026-11-24.md).
The PhotoCraft connector (fixed argv, paths inside the project, missing app, time limit) and the upload checks.
A fake photocraft-cli (a tiny shell script) stands in for the app; the real app is never called here."""
import json
import os
from io import BytesIO
from pathlib import Path

import pytest
from PIL import Image

from release_manager import playground as pg
from release_manager import psd_export as px
from release_manager.paths import repo_root
from release_manager.tools import photocraft as pc

LAYOUT = {"save": 0, "lines": 3, "x": 0.4, "y": 0.3, "size": 0.08, "lead": 0.18, "track": 0.0, "nsize": 0.04, "mdx": 0.0,
          "mdy": 0.0, "ms": 1.0, "line": 2, "ntrack": 0.06, "ntx": 0.3, "nty": 0.6, "nts": 0.4, "fxw": 0, "os": 1.0,
          "font": "barlowc", "align": "left", "color": "ivory", "npos": "under", "nfont": "pirata", "ncolor": "ivory",
          "tree": "remove", "starset": "", "ntr": "none", "cols": "", "fx": "xerox", "fxmix": "xerox:25:notmoon;anaglyph:57:trees",
          "name": True, "owl": True, "stars": True, "flip": False, "nt": False, "ntf": False, "tgrain": True, "tshadow": False}
TEXT = {"title": {"lines": ["HALF", "THE", "NIGHT"], "x": 1200.0, "y": 1130.0, "size": 255.0, "leading": 260.0},
        "name": {"x": 1200.0, "y": 2100.0, "size": 126.0}}
FAKE = """#!/bin/sh
for a; do last=$a; done
case "$1" in --version) echo "photocraft-cli 0.0-test"; exit 0;; esac
printf '%s\\n' "$@" > "$(dirname "$last")/argv.txt"
: > "$last"
"""


def png(n=3000, colour=(0, 0, 0, 0)):
    b = BytesIO()
    Image.new("RGBA", (n, n), colour).save(b, "PNG")
    return b.getvalue()


@pytest.fixture
def fake_cli(tmp_path):
    p = tmp_path / "bin" / "photocraft-cli"
    p.parent.mkdir()
    p.write_text(FAKE)
    os.chmod(p, 0o755)
    return p


def recipe(out="artwork/edits/r/photocraft/a.psd"):
    return {"out": out, "px": 3000, "blocks": [
        {"group": "Picture", "layers": [{"file": "bg.png", "name": "Background"}, {"file": "moonlight.png", "name": "Moonlight", "blend": "softlight"}]},
        {"group": "Text", "layers": [{"text": "HALF\rTHE\rNIGHT", "name": "Title", "x": 10, "y": 20, "size": 200, "leading": 210,
                                      "font": "BarlowCondensed-ExtraBold", "color": "#e2d6bc", "tracking": 0, "align": "left"},
                                     {"file": "tpix.png", "name": "Title + name as pixels", "visible": False}]}]}


def pieces_dir(root, names=("bg", "moonlight", "tpix")):
    d = root / "artwork" / "scratch"
    d.mkdir(parents=True)
    for n in names:
        (d / (n + ".png")).write_bytes(png(8))
    return d


# --- connector ----------------------------------------------------------------------------------------
def test_connector_builds_a_fixed_argv(tmp_path, fake_cli):
    d = pieces_dir(tmp_path)
    argv, out = pc.build_argv(d, recipe(), tmp_path, cli=fake_cli)
    assert argv[:3] == [str(fake_cli), "run", "--new"] and argv[-2:] == ["--out", str(out)]
    assert json.loads(argv[3]) == {"width": 3000, "height": 3000, "background": "transparent", "resolution": 72, "name": "a"}
    cmds = [argv[i + 1] for i, a in enumerate(argv) if a == "--cmd"]
    assert cmds == ["file.placeEmbedded", "layer.setProps", "layer.select", "layer.delete", "layer.select",   # first piece replaces "Layer 1"
                    "file.placeEmbedded", "layer.setProps", "layer.select", "layer.select", "layer.groupLayers",
                    "type.create", "file.placeEmbedded", "layer.setProps", "layer.select", "layer.select", "layer.groupLayers"]
    params = [json.loads(argv[i + 1]) for i, a in enumerate(argv) if a == "--params"]
    assert params[0] == {"path": str((d / "bg.png").resolve()), "smartObject": False, "scale": 100}
    assert params[6]["blend"] == "Soft Light" and params[9] == {"name": "Picture"}
    t = params[10]
    assert t["text"] == "HALF\rTHE\rNIGHT" and t["font"] == "BarlowCondensed-ExtraBold" and t["leading"] == 210
    assert params[12]["visible"] is False and params[-1] == {"name": "Text"}
    assert all(isinstance(a, str) for a in argv)   # a list for subprocess, never a shell line


def test_connector_refuses_paths_outside_the_project(tmp_path, fake_cli):
    root = tmp_path / "proj"
    d = pieces_dir(root)
    outside = tmp_path / "elsewhere"
    outside.mkdir()
    with pytest.raises(ValueError, match="outside"):
        pc.build_argv(outside, recipe(), root, cli=fake_cli)                       # input folder outside
    with pytest.raises(ValueError, match="outside"):
        pc.build_argv(d, recipe("../../x.psd"), root, cli=fake_cli)               # output outside artwork/
    with pytest.raises(ValueError):
        pc.build_argv(d, recipe("releases/x.psd"), root, cli=fake_cli)            # inside the project, not under artwork/
    r = recipe()
    r["blocks"][0]["layers"][0]["file"] = "../bg.png"
    with pytest.raises(ValueError):
        pc.build_argv(d, r, root, cli=fake_cli)                                     # a piece outside the input folder
    (d / "link.png").symlink_to(outside / "x.png")
    r["blocks"][0]["layers"][0]["file"] = "link.png"
    with pytest.raises(ValueError):
        pc.build_argv(d, r, root, cli=fake_cli)                                     # a link pointing out
    (root / "artwork" / "edits" / "r" / "photocraft").mkdir(parents=True)
    (root / "artwork" / "edits" / "r" / "photocraft" / "a.psd").write_bytes(b"old")
    with pytest.raises(ValueError, match="new"):
        pc.build_argv(d, recipe(), root, cli=fake_cli)                              # never overwrite


def test_connector_refuses_bad_values(tmp_path, fake_cli):
    d = pieces_dir(tmp_path)
    for path, bad in ((("blocks", 0, "layers", 0, "blend"), "dissolve"), (("blocks", 0, "layers", 0, "name"), 'x"; rm -rf'),
                      (("blocks", 1, "layers", 0, "font"), "a b"), (("blocks", 1, "layers", 0, "color"), "red"), (("px",), 2000)):
        r = recipe()
        obj = r
        for k in path[:-1]:
            obj = obj[k]
        obj[path[-1]] = bad
        with pytest.raises(ValueError):
            pc.build_argv(d, r, tmp_path, cli=fake_cli)


def test_connector_reports_a_missing_app(tmp_path):
    d = pieces_dir(tmp_path)
    nowhere = tmp_path / "no" / "photocraft-cli"
    assert pc.available(nowhere) is False
    with pytest.raises(pc.PhotoCraftMissing):
        pc.build_argv(d, recipe(), tmp_path, cli=nowhere)
    with pytest.raises(pc.PhotoCraftMissing):
        pc.run(d, recipe(), tmp_path, cli=nowhere)


def test_connector_time_limit(tmp_path):
    d = pieces_dir(tmp_path)
    slow = tmp_path / "slow-cli"
    slow.write_text("#!/bin/sh\nsleep 5\n")
    os.chmod(slow, 0o755)
    with pytest.raises(pc.PhotoCraftError, match="longer than 1 s"):
        pc.run(d, recipe(), tmp_path, cli=slow, timeout=1)


def test_connector_runs_and_returns_the_new_file(tmp_path, fake_cli):
    d = pieces_dir(tmp_path)
    out = pc.run(d, recipe(), tmp_path, cli=fake_cli)
    assert out == (tmp_path / "artwork/edits/r/photocraft/a.psd").resolve() and out.is_file()
    assert pc.version(fake_cli) == "photocraft-cli 0.0-test"


# --- the numbers -----------------------------------------------------------------------------------------
def test_effect_opacities_match_the_page():
    assert px.fx_opacities([("xerox", 25, "notmoon"), ("anaglyph", 57, "trees")]) == [0.25, 0.57]
    # whole picture: stacked normal layers with these opacities = render()'s shares (picture 1 - sum, each effect its Wet)
    for mix in ([("a", 30, "all"), ("b", 50, "all")], [("a", 80, "all"), ("b", 70, "all"), ("c", 40, "all")]):
        ops = px.fx_opacities(mix)
        w = [m[1] / 100 for m in mix]
        k = 1 / sum(w) if sum(w) > 1 else 1
        share = [1.0] + [0.0] * len(mix)                   # picture, effect 1, effect 2, ...
        for i, o in enumerate(ops):
            share = [s * (1 - o) for s in share]
            share[i + 1] += o
        assert share[0] == pytest.approx(max(0, 1 - sum(w) * k))
        assert share[1:] == pytest.approx([x * k for x in w])


def test_mix_of_reads_the_layout_like_the_page():
    assert px.mix_of(LAYOUT, False) == [("xerox", 25, "notmoon"), ("anaglyph", 57, "trees")]
    assert px.mix_of(LAYOUT, True) == [("xerox", 25, "all"), ("anaglyph", 57, "all")]   # no layers: no parts
    assert px.mix_of(dict(LAYOUT, fxmix="xerox:0;grit:40:moon"), False) == [("grit", 40, "moon")]


def test_postscript_names_of_the_free_fonts():
    root = repo_root()
    f = root / "docs/brand/fonts/free/BarlowCondensed-ExtraBold.ttf"
    if not f.is_file():
        pytest.skip("font files not on this machine")
    assert px.ps_name_of_file(f) == "BarlowCondensed-ExtraBold"
    assert px.font_ps(root, "pirata") == "PirataOne-Regular"
    assert px.font_ps(root, "futura") == "Futura-CondensedExtraBold"
    assert px.font_ps(root, "nosuch") is None


# --- the route ------------------------------------------------------------------------------------------
@pytest.fixture
def client(tmp_path, monkeypatch, fake_cli):
    import release_manager.views.playground as vp
    from release_manager.webapp import app
    app.config["TESTING"] = True
    app.config["WTF_CSRF_ENABLED"] = False
    monkeypatch.setattr(vp, "PROJECT_ROOT", tmp_path)
    monkeypatch.setattr(vp, "load_release", lambda slug: {"slug": slug, "brand": {"playground": {"title": "HALF THE NIGHT"}}} if slug == "my-rel" else None)
    monkeypatch.setattr(pc, "CLI", fake_cli)
    trash = tmp_path / "Trash"
    trash.mkdir()
    real = px.to_trash
    monkeypatch.setattr(px, "to_trash", lambda p, t=None: real(p, trash))
    (tmp_path / "plans" / "playground-wall").mkdir(parents=True)
    (tmp_path / "plans" / "playground-wall" / "my-rel-colours.json").write_text(json.dumps({"kept": [{"pick": "el-x", "cols": {}}]}))
    with app.test_client() as c:
        yield c


def post(client, files, settings=None, **kw):
    s = settings if settings is not None else json.dumps(dict({"px": 3000, "keep": None, "layout": LAYOUT, "text": TEXT}, **kw))
    data = {"settings": s}
    for k, b in files.items():
        data[k] = (BytesIO(b), k + ".png")
    return client.post("/playground/my-rel/layout/psd", data=data, content_type="multipart/form-data")


GOOD = ("bg", "hill", "trees", "fx0", "fx1", "tgrain", "tpix")


def test_route_builds_the_psd_and_its_note(client, tmp_path):
    p = png()
    r = post(client, {k: p for k in GOOD})
    d = r.get_json()
    assert r.status_code == 200 and d["ok"], d
    assert d["file"].startswith("artwork/edits/my-rel/photocraft/my-rel-now-") and d["file"].endswith(".psd")
    assert (tmp_path / d["file"]).is_file()
    note = json.loads((tmp_path / d["note"]).read_text())
    names = note["layers_bottom_to_top"]
    assert names[:3] == ["Background", "Hill", "Trees"] and names[5:] == ["Title", "Artist name", "Text grain", "Title + name as pixels"]
    assert names[3].startswith("Effect 1 ") and names[3].endswith("25% all but the moon") and names[4].endswith("57% trees")
    assert note["groups"] == ["Picture", "Text"] and note["fonts"]["title"] in (None, "BarlowCondensed-ExtraBold")
    assert d["layers"] == 9
    argv = (tmp_path / "artwork/edits/my-rel/photocraft/argv.txt").read_text()
    assert "type.create" in argv and '"name":"Artist name"' in argv
    # the scratch pieces went to the Trash, nothing is left beside the PSD but the PSD, its note and the fake's argv
    left = sorted(x.name for x in (tmp_path / "artwork/edits/my-rel/photocraft").iterdir())
    assert len(left) == 3 and not any(x.startswith(".scratch") for x in left)
    assert any(x.name.startswith(".scratch") for x in (tmp_path / "Trash").iterdir())
    r2 = post(client, {k: p for k in GOOD}).get_json()                                 # same day: a new name, never an overwrite
    assert r2["ok"] and r2["file"] != d["file"]


FULL = {"bg": None, "fx0": None, "fx1": None, "tgrain": None, "tpix": None}   # every piece LAYOUT asks for


def less(*keys):
    return {k: v for k, v in FULL.items() if k not in keys}


@pytest.mark.parametrize("says,files,settings", [
    # each case is complete but for ONE fault, and must be refused for that reason
    ("not a PNG", dict(FULL, bg=b"GIF89a...."), None),
    ("not a PNG", dict(FULL, bg="jpeg"), None),
    ("3000 x 3000", dict(FULL, bg="small"), None),
    ("unknown layer evil", dict(FULL, evil=None), None),
    ("layer rim does not fit", dict(FULL, rim=None), None),
    ("layer tshadow does not fit", dict(FULL, tshadow=None), None),
    ("layer fx1 is missing", less("fx1"), None),
    ("layer tpix is missing", less("tpix"), None),
    ("layer tgrain is missing", less("tgrain"), None),
    ("layer bg is missing", less("bg"), None),
    ("bad x", FULL, {"layout": dict(LAYOUT, x=9)}),
    ("bad fxmix", FULL, {"layout": dict(LAYOUT, fxmix="x:1:y; rm -rf")}),
    ("3000 or 4000", FULL, {"px": 2000}),
    ("not the cover title", FULL, {"text": dict(TEXT, title=dict(TEXT["title"], lines=["HACKED"]))}),
    ("bad name x", FULL, {"text": dict(TEXT, name=dict(TEXT["name"], x="1"))}),
    ("bad title size", FULL, {"text": dict(TEXT, title=dict(TEXT["title"], size=float("inf")))}),
    ("bad name", FULL, {"text": {"title": TEXT["title"]}}),
    ("keep is not the layout", FULL, {"keep": 7}),
    ("bad settings", FULL, "not json"),
])
def test_route_refuses_bad_uploads(client, tmp_path, says, files, settings):
    good = png()
    jp = BytesIO()
    Image.new("RGB", (3000, 3000)).save(jp, "JPEG")
    sub = {None: good, "jpeg": jp.getvalue(), "small": png(1000)}
    f = {k: v if isinstance(v, bytes) else sub[v] for k, v in files.items()}
    if settings == "not json":
        r = post(client, f, settings="{nope")
    else:
        r = post(client, f, **(settings or {}))
    assert r.status_code == 400 and says in r.get_json()["error"], (says, r.get_json())
    d = tmp_path / "artwork" / "edits" / "my-rel" / "photocraft"
    assert not d.exists() or not list(d.iterdir())               # nothing written, no scratch left


def test_a_complete_upload_passes_so_each_refusal_above_is_its_own_fault(client):
    p = png()
    assert post(client, {k: p for k in FULL}).status_code == 200


def test_a_failed_or_slow_photocraft_leaves_no_half_file(client, tmp_path, monkeypatch):
    half = tmp_path / "bin" / "half-cli"
    half.write_text("#!/bin/sh\nfor a; do last=$a; done\ncase \"$1\" in --version) exit 0;; esac\nprintf half > \"$last\"\nexit 3\n")
    os.chmod(half, 0o755)
    monkeypatch.setattr(pc, "CLI", half)
    p = png()
    r = post(client, {k: p for k in FULL})
    assert r.status_code == 500 and "PhotoCraft failed" in r.get_json()["error"]
    d = tmp_path / "artwork" / "edits" / "my-rel" / "photocraft"
    assert list(d.iterdir()) == []                                # the half-written PSD and the scratch pieces are gone
    names = sorted(x.name for x in (tmp_path / "Trash").iterdir())
    assert any(n.endswith(".psd") for n in names) and any(n.startswith(".scratch") for n in names)   # in the Trash, not deleted


def test_the_note_survives_a_version_call_that_fails(client, tmp_path, monkeypatch):
    monkeypatch.setattr(pc, "version", lambda cli=None, timeout=10: (_ for _ in ()).throw(OSError("gone")))
    p = png()
    d = post(client, {k: p for k in FULL}).get_json()
    assert d["ok"] and json.loads((tmp_path / d["note"]).read_text())["version"] == "unknown"


# --- drift guards: the server repeats three small tables of the page; they must stay the same ------------------
TEMPLATE = (Path(__file__).resolve().parent.parent / "release_manager" / "templates" / "playground_layout.html").read_text()


def test_text_colours_are_the_pages():
    import re
    m = re.search(r"var TEXTCOL = \{([^}]*)\}", TEMPLATE)
    page = dict(re.findall(r"(\w+): '(#[0-9a-f]{6})'", m.group(1)))
    assert page == px.TEXTCOL


def test_system_font_names_are_the_pages_local_names():
    import re
    page = dict(re.findall(r"\{k: '(\w+)',[^}]*?src: 'local\(\"([^\"]+)\"\)", TEMPLATE))
    assert page and page == px.SYSTEM_PS
    served = set(re.findall(r"LF\('(\w+)'\)", TEMPLATE)) - {"k"}
    assert served <= set(pg.LAYOUT_FONT_FILES)                   # every served face has a file the PSD can read its name from


def test_part_names_are_the_pages():
    import re
    m = re.search(r"\{all: 'Whole picture', trees: 'Trees', moon: 'Moon \+ owl', hill: 'Hill', notmoon: 'All but the moon'\}", TEMPLATE)
    assert m and set(px.WHERE) == {"all", "trees", "moon", "hill", "notmoon"}


def test_route_and_button_when_photocraft_is_missing(client, tmp_path, monkeypatch):
    monkeypatch.setattr(pc, "CLI", tmp_path / "gone" / "photocraft-cli")
    r = post(client, {"bg": png(), "tpix": png()})
    assert r.status_code == 400 and r.get_json()["error"] == "PhotoCraft not installed"


def test_layout_page_shows_the_button_or_the_grey_note(tmp_path, monkeypatch, fake_cli):
    import release_manager.views.playground as vp
    from release_manager.webapp import app
    app.config["TESTING"] = True
    (tmp_path / "artwork" / "t").mkdir(parents=True)
    Image.new("RGB", (64, 48), (90, 60, 40)).save(tmp_path / "artwork" / "t" / "base.png")
    monkeypatch.setattr(vp, "PROJECT_ROOT", tmp_path)
    monkeypatch.setattr(vp, "load_release", lambda slug: {"slug": slug, "brand": {"playground": {"base": "artwork/t/base.png"}}})
    with app.test_client() as c:
        monkeypatch.setattr(pc, "CLI", fake_cli)
        html = c.get("/playground/r1/layout").get_data(as_text=True)
        assert 'id="psdsave"' in html and "PhotoCraft not installed" not in html
        monkeypatch.setattr(pc, "CLI", tmp_path / "gone")
        html = c.get("/playground/r1/layout").get_data(as_text=True)
        assert 'id="psdsave"' not in html and "PhotoCraft not installed" in html
