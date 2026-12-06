"""Build an MPC 2.x drum program (.xpm) from a folder of one-shot WAVs.

Method: start from a REAL Akai drum program (template), keep its file layout,
reset every pad to the template's empty-pad defaults, strip effects, then put
one sample on layer 1 of pads 1..N. The WAVs are COPIED next to the .xpm
(MPC finds samples by name in the program's folder). Originals are never touched.

Usage (dry run first, then --run):
  python3 -I build_xpm.py --template T.xpm --src DIR --name "CC Snares 1" --out DIR [--run]

Verification is Amir loading it on the MPC and the pads playing. Valid XML proves nothing.
"""
import argparse
import re
import shutil
import subprocess
import sys
import wave
from pathlib import Path
from xml.sax.saxutils import escape

MAX_PADS = 128
FFPROBE = Path.home() / ".local/bin/ffprobe"


def frames(path: Path) -> int:
    try:
        with wave.open(str(path)) as w:
            return w.getnframes()
    except Exception:
        out = subprocess.run(
            [str(FFPROBE), "-v", "error", "-select_streams", "a:0", "-count_packets",
             "-show_entries", "stream=duration_ts", "-of", "csv=p=0", str(path)],
            capture_output=True, text=True, check=True).stdout.strip()
        return int(out.split(",")[0])


def build(template: str, name: str, samples: list) -> str:
    t = template
    # program name
    t = re.sub(r"<ProgramName>.*?</ProgramName>", f"<ProgramName>{escape(name)}</ProgramName>", t, count=1)
    # program-level part (between pad JSON and <Instruments>): drop inserts, default volume
    a = t.find("</ProgramPads-v2.10>")
    b = t.find("<Instruments>")
    head = t[a:b]
    head = re.sub(r"\s*<Insert\d>.*?</Insert\d>", "", head, flags=re.S)
    head = re.sub(r"<InsertEnable(\d)>True</InsertEnable\1>", r"<InsertEnable\1>False</InsertEnable\1>", head)
    head = re.sub(r"<Volume>[^<]*</Volume>", "<Volume>0.707946</Volume>", head, count=1)
    t = t[:a] + head + t[b:]

    blocks = re.findall(r'<Instrument number="\d+">.*?</Instrument>', t, re.S)
    if len(blocks) != MAX_PADS:
        sys.exit(f"template has {len(blocks)} instruments, expected {MAX_PADS}")
    empty = blocks[-1]  # pad 128: template's untouched defaults
    if re.search(r"<SampleName>[^<]+</SampleName>", empty) or "<Insert1>" in empty:
        sys.exit("template pad 128 is not empty; pick another template")

    new_blocks = []
    for i in range(MAX_PADS):
        blk = empty.replace('<Instrument number="128">', f'<Instrument number="{i + 1}">', 1)
        if i < len(samples):
            stem, n = samples[i]
            def fill(m):
                layer = m.group(0)
                layer = layer.replace("<SampleName></SampleName>", f"<SampleName>{escape(stem)}</SampleName>", 1)
                layer = re.sub(r"<SliceEnd>[^<]*</SliceEnd>", f"<SliceEnd>{n}</SliceEnd>", layer, count=1)
                return layer
            blk = re.sub(r'<Layer number="1">.*?</Layer>', fill, blk, count=1, flags=re.S)
        new_blocks.append(blk)

    start = t.find(blocks[0])
    end = t.find(blocks[-1]) + len(blocks[-1])
    return t[:start] + "\n      ".join(new_blocks) + t[end:]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--template", required=True)
    ap.add_argument("--src", required=True)
    ap.add_argument("--name", required=True)
    ap.add_argument("--out", required=True, help="parent folder; program goes in <out>/<name>/")
    ap.add_argument("--run", action="store_true")
    a = ap.parse_args()

    src = Path(a.src)
    wavs = sorted(p for p in src.iterdir() if p.suffix.lower() == ".wav" and not p.name.startswith("."))
    if not wavs:
        sys.exit("no WAVs in src")
    if len(wavs) > MAX_PADS:
        sys.exit(f"{len(wavs)} WAVs > {MAX_PADS} pads; split first")
    dest = Path(a.out) / a.name
    if dest.exists():
        sys.exit(f"{dest} exists; not overwriting")

    samples = [(p.stem, frames(p)) for p in wavs]
    print(f"program: {a.name}  pads: {len(samples)}  -> {dest}")
    for i, (stem, n) in enumerate(samples):
        bank = "ABCDEFGH"[i // 16]
        print(f"  {bank}{i % 16 + 1:02d}  {stem}  ({n} frames)")
    if not a.run:
        print("dry run: nothing written (add --run)")
        return

    template = Path(a.template).read_text(encoding="utf-8")
    xml = build(template, a.name, samples)
    dest.mkdir(parents=True)
    for p in wavs:
        shutil.copy2(p, dest / p.name)
    (dest / f"{a.name}.xpm").write_text(xml, encoding="utf-8")
    print(f"wrote {dest / (a.name + '.xpm')} + {len(wavs)} WAV copies")


if __name__ == "__main__":
    main()
