"""Builds data/bk_picker.html: every Banjo-Kazooie clip (sounds-src/bk) with a player and a cue picker, so the
sounds can be assigned by ear. "Save picks" downloads bk_picks.json - put it in data/ and run tools/make_sounds.py.

    python tools/make_bk_picker.py

Clips are grouped by a rough acoustic guess (length, pitch, how voice-like they are) - only a guess, the ear decides.
"""
import json
import sys
import wave
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import make_sounds  # noqa: E402

BK = make_sounds.BK
OUT = ROOT / "data" / "bk_picker.html"

# what each cue is for (shown in the picker); anything not listed shows its name only
ABOUT = {
    "babble": "talk gibberish, any speaker (short syllables, played over and over while a line types)",
    "dwarf_babble": "talk gibberish: dwarves", "gnome_babble": "talk gibberish: gnomes",
    "troll_babble": "talk gibberish: trolls", "trollcaster_babble": "talk gibberish: troll shamans",
    "trollboss_babble": "talk gibberish: troll bosses", "trogg_babble": "talk gibberish: troggs",
    "wolf_babble": "talk gibberish: wolves", "boar_babble": "talk gibberish: boars",
    "check_success": "skill check passed", "check_failure": "skill check failed",
    "check_crit_success": "natural 20 on a check", "check_crit_failure": "natural 1 on a check",
    "crit_hit": "critical hit", "crit_miss": "natural 1 on an attack", "evade": "an enemy misses you (whoosh)",
    "evade_sting": "an enemy misses you (little fanfare after)", "save_ok": "saving throw made",
    "save_fail": "saving throw failed", "combat_start": "combat begins", "your_turn": "your turn starts",
    "enemy_turn": "an enemy's turn starts", "threatened": "you're in an enemy's reach", "enemy_down": "an enemy dies",
    "loot": "after a kill", "knocked_prone": "knocked down", "victory": "fight won", "resolved": "talk won peacefully",
    "defeat": "you died", "cleared": "a whole zone cleared", "clue": "learned a clue / found a secret",
    "talk_open": "conversation opens", "talk_pick": "you pick a reply", "patience_drop": "talker loses patience",
    "me_pissed": "you grumble (bad check)", "heartbeat": "low health",
}


def analyse(f):
    with wave.open(str(f)) as w:
        sr, n, ch, sw = w.getframerate(), w.getnframes(), w.getnchannels(), w.getsampwidth()
        raw = w.readframes(n)
    x = np.frombuffer(raw, dtype={1: np.uint8, 2: np.int16, 4: np.int32}[sw]).astype(np.float64)
    if sw == 1:
        x -= 128
    if ch > 1:
        x = x.reshape(-1, ch).mean(axis=1)
    x /= (np.abs(x).max() or 1)
    fl, frames, voiced, pitches = int(sr * 0.04), 0, 0, []
    for i in range(0, max(1, len(x) - fl), fl):
        fr = x[i:i + fl]
        if np.sqrt(np.mean(fr ** 2)) < 0.05:
            continue
        frames += 1
        fr = fr - fr.mean()
        ac = np.correlate(fr, fr, "full")[fl - 1:]
        lo, hi = int(sr / 1000), int(sr / 80)
        if hi >= len(ac):
            continue
        k = lo + int(np.argmax(ac[lo:hi]))
        if ac[k] / (ac[0] or 1) > 0.5:
            voiced += 1
            pitches.append(sr / k)
    v = voiced / frames if frames else 0
    spread = float(np.std(np.log2(pitches))) * 12 if len(pitches) > 1 else 0
    return len(x) / sr, v, spread


def group(dur, v, spread):
    if v >= 0.5 and spread >= 0.6 and dur <= 0.45:
        return 0, "Short and voice-like - best babble candidates"
    if v >= 0.5 and spread >= 0.6 and dur <= 0.9:
        return 1, "Voice-like, a bit longer - barks, grunts, squawks"
    if v >= 0.6 and spread < 0.6:
        return 2, "Steady tones - notes, chimes, jingles"
    if v >= 0.5:
        return 3, "Long and tonal - jingles, cackles, fanfares"
    return 4, "Noisy - hits, whooshes, pops, thuds"


def main():
    clips = []
    for f in sorted(BK.glob("*.wav")):
        dur, v, spread = analyse(f)
        g, label = group(dur, v, spread)
        clips.append({"f": f.name, "d": round(dur, 2), "g": g, "gl": label})
    clips.sort(key=lambda c: (c["g"], c["f"]))
    cues = sorted(set(make_sounds.CUES) | set(make_sounds.BK_CUES),
                  key=lambda c: (not c.endswith("babble"), c))
    data = {"clips": clips, "cues": [{"c": c, "a": ABOUT.get(c, "")} for c in cues]}
    OUT.write_text(PAGE.replace("__DATA__", json.dumps(data)), encoding="utf-8")
    print(f"{len(clips)} clips -> {OUT}")


PAGE = r"""<!doctype html><meta charset=utf-8><title>Banjo-Kazooie picker</title>
<style>
:root{--bg:#1b1712;--panel:#262019;--ink:#e8dcc0;--dim:#a89878;--accent:#e0b040;--line:#3a3127}
body{margin:0;font:14px system-ui,sans-serif;background:var(--bg);color:var(--ink)}
header{position:sticky;top:0;background:var(--panel);border-bottom:1px solid var(--line);padding:10px 16px;z-index:2}
h1{font-size:17px;margin:0 0 4px}p{margin:4px 0;color:var(--dim)}
main{padding:8px 16px 80px;max-width:1100px}
h2{font-size:15px;color:var(--accent);margin:22px 0 6px}
.row{display:flex;align-items:center;gap:10px;padding:4px 6px;border-bottom:1px solid var(--line)}
.row.tagged{background:#2f2a1c}
.row button.play{width:34px;height:28px;border:1px solid var(--line);background:#332a20;color:var(--ink);border-radius:4px;cursor:pointer}
.row .name{font:12px monospace;color:var(--dim);width:270px;overflow:hidden;text-overflow:ellipsis}
.row .dur{width:48px;color:var(--dim);font-size:12px}
select{background:#332a20;color:var(--ink);border:1px solid var(--line);border-radius:4px;padding:3px;max-width:420px}
button.big{background:var(--accent);color:#1b1712;border:0;border-radius:4px;padding:6px 12px;font-weight:600;cursor:pointer;margin-right:6px}
#summary{font-size:12px;color:var(--dim);margin-top:6px;max-height:90px;overflow:auto}
label.rep{font-size:12px;color:var(--dim)}
</style>
<header>
<h1>Banjo-Kazooie sound picker</h1>
<p>Press &#9654; to listen (or click a row and use &uarr;/&darr; + Space). Pick a game moment for any clip you like - leave the rest.
For babble, pick several short syllables per voice. When done: <b>Save picks</b>, put <code>bk_picks.json</code> in
<code>bg3-wow\data\</code> (or just tell Claude it's in Downloads).</p>
<button class=big id=save>Save picks</button><button class=big id=copy>Copy picks</button>
<label class=rep><input type=checkbox id=replace> picked clips <b>replace</b> a cue's current sounds (otherwise they're added)</label>
<div id=summary></div>
</header>
<main id=list></main>
<script>
const DATA = __DATA__;
const KEY = "bkpicks";
let picks = {};
try { picks = JSON.parse(localStorage.getItem(KEY) || "{}"); } catch (e) {}
let replaceAll = false;
try { replaceAll = localStorage.getItem(KEY + "_rep") === "1"; } catch (e) {}
document.getElementById("replace").checked = replaceAll;
const list = document.getElementById("list");
const rows = [];
let audio = null, cur = -1;
function play(i) {
  if (audio) audio.pause();
  audio = new Audio("../sounds-src/bk/" + DATA.clips[i].f);
  audio.play();
  cur = i;
  rows.forEach((r, j) => r.style.outline = j === i ? "1px solid var(--accent)" : "");
}
function opts(sel) {
  let h = '<option value="">-</option>';
  for (const c of DATA.cues) h += `<option value="${c.c}"${c.c === sel ? " selected" : ""}>${c.c}${c.a ? " - " + c.a : ""}</option>`;
  return h;
}
let g = -1;
DATA.clips.forEach((c, i) => {
  if (c.g !== g) { g = c.g; const h = document.createElement("h2"); h.textContent = c.gl; list.appendChild(h); }
  const r = document.createElement("div");
  r.className = "row" + (picks[c.f] ? " tagged" : "");
  r.innerHTML = `<button class=play>&#9654;</button><span class=name>${c.f.replace(".wav", "")}</span><span class=dur>${c.d}s</span><select>${opts(picks[c.f])}</select>`;
  r.querySelector("button").onclick = () => play(i);
  r.onclick = (e) => { if (e.target.tagName !== "SELECT") cur = i; };
  r.querySelector("select").onchange = (e) => {
    if (e.target.value) picks[c.f] = e.target.value; else delete picks[c.f];
    r.className = "row" + (picks[c.f] ? " tagged" : "");
    store();
  };
  list.appendChild(r);
  rows.push(r);
});
document.addEventListener("keydown", (e) => {
  if (e.target.tagName === "SELECT") return;
  if (e.key === "ArrowDown" || e.key === "ArrowUp") {
    e.preventDefault();
    const i = Math.max(0, Math.min(rows.length - 1, cur + (e.key === "ArrowDown" ? 1 : -1)));
    rows[i].scrollIntoView({block: "center"}); play(i);
  } else if (e.key === " " && cur >= 0) { e.preventDefault(); play(cur); }
});
function result() {
  const out = {};
  for (const [f, c] of Object.entries(picks)) (out[c] = out[c] || []).push(f);
  if (replaceAll) out._replace = Object.keys(out);
  return out;
}
function store() {
  try { localStorage.setItem(KEY, JSON.stringify(picks)); localStorage.setItem(KEY + "_rep", replaceAll ? "1" : "0"); } catch (e) {}
  const r = result();
  document.getElementById("summary").textContent = Object.keys(picks).length + " clips picked. " +
    Object.entries(r).filter(([k]) => k !== "_replace").map(([k, v]) => k + " x" + v.length).join(", ");
}
document.getElementById("replace").onchange = (e) => { replaceAll = e.target.checked; store(); };
document.getElementById("save").onclick = () => {
  const a = document.createElement("a");
  a.href = URL.createObjectURL(new Blob([JSON.stringify(result(), null, 1)], {type: "application/json"}));
  a.download = "bk_picks.json"; a.click();
};
document.getElementById("copy").onclick = () => navigator.clipboard.writeText(JSON.stringify(result()));
store();
</script>
"""

if __name__ == "__main__":
    main()
