"""(tools/extract_pak_audio.py --group) Group the decoded clips by timbre (the average shape of their spectrum on a mel scale), so a group can be named
after one listen. Writes _clusters.json next to the clips."""
import json
import sys
import wave
from pathlib import Path

import numpy as np

d = Path(sys.argv[1])
K = int(sys.argv[2]) if len(sys.argv) > 2 else 8
rows = {r["name"]: r for r in json.load(open(d / "_analysis.json"))}


def load(f):
    with wave.open(str(f)) as w:
        ch, sr, n = w.getnchannels(), w.getframerate(), w.getnframes()
        x = np.frombuffer(w.readframes(n), np.int16).astype(float) / 32768
    return x.reshape(-1, ch).mean(axis=1), sr


def mel_filters(sr, nfft, nb=32, lo=60, hi=10000):
    mel = lambda f: 2595 * np.log10(1 + f / 700)            # noqa: E731
    inv = lambda m: 700 * (10 ** (m / 2595) - 1)             # noqa: E731
    pts = inv(np.linspace(mel(lo), mel(hi), nb + 2))
    bins = np.floor((nfft + 1) * pts / sr).astype(int)
    fb = np.zeros((nb, nfft // 2 + 1))
    for i in range(nb):
        a, b, c = bins[i], bins[i + 1], bins[i + 2]
        fb[i, a:b] = np.linspace(0, 1, b - a, endpoint=False)
        fb[i, b:c] = np.linspace(1, 0, c - b, endpoint=False)
    return fb


feats, names = [], []
fb = None
for f in sorted(d.glob("*.wav")):
    x, sr = load(f)
    nfft = 2048
    if fb is None:
        fb = mel_filters(sr, nfft)
    frames = [x[i:i + nfft] * np.hanning(nfft) for i in range(0, len(x) - nfft, nfft // 2)]
    S = np.abs(np.fft.rfft(np.array(frames), axis=1)) ** 2
    E = S.sum(axis=1)
    loud = E > E.max() * 0.05                                 # the sounding part only
    M = np.log(fb @ S[loud].T + 1e-10)                        # bands x frames
    shape = M.mean(axis=1)
    shape -= shape.mean()                                     # the shape, not the level
    # how it moves: the spectral change frame to frame (plucked / bowed / blown), and how much it decays
    flux = float(np.mean(np.abs(np.diff(M, axis=1)))) if M.shape[1] > 2 else 0
    feats.append(np.concatenate([shape, [flux * 3]]))
    names.append(f.stem)
X = np.array(feats)
X = (X - X.mean(0)) / (X.std(0) + 1e-9)
# k-means, a few restarts, keep the tightest
rng = np.random.default_rng(1)
best = None
for _ in range(20):
    C = X[rng.choice(len(X), K, replace=False)]
    for _ in range(100):
        lab = np.argmin(((X[:, None] - C[None]) ** 2).sum(-1), 1)
        C2 = np.array([X[lab == k].mean(0) if (lab == k).any() else C[k] for k in range(K)])
        if np.allclose(C, C2):
            break
        C = C2
    inertia = ((X - C[lab]) ** 2).sum()
    if best is None or inertia < best[0]:
        best = (inertia, lab, C)
_, lab, C = best
# within each group, the most typical clip first (closest to its centre)
dist = np.sqrt(((X - C[lab]) ** 2).sum(1))
out = {}
for k in range(K):
    idx = [i for i in np.argsort(dist) if lab[i] == k]
    out[k] = [names[i] for i in idx]
    cen = np.mean([rows[names[i]]["centroid"] for i in idx])
    f0 = np.median([rows[names[i]]["f0"] for i in idx])
    att = np.mean([rows[names[i]]["attack"] for i in idx])
    dur = np.median([rows[names[i]]["dur"] for i in idx])
    print(f"group {k}: {len(idx):3d} clips  brightness {cen:5.0f} Hz  pitch ~{f0:4.0f} Hz  attack {att:.2f}s  length ~{dur:.1f}s  "
          f"e.g. {', '.join(names[i] for i in idx[:3])}")
json.dump(out, open(d / "_clusters.json", "w"), indent=0)
