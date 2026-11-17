"""The sting picker: data/sting_picker.html - sort the decoded music clips (sounds-src/dos2/) by instrument and pick the
ones that make good kill stings.

    python tools/make_sting_picker.py

The clips were sliced out of Larian .pak audio (Wwise) and decoded with vgmstream; they carry no names, so they come
grouped by timbre (sounds-src/dos2/_clusters.json: clips that sound alike - likely one instrument - sit together, the
most typical first). Name a group's instrument (or a single clip's), tick the clips to use, and "Copy prompt" gives a text
with data/sting_picks.json for Claude Code: tools/make_sounds.py turns each instrument into a sting_<instrument> cue
(the first few seconds of each clip), and the addon plays yours when an enemy falls on your turn (DnDInstruments.lua).
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "sounds-src" / "dos2"
OUT = ROOT / "data" / "sting_picker.html"
PICKS = ROOT / "data" / "sting_picks.json"
INSTRUMENTS = ["Bansuri", "Cello", "Oud", "Tambura", "Lute", "Harp", "Fiddle", "Flute", "Drums", "Voice", "Choir", "Strings",
               "Brass", "Piano / bells"]


def main():
    clusters = json.loads((SRC / "_clusters.json").read_text())
    info = {r["name"]: {"dur": r["dur"], "key": r["key"], "active": r["active"]}
            for r in json.loads((SRC / "_analysis.json").read_text())}
    picks = json.loads(PICKS.read_text(encoding="utf-8")) if PICKS.exists() else {}
    data = {"groups": [clusters[k] for k in sorted(clusters, key=int)], "info": info, "instruments": INSTRUMENTS,
            "picks": picks}
    OUT.write_text(TEMPLATE.replace("/*DATA*/null", json.dumps(data, separators=(",", ":"))), encoding="utf-8")
    print(f"{OUT}: {sum(len(g) for g in data['groups'])} clips in {len(data['groups'])} groups")


TEMPLATE = r"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Sting Picker</title>
<style>
:root{--bg:#16130f;--panel:#211c16;--panel2:#2a241c;--line:#3b3226;--text:#eadfc8;--dim:#a8987c;--gold:#e6b84a;--green:#7fcf6a;
--blue:#6fb2e8;--red:#e0604f}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--text);font:14px/1.45 system-ui,Segoe UI,sans-serif}
header{position:sticky;top:0;z-index:5;background:#120f0b;border-bottom:1px solid var(--line);padding:10px 16px;display:flex;
gap:12px;align-items:center;flex-wrap:wrap}
h1{font:600 18px Georgia,serif;color:var(--gold);margin:0}
#tally{color:var(--dim);font-size:13px;margin-left:auto}
main{padding:14px 16px 80px;max-width:1100px;margin:0 auto}
.help{color:var(--dim);font-size:13px;margin:0 0 12px}
.group{background:var(--panel);border:1px solid var(--line);border-radius:8px;margin:0 0 12px}
.ghead{display:flex;gap:10px;align-items:center;flex-wrap:wrap;padding:10px 14px;border-bottom:1px solid var(--line)}
.ghead h2{font:600 15px Georgia,serif;color:var(--gold);margin:0}
.clip{display:grid;grid-template-columns:44px 1fr 90px 110px 170px 70px;gap:8px;align-items:center;padding:5px 14px;
border-top:1px solid #2c251c}
.clip:first-of-type{border-top:0}.clip.on{background:#1f2a1a}.clip.no{opacity:.4}
.name{font:12px ui-monospace,Consolas,monospace;word-break:break-all}.meta{color:#8d7f66;font-size:12px}
select,input[type=text],textarea{background:#120f0b;color:var(--text);border:1px solid var(--line);border-radius:6px;padding:4px 7px;font:inherit}
.btn{background:#33291e;border:1px solid var(--line);color:var(--text);border-radius:6px;padding:4px 10px;cursor:pointer;font:inherit}
.btn:hover{border-color:var(--gold)}.btn.gold{background:var(--gold);color:#1a1409;border-color:var(--gold);font-weight:600}
.play.playing{color:var(--gold);border-color:var(--gold)}
.use{display:flex;align-items:center;gap:4px;font-size:13px;cursor:pointer}
textarea{width:100%;min-height:220px;font:12px ui-monospace,Consolas,monospace;margin-top:8px}
.more{padding:6px 14px}
@media (max-width:760px){.clip{grid-template-columns:40px 1fr 80px}.clip>:nth-child(n+4){grid-column:span 1}}
</style></head><body>
<header><h1>Sting Picker</h1><span class="meta">click a clip to hear it; click again to stop</span><span id="tally"></span></header>
<main>
<p class="help">285 short clips from the music packs, grouped by how they sound: each group is probably one instrument, its most
typical clip first. Name the group (or override a single clip), tick <b>use</b> on the ones that would make a good kill sting -
only their first ~4 seconds will play, so a strong opening matters more than the ending - and mark junk <b>not a sting</b>.
Your work stays in this browser. When you're done, <b>Copy prompt</b> and paste it into Claude Code.</p>
<div id="groups"></div>
<div class="group"><div class="ghead"><h2>Done?</h2><button class="btn gold" id="copy">Copy prompt</button>
<button class="btn" id="clear">Clear everything</button></div>
<div class="more"><textarea id="out" readonly></textarea></div></div>
</main>
<script>
const DATA = /*DATA*/null;
const $ = s => document.querySelector(s), esc = s => String(s).replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
let S = {group:{}, clip:{}, use:{}, no:{}, shown:{}};
try { const v = JSON.parse(localStorage.getItem("stingPicker") || "null"); if (v) S = Object.assign(S, v); } catch (e) {}
// what's already picked (data/sting_picks.json) comes in ticked the first time
if (!Object.keys(S.use).length && DATA.picks) Object.entries(DATA.picks).forEach(([inst, files]) => files.forEach(f => {
  const n = f.split("/").pop().replace(/\.wav$/, ""); S.use[n] = true; S.clip[n] = inst; }));
const save = () => { try { localStorage.setItem("stingPicker", JSON.stringify(S)); } catch (e) {} tally(); };
const audio = new Audio(); let cur = null;
function play(n, b) {
  if (cur === b && !audio.paused) { audio.pause(); b.classList.remove("playing"); cur = null; return; }
  if (cur) cur.classList.remove("playing");
  audio.src = "../sounds-src/dos2/" + n + ".wav"; audio.play().catch(() => {}); cur = b; b.classList.add("playing");
}
audio.onended = () => { if (cur) cur.classList.remove("playing"); cur = null; };
const instOf = (n, g) => S.clip[n] || S.group[g] || "";
function opts(sel, first) {
  return `<option value="">${first}</option>` + DATA.instruments.map(i => `<option${sel == i ? " selected" : ""}>${i}</option>`).join("") +
    `<option value="__other"${sel && !DATA.instruments.includes(sel) ? " selected" : ""}>${sel && !DATA.instruments.includes(sel) ? esc(sel) : "other..."}</option>`;
}
function render() {
  let h = "";
  DATA.groups.forEach((clips, g) => {
    const shown = S.shown[g] || 12, nUse = clips.filter(n => S.use[n]).length;
    h += `<div class="group"><div class="ghead"><h2>Group ${g + 1}</h2><span class="meta">${clips.length} clips${nUse ? `, ${nUse} ticked` : ""}</span>
      <label class="meta">this group is: <select data-g="${g}">${opts(S.group[g], "(not named yet)")}</select></label>
      <button class="btn" data-useall="${g}">tick all shown</button></div>`;
    clips.slice(0, shown).forEach(n => {
      const i = DATA.info[n] || {};
      h += `<div class="clip${S.use[n] ? " on" : ""}${S.no[n] ? " no" : ""}"><button class="btn play" data-play="${n}">&#9654;</button>
        <span class="name">${n}</span><span class="meta">${i.dur} s (${i.active} s sounding)</span><span class="meta">${i.key || ""}</span>
        <select data-c="${n}">${opts(S.clip[n], S.group[g] ? "as group: " + esc(S.group[g]) : "as group")}</select>
        <span><label class="use"><input type="checkbox" data-use="${n}"${S.use[n] ? " checked" : ""}> use</label>
        <label class="use"><input type="checkbox" data-no="${n}"${S.no[n] ? " checked" : ""}> not a sting</label></span></div>`;
    });
    if (clips.length > shown) h += `<div class="more"><button class="btn" data-more="${g}">show ${Math.min(20, clips.length - shown)} more of ${clips.length - shown}</button></div>`;
    h += "</div>";
  });
  $("#groups").innerHTML = h;
}
function tally() {
  const by = {};
  DATA.groups.forEach((clips, g) => clips.forEach(n => { if (S.use[n] && !S.no[n]) { const i = instOf(n, g) || "(unnamed)"; by[i] = (by[i] || 0) + 1; } }));
  $("#tally").textContent = Object.keys(by).length ? Object.entries(by).map(([i, n]) => `${i} ${n}`).join(" · ") : "nothing ticked yet";
  return by;
}
function prompt_() {
  const picks = {}, unnamed = [];
  DATA.groups.forEach((clips, g) => clips.forEach(n => {
    if (!S.use[n] || S.no[n]) return;
    const i = instOf(n, g);
    if (!i) { unnamed.push(n); return; }
    (picks[i] = picks[i] || []).push("dos2/" + n + ".wav");
  }));
  const named = {}; DATA.groups.forEach((c, g) => { if (S.group[g]) named["group " + (g + 1)] = S.group[g]; });
  const L = ["Instrument stings from the sting picker (data/sting_picker.html). Write this to data/sting_picks.json, rebuild the",
    "sound bank (python tools/make_sounds.py), set the instruments in addon/DnD/DnDInstruments.lua to these (with a line",
    "each about how it sounds), copy the addon and tell me to fully restart the client.", "",
    "```json", JSON.stringify(picks, null, 1), "```", ""];
  if (Object.keys(named).length) L.push("How I named the groups: " + Object.entries(named).map(([k, v]) => `${k} = ${v}`).join(", "), "");
  if (unnamed.length) L.push(`Ticked but not named (left out): ${unnamed.join(", ")}`, "");
  const junk = Object.keys(S.no).filter(n => S.no[n]);
  if (junk.length) L.push(`Not stings: ${junk.length} clips`, "");
  return L.join("\n");
}
document.addEventListener("click", e => {
  const t = e.target.closest("button"); if (!t) return;
  if (t.dataset.play) play(t.dataset.play, t);
  else if (t.dataset.more) { S.shown[t.dataset.more] = (S.shown[t.dataset.more] || 12) + 20; save(); render(); }
  else if (t.dataset.useall) { const g = +t.dataset.useall; DATA.groups[g].slice(0, S.shown[g] || 12).forEach(n => { if (!S.no[n]) S.use[n] = true; }); save(); render(); }
  else if (t.id == "copy") { $("#out").value = prompt_(); $("#out").select(); (navigator.clipboard ? navigator.clipboard.writeText($("#out").value) : Promise.resolve(document.execCommand("copy")));
    t.textContent = "Copied!"; setTimeout(() => t.textContent = "Copy prompt", 1200); }
  else if (t.id == "clear" && confirm("Clear every name and tick?")) { S = {group:{}, clip:{}, use:{}, no:{}, shown:{}}; save(); render(); }
});
document.addEventListener("change", e => {
  const t = e.target;
  const pick = v => v == "__other" ? (prompt("Which instrument?") || "").trim() : v;
  if (t.dataset.g !== undefined) { const v = pick(t.value); if (v) S.group[t.dataset.g] = v; else delete S.group[t.dataset.g]; save(); render(); }
  else if (t.dataset.c !== undefined) { const v = pick(t.value); if (v) S.clip[t.dataset.c] = v; else delete S.clip[t.dataset.c]; save(); render(); }
  else if (t.dataset.use !== undefined) { S.use[t.dataset.use] = t.checked; if (t.checked) delete S.no[t.dataset.use]; save(); render(); }
  else if (t.dataset.no !== undefined) { S.no[t.dataset.no] = t.checked; if (t.checked) delete S.use[t.dataset.no]; save(); render(); }
});
render(); tally();
</script></body></html>
"""

if __name__ == "__main__":
    main()
