"""A minimal SoundFont 2 reader: pull one instrument's sample out and play it at a given note.

    sf = SoundFont(path)
    sig, sr = sf.note("OCARINA", 62, 0.9)       # D4 for 0.9 s (held on the sample's loop), float mono, sample rate
    sig, sr = sf.oneshot("AMB DIG")             # the instrument's sample once through, at its own pitch

Only what the sound bank needs: instrument zones (key range, root key, tuning, loop mode) and 16-bit samples. Presets,
modulators, envelopes and filters are ignored - the caller shapes the note (attack / release) itself.
"""
import struct
from pathlib import Path

import numpy as np

GEN_KEYRANGE, GEN_COARSE, GEN_FINE, GEN_SAMPLE, GEN_MODES, GEN_ROOT = 43, 51, 52, 53, 54, 58


class SoundFont:
    def __init__(self, path):
        data = Path(path).read_bytes()
        self.chunks = {}
        self._walk(data, 12, len(data))
        self.smpl = np.frombuffer(self.chunks["smpl"], dtype="<i2").astype(np.float32) / 32768.0
        inst = self.chunks["inst"]
        self.inst = [(inst[i:i + 20].split(b"\0")[0].decode("latin1"), struct.unpack_from("<H", inst, i + 20)[0])
                     for i in range(0, len(inst), 22)]
        ibag = self.chunks["ibag"]
        self.ibag = [struct.unpack_from("<H", ibag, i)[0] for i in range(0, len(ibag), 4)]
        igen = self.chunks["igen"]
        self.igen = [(struct.unpack_from("<H", igen, i)[0], igen[i + 2:i + 4]) for i in range(0, len(igen), 4)]
        shdr = self.chunks["shdr"]
        self.shdr = []
        for i in range(0, len(shdr), 46):
            name = shdr[i:i + 20].split(b"\0")[0].decode("latin1")
            start, end, ls, le, rate = struct.unpack_from("<5I", shdr, i + 20)
            pitch, corr = struct.unpack_from("<Bb", shdr, i + 40)
            self.shdr.append(dict(name=name, start=start, end=end, ls=ls, le=le, rate=rate, pitch=pitch, corr=corr))

    def _walk(self, data, pos, end):
        while pos + 8 <= end:
            tag, size = data[pos:pos + 4].decode("latin1"), struct.unpack_from("<I", data, pos + 4)[0]
            if tag == "LIST":
                self._walk(data, pos + 12, pos + 8 + size)
            else:
                self.chunks[tag] = data[pos + 8:pos + 8 + size]
            pos += 8 + size + (size & 1)

    def names(self):
        return [n for n, _ in self.inst[:-1]]

    def zones(self, name):
        """the instrument's zones: dicts with lo, hi, sample, root, coarse, fine, loop"""
        idx = next((i for i, (n, _) in enumerate(self.inst[:-1]) if n == name), None)
        if idx is None:
            raise KeyError(f"no instrument {name!r} in the soundfont")
        out = []
        for b in range(self.inst[idx][1], self.inst[idx + 1][1]):
            z = dict(lo=0, hi=127, coarse=0, fine=0, loop=0, root=None, sample=None)
            for oper, amt in self.igen[self.ibag[b]:self.ibag[b + 1]]:
                if oper == GEN_KEYRANGE:
                    z["lo"], z["hi"] = amt[0], amt[1]
                elif oper == GEN_SAMPLE:
                    z["sample"] = struct.unpack("<H", amt)[0]
                elif oper == GEN_ROOT:
                    z["root"] = struct.unpack("<h", amt)[0]
                elif oper == GEN_COARSE:
                    z["coarse"] = struct.unpack("<h", amt)[0]
                elif oper == GEN_FINE:
                    z["fine"] = struct.unpack("<h", amt)[0]
                elif oper == GEN_MODES:
                    z["loop"] = struct.unpack("<H", amt)[0] & 3
            if z["sample"] is not None:
                out.append(z)
        return out

    def _zone_for(self, name, key):
        zs = self.zones(name)
        inside = [z for z in zs if z["lo"] <= key <= z["hi"]]
        return (inside or sorted(zs, key=lambda z: min(abs(key - z["lo"]), abs(key - z["hi"]))))[0]

    def measured_root(self, z):
        """the zone's sample's real pitch as a (fractional) MIDI note, by autocorrelation - some converted soundfonts
        put the octave fix in the preset, so the instrument zone's root key can be 12 semitones out"""
        s = self.shdr[z["sample"]]
        x = self.smpl[s["start"]:s["end"]]
        seg = x[len(x) // 4: len(x) // 4 + 4096]
        a = np.correlate(seg, seg, "full")[len(seg) - 1:]
        lo = int(s["rate"] / 2000)
        lag = np.argmax(a[lo:len(seg) // 2]) + lo
        return 69 + 12 * np.log2(s["rate"] / lag / 440.0)

    def note(self, name, key, dur, measure=False):
        """the instrument at MIDI note 'key' for 'dur' seconds (looped samples are held; others play out, up to dur).
        measure: tune from the sample's measured pitch instead of the soundfont's root key"""
        z = self._zone_for(name, key)
        s = self.shdr[z["sample"]]
        if measure:
            cents = (key - self.measured_root(z)) * 100
        else:
            root = z["root"] if z["root"] not in (None, -1) else s["pitch"]
            cents = (key - root) * 100 + z["coarse"] * 100 + z["fine"] + s["corr"]
        ratio = 2 ** (cents / 1200)
        raw = self.smpl[s["start"]:s["end"]]
        need = int(dur * s["rate"] * ratio) + 2
        if z["loop"] in (1, 3) and s["le"] > s["ls"]:
            head = self.smpl[s["start"]:s["ls"]]
            loop = self.smpl[s["ls"]:s["le"]]
            reps = max(1, int(np.ceil((need - len(head)) / max(1, len(loop)))))
            raw = np.concatenate([head, np.tile(loop, reps)])
        raw = raw[:need]
        # resample by the pitch ratio (linear interpolation is plenty for these short bright notes)
        pos = np.arange(0, len(raw) - 1, ratio)
        return np.interp(pos, np.arange(len(raw)), raw).astype(np.float32), s["rate"]

    def oneshot(self, name):
        """the instrument's first sample once through at its own pitch"""
        z = self.zones(name)[0]
        s = self.shdr[z["sample"]]
        return self.smpl[s["start"]:s["end"]].copy(), s["rate"]
