"""(tools/extract_pak_audio.py --group) Measure every decoded clip: length, loudness shape, brightness, pitch, key - to find the instrument stings."""
import hashlib
import json
import sys
import wave
from pathlib import Path

import numpy as np

d = Path(sys.argv[1])
N = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
MAJ = np.array([6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88])
MIN = np.array([6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17])


def load(f):
    with wave.open(str(f)) as w:
        ch, sr, n = w.getnchannels(), w.getframerate(), w.getnframes()
        x = np.frombuffer(w.readframes(n), np.int16).astype(float) / 32768
    x = x.reshape(-1, ch).mean(axis=1)
    return x, sr


rows = []
seen = {}
for f in sorted(d.glob("*.wav")):
    x, sr = load(f)
    h = hashlib.md5((x[:: 50] * 1000).astype(np.int16).tobytes()).hexdigest()
    dup = seen.get(h)
    seen.setdefault(h, f.stem)
    dur = len(x) / sr
    hop = sr // 20
    env = np.array([np.sqrt(np.mean(x[i:i + hop] ** 2)) for i in range(0, len(x) - hop, hop)]) + 1e-9
    peak = env.max()
    active = env > peak * 0.1
    act_dur = active.sum() / 20
    attack = np.argmax(env > peak * 0.5) / 20
    # the spectrum of the loud part
    seg = x[: int(min(len(x), sr * 6))]
    spec = np.abs(np.fft.rfft(seg * np.hanning(len(seg))))
    fr = np.fft.rfftfreq(len(seg), 1 / sr)
    p = spec ** 2
    centroid = float((fr * p).sum() / p.sum())
    flat = float(np.exp(np.mean(np.log(spec[1:] + 1e-12))) / (np.mean(spec[1:]) + 1e-12))
    ok = (fr > 60) & (fr < 4000)
    c = np.zeros(12)
    for fq, mg in zip(fr[ok][::4], p[ok][::4]):
        c[int(round(12 * np.log2(fq / 440) + 9)) % 12] += mg
    c /= c.max() + 1e-12
    best = max([(np.corrcoef(np.roll(MAJ, k), c)[0, 1], N[k] + " major") for k in range(12)] +
               [(np.corrcoef(np.roll(MIN, k), c)[0, 1], N[k] + " minor") for k in range(12)])
    # the strongest low partial: a rough sense of register
    band = (fr > 60) & (fr < 1500)
    f0 = float(fr[band][np.argmax(p[band])])
    rows.append(dict(name=f.stem, dur=round(dur, 2), active=round(act_dur, 2), attack=attack, centroid=round(centroid),
                     flat=round(flat, 3), key=best[1], keyfit=round(float(best[0]), 2), f0=round(f0), dup=dup,
                     loud=round(float(20 * np.log10(peak)), 1)))
json.dump(rows, open(d / "_analysis.json", "w"), indent=0)
print(len(rows), "clips,", sum(1 for r in rows if r["dup"]), "duplicates")
for r in sorted(rows, key=lambda r: r["dur"]):
    if not r["dup"]:
        print(f'{r["name"]:24s} {r["dur"]:5.1f}s act {r["active"]:4.1f} att {r["attack"]:.2f} cen {r["centroid"]:5d} '
              f'flat {r["flat"]:.3f} f0 {r["f0"]:5d} {r["key"]:9s} {r["keyfit"]:.2f} {r["loud"]}dB')
