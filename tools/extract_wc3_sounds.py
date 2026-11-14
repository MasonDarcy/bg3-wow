"""Copies every sound file out of a Warcraft III install (read-only) into bg3-wow/sounds-src/wc3/, keeping WC3's paths.

    python tools/extract_wc3_sounds.py ["C:\\Program Files (x86)\\Warcraft III"]

Later archives override earlier ones (War3Patch wins). Also writes sounds-src/wc3/index.txt (path, size) for searching.
"""
import ctypes
import sys
from pathlib import Path

from mpq import STORM, MPQ_OPEN_READ_ONLY

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "sounds-src" / "wc3"
WC3 = Path(sys.argv[1] if len(sys.argv) > 1 else r"C:\Program Files (x86)\Warcraft III")
ARCHIVES = ["War3.mpq", "War3x.mpq", "War3xLocal.mpq", "War3Patch.mpq"]   # lowest priority first
EXTS = (".wav", ".mp3", ".ogg", ".flac")


def read(h, name):
    f = ctypes.c_void_p()
    if not STORM.SFileOpenFileEx(h, name.encode("latin-1"), 0, ctypes.byref(f)):
        return None
    try:
        size = STORM.SFileGetFileSize(f, None)
        buf = ctypes.create_string_buffer(size)
        got = ctypes.c_uint32()
        STORM.SFileReadFile(f, buf, size, ctypes.byref(got), None)
        return buf.raw[:got.value] if got.value else None
    finally:
        STORM.SFileCloseFile(f)


def main():
    handles = []
    for name in ARCHIVES:
        p = WC3 / name
        if not p.exists():
            continue
        h = ctypes.c_void_p()
        if not STORM.SFileOpenArchive(str(p).encode(), 0, MPQ_OPEN_READ_ONLY, ctypes.byref(h)):
            raise SystemExit(f"cannot open {p}")
        handles.append((name, h))
    if not handles:
        raise SystemExit(f"no WC3 archives in {WC3}")

    wanted = {}                     # lower-case path -> (archive handle, real path); later archives win
    for name, h in handles:
        lst = read(h, "(listfile)") or b""
        n = 0
        for line in lst.decode("latin-1").splitlines():
            line = line.strip()
            if line.lower().endswith(EXTS):
                wanted[line.lower()] = (h, line)
                n += 1
        print(f"{name}: {n} sound entries")

    index = []
    for _, (h, path) in sorted(wanted.items()):
        data = read(h, path)
        if not data:
            continue
        dest = OUT / Path(*path.split("\\"))
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(data)
        index.append(f"{path}\t{len(data)}")
    for _, h in handles:
        STORM.SFileCloseArchive(h)
    (OUT / "index.txt").write_text("\n".join(index) + "\n", encoding="utf-8")
    print(f"extracted {len(index)} files to {OUT}")


if __name__ == "__main__":
    main()
