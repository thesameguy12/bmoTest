"""Shows how loud the default mic is, for 15 seconds. Talk and watch the bar.
    venv/bin/python linux/mic_test.py        (Windows: python linux\\mic_test.py)
BMO counts sound above MIN_VOICE_RMS (config.py) as speech."""
import sys
from pathlib import Path

import numpy as np
import sounddevice as sd

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import config  # noqa: E402

print("mic:", sd.query_devices(kind="input")["name"])
limit, loudest = config.MIN_VOICE_RMS, 0.0
with sd.InputStream(samplerate=16000, channels=1, dtype="float32", blocksize=1600) as s:
    for _ in range(150):                                  # 150 x 0.1 s
        rms = float(np.sqrt(np.mean(s.read(1600)[0] ** 2)))
        loudest = max(loudest, rms)
        bar = "#" * min(50, int(rms / limit * 10))
        print(f"\r{rms:.4f} {'SPEECH' if rms > limit else '      '} |{bar:<50}|", end="", flush=True)
print(f"\nloudest: {loudest:.4f}   MIN_VOICE_RMS: {limit}")
if loudest < 0.001:
    print("-> no sound at all: mic muted, wrong mic, or (laptop mic) the stream isn't running")
elif loudest < limit:
    print(f"-> too quiet for BMO: set MIN_VOICE_RMS = {loudest / 2:.3f} in config_local.py")
else:
    print("-> mic OK")
