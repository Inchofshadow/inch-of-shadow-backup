"""Read a clock-test recording (.npz from measure_latency.py clock --save) and report, per input,
how late each hit lands against the 1/16 grid, block by block, to see if it drifts over time.

  .venv/bin/python -I analyze_clock.py recording.npz [--block 8]

A hit = the level jumps 15 dB within 4 ms and passes -50 dBFS. Hits more than 30 ms off the grid are
counted apart (shuffle, flams, notes off the 1/16 grid), not as timing error.
"""
import argparse
import statistics

import numpy as np


def hits_ms(x, sr, pre):
    fr = int(0.001 * sr)
    n = len(x) // fr
    db = 20 * np.log10(np.sqrt(np.mean(x[:n * fr].reshape(n, fr) ** 2, axis=1)) + 1e-9)
    out, last = [], -10 ** 9
    for i in range(4, n):
        if db[i] > -50 and db[i] - db[i - 4] >= 15 and i - last > 80:
            s0 = (i - 4) * fr
            seg = np.abs(x[s0:(i + 1) * fr])
            k = int(np.nonzero(seg > 0.1 * seg.max())[0][0])
            out.append((s0 + k - pre) / sr * 1000.0)
            last = i
    return [h for h in out if h > -20]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--block", type=int, default=8, help="bars per block")
    args = ap.parse_args()
    d = np.load(args.file)
    audio, inputs = d["audio"], d["inputs"]
    sr, bpm, pre = int(d["sr"]), float(d["bpm"]), int(d["pre"])
    six = 60000.0 / bpm / 4.0
    bar = six * 16
    print(f"sr={sr} bpm={bpm} length={(len(audio) - pre) / sr:.1f} s")
    for col, inp in enumerate(inputs):
        hs = hits_ms(audio[:, col], sr, pre)
        if not hs:
            print(f"input {inp}: no hits")
            continue
        on, off = [], 0
        for h in hs:
            dev = h - round(h / six) * six
            if abs(dev) <= 30:
                on.append((h, dev))
            else:
                off += 1
        devs = [v for _, v in on]
        print(f"input {inp}: {len(hs)} hits, {len(on)} on grid, {off} off grid")
        if len(devs) < 2:
            continue
        print(f"  all: median {statistics.median(devs):.2f} ms  sd {statistics.stdev(devs):.2f}"
              f"  range {min(devs):.2f} to {max(devs):.2f}")
        blocks = {}
        for h, v in on:
            blocks.setdefault(int(h // (bar * args.block)), []).append(v)
        for b in sorted(blocks):
            v = blocks[b]
            print(f"  bars {b * args.block + 1:3d}-{(b + 1) * args.block:3d}: median {statistics.median(v):6.2f}"
                  f"  range {min(v):6.2f} to {max(v):6.2f}  (n={len(v)})")


if __name__ == "__main__":
    main()
