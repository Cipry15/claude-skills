"""IMG_0477 "Mod iarnă" mix: voice + soft UI sounds + music bed.

Timeline: voice 0–10.76 s, end card 10.8–13.36. Music "Lofi Coffee Shop" (Pixabay) from 70 s into the track,
~21 dB under the voice, up on the end card. Effects: HyperFrames Pixabay set (assets/audio/src/CREDITS.md).
Loudness afterwards with ffmpeg-skill loudness.py.
"""
import pathlib, subprocess
import numpy as np, soundfile as sf

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "assets/audio/src"
SR, DUR, FRAME = 48000, 13.36, 1 / 30
VOICE_END, END = 10.66, 10.8


def load(path, rate=1.0):
    af = ["-af", f"asetrate={int(SR * rate)},aresample={SR}"] if rate != 1.0 else []
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(path), *af, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()


db = lambda v: 10 ** (v / 20)
rms = lambda x: np.sqrt(np.mean(x ** 2))
n = int(DUR * SR)
voice = load(ROOT / "assets/audio/voice.wav")[:n]
voice = np.pad(voice, (0, n - len(voice)))
v_rms = rms(voice[voice ** 2 > db(-40) ** 2])
out = voice.copy()


def put(x, at, gain):
    i = int(round(at * SR))
    if i < 0:
        x, i = x[-i:], 0
    m = min(len(x), n - i)
    out[i:i + m] += x[:m] * gain


def onset(x):
    env = np.sqrt(np.convolve(x ** 2, np.ones(480) / 480, "same"))
    return np.argmax(env > env.max() * 0.1) / SR


def hit(name, t, rel_db, rate=1.0):
    x = load(SRC / name, rate)
    put(x, t + FRAME - onset(x), v_rms * db(rel_db) / np.abs(x).max())


music = load(SRC / "music.mp3")
music = music[int(70 * SR):int(70 * SR) + n]
music = np.pad(music, (0, n - len(music)))
music *= v_rms / rms(music)
t = np.arange(n) / SR
under, lift = db(-21), db(-8)
env = np.where(t < VOICE_END, under, under + (lift - under) * np.clip((t - VOICE_END) / 0.35, 0, 1))
env *= np.clip(t / 0.05, 0, 1) * np.clip((DUR - t) / 0.8, 0, 1)
out += music * env

# notification "ding" (pop pitched up + shimmer)
hit("pop.mp3", 0.08, -12, 1.5)
hit("sparkle.mp3", 0.12, -16)
hit("whoosh-short.mp3", 1.6, -16)
# toggle switches ON on "iarnă"
hit("click-soft.mp3", 2.76, -8)
hit("sparkle.mp3", 2.8, -12, 0.85)
# clock: pop in, strike, flip to 18:00
hit("pop.mp3", 5.0, -14)
hit("whoosh-short.mp3", 6.68, -14, 1.3)
hit("pop.mp3", 7.42, -10, 1.2)
# "aceeași calitate" chip
hit("pop.mp3", 9.36, -12, 0.9)
# end card
hit("whoosh.mp3", END - 0.1, -10)
hit("sparkle.mp3", END + 0.15, -14)

out *= min(1.0, db(-1.5) / np.abs(out).max())
sf.write(ROOT / "assets/audio/mix.wav", out, SR)
print("ok, voice rms", round(20 * np.log10(v_rms), 1))
