"""Listen on every MIDI input for a while and print a short summary of what came in per port.

Sends nothing. Use it to see which Mac port a cable arrives on, e.g. play a key on a synth.

  .venv/bin/python midi_listen.py --seconds 30
"""
import argparse
import collections
import time

import mido


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seconds", type=float, default=30.0)
    args = ap.parse_args()
    names = mido.get_input_names()
    ports = [mido.open_input(n) for n in names]
    counts = {n: collections.Counter() for n in names}
    firsts = {n: [] for n in names}
    print("listening", args.seconds, "s on:", ", ".join(names), flush=True)
    end = time.time() + args.seconds
    try:
        while time.time() < end:
            for n, p in zip(names, ports):
                for msg in p.iter_pending():
                    kind = msg.type + (f" ch{msg.channel + 1}" if hasattr(msg, "channel") else "")
                    counts[n][kind] += 1
                    if len(firsts[n]) < 5 and msg.type not in ("clock", "active_sensing"):
                        firsts[n].append(str(msg))
            time.sleep(0.001)
    finally:
        for p in ports:
            p.close()
    for n in names:
        print(f"{n}: " + (", ".join(f"{k} x{v}" for k, v in counts[n].most_common()) or "nothing"))
        for f in firsts[n]:
            print("   ", f)


if __name__ == "__main__":
    main()
