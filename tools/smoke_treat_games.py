"""Offline smoke test for the treat minigames: drives addon/DnD/DnDGames.lua in lupa (Lua 5.1) against a mock of the
WoW UI API - every game played to a win, the puzzles also to a loss - and checks what it sends the server.

    python tools/smoke_treat_games.py
"""
from pathlib import Path

from lupa import lua51

LAST_FILES = []

MOCK = r'''
local now, cx, cy = 100, 0, 0
sent = {}
function SetNow(t) now = t end
function SetCursor(x, y) cx, cy = x, y end
local function obj()
  local o = { scripts = {}, shown = true, alpha = 1 }
  return setmetatable(o, { __index = function(t, k)
    local m = {
      SetScript = function(self, n, f) self.scripts[n] = f end,
      GetScript = function(self, n) return self.scripts[n] end,
      Show = function(self) self.shown = true; if self.scripts.OnShow then self.scripts.OnShow(self) end end,
      Hide = function(self) local was = self.shown; self.shown = false; if was and self.scripts.OnHide then self.scripts.OnHide(self) end end,
      IsShown = function(self) return self.shown end,
      SetAlpha = function(self, a) assert(type(a) == "number", "alpha not a number"); self.alpha = a end,
      GetAlpha = function(self) return self.alpha end,
      GetEffectiveScale = function() return 1 end,
      GetLeft = function() return 0 end, GetTop = function() return 300 end,
      GetFrameLevel = function() return 1 end,
      CreateTexture = function() return obj() end,
      CreateFontString = function() return obj() end,
      SetTexCoord = function(self, l, r, t2, b) assert(l and r and t2 and b, "texcoord") end,
      SetWidth = function(self, w) assert(type(w) == "number" and w == w, "width") end,
      SetHeight = function(self, h) assert(type(h) == "number" and h == h, "height") end,
      SetPoint = function(self, p, rel, rp, x, y) if x then assert(x == x and y == y, "NaN point") end end,
    }
    return m[k] or function() end
  end })
end
UIParent = obj()
function CreateFrame(kind, name) local f = obj() if name then _G[name] = f end return f end
function GetTime() return now end
function GetCursorPosition() return cx, cy end
function PlaySound() end
FILES = {}
function PlaySoundFile(f) table.insert(FILES, f) end
function SendAddonMessage(p, m) table.insert(sent, m) end
function UnitName() return "Me" end
function GetItemIcon() return "Interface\\Icons\\X" end
tinsert, tremove = table.insert, table.remove
UISpecialFrames, SlashCmdList = {}, {}
function strsplit(sep, s)
  local out = {}
  for p in string.gmatch(s .. sep, "(.-)" .. sep:gsub("%^", "%%^")) do table.insert(out, p) end
  return unpack(out)
end
played = {}
DnD_API = { Sfx = function(c) table.insert(played, c) return true end }
'''

DRIVER = r'''
local panel = DnDGame
local function stage() -- the stage is the frame whose OnMouseDown the game set
  return STAGE
end
function Tick(sec)
  local steps = math.max(1, math.floor(sec / 0.02 + 0.5))
  local dt = sec / steps
  for i = 1, steps do
    SetNow(GetTime() + dt)
    local f = panel:GetScript("OnUpdate")
    if f and panel:IsShown() then f(panel, dt) end
  end
end
'''


def run(kind, level, play):
    L = lua51.LuaRuntime(unpack_returned_tuples=True)
    L.execute(MOCK)
    src = (Path(__file__).resolve().parent.parent / "addon" / "DnD" / "DnDGames.lua").read_text(encoding="utf-8")
    # find the stage: the frame with SetScript OnMouseDown - capture it by wrapping CreateFrame
    L.execute(r'''
      local cf = CreateFrame
      FRAMES = {}
      function CreateFrame(...) local f = cf(...) table.insert(FRAMES, f) return f end
    ''')
    L.execute(src)
    L.execute((Path(__file__).resolve().parent.parent / "addon" / "DnD" / "DnDGames2.lua").read_text(encoding="utf-8"))
    L.execute((Path(__file__).resolve().parent.parent / "addon" / "DnD" / "DnDGames3.lua").read_text(encoding="utf-8"))
    L.execute(DRIVER)
    L.execute(f'DnD_TreatGame(7, "{kind}", {level}, 4242, 118)')
    L.execute('''
      for _, f in ipairs(FRAMES) do if f.scripts.OnMouseDown or f.scripts.OnMouseUp then STAGE = f end end
      function Click(x, y) SetCursor(x, 300 - y); STAGE = STAGE or FRAMES[1]
        for _, f in ipairs(FRAMES) do if f.scripts.OnMouseDown then STAGE = f end end
        STAGE.scripts.OnMouseDown(STAGE) end
      function Up() if STAGE.scripts.OnMouseUp then STAGE.scripts.OnMouseUp(STAGE) end end
      function Move(x, y) SetCursor(x, 300 - y) end
      function Wheel(d) STAGE.scripts.OnMouseWheel(STAGE, d) end
      function Done() return #sent > 0 end
    ''')
    play(L)
    L.execute("Tick(4)")
    sent = list(L.eval("sent").values())
    played = list(L.eval("played").values())
    LAST_FILES[:] = list(L.eval("FILES").values())
    shown = L.eval("DnDGame:IsShown()")
    return sent, played, shown


def geode(L):
    L.execute("Tick(0.2)")
    for _ in range(6):
        L.execute("Click(200, 150) Tick(0.25)")


def ice(L):
    L.execute("Tick(0.2)")
    for _ in range(5):
        L.execute("Click(200, 150) Tick(0.25)")


def dig(L):
    L.execute("Tick(0.2)")
    L.execute("Click(200, 150)")
    for i in range(400):
        x = 120 + (i * 7) % 160
        y = 110 + (i // 23) * 6 % 90
        L.execute(f"SetCursor({x}, {300 - y}) Tick(0.02)")
    L.execute("Up()")


def runes_win(L):
    # read the sequence by watching which rune lights during the show
    L.execute('''
      SEQ = {}
      local base = PlaySoundFile
      PlaySoundFile = function(f) local n = f:match("rune_(%d)%.ogg$") if n and not INPUT then table.insert(SEQ, tonumber(n)) end return base(f) end
    ''')
    L.execute("Tick(4.5)")
    L.execute('''
      INPUT = true
      local xs = {}
      for i = 1, 5 do xs[i] = 44 + (i - 1) * 78 end
      for _, r in ipairs(SEQ) do Click(xs[r], 150 + (r % 2 == 0 and 12 or -6)) Tick(0.3) end
    ''')


def runes_lose(L):
    L.execute("Tick(4.5)")
    for _ in range(8):                  # (until it ends: a long hard sequence can still be replaying when we press)
        if L.eval("Done()"):
            break
        L.execute('''
          -- press the rune that is surely wrong twice in a row: the same stone twice isn't in the sequence
          Click(44, 144) Tick(0.2) Click(44, 144) Tick(5)
        ''')


def song_known(L):
    # level 0: the stones play the air first; play it back
    runes_win(L)


def song_blind(L):
    # level 1: nobody plays it - a wrong guess first (feedback, a try spent), then the right one
    L.execute('''
      local xs = {}
      for i = 1, 5 do xs[i] = 44 + (i - 1) * 78 end
      local function Press(r) Click(xs[r], 150 + (r % 2 == 0 and 12 or -6)) Tick(0.1) end
      local mel = DnDGame_SongMelody()
      for k = 1, 4 do Press(mel[k] % 5 + 1) end
      Tick(1)
      for k = 1, 4 do Press(mel[k]) end
    ''')


def song_lose(L):
    L.execute('''
      local xs = {}
      for i = 1, 5 do xs[i] = 44 + (i - 1) * 78 end
      local mel = DnDGame_SongMelody()
      for attempt = 1, 6 do
        for k = 1, 4 do local r = mel[k] % 5 + 1 Click(xs[r], 150 + (r % 2 == 0 and 12 or -6)) Tick(0.1) end
        Tick(1)
      end
    ''')


def lock_win(L):
    # click whenever the active pin is on the line: poll by ticking in small steps and clicking at the zero crossing
    L.execute("Tick(0.1)")
    L.execute('''
      local s = 400 / 512
      for step = 1, 2000 do
        Tick(0.02)
        if #sent > 0 then break end
        -- the game's own state isn't visible; click often - wrong clicks cost picks, so only click near the middle
        -- of each swing: estimate from timing, period 1.7 s (easy), pins swing as sin; just click every frame we
        -- think it's aligned using the exposed debug hook
        if DnDGame_LockAligned and DnDGame_LockAligned() then Click(200, 150) end
      end
    ''')


def tune_win(L, hard=False):
    L.execute("Tick(0.2)")
    # turn each crystal's dial toward its target, a notch at a time, like a player listening
    L.execute('''
      for _, c in ipairs(DnDGame_Tune) do
        local guard = 0
        while c.pos ~= c.target and guard < 20 do c.nudge(c.pos < c.target and 1 or -1) Tick(0.35) guard = guard + 1 end
      end
      Tick(1.5)
    ''')


def lock_lose(L):
    L.execute("Tick(0.1)")
    L.execute('''
      for i = 1, 3 do
        local tries = 0
        repeat Tick(0.02) tries = tries + 1 until (DnDGame_LockAligned and not DnDGame_LockAligned(1.6)) or tries > 200
        Click(200, 150) Tick(0.4)
      end
    ''')


import sys

from smoke_treat_games2 import NEW_GAMES
from smoke_treat_games3 import NEW_GAMES3


if __name__ == "__main__":
    bad = 0
    for name, kind, level, fn, want in NEW_GAMES3 + NEW_GAMES + (("geode", "geode", 0, geode, "1"), ("ice", "ice", 0, ice, "1"),
                                        ("dig", "dig", 0, dig, "1"), ("runes win easy", "runes", 0, runes_win, "1"),
                                        ("runes win hard", "runes", 1, runes_win, "1"),
                                        ("runes lose", "runes", 1, runes_lose, "0"),
                                        ("lock win easy", "lock", 0, lock_win, "1"), ("lock win hard", "lock", 1, lock_win, "1"),
                                        ("lock lose", "lock", 0, lock_lose, "0"),
                                        ("tune easy", "tune", 0, tune_win, "1"), ("tune hard", "tune", 1, tune_win, "1"),
                                        ("song known", "song", 0, song_known, "1"), ("song blind", "song", 1, song_blind, "1"),
                                        ("song lose", "song", 1, song_lose, "0")):
        if len(sys.argv) > 1 and not any(w in name for w in sys.argv[1:]):
            continue
        try:
            sent, played, shown = run(kind, level, fn)
            ok = sent == [f"treatgame^7^4242^{want}"] and not shown
            for f in LAST_FILES:                            # every sound a game asks for must exist
                p = Path(__file__).resolve().parent.parent / "addon" / "DnD" / f.replace("Interface\\AddOns\\DnD\\", "").replace("\\", "/")
                if not p.exists():
                    ok = False
                    print("   missing sound:", f)
            bad += not ok
            print(f"{'OK  ' if ok else 'FAIL'} {name:16} sent={sent} closed={not shown} sounds={sorted(set(played))}")
        except Exception as e:
            bad += 1
            print(f"ERR  {name:16} {e}")
    print("all OK" if not bad else f"{bad} FAILED")
