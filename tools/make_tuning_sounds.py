"""Synthesises the tuning puzzle's tones (addon/DnD/sounds/tune/*.ogg) - the "singing stones" treat game.

Each crystal is a voice over a fixed root (A3, 220 Hz) tuned to a pure (just) interval from the harmonic series:
the fifth 3:2, the octave 2:1, the major third 5:4. A dial steps its crystal's pitch in 15-cent steps; every file has
the root and the crystal sounding together, so the ear hears what tuners hear: off the interval, the voices' shared
overtones (the root's 3rd partial against the fifth's 2nd, its 2nd against the octave's 1st, its 5th against the
third's 4th) beat against each other - a wobble that slows as you get close and stops dead when the interval is true.

  tune_root.ogg          the root alone
  tune_<voice>_<k>.ogg   root + voice detuned by (k - 9) x 15 cents, k = 0..18 (9 = in tune); voice: fifth, octave, third
  tune_chord.ogg         all of them true at once: the reward
  rune_1..5.ogg          the runestone game's notes: D4 F4 A4 B4 D5 (the ocarina's five notes), played on the Majora's
                         Mask soundfont's ocarina (sounds-src/soundfont; else synthesised chimes)

Tones are rich in harmonics (amplitude 1/n^1.1, n = 1..8) with a slow chime-like decay; the beating is real, not faked.
Run: python tools/make_tuning_sounds.py   (needs ffmpeg; then copy addon/DnD to the client)
"""
import shutil
import subprocess
import tempfile
import wave
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "addon" / "DnD" / "sounds" / "tune"
SR = 44100
BASE = 220.0
VOICES = {"fifth": 3 / 2, "octave": 2.0, "third": 5 / 4}
STEP_CENTS, STEPS = 15, 9


def tone(freq, dur, decay=2.4, partials=8, phase=0.0):
    t = np.arange(int(SR * dur)) / SR
    out = np.zeros_like(t)
    for n in range(1, partials + 1):
        # higher partials fade sooner, like a struck crystal; a hair of stretch keeps it from sounding like an organ
        a = 1 / n ** 1.1
        out += a * np.sin(2 * np.pi * freq * n * t + phase * n) * np.exp(-t * (1 / decay) * (1 + 0.25 * (n - 1)))
    attack = np.minimum(1, t / 0.012)
    return out * attack


def write(path, sig):
    sig = sig / (np.abs(sig).max() or 1) * 0.55
    fade = np.minimum(1, (len(sig) - np.arange(len(sig))) / (SR * 0.15))
    sig = sig * fade
    with tempfile.TemporaryDirectory() as d:
        wav = Path(d) / "t.wav"
        with wave.open(str(wav), "wb") as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(SR)
            w.writeframes((sig * 32767).astype(np.int16).tobytes())
        r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(wav), "-c:a", "libvorbis", "-q:a", "4", str(path)],
                           capture_output=True, text=True)
        if r.returncode:
            raise SystemExit(r.stderr)


def ocarina(sf_path, key, dur=1.15):
    """the runestones' note on the Majora's Mask soundfont's ocarina: held, with a breathy release"""
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from sf2 import SoundFont
    sig, rate = SoundFont(sf_path).note("OCARINA", key, dur, measure=True)
    t = np.arange(int(len(sig) * SR / rate))
    sig = np.interp(t * rate / SR, np.arange(len(sig)), sig)          # 32 kHz -> 44.1 kHz
    n = len(sig)
    env = np.minimum(1, np.arange(n) / (SR * 0.015))
    rel = int(SR * 0.45)
    env[n - rel:] *= np.linspace(1, 0, rel) ** 1.5
    return sig * env


def main():
    if not shutil.which("ffmpeg"):
        raise SystemExit("ffmpeg not on PATH")
    OUT.mkdir(parents=True, exist_ok=True)
    dur = 2.4
    write(OUT / "tune_root.ogg", tone(BASE, dur))
    for name, ratio in VOICES.items():
        for k in range(2 * STEPS + 1):
            cents = (k - STEPS) * STEP_CENTS
            f = BASE * ratio * 2 ** (cents / 1200)
            write(OUT / f"tune_{name}_{k}.ogg", tone(BASE, dur) + 0.9 * tone(f, dur, phase=0.7))
    chord = sum(tone(BASE * r, 4.5, decay=3.5, phase=i * 0.9) for i, r in enumerate((1, 5 / 4, 3 / 2, 2, 3)))
    write(OUT / "tune_chord.ogg", chord)
    sf = next((ROOT / "sounds-src" / "soundfont").glob("Majora*Soundfont.sf2"), None)
    for i, (f, key) in enumerate(((293.66, 62), (349.23, 65), (440.0, 69), (493.88, 71), (587.33, 74)), 1):
        write(OUT / f"rune_{i}.ogg", ocarina(sf, key) if sf else tone(f, 1.4, decay=0.9, partials=6))
    print(f"{len(list(OUT.glob('*.ogg')))} tuning tones -> {OUT}")


if __name__ == "__main__":
    main()
