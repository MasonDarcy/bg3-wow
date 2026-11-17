"""Decode the short sounds in Larian audio .pak files (Wwise RIFF/WAVE, format 0xFFFF) into WAVs for the sound tools.

    python tools/extract_pak_audio.py                     the music packs (Music, Music_1), clips up to 20 s, into
                                                          sounds-src/dos2/
    python tools/extract_pak_audio.py Scripted Status_FX --max 6 --out sounds-src/dos2_fx
    python tools/extract_pak_audio.py --group sounds-src/dos2     measure and group the clips by timbre afterwards
                                                                  (_analysis.json, _clusters.json for the sting picker)

The .pak files live in sounds-src/_downloads/larian_pak/ and the decoder in sounds-src/_tools/vgmstream/ (both
git-ignored: someone else's files). A .pak is just Wwise sounds one after another, named by number only; each clip is
written as <pak>_<n>_<seconds>s.wav. Nothing here is shipped: tools/make_sounds.py picks clips by path.
"""
import argparse
import mmap
import struct
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAKS = ROOT / "sounds-src" / "_downloads" / "larian_pak"
VGM = ROOT / "sounds-src" / "_tools" / "vgmstream" / "vgmstream-cli.exe"


def extract(pak: Path, out: Path, maxs: float):
    out.mkdir(parents=True, exist_ok=True)
    wem = out / "_wem"
    wem.mkdir(exist_ok=True)
    n = done = 0
    with open(pak, "rb") as fh:
        m = mmap.mmap(fh.fileno(), 0, access=mmap.ACCESS_READ)
        pos = 0
        while True:
            i = m.find(b"RIFF", pos)
            if i < 0:
                break
            size = struct.unpack_from("<I", m, i + 4)[0]
            if m[i + 8:i + 12] != b"WAVE":
                pos = i + 4
                continue
            sr = struct.unpack_from("<I", m, i + 24)[0]
            ns = struct.unpack_from("<I", m, i + 0x14 + 0x18)[0]     # Wwise's sample count in the extended fmt
            secs = ns / sr if sr else 0
            n += 1
            pos = i + 8 + size
            if secs > maxs:
                continue
            name = f"{pak.stem}_{n:04d}_{secs:.1f}s"
            dest = out / (name + ".wav")
            if dest.exists():
                done += 1
                continue
            w = wem / (name + ".wem")
            w.write_bytes(m[i:i + 8 + size])
            r = subprocess.run([str(VGM), "-o", str(dest), str(w)], capture_output=True, text=True)
            if r.returncode == 0:
                done += 1
            else:
                print("could not decode", name)
    print(f"{pak.name}: {n} sounds, {done} up to {maxs:g} s decoded into {out}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("paks", nargs="*", default=["Music", "Music_1"])
    ap.add_argument("--max", type=float, default=20.0, help="longest clip to keep, seconds")
    ap.add_argument("--out", default=str(ROOT / "sounds-src" / "dos2"))
    ap.add_argument("--group", help="instead: measure and group the clips in this folder")
    a = ap.parse_args()
    if a.group:
        import subprocess as sp
        import sys
        here = Path(__file__).parent
        sp.run([sys.executable, str(here / "clip_analyze.py"), a.group], check=True)
        sp.run([sys.executable, str(here / "clip_cluster.py"), a.group, "8"], check=True)
        return
    if not VGM.exists():
        raise SystemExit(f"vgmstream not found: unzip vgmstream-win64.zip into {VGM.parent}")
    for name in a.paks:
        extract(PAKS / (name if name.endswith(".pak") else name + ".pak"), Path(a.out), a.max)


if __name__ == "__main__":
    main()
