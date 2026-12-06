"""Measure how late a hardware synth sounds after a MIDI note leaves the computer.

Sends short test notes on one MIDI output port and records the audio interface inputs at the same
time. Reads the delay between "note sent" and "sound arrives" per note (offset) and how much it
varies (wobble). Nothing is played to the speakers by this script.

  .venv/bin/python measure_latency.py list
  .venv/bin/python measure_latency.py scan --port "Port A"
  .venv/bin/python measure_latency.py measure --port "Port A" --channel 1 --input 6

Inputs are 1-based, as printed on the interface.
"""
import argparse
import statistics
import sys
import threading
import time

import mido
import numpy as np
import sounddevice as sd

NOTE = 60
VELOCITY = 100
NOTE_LEN = 0.10
MIN_DBFS = -50.0


def find_audio_device(name):
    for i, d in enumerate(sd.query_devices()):
        if d["max_input_channels"] > 0 and name.lower() in d["name"].lower():
            return i, d
    sys.exit(f"No audio input device matching '{name}'. Run: list")


def find_midi_port(name):
    for p in mido.get_output_names():
        if name.lower() in p.lower():
            return p
    sys.exit(f"No MIDI output port matching '{name}'. Run: list")


class Recorder:
    def __init__(self, device, channels, samplerate):
        self.blocks = []
        self.first_adc = None
        self.flags = 0
        self.lock = threading.Lock()
        self.stream = sd.InputStream(device=device, channels=channels, samplerate=samplerate,
                                     dtype="float32", callback=self._cb)
        self.sr = samplerate

    def _cb(self, indata, frames, t, status):
        if status:
            self.flags += 1
        with self.lock:
            if self.first_adc is None:
                self.first_adc = t.inputBufferAdcTime
            self.blocks.append(indata.copy())

    def audio(self):
        with self.lock:
            return np.concatenate(self.blocks) if self.blocks else np.zeros((0, 1), "float32")

    def index_of(self, stream_time):
        return int(round((stream_time - self.first_adc) * self.sr))


def play_notes(rec, port, channel, count, gap, note=NOTE):
    """Send `count` notes, return the stream time of each note-on."""
    sent = []
    for _ in range(count):
        t = rec.stream.time
        port.send(mido.Message("note_on", note=note, velocity=VELOCITY, channel=channel - 1))
        sent.append(t)
        time.sleep(NOTE_LEN)
        port.send(mido.Message("note_off", note=note, channel=channel - 1))
        time.sleep(gap - NOTE_LEN)
    return sent


def onset_ms(sig, sr, start, window, min_db=MIN_DBFS):
    """First sample after `start` that rises clearly above the noise before it. None if silent."""
    pre = sig[max(0, start - int(0.1 * sr)):start]
    seg = np.abs(sig[start:start + window])
    if len(pre) == 0 or len(seg) == 0:
        return None, 0.0
    noise = float(np.sqrt(np.mean(pre ** 2))) if len(pre) else 0.0
    thresh = max(noise * 10.0, 10 ** (min_db / 20.0))
    hits = np.nonzero(seg > thresh)[0]
    peak = float(seg.max())
    if len(hits) == 0:
        return None, peak
    return hits[0] / sr * 1000.0, peak


def db(x):
    return 20 * np.log10(x) if x > 0 else -120.0


def cmd_list(_):
    print("MIDI outputs:")
    for p in mido.get_output_names():
        print("  ", p)
    print("MIDI inputs:")
    for p in mido.get_input_names():
        print("  ", p)
    print("Audio input devices:")
    for i, d in enumerate(sd.query_devices()):
        if d["max_input_channels"] > 0:
            print(f"   [{i}] {d['name']}  in={d['max_input_channels']}  sr={int(d['default_samplerate'])}")


def open_all(args):
    idx, dev = find_audio_device(args.device)
    sr = int(dev["default_samplerate"])
    chans = min(dev["max_input_channels"], args.max_inputs)
    rec = Recorder(idx, chans, sr)
    port = mido.open_output(find_midi_port(args.port))
    rec.stream.start()
    time.sleep(0.5)
    return rec, port, sr, chans


def cmd_scan(args):
    """One note per MIDI channel; report which inputs answered."""
    rec, port, sr, chans = open_all(args)
    try:
        results = []
        for ch in range(1, 17):
            sent = play_notes(rec, port, ch, 1, args.gap, args.note)
            results.append((ch, sent[0]))
        time.sleep(0.3)
    finally:
        rec.stream.stop()
        port.close()
    audio = rec.audio()
    print(f"port={args.port}  sr={sr}  inputs 1-{chans}  dropouts={rec.flags}")
    found = False
    for ch, t in results:
        start = rec.index_of(t)
        for i in range(chans):
            ms, peak = onset_ms(audio[:, i], sr, start, int(args.gap * sr), args.min_db)
            if ms is not None:
                found = True
                print(f"  MIDI ch {ch:2d} -> input {i + 1:2d}: {ms:6.2f} ms  peak {db(peak):6.1f} dBFS")
    if not found:
        print("  no input answered on any channel")


def cmd_measure(args):
    rec, port, sr, chans = open_all(args)
    if not 1 <= args.input <= chans:
        sys.exit(f"--input must be 1-{chans}")
    try:
        sent = play_notes(rec, port, args.channel, args.count, args.gap, args.note)
        time.sleep(0.3)
    finally:
        rec.stream.stop()
        port.close()
    sig = rec.audio()[:, args.input - 1]
    vals = []
    for t in sent:
        ms, _ = onset_ms(sig, sr, rec.index_of(t), int(args.gap * sr))
        if ms is not None:
            vals.append(ms)
    print(f"port={args.port} ch={args.channel} input={args.input} sr={sr} dropouts={rec.flags}")
    if len(vals) < 2:
        print(f"  only {len(vals)} of {args.count} notes heard: check channel, input and synth volume")
        return
    print(f"  notes heard {len(vals)}/{args.count}")
    print(f"  offset median {statistics.median(vals):.2f} ms   mean {statistics.mean(vals):.2f} ms")
    print(f"  wobble  min {min(vals):.2f}  max {max(vals):.2f}  spread {max(vals) - min(vals):.2f} ms"
          f"  sd {statistics.stdev(vals):.2f}")
    print("  each:", " ".join(f"{v:.1f}" for v in vals))


def find_hits(sig, sr, min_db, start, refractory_ms=100.0):
    """Sample indexes (from `start`) where the level jumps above the noise, one per hit."""
    pre = sig[max(0, start - int(0.3 * sr)):start]
    noise = float(np.sqrt(np.mean(pre ** 2))) if len(pre) else 0.0
    thresh = max(noise * 10.0, 10 ** (min_db / 20.0))
    env = np.abs(sig[start:])
    above = env > thresh
    hits, last = [], -10 ** 9
    gap = int(refractory_ms / 1000.0 * sr)
    for i in np.nonzero(above[1:] & ~above[:-1])[0] + 1:
        if i - last > gap:
            hits.append(int(i))
        last = i if i - last > gap else last
    return hits


def cmd_clock(args):
    """Send Start + MIDI clock for some bars, then Stop. Read every hit against the 16th-note grid."""
    rec, port, sr, chans = open_all(args)
    tick = 60.0 / args.bpm / 24.0
    sixteenth_ms = 60000.0 / args.bpm / 4.0
    try:
        port.send(mido.Message("stop"))
        time.sleep(0.4)
        port.send(mido.Message("start"))
        t0 = None
        nxt = rec.stream.time + 0.005
        for _ in range(args.bars * 4 * 24):
            while rec.stream.time < nxt:
                pass
            port.send(mido.Message("clock"))
            if t0 is None:
                t0 = rec.stream.time
            nxt += tick
        port.send(mido.Message("stop"))
        time.sleep(0.5)
    finally:
        rec.stream.stop()
        port.close()
    audio = rec.audio()
    start = rec.index_of(t0)
    if args.save:
        cols = [int(c) - 1 for c in args.save_inputs.split(",")] if args.save_inputs else list(range(chans))
        np.savez(args.save, audio=audio[max(0, start - int(0.3 * sr)):, cols], inputs=np.array(cols) + 1,
                 sr=sr, bpm=args.bpm, pre=int(0.3 * sr))
    print(f"port={args.port} bpm={args.bpm} bars={args.bars} sr={sr} dropouts={rec.flags}")
    any_hit = False
    for i in range(chans):
        hits = find_hits(audio[:, i], sr, args.min_db, start)
        if not hits:
            continue
        any_hit = True
        devs = []
        for h in hits:
            ms = h / sr * 1000.0
            devs.append(ms - round(ms / sixteenth_ms) * sixteenth_ms)
        first = hits[0] / sr * 1000.0
        line = f"  input {i + 1:2d}: {len(hits)} hits, first at {first:.1f} ms"
        if len(devs) >= 2:
            line += (f", late vs grid median {statistics.median(devs):.2f} ms,"
                     f" spread {max(devs) - min(devs):.2f} ms")
        print(line)
    if not any_hit:
        print("  nothing played on any input")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("list").set_defaults(fn=cmd_list)
    for name, fn in (("scan", cmd_scan), ("measure", cmd_measure)):
        p = sub.add_parser(name)
        p.add_argument("--port", required=True, help="part of the MIDI output port name")
        p.add_argument("--device", default="Fireface", help="part of the audio device name")
        p.add_argument("--max-inputs", type=int, default=12)
        p.add_argument("--gap", type=float, default=0.5, help="seconds between notes")
        p.add_argument("--min-db", type=float, default=MIN_DBFS, help="quietest hit counted")
        p.add_argument("--note", type=int, default=NOTE, choices=range(0, 128), metavar="0-127")
        if name == "measure":
            p.add_argument("--channel", type=int, required=True, choices=range(1, 17))
            p.add_argument("--input", type=int, required=True)
            p.add_argument("--count", type=int, default=16)
        p.set_defaults(fn=fn)
    c = sub.add_parser("clock")
    c.add_argument("--port", required=True)
    c.add_argument("--device", default="Fireface")
    c.add_argument("--max-inputs", type=int, default=12)
    c.add_argument("--bpm", type=float, default=120.0)
    c.add_argument("--bars", type=int, default=2, choices=range(1, 129), metavar="1-128")
    c.add_argument("--min-db", type=float, default=MIN_DBFS)
    c.add_argument("--save", help="write the raw recording (.npz) here, for analyze_clock.py")
    c.add_argument("--save-inputs", help="only these inputs, e.g. 1,2,5,7")
    c.set_defaults(fn=cmd_clock)
    args = ap.parse_args()
    args.fn(args)


if __name__ == "__main__":
    main()
