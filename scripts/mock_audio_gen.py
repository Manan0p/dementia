import wave
import struct
import math
import os
from pathlib import Path

# Generate a 1-second 440Hz tone at 16kHz mono

def generate_tone_wav(path: str, duration_s: float = 1.0, freq: float = 440.0, rate: int = 16000):
    n_samples = int(duration_s * rate)
    amp = 16000
    with wave.open(path, 'w') as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(rate)
        for i in range(n_samples):
            val = int(amp * math.sin(2 * math.pi * freq * (i / rate)))
            wf.writeframes(struct.pack('<h', val))

if __name__ == "__main__":
    outdir = Path("./scripts/mock_audio")
    outdir.mkdir(parents=True, exist_ok=True)
    for i in range(1, 5):
        generate_tone_wav(str(outdir / f"sample_{i}.wav"), duration_s=1.2 + 0.2 * i)
    print(f"Generated WAVs in {outdir}")
