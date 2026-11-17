"""The sound studio: data/sound_studio.html - a page to audition, map and plan the addon's sounds.

    python tools/make_sound_studio.py          (re-run after make_sounds.py, or when a source pack changes)

Open data/sound_studio.html in a browser (straight from disk: it plays the built bank, addon/DnD/sounds/*.ogg, and the
raw source packs, sounds-src/). Every cue is listed by situation with its variants, every creature voice with the
creatures that use it, and every clip in the source packs is searchable. Drop variants, add clips, leave notes, propose
new cues or re-voice a creature; the page keeps your work (in the browser) and "Generate prompt" turns it into a text to
paste into Claude Code, which applies it to tools/make_sounds.py (CUES / GAME_CUES) and addon/DnD/DnD.lua (VOICES).
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import make_sounds as ms  # noqa: E402
import sound_suggestions as sg  # noqa: E402

OUT = ROOT / "data" / "sound_studio.html"
LOUD = {ms.STING: "sting (loudest)", ms.BARK: "bark", ms.DICE: "dice / impact", ms.TICK: "tick (quiet)", ms.BABBLE: "babble (quiet)"}

# when each cue plays (the voices are described by their suffix, below)
SITUATIONS = {
    "d20_roll": "The big d20 of a skill check tumbles (talks, finds): the landing boom hits as the die lands.",
    "check_success": "A skill check succeeds (a different lick each time).",
    "check_failure": "A skill check fails.",
    "check_crit_success": "A skill check rolls a natural 20.",
    "check_crit_failure": "A skill check rolls a natural 1.",
    "dice_small": "The roll panel's little d20 tumbles (attacks and saves in a fight).",
    "dmg_dice": "The damage dice tumble under a hit in the roll panel.",
    "crit_hit": "An attack roll is a critical hit.",
    "crit_miss": "An attack roll is a natural 1.",
    "evade": "An enemy's attack misses you: the deflect (with the MISSED! toast).",
    "evade_sting": "...and the little fanfare after the deflect.",
    "save_ok": "A saving throw succeeds (roll panel).",
    "save_fail": "A saving throw fails (roll panel).",
    "hit_fire": "Fire damage lands.", "hit_cold": "Cold damage lands.", "hit_lightning": "Lightning damage lands.",
    "hit_thunder": "Thunder damage lands.", "hit_acid": "Acid damage lands.", "hit_necrotic": "Necrotic damage lands.",
    "hit_psychic": "Psychic damage lands.", "hit_poison": "Poison damage lands.", "hit_force": "Force damage lands.",
    "hit_slashing": "Slashing damage lands (swords, axes, claws).", "hit_piercing": "Piercing damage lands (arrows, spears, bites).",
    "hit_bludgeoning": "Bludgeoning damage lands (maces, fists, slams).",
    "hit_radiant": "Radiant damage lands.",
    "combat_start": "A fight starts (the horn).",
    "combat_drums": "Drums under the start of a fight.",
    "your_turn": "Your turn comes up.",
    "enemy_turn": "An enemy's turn comes up.",
    "threatened": "You're in reach of an enemy that could make an Opportunity Attack (\"Watch out!\").",
    "enemy_down": "An enemy falls.",
    "loot": "Coin or loot after a kill or a find.",
    "knocked_prone": "Someone is knocked prone.",
    "level_up": "You level up.",
    "spell_power": "Self-cast power-ups with no sound of their own: Rage, Reckless Attack, Action Surge.",
    "spell_guard": "Patient Defense.",
    "spell_heal": "Second Wind, Wholeness of Body.",
    "spell_charge": "Metamagic, Font of Magic.",
    "spell_poof": "Cloak of Shadows, Shadow Step.",
    "spell_wind": "Step of the Wind, Cunning Action: Dash.",
    "spell_dark": "Tides of Chaos, Dark One's Own Luck.",
    "spell_luck": "Bend Luck.",
    "act_dash": "You Dash (or Cunning Action: Dash).", "act_disengage": "You Disengage (or Cunning Action: Disengage).",
    "act_jump": "You Jump.", "act_shove": "You Shove someone.", "act_help": "You Help a downed ally back up.",
    "act_hide": "You Hide.", "act_throw": "You Throw something.", "act_rest": "You take a Short Rest.",
    "act_end_turn": "You end your turn.",
    "victory": "A fight is won (the VICTORY banner).",
    "resolved": "A conversation ends in peace (the item-get fanfare).",
    "defeat": "The party is wiped out.",
    "cleared": "A whole zone is cleared.",
    "heartbeat": "You're badly hurt: a slow lub-dub.",
    "clue": "You learn a clue in a conversation, or a find teaches you something.",
    "talk_open": "A conversation opens.",
    "talk_pick": "You pick a conversation option.",
    "patience_drop": "A talker's patience drops.",
    "me_pissed": "Your character grumbles when a check fails badly.",
    "babble": "The gibberish syllables while a line types (anyone without a voice of their own).",
    # treat minigames
    "game_open": "A treat minigame opens.", "game_rock_hit": "A pick strikes rock (geode, dig).",
    "game_rock_break": "Rock breaks open.", "game_crystal": "A crystal chimes.", "game_ice_hit": "A pick strikes ice.",
    "game_ice_break": "Ice shatters.", "game_dig": "Digging.", "game_reveal": "A minigame reveals its prize.",
    "game_secret": "A hidden thing is found in a minigame.", "game_wrong": "A wrong move in a minigame.",
    "game_solved": "A minigame is solved.", "game_pin": "A lock pin sets / a tick.", "game_pick_snap": "A lockpick snaps.",
    "game_unlock": "A lock opens.", "game_creak": "Something creaks (a lid, a web).", "game_pop": "A small pop or bounce.",
    "game_lid": "A lid falls.", "game_slosh": "Water sloshes.", "game_sift": "Sifting sand or dirt.",
    "game_stone": "A stone is set down or picked up.", "game_tumbler": "A tumbler clicks.", "game_dial": "A dial turns.",
    "game_slide": "A block slides.", "game_flow": "Water flows / drains.", "game_flip": "A page turns.",
    "game_beam": "A beam or plank is lifted.", "game_rubble": "Rubble falls.", "game_zap": "A shock / zap.",
    "game_pour": "Something is poured.", "game_reel": "A fishing line reels.", "game_splash": "A splash.",
    "game_snap": "A line or web snaps.", "game_wheel": "A letter wheel turns.", "game_cup": "A cup is lifted (shell game).",
    "game_bellows": "Bellows puff up a fire.", "game_hiss": "Steam hisses.", "game_step": "Footsteps.",
    "game_drum": "A drum beat.", "game_squeak": "A squeak or scamper.", "game_drip": "Water drips.",
    "game_whoosh": "A throw / whoosh.",
    # the tavern
    "tav_card": "A card is dealt or turned at the tavern table.", "tav_drink": "A drink is downed.",
    "tav_win": "You win at the tavern table.", "tav_bet": "Coins go on the table.", "tav_lose": "You lose at the tavern table.",
}
VOICE_SUFFIX = {
    "what": "speaks a line in a conversation",
    "pissed": "their patience drops (annoyed)",
    "attack": "a talk turns into a fight, or they enter combat (battle cry)",
    "yes": "a talk with them ends in peace (agreeable)",
    "babble": "the gibberish syllables while their line types",
}
CATEGORIES = [
    ("Dice and checks", lambda c: c in ("d20_roll", "dice_small", "dmg_dice") or c.startswith("check_")),
    ("Attack and save results", lambda c: c in ("crit_hit", "crit_miss", "evade", "evade_sting", "save_ok", "save_fail")),
    ("Damage landing, by type", lambda c: c.startswith("hit_")),
    ("Combat flow", lambda c: c in ("combat_start", "combat_drums", "your_turn", "enemy_turn", "threatened", "enemy_down",
                                    "loot", "knocked_prone", "level_up", "victory", "defeat", "heartbeat")),
    ("Common actions", lambda c: c.startswith("act_")),
    ("Class actions (no sound of their own)", lambda c: c.startswith("spell_")),
    ("Story and conversation", lambda c: c in ("resolved", "cleared", "clue", "talk_open", "talk_pick", "patience_drop",
                                               "me_pissed", "babble")),
    ("Treat minigames", lambda c: c.startswith("game_")),
    ("The tavern", lambda c: c.startswith("tav_")),
    ("Instrument stings (yours, when an enemy falls on your turn)", lambda c: c.startswith("sting_")),
    ("Instrument motifs (yours, when a talk ends in peace)", lambda c: c.startswith("motif_")),
]


def source_label(src):
    kind = src[0]
    if kind == "bg3":
        return f"bg3 recording {src[1]:.2f}-{src[2]:.2f} s"
    trim = src[2] if len(src) > 2 else None
    t = f" ({trim[0]}-{trim[1]} s)" if trim else ""
    return f"{kind}: {src[1]}{t}"


def clip_seconds(f):
    """A clip's length in seconds (wav only; 0 if it can't be read)."""
    import wave
    try:
        with wave.open(str(f)) as w:
            return round(w.getnframes() / w.getframerate(), 2)
    except Exception:
        return 0


def main():
    cues = dict(ms.CUES)
    cues.update(ms.GAME_CUES)
    ms.CUES = cues
    ms.apply_bk_picks()
    ms.apply_sting_picks()
    cues = ms.CUES
    counts = dict(re.findall(r"^\s+(\w+) = (\d+),", (ROOT / "addon" / "DnD" / "DnDSounds.lua").read_text(encoding="utf-8"), re.M))
    lua = (ROOT / "addon" / "DnD" / "DnD.lua").read_text(encoding="utf-8")
    vblock = lua[lua.index("local VOICES = {"):lua.index("local function VoiceOf")]
    voices = re.findall(r'\{ "([^"]+)", "(\w+)" \}', vblock)
    # every cue in the bank (and every voice name), its variants, sources, loudness and situation
    data_cues = []
    voice_names = sorted({v for _, v in voices} | {c.rsplit("_", 1)[0] for c in counts if c.rsplit("_", 1)[-1] in VOICE_SUFFIX
                                                     and c not in SITUATIONS})
    for cue in sorted(set(counts) | set(cues)):
        loud, sources = cues.get(cue, (ms.BK_CUES.get(cue, ms.BARK), []))
        suffix = cue.rsplit("_", 1)[-1]
        voice = cue.rsplit("_", 1)[0] if suffix in VOICE_SUFFIX and cue not in SITUATIONS else None
        cat = "Creature voices" if voice else next((name for name, test in CATEGORIES if test(cue)), "Other")
        data_cues.append({
            "cue": cue, "n": int(counts.get(cue, 0)), "cat": cat, "voice": voice, "suffix": suffix if voice else None,
            "loud": LOUD.get(loud, str(loud)), "sources": [source_label(s) for s in sources],
            "when": SITUATIONS.get(cue) or (f"{voice}: {VOICE_SUFFIX[suffix]}" if voice else ""),
        })
    # the source packs: every clip, relative to data/
    src, dur = [], []
    # every pack folder (a new download unpacked into sounds-src/<pack>/ shows up by itself); the bank's own first
    known = ["wc3", "wc2", "oot", "sfx", "bk", "bg3"]
    folders = known + sorted(d.name for d in ms.SRC.iterdir() if d.is_dir() and d.name not in known + ["soundfont"]
                                    and not d.name.startswith("_"))   # (_downloads, _tools: archives, not clips)
    for pack in folders:
        for f in sorted((ms.SRC / pack).rglob("*")):
            if f.suffix.lower() in (".wav", ".ogg", ".mp3"):
                src.append(f.relative_to(ms.SRC).as_posix())
                dur.append(clip_seconds(f))
    # the newer packs' clips the bank already uses (as ("pack", path)); the rest of those packs are unassigned
    in_bank = sorted({sp[1] for _, sources in cues.values() for sp in sources if sp[0] == "pack"})
    # suggestions (every file must exist)
    have = set(src)
    def clips(lst):
        out = [[path + ".wav", why] for path, why in lst]
        for c, _ in out:
            assert c in have, f"sound_suggestions: no such clip sounds-src/{c}"
        return out
    suggest = {}
    for cue, lst in sg.SUGGEST.items():
        assert cue in counts or cue in cues, f"sound_suggestions: no cue {cue}"
        suggest[cue] = [c for c in clips(lst) if c[0] not in in_bank]
    new_suggest = [{"name": n, "when": w, "clips": clips(lst)} for n, w, lst in sg.NEW_SUGGEST]
    spell = dict(re.findall(r'\["([^"]+)"\] = "(spell_\w+)"', lua))
    data = {"cues": data_cues, "voices": voices, "voiceNames": voice_names, "src": src, "dur": dur, "spellSounds": spell,
            "newPacks": [f for f in folders if f not in known], "inBank": in_bank, "suggest": suggest,
            "newSuggest": new_suggest,
            "categories": [c for c, _ in CATEGORIES] + ["Creature voices", "Other"]}
    html = TEMPLATE.replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
    OUT.write_text(html, encoding="utf-8")
    print(f"{OUT}: {len(data_cues)} cues, {len(voices)} creature patterns, {len(src)} source clips, "
          f"{sum(len(v) for v in suggest.values())} suggestions for {len(suggest)} cues, {len(new_suggest)} new cues")


TEMPLATE = r"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Sound Studio</title>
<style>
:root{--bg:#16130f;--panel:#211c16;--panel2:#2a241c;--line:#3b3226;--text:#eadfc8;--dim:#a8987c;--gold:#e6b84a;--red:#e0604f;
--green:#7fcf6a;--blue:#6fb2e8;--chip:#33291e}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--text);font:14px/1.45 system-ui,Segoe UI,sans-serif}
header{position:sticky;top:0;z-index:5;background:#120f0b;border-bottom:1px solid var(--line);padding:10px 16px;display:flex;
gap:14px;align-items:center;flex-wrap:wrap}
h1{font:600 18px Georgia,serif;color:var(--gold);margin:0 8px 0 0}
nav button{background:none;border:1px solid transparent;color:var(--dim);padding:6px 12px;border-radius:6px;cursor:pointer;font:inherit}
nav button.on{border-color:var(--gold);color:var(--gold)}
#count{margin-left:auto;color:var(--dim);font-size:13px}
main{padding:14px 16px 80px;max-width:1200px;margin:0 auto}
.tab{display:none}.tab.on{display:block}
details{background:var(--panel);border:1px solid var(--line);border-radius:8px;margin:0 0 10px}
summary{cursor:pointer;padding:10px 14px;font-weight:600;color:var(--gold);list-style:none}
summary::-webkit-details-marker{display:none}summary:before{content:"\25B8  ";color:var(--dim)}details[open]>summary:before{content:"\25BE  "}
.cue{border-top:1px solid var(--line);padding:10px 14px;display:grid;grid-template-columns:200px 1fr;gap:4px 14px}
.cue.changed{background:#2b2417}
.name{font:600 13px ui-monospace,Consolas,monospace;color:var(--text);word-break:break-all}
.when{color:var(--dim);font-size:13px}
.meta{font-size:12px;color:#7d6f58}
.vars{display:flex;flex-wrap:wrap;gap:6px;margin:4px 0}
.v{display:inline-flex;align-items:center;border:1px solid var(--line);border-radius:6px;overflow:hidden;background:var(--panel2)}
.v button{background:none;border:0;color:var(--text);padding:4px 8px;cursor:pointer;font:inherit}
.v button.play:hover{color:var(--gold)}.v.drop{opacity:.45;border-color:var(--red)}.v.drop .play{text-decoration:line-through}
.v .x{color:var(--dim);border-left:1px solid var(--line)}.v .x:hover{color:var(--red)}
.v.add{border-color:#4f6e3a}.v.add .play{color:var(--green)}
.row{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin-top:4px}
select,input[type=text],textarea{background:#120f0b;color:var(--text);border:1px solid var(--line);border-radius:6px;padding:5px 8px;font:inherit}
textarea{width:100%;min-height:34px;resize:vertical}
.btn{background:var(--chip);border:1px solid var(--line);color:var(--text);border-radius:6px;padding:5px 10px;cursor:pointer;font:inherit}
.btn:hover{border-color:var(--gold)}.btn.gold{background:var(--gold);color:#1a1409;border-color:var(--gold);font-weight:600}
.chips{display:flex;flex-wrap:wrap;gap:6px}.chip{background:var(--chip);border:1px solid var(--line);border-radius:12px;padding:2px 9px;font-size:12px}
.chip.on{border-color:var(--gold);color:var(--gold)}
.list{background:var(--panel);border:1px solid var(--line);border-radius:8px}
.srow{display:grid;grid-template-columns:40px 1fr 260px;gap:8px;align-items:center;padding:5px 10px;border-top:1px solid var(--line)}
.srow:first-child{border-top:0}.path{font:12px ui-monospace,Consolas,monospace;word-break:break-all}
.srow .pk{color:var(--dim);font-size:11px;text-transform:uppercase;margin-right:6px}
.help{color:var(--dim);font-size:13px;margin:0 0 12px}
#prompt{min-height:340px;font:12px ui-monospace,Consolas,monospace}
.playing{color:var(--gold)!important}
.toolbar{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin-bottom:12px}
.vgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:10px}
.vcard{background:var(--panel);border:1px solid var(--line);border-radius:8px;padding:10px 12px}
.vcard h3{margin:0 0 4px;font:600 15px Georgia,serif;color:var(--gold)}
.miss{color:#c98a5a;font-size:12px}
.v.sug{border-style:dashed;border-color:var(--blue);background:#17222c}.v.sug .play{color:var(--blue)}
.v.sug .ok{color:var(--green)}.v.sug.add{border-style:solid;border-color:#4f6e3a;background:var(--panel2)}
.v.sug.add .play{color:var(--green)}
.new{background:var(--blue);color:#0d1620;font-size:10px;font-weight:700;border-radius:3px;padding:0 4px;margin-right:6px}
.new.kept{background:var(--green)}
.cue.hassug{box-shadow:inset 3px 0 0 var(--blue)}.sugn{color:var(--blue);font-weight:400}
.dur{color:#7d6f58;font-size:11px;margin-left:6px}
@media (max-width:700px){.cue{grid-template-columns:1fr}.srow{grid-template-columns:34px 1fr}.srow>:last-child{grid-column:1/-1}}
</style></head><body>
<header><h1>Sound Studio</h1>
<nav><button data-tab="cues" class="on">Cues</button><button data-tab="voices">Creature voices</button>
<button data-tab="src">Source clips</button><button data-tab="out">Changes &amp; prompt</button></nav>
<span id="count"></span></header>
<main>
<section id="cues" class="tab on">
<p class="help">Every sound the addon plays, by situation. Click a variant to hear it; &times; marks it to be dropped. Add clips
from <b>Source clips</b>, leave a note, or ask for it louder or quieter. Changed cues are highlighted.</p>
<div class="toolbar"><input type="text" id="cueSearch" placeholder="filter cues..." size="28">
<button class="btn" id="newCueBtn">+ Propose a new cue / situation</button>
<label class="chip"><input type="checkbox" id="sugOnly"> only cues with suggestions waiting</label>
<label class="chip"><input type="checkbox" id="showDismissed"> show dismissed</label></div>
<p class="help"><span class="new">NEW</span>Blue dashed chips are clips from the new packs suggested for a cue (picked by name, not
yet assigned): play them, &check; keeps one (it turns green and goes in the prompt), &times; dismisses it.</p>
<div id="cueList"></div></section>
<section id="voices" class="tab">
<p class="help">Each creature voice: the creatures that use it (by name pattern, from DnD.lua's VOICES) and its four kinds of line.
Re-voice a creature, or add a pattern for creatures that have no voice yet.</p>
<div class="toolbar"><input type="text" id="voiceSearch" placeholder="filter voices or creatures..." size="30">
<button class="btn" id="newPatternBtn">+ Give a creature a voice</button></div>
<div id="voiceList" class="vgrid"></div></section>
<section id="src" class="tab">
<p class="help">Every clip in the source packs (sounds-src/). Search by words in the path (all must match), filter by pack,
play, and add to a cue. Starred clips gather at the top for a shortlist. <span class="new">NEW</span> marks a clip from a new pack
that isn't assigned to anything yet (green once you've kept it for a cue). The Wind Waker pack (ww) is numbered rather than named:
its lengths help.</p>
<div class="toolbar"><input type="text" id="srcSearch" placeholder="e.g. troll what   or   fire hit" size="34">
<span class="chips" id="packChips"></span><label class="chip"><input type="checkbox" id="starOnly"> starred only</label>
<label class="chip"><input type="checkbox" id="newOnly"> new &amp; unassigned only</label></div>
<div id="srcInfo" class="help"></div><div id="srcList" class="list"></div>
<div class="row" style="margin-top:10px"><button class="btn" id="more">Show more</button></div></section>
<section id="out" class="tab">
<p class="help">Everything you've changed, as a prompt to paste into Claude Code. Your work is kept in this browser between
visits; export it to keep a copy.</p>
<div class="toolbar"><button class="btn gold" id="gen">Generate prompt</button><button class="btn" id="copy">Copy</button>
<button class="btn" id="exportBtn">Export JSON</button><label class="btn">Import JSON<input type="file" id="importFile"
accept=".json" hidden></label><button class="btn" id="clearAll">Clear everything</button></div>
<label class="help">General notes (anything else - a mood, a mixing complaint, ideas):</label>
<textarea id="general" placeholder="e.g. the hit sounds are too loud next to the dice"></textarea>
<textarea id="prompt" readonly placeholder="Press Generate prompt"></textarea></section>
</main>
<script>
const DATA = /*DATA*/null;
const SOUNDS = "../addon/DnD/sounds/", SRC = "../sounds-src/";
const $ = s => document.querySelector(s), esc = s => String(s).replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
let S = {cues:{}, newCues:[], revoice:{}, patterns:[], stars:[], general:"", sugg:{}};
try { const saved = JSON.parse(localStorage.getItem("soundStudio") || "null"); if (saved) S = Object.assign(S, saved); } catch (e) {}
S.sugg = S.sugg || {};
const DUR = new Map(DATA.src.map((p, i) => [p, DATA.dur[i]]));
const fmtDur = p => DUR.get(p) ? DUR.get(p).toFixed(1) + " s" : "";
const isNew = p => DATA.newPacks.includes(p.split("/")[0]);
// suggestions: cue|path -> "ok" (kept) / "no" (dismissed) / unset (waiting)
const sugList = c => DATA.suggest[c] || [];
const sugKept = c => sugList(c).filter(([p]) => S.sugg[c + "|" + p] == "ok").map(x => x[0]);
const sugWaiting = c => sugList(c).filter(([p]) => !S.sugg[c + "|" + p]).length;
const newSugWaiting = () => DATA.newSuggest.filter(n => !S.sugg["new:" + n.name]);
const sugBy = {};   // path -> the cues it's suggested for
Object.entries(DATA.suggest).forEach(([c, l]) => l.forEach(([p]) => (sugBy[p] = sugBy[p] || []).push(c)));
DATA.newSuggest.forEach(n => n.clips.forEach(([p]) => (sugBy[p] = sugBy[p] || []).push(n.name + " (new)")));
function keptFor(p) {   // the cues a new-pack clip has been given to so far (kept suggestions, adds, new cues)
  const out = Object.keys(DATA.suggest).filter(c => S.sugg[c + "|" + p] == "ok");
  Object.entries(S.cues).forEach(([c, st]) => { if (st.add.includes(p)) out.push(c); });
  S.newCues.forEach(n => { if (n.add.includes(p)) out.push(n.name); });
  return [...new Set(out)];
}
function save() { try { localStorage.setItem("soundStudio", JSON.stringify(S)); } catch (e) {} count(); }
function cueState(c) { return S.cues[c] || (S.cues[c] = {drop:[], add:[], note:"", level:""}); }
function changed(c) { const s = S.cues[c]; return !!(s && (s.drop.length || s.add.length || s.note || s.level)) || sugKept(c).length > 0; }
const touchedCues = () => [...new Set(Object.keys(S.cues).concat(Object.keys(DATA.suggest)))];
function count() {
  const n = touchedCues().filter(changed).length + S.newCues.length + Object.keys(S.revoice).length + S.patterns.length;
  const w = Object.keys(DATA.suggest).reduce((a, c) => a + sugWaiting(c), 0) + newSugWaiting().length;
  $("#count").innerHTML = (n ? n + " change" + (n > 1 ? "s" : "") + " so far" : "no changes yet") +
    (w ? ` &middot; <span class="sugn">${w} suggestion${w > 1 ? "s" : ""} waiting</span>` : "");
}
// one player for everything: a click plays, another click on the same stops
const audio = new Audio(); let playingBtn = null;
function play(url, btn) {
  if (playingBtn === btn && !audio.paused) { audio.pause(); btn.classList.remove("playing"); playingBtn = null; return; }
  if (playingBtn) playingBtn.classList.remove("playing");
  audio.src = url; audio.currentTime = 0; audio.play().catch(() => {});
  playingBtn = btn; btn && btn.classList.add("playing");
}
audio.onended = () => { if (playingBtn) playingBtn.classList.remove("playing"); playingBtn = null; };
const allCueNames = () => DATA.cues.map(c => c.cue).concat(S.newCues.map(n => n.name)).sort();

// ---------- cues
function variantsHtml(c) {
  const st = cueState(c.cue); let h = "";
  for (let i = 1; i <= c.n; i++) {
    const drop = st.drop.includes(i);
    h += `<span class="v${drop ? " drop" : ""}"><button class="play" data-url="${SOUNDS}${c.cue}_${i}.ogg">&#9654; ${i}</button>` +
         `<button class="x" title="drop this variant" data-drop="${c.cue}|${i}">&times;</button></span>`;
  }
  st.add.forEach((p, k) => h += `<span class="v add"><button class="play" data-url="${SRC}${esc(p)}" title="${esc(p)}">&#9654; + ${esc(p.split("/").pop())}</button>` +
         `<button class="x" title="remove" data-unadd="${c.cue}|${k}">&times;</button></span>`);
  const showNo = $("#showDismissed") && $("#showDismissed").checked;
  sugList(c.cue).forEach(([p, why]) => {
    const k = c.cue + "|" + p, st = S.sugg[k];
    if (st == "no" && !showNo) return;
    const pk = p.split("/")[0], name = p.split("/").pop().replace(/\.wav$/, "");
    h += `<span class="v sug${st == "ok" ? " add" : ""}${st == "no" ? " drop" : ""}"><button class="play" data-url="${SRC}${esc(p)}" ` +
         `title="${esc(why)} - ${esc(p)} ${fmtDur(p)}">&#9654; ${st == "ok" ? "&check; " : ""}${pk}: ${esc(name)}</button>` +
         (st == "ok" ? "" : `<button class="x ok" title="keep: assign it to this cue" data-sugok="${esc(k)}">&check;</button>`) +
         `<button class="x" title="${st == "ok" ? "un-keep" : st == "no" ? "bring it back" : "dismiss"}" data-sugno="${esc(k)}">${st == "no" ? "&#8634;" : "&times;"}</button></span>`;
  });
  return h || '<span class="meta">no variants built yet</span>';
}
function cueHtml(c) {
  const st = cueState(c.cue);
  return `<div class="cue${changed(c.cue) ? " changed" : ""}${sugWaiting(c.cue) ? " hassug" : ""}" id="cue-${c.cue}"><div><div class="name">${c.cue}</div>
    <div class="meta">${esc(c.loud)}</div></div><div><div class="when">${esc(c.when || "")}</div>
    <div class="vars">${variantsHtml(c)}</div>
    <div class="meta" title="${esc(c.sources.join("\n"))}">${c.sources.length} source${c.sources.length == 1 ? "" : "s"}: ${esc(c.sources.slice(0, 3).join(" | "))}${c.sources.length > 3 ? " ..." : ""}</div>
    <div class="row"><select data-level="${c.cue}"><option value="">loudness: as is</option><option${st.level == "louder" ? " selected" : ""}>louder</option>
    <option${st.level == "quieter" ? " selected" : ""}>quieter</option></select>
    <input type="text" data-note="${c.cue}" value="${esc(st.note)}" placeholder="note (what it should sound like, where else it should play...)" style="flex:1;min-width:200px"></div></div></div>`;
}
function renderCues() {
  const q = $("#cueSearch").value.toLowerCase().trim(), sugOnly = $("#sugOnly").checked;
  let h = "";
  const ns = newSugWaiting();
  if (ns.length) {
    h += `<details open><summary>Suggested new cues <span class="sugn">(${ns.length} waiting)</span></summary>`;
    ns.forEach(n => {
      h += `<div class="cue hassug"><div><div class="name"><span class="new">NEW</span>${esc(n.name)}</div><div class="meta">suggested</div></div>
        <div><div class="when">${esc(n.when)}</div><div class="vars">` +
        n.clips.map(([p, why]) => `<span class="v sug"><button class="play" data-url="${SRC}${esc(p)}" title="${esc(why)} - ${esc(p)} ${fmtDur(p)}">&#9654; ${esc(p.split("/").pop().replace(/\.wav$/, ""))}</button></span>`).join("") +
        `</div><div class="row"><button class="btn" data-newok="${esc(n.name)}">&check; Keep this cue (with all its clips; trim them after)</button>
        <button class="btn" data-newno="${esc(n.name)}">&times; Dismiss</button></div></div></div>`;
    });
    h += "</details>";
  }
  if (S.newCues.length) {
    h += `<details open><summary>Proposed new cues (${S.newCues.length})</summary>`;
    S.newCues.forEach((n, k) => {
      h += `<div class="cue changed"><div><div class="name">${esc(n.name)}</div><div class="meta">new</div></div><div>
        <textarea data-newwhen="${k}" placeholder="when should it play?">${esc(n.when)}</textarea><div class="vars">` +
        n.add.map((p, j) => `<span class="v add"><button class="play" data-url="${SRC}${esc(p)}" title="${esc(p)}">&#9654; ${esc(p.split("/").pop())}</button>` +
        `<button class="x" data-newunadd="${k}|${j}">&times;</button></span>`).join("") +
        `</div><div class="row"><span class="meta">add clips from Source clips</span><button class="btn" data-newdel="${k}">delete this proposal</button></div></div></div>`;
    });
    h += "</details>";
  }
  for (const cat of DATA.categories) {
    if (cat == "Creature voices") continue;
    const list = DATA.cues.filter(c => c.cat == cat && (!q || c.cue.includes(q) || (c.when || "").toLowerCase().includes(q))
                                  && (!sugOnly || sugWaiting(c.cue)));
    if (!list.length) continue;
    const nch = list.filter(c => changed(c.cue)).length, nw = list.reduce((a, c) => a + sugWaiting(c.cue), 0);
    h += `<details${q || nch || sugOnly ? " open" : ""}><summary>${cat} (${list.length})${nch ? ` - ${nch} changed` : ""}` +
         `${nw ? ` <span class="sugn">- ${nw} suggestion${nw > 1 ? "s" : ""} waiting</span>` : ""}</summary>${list.map(cueHtml).join("")}</details>`;
  }
  $("#cueList").innerHTML = h;
}

// ---------- voices
function renderVoices() {
  const q = $("#voiceSearch").value.toLowerCase().trim();
  const byVoice = {};
  DATA.voices.forEach(([pat, v]) => (byVoice[v] = byVoice[v] || []).push(pat));
  let h = "";
  for (const v of DATA.voiceNames) {
    const pats = byVoice[v] || [];
    if (q && !v.includes(q) && !pats.some(p => p.toLowerCase().includes(q))) continue;
    const lines = ["what", "pissed", "attack", "yes", "babble"].map(sfx => {
      const c = DATA.cues.find(x => x.cue == v + "_" + sfx);
      if (!c) return sfx == "babble" ? "" : `<div class="miss">no "${sfx}" lines - <a href="#" data-mkcue="${v}_${sfx}">propose some</a></div>`;
      return `<div><span class="meta">${sfx}</span> <span class="vars" style="display:inline-flex">${variantsHtml(c)}</span></div>`;
    }).join("");
    h += `<div class="vcard"><h3>${v}</h3><div class="chips" style="margin-bottom:6px">` +
      pats.map(p => `<span class="chip${S.revoice[p] ? " on" : ""}" title="re-voice">${esc(p)}${S.revoice[p] ? " &rarr; " + esc(S.revoice[p]) : ""}
        <select data-revoice="${esc(p)}" style="padding:0 2px;font-size:11px"><option value="">re-voice...</option>${DATA.voiceNames.filter(x => x != v).map(x =>
        `<option${S.revoice[p] == x ? " selected" : ""}>${x}</option>`).join("")}</select></span>`).join("") +
      (pats.length ? "" : '<span class="meta">no creatures use it yet</span>') + `</div>${lines}</div>`;
  }
  if (S.patterns.length)
    h = `<div class="vcard" style="grid-column:1/-1"><h3>New creature voices</h3>` + S.patterns.map((p, k) =>
      `<div class="row"><input type="text" data-patname="${k}" value="${esc(p.pattern)}" placeholder="name or part of it (e.g. Bloodfang)">
      &rarr; <select data-patvoice="${k}">${DATA.voiceNames.map(x => `<option${p.voice == x ? " selected" : ""}>${x}</option>`).join("")}
      <option${p.voice == "(new voice)" ? " selected" : ""}>(new voice)</option></select>
      <input type="text" data-patnote="${k}" value="${esc(p.note || "")}" placeholder="note" style="flex:1"><button class="btn" data-patdel="${k}">&times;</button></div>`).join("") + "</div>" + h;
  $("#voiceList").innerHTML = h;
}

// ---------- source clips
let srcShown = 200, pack = "";
const packs = [...new Set(DATA.src.map(p => p.split("/")[0]))];
$("#packChips").innerHTML = ['all'].concat(packs).map(p => `<span class="chip${(p == "all" ? "" : p) == pack ? " on" : ""}" data-pack="${p}">${p}</span>`).join("");
function cueOptions() { return '<option value="">add to cue...</option>' + allCueNames().map(n => `<option>${n}</option>`).join(""); }
function srcBadge(p) {
  if (!isNew(p)) return "";
  if (DATA.inBank.includes(p)) return '<span class="new kept" title="already in the bank">IN BANK</span>';
  const k = keptFor(p);
  return k.length ? `<span class="new kept" title="kept for ${esc(k.join(", "))} (not built yet)">KEPT: ${esc(k.join(", "))}</span>`
                  : '<span class="new" title="from a new pack, not assigned to anything">NEW</span>';
}
function renderSrc() {
  const words = $("#srcSearch").value.toLowerCase().split(/\s+/).filter(Boolean);
  let list = DATA.src.filter(p => (!pack || p.startsWith(pack + "/")) && words.every(w => p.toLowerCase().includes(w)));
  if ($("#starOnly").checked) list = list.filter(p => S.stars.includes(p));
  if ($("#newOnly").checked) list = list.filter(p => isNew(p) && !keptFor(p).length && !DATA.inBank.includes(p));
  list.sort((a, b) => (S.stars.includes(b) ? 1 : 0) - (S.stars.includes(a) ? 1 : 0));
  $("#srcInfo").textContent = `${list.length} clip${list.length == 1 ? "" : "s"}${list.length > srcShown ? ` (showing ${srcShown})` : ""}`;
  const opts = cueOptions();
  $("#srcList").innerHTML = list.slice(0, srcShown).map(p => `<div class="srow"><button class="btn play" data-url="${SRC}${esc(p)}">&#9654;</button>
    <div class="path">${srcBadge(p)}<span class="pk">${p.split("/")[0]}</span>${esc(p.split("/").slice(1).join("/"))}<span class="dur">${fmtDur(p)}</span>
    ${sugBy[p] ? `<div class="meta sugn">suggested for ${esc(sugBy[p].join(", "))}</div>` : ""}</div>
    <div class="row" style="margin:0"><button class="btn" data-star="${esc(p)}" title="star">${S.stars.includes(p) ? "&#9733;" : "&#9734;"}</button>
    <select data-addto="${esc(p)}">${opts}</select></div></div>`).join("");
  $("#more").style.display = list.length > srcShown ? "" : "none";
}

// ---------- the prompt
function generate() {
  S.general = $("#general").value; save();
  const L = ["Sound changes from the sound studio (data/sound_studio.html). Apply them to tools/make_sounds.py (CUES / GAME_CUES)",
    "and addon/DnD/DnD.lua (VOICES, and any wiring for new cues), rebuild the bank (python tools/make_sounds.py), copy the addon",
    "and tell me to fully restart the client. Source clips are paths under sounds-src/; variant numbers are the built",
    "addon/DnD/sounds/<cue>_<n>.ogg files. A clip from a pack make_sounds has no kind for goes in as (\"pack\", \"<path under sounds-src>\").", ""];
  const cues = touchedCues().filter(changed).sort();
  if (cues.length) {
    L.push("Changes to existing cues:");
    for (const c of cues) {
      const s = S.cues[c] || {drop:[], add:[], note:"", level:""}, d = DATA.cues.find(x => x.cue == c), parts = [];
      const adds = s.add.concat(sugKept(c).filter(p => !s.add.includes(p)));
      if (s.drop.length) parts.push("drop variant" + (s.drop.length > 1 ? "s " : " ") + s.drop.sort((a, b) => a - b).join(", "));
      if (adds.length) parts.push("add " + adds.map(p => '"sounds-src/' + p + '"').join(", "));
      if (s.level) parts.push("make it " + s.level);
      if (s.note) parts.push('note: "' + s.note + '"');
      L.push(`- ${c}${d && d.when ? " (" + d.when + ")" : ""}: ${parts.join("; ")}`);
    }
    L.push("");
  }
  const nc = S.newCues.filter(n => n.name);
  if (nc.length) {
    L.push("New cues (wire each one up where it says it should play):");
    nc.forEach(n => L.push(`- ${n.name}: plays when "${n.when || "?"}"; clips: ${n.add.length ? n.add.map(p => '"sounds-src/' + p + '"').join(", ") : "(pick some)"}`));
    L.push("");
  }
  const rv = Object.keys(S.revoice);
  if (rv.length || S.patterns.some(p => p.pattern)) {
    L.push("Creature voices (DnD.lua VOICES):");
    rv.forEach(p => { const was = (DATA.voices.find(v => v[0] == p) || [])[1]; L.push(`- "${p}": use the ${S.revoice[p]} voice (was ${was})`); });
    S.patterns.filter(p => p.pattern).forEach(p => L.push(`- new: creatures named like "${p.pattern}" get the ${p.voice} voice${p.note ? ' - note: "' + p.note + '"' : ""}`));
    L.push("");
  }
  if (S.general) { L.push("General notes:", S.general, ""); }
  if (L.length == 5) L.push("(no changes yet)");
  $("#prompt").value = L.join("\n");
}

// ---------- events
document.addEventListener("click", e => {
  const t = e.target.closest("button, a, .chip");
  if (!t) return;
  if (t.dataset.tab) {
    document.querySelectorAll("nav button").forEach(b => b.classList.toggle("on", b == t));
    document.querySelectorAll(".tab").forEach(s => s.classList.toggle("on", s.id == t.dataset.tab));
    if (t.dataset.tab == "voices") renderVoices();
    if (t.dataset.tab == "src") renderSrc();
    if (t.dataset.tab == "out") { $("#general").value = S.general || ""; generate(); }
  } else if (t.dataset.url) play(t.dataset.url, t);
  else if (t.dataset.drop) {
    const [c, i] = t.dataset.drop.split("|"), st = cueState(c), n = +i;
    st.drop = st.drop.includes(n) ? st.drop.filter(x => x != n) : st.drop.concat(n); save(); rerender();
  } else if (t.dataset.unadd) { const [c, k] = t.dataset.unadd.split("|"); cueState(c).add.splice(+k, 1); save(); rerender(); }
  else if (t.dataset.newunadd) { const [k, j] = t.dataset.newunadd.split("|"); S.newCues[+k].add.splice(+j, 1); save(); renderCues(); }
  else if (t.dataset.sugok) { S.sugg[t.dataset.sugok] = "ok"; save(); rerender(); }
  else if (t.dataset.sugno) { const k = t.dataset.sugno; if (S.sugg[k]) delete S.sugg[k]; else S.sugg[k] = "no"; save(); rerender(); }
  else if (t.dataset.newok) { const n = DATA.newSuggest.find(x => x.name == t.dataset.newok);
    S.sugg["new:" + n.name] = "ok"; S.newCues.push({name: n.name, when: n.when, add: n.clips.map(x => x[0])}); save(); renderCues(); }
  else if (t.dataset.newno) { S.sugg["new:" + t.dataset.newno] = "no"; save(); renderCues(); }
  else if (t.dataset.newdel) { const gone = S.newCues.splice(+t.dataset.newdel, 1)[0]; if (gone) delete S.sugg["new:" + gone.name];
    save(); renderCues(); }
  else if (t.dataset.patdel) { S.patterns.splice(+t.dataset.patdel, 1); save(); renderVoices(); }
  else if (t.dataset.star) { const p = t.dataset.star; S.stars = S.stars.includes(p) ? S.stars.filter(x => x != p) : S.stars.concat(p); save(); renderSrc(); }
  else if (t.dataset.pack !== undefined) { pack = t.dataset.pack == "all" ? "" : t.dataset.pack; srcShown = 200;
    document.querySelectorAll("[data-pack]").forEach(c => c.classList.toggle("on", c == t)); renderSrc(); }
  else if (t.dataset.mkcue) { e.preventDefault(); S.newCues.push({name: t.dataset.mkcue, when: "", add: []}); save();
    alert(`"${t.dataset.mkcue}" added to the proposed cues: pick clips for it in Source clips.`); renderVoices(); }
  else if (t.id == "newCueBtn") { const name = (prompt("A name for the new cue (lower case, e.g. door_open or hit_radiant):") || "").trim().replace(/\s+/g, "_");
    if (name) { S.newCues.push({name, when: "", add: []}); save(); renderCues(); } }
  else if (t.id == "newPatternBtn") { S.patterns.push({pattern: "", voice: DATA.voiceNames[0], note: ""}); save(); renderVoices(); }
  else if (t.id == "more") { srcShown += 300; renderSrc(); }
  else if (t.id == "gen") generate();
  else if (t.id == "copy") { generate(); $("#prompt").select(); navigator.clipboard ? navigator.clipboard.writeText($("#prompt").value) : document.execCommand("copy");
    t.textContent = "Copied!"; setTimeout(() => t.textContent = "Copy", 1200); }
  else if (t.id == "exportBtn") { const a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([JSON.stringify(S, null, 1)], {type: "application/json"}));
    a.download = "sound-studio-changes.json"; a.click(); }
  else if (t.id == "clearAll") { if (confirm("Clear every change (stars too)?")) { S = {cues:{}, newCues:[], revoice:{}, patterns:[], stars:[], general:"", sugg:{}}; save(); rerender(); } }
});
document.addEventListener("change", e => {
  const t = e.target;
  if (t.dataset.level !== undefined) { cueState(t.dataset.level).level = t.value; save(); rerender(); }
  else if (t.dataset.note !== undefined) { cueState(t.dataset.note).note = t.value.trim(); save(); rerender(); }
  else if (t.dataset.addto !== undefined && t.value) {
    const p = t.dataset.addto, n = t.value, nc = S.newCues.find(x => x.name == n);
    if (nc) { if (!nc.add.includes(p)) nc.add.push(p); } else { const st = cueState(n); if (!st.add.includes(p)) st.add.push(p); }
    save(); t.value = ""; t.blur(); t.insertAdjacentHTML("afterend", `<span class="meta"> added to ${esc(n)}</span>`);
  } else if (t.dataset.revoice !== undefined) { if (t.value) S.revoice[t.dataset.revoice] = t.value; else delete S.revoice[t.dataset.revoice]; save(); renderVoices(); }
  else if (t.dataset.patname !== undefined) { S.patterns[+t.dataset.patname].pattern = t.value.trim(); save(); }
  else if (t.dataset.patvoice !== undefined) { S.patterns[+t.dataset.patvoice].voice = t.value; save(); }
  else if (t.dataset.patnote !== undefined) { S.patterns[+t.dataset.patnote].note = t.value.trim(); save(); }
  else if (t.dataset.newwhen !== undefined) { S.newCues[+t.dataset.newwhen].when = t.value.trim(); save(); }
  else if (t.id == "starOnly" || t.id == "newOnly") renderSrc();
  else if (t.id == "sugOnly" || t.id == "showDismissed") renderCues();
  else if (t.id == "general") { S.general = t.value; save(); }
  else if (t.id == "importFile" && t.files[0]) t.files[0].text().then(txt => { try { S = Object.assign(S, JSON.parse(txt)); save(); rerender(); } catch (er) { alert("Not a sound studio file."); } });
});
let timer; const deb = f => { clearTimeout(timer); timer = setTimeout(f, 150); };
$("#cueSearch").addEventListener("input", () => deb(renderCues));
$("#voiceSearch").addEventListener("input", () => deb(renderVoices));
$("#srcSearch").addEventListener("input", () => { srcShown = 200; deb(renderSrc); });
function rerender() { renderCues(); if ($("#voices").classList.contains("on")) renderVoices(); if ($("#src").classList.contains("on")) renderSrc(); }
count(); renderCues();
</script></body></html>
"""

if __name__ == "__main__":
    main()
