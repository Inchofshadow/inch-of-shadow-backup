"""Record from the interface inputs and print the level of each. Sends no MIDI and plays nothing.

  .venv/bin/python capture_test.py [seconds]

Exact -240 on every input = the Mac is giving this program no audio (microphone permission).
"""
import sys

import numpy as np
import sounddevice as sd

seconds = float(sys.argv[1]) if len(sys.argv) > 1 else 1.0
idx = [k for k, d in enumerate(sd.query_devices())
       if "Fireface" in d["name"] and d["max_input_channels"] > 0][0]
sr = int(sd.query_devices(idx)["default_samplerate"])
print(f"recording {seconds:.0f} s ...", flush=True)
audio = sd.rec(int(sr * seconds), samplerate=sr, channels=12, device=idx, dtype="float32")
sd.wait()
print("sr", sr)
for c in range(12):
    x = audio[:, c]
    rms = 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)
    peak = 20 * np.log10(np.abs(x).max() + 1e-12)
    print(f"in {c + 1:2d}: rms {rms:7.1f}  peak {peak:7.1f} dBFS")
