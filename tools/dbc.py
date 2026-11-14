"""WDBC read/modify/write for 3.3.5a client DBCs (base = data/dbc.stock)."""
import struct
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STOCK = ROOT / "data" / "dbc.stock"


class Dbc:
    def __init__(self, name):
        self.name = name
        data = (STOCK / f"{name}.dbc").read_bytes()
        magic, nrec, self.nfield, self.recsize, _ = struct.unpack_from("<4s4I", data)
        assert magic == b"WDBC"
        self.order = []
        self.records = {}
        for i in range(nrec):
            rec = bytearray(data[20 + i * self.recsize: 20 + (i + 1) * self.recsize])
            rid = struct.unpack_from("<I", rec, 0)[0]
            self.order.append(rid)
            self.records[rid] = rec
        self.strings = bytearray(data[20 + nrec * self.recsize:])

    def get(self, rid, i, fmt="I"):
        return struct.unpack_from("<" + fmt, self.records[rid], i * 4)[0]

    def set(self, rid, i, value, fmt=None):
        if fmt is None:
            fmt = "f" if isinstance(value, float) else ("i" if value < 0 else "I")
        struct.pack_into("<" + fmt, self.records[rid], i * 4, value)

    def string(self, off):
        return self.strings[off:self.strings.index(b"\0", off)].decode("utf-8", "replace")

    def add_string(self, text):
        off = len(self.strings)
        self.strings += text.encode("utf-8") + b"\0"
        return off

    def clone(self, src, new_id):
        rec = bytearray(self.records[src])
        struct.pack_into("<I", rec, 0, new_id)
        if new_id not in self.records:
            self.order.append(new_id)
        self.records[new_id] = rec
        return new_id

    def rows(self):
        return [(rid, self.records[rid]) for rid in self.order]

    def write(self, path):
        out = bytearray(struct.pack("<4s4I", b"WDBC", len(self.records), self.nfield, self.recsize, len(self.strings)))
        for rid in self.order:
            out += self.records[rid]
        out += self.strings
        Path(path).write_bytes(out)
