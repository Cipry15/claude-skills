"""v4 "știre de ultimă oră" mix: voice + news stinger + glitch hit + music bed.

Timeline: cut voice 0–9.8 s, end card 9.82–12.0. Music = "Lofi Coffee Shop" (Pixabay) from 40 s into
the track (a different section than v1–v3), ~22 dB under the voice, up on the end card.
Effects: HyperFrames bundled Pixabay set (assets/audio/src/CREDITS.md). Loudness: ffmpeg-skill loudness.py.
"""
import pathlib, subprocess
import numpy as np, soundfile as sf

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "assets/audio/src"
SR, DUR, FRAME = 48000, 13.8, 1 / 30
JUMP, LAD, VOICE_END, END = 6.32, 9.8, 11.45, 11.55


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
music = music[int(40 * SR):int(40 * SR) + n]
music = np.pad(music, (0, n - len(music)))
music *= v_rms / rms(music)
t = np.arange(n) / SR
under, lift = db(-22), db(-8)
env = np.where(t < VOICE_END, under, under + (lift - under) * np.clip((t - VOICE_END) / 0.3, 0, 1))
env *= np.clip(t / 0.05, 0, 1) * np.clip((DUR - t) / 0.7, 0, 1)
out += music * env

# news stinger on the open: bass impact + whoosh as the banner slams in
hit("impact-bass-1.mp3", 0.0, -3)
hit("whoosh-short.mp3", 0.05, -8)
hit("click-soft.mp3", 0.3, -12)
# glitch hit on the jump cut (pitched-up whoosh + low impact)
hit("whoosh.mp3", JUMP - 0.12, -7, 1.25)
hit("impact-bass-1.mp3", JUMP - 0.02, -10, 1.3)
# punch-in accents
hit("pop.mp3", 0.59, -16)
hit("pop.mp3", 3.07, -16, 0.9)
hit("pop.mp3", 7.81, -16, 1.1)
# second glitch into the ladder ending + accents on "like" and "follow"
hit("whoosh.mp3", LAD - 0.12, -7, 1.35)
hit("impact-bass-1.mp3", LAD - 0.02, -10, 1.2)
hit("pop.mp3", 10.73, -14, 1.15)
hit("pop.mp3", 11.03, -14, 1.3)
# end card
hit("impact-bass-1.mp3", END, -6)
hit("whoosh-short.mp3", END - 0.08, -10)

out *= min(1.0, db(-1.5) / np.abs(out).max())
sf.write(ROOT / "assets/audio/mix.wav", out, SR)
print("ok, voice rms", round(20 * np.log10(v_rms), 1))
