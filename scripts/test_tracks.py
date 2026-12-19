"""Generate three original low-level MP3 motifs in local/ without device access."""
import math
from pathlib import Path
import struct
import subprocess

RATE = 44100
OUT = Path(__file__).resolve().parents[1] / "local" / "test-music"


def render(notes):
    samples = bytearray()
    for note in notes:
        for i in range(RATE // 2):
            t = i / RATE
            phase = math.tau * note * t
            envelope = min(1, t * 80) * math.exp(-7 * t) * min(1, (.5 - t) * 40)
            value = (math.sin(phase) + .18 * math.sin(phase * 2)) * envelope
            samples.extend(struct.pack("<h", round(value * 3200)))
    return bytes(samples) * 6


def main():
    OUT.mkdir(mode=0o700, parents=True, exist_ok=True)
    for index, notes in enumerate(((262, 330, 392, 523, 494, 392, 330, 294),
                                   (523, 440, 392, 330, 294, 349, 330, 262),
                                   (392, 392, 294, 349, 440, 330, 494, 392)), 1):
        title = f"Salmon Study {index}"
        output = OUT / f"study-{index}.mp3"
        subprocess.run(["ffmpeg", "-v", "error", "-n", "-f", "s16le", "-ar",
                        str(RATE), "-ac", "1", "-i", "-", "-c:a", "libmp3lame",
                        "-b:a", "128k", "-metadata", f"title={title}", "-metadata",
                        "album=Salmon Studies", "-metadata", f"track={index}",
                        "-metadata", "artist=Revival Lab", str(output)],
                       input=render(notes), check=True)
        print(output.name, output.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
