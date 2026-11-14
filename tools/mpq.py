"""StormLib helpers: read files out of the stock client MPQ chain, and write our patch MPQ."""
import ctypes
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CLIENT = ROOT / "client"
STORM = ctypes.WinDLL(str(ROOT / "tools" / "lib" / "StormLib.dll"))
STORM.SFileOpenArchive.argtypes = [ctypes.c_char_p, ctypes.c_uint32, ctypes.c_uint32, ctypes.POINTER(ctypes.c_void_p)]
STORM.SFileOpenFileEx.argtypes = [ctypes.c_void_p, ctypes.c_char_p, ctypes.c_uint32, ctypes.POINTER(ctypes.c_void_p)]
STORM.SFileGetFileSize.argtypes = [ctypes.c_void_p, ctypes.POINTER(ctypes.c_uint32)]
STORM.SFileGetFileSize.restype = ctypes.c_uint32
STORM.SFileReadFile.argtypes = [ctypes.c_void_p, ctypes.c_void_p, ctypes.c_uint32, ctypes.POINTER(ctypes.c_uint32), ctypes.c_void_p]
STORM.SFileCloseFile.argtypes = [ctypes.c_void_p]
STORM.SFileCloseArchive.argtypes = [ctypes.c_void_p]
STORM.SFileCreateArchive.argtypes = [ctypes.c_char_p, ctypes.c_uint32, ctypes.c_uint32, ctypes.POINTER(ctypes.c_void_p)]
STORM.SFileAddFileEx.argtypes = [ctypes.c_void_p, ctypes.c_char_p, ctypes.c_char_p, ctypes.c_uint32, ctypes.c_uint32, ctypes.c_uint32]

# lowest priority first; later archives override earlier ones (stock 3.3.5a load order)
CHAIN = ["common.MPQ", "common-2.MPQ", "expansion.MPQ", "lichking.MPQ",
         "enUS/locale-enUS.MPQ", "enUS/expansion-locale-enUS.MPQ", "enUS/lichking-locale-enUS.MPQ",
         "patch.MPQ", "patch-2.MPQ", "patch-3.MPQ",
         "enUS/patch-enUS.MPQ", "enUS/patch-enUS-2.MPQ", "enUS/patch-enUS-3.MPQ"]
MPQ_OPEN_READ_ONLY = 0x100


class Chain:
    def __init__(self):
        self.handles = []
        for name in CHAIN:
            h = ctypes.c_void_p()
            if not STORM.SFileOpenArchive(str(CLIENT / "Data" / name).encode(), 0, MPQ_OPEN_READ_ONLY, ctypes.byref(h)):
                raise SystemExit(f"cannot open {name}")
            self.handles.append(h)

    def read(self, archived):
        """Highest-priority copy of a file, or None."""
        for h in reversed(self.handles):
            f = ctypes.c_void_p()
            if STORM.SFileOpenFileEx(h, archived.encode(), 0, ctypes.byref(f)):
                try:
                    size = STORM.SFileGetFileSize(f, None)
                    buf = ctypes.create_string_buffer(size)
                    got = ctypes.c_uint32()
                    STORM.SFileReadFile(f, buf, size, ctypes.byref(got), None)
                    if got.value:
                        return buf.raw[:got.value]
                finally:
                    STORM.SFileCloseFile(f)
        return None

    def close(self):
        for h in self.handles:
            STORM.SFileCloseArchive(h)


def write_mpq(out_path, files):
    """files: [(local_path, archived_name)]. Deterministic output (no attributes file)."""
    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    if out_path.exists():
        out_path.unlink()
    h = ctypes.c_void_p()
    if not STORM.SFileCreateArchive(str(out_path).encode(), 0x01000000 | 0x00100000, max(64, len(files) * 2), ctypes.byref(h)):
        raise SystemExit(f"SFileCreateArchive failed: {ctypes.GetLastError()}")
    try:
        for local, archived in files:
            if not STORM.SFileAddFileEx(h, str(local).encode(), archived.encode(), 0x200 | 0x80000000, 0x02, 0xFFFFFFFF):
                raise SystemExit(f"SFileAddFileEx failed for {archived}")
    finally:
        STORM.SFileCloseArchive(h)
