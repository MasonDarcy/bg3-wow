"""Offline smoke test for the upcast picker (addon/DnD/DnDUpcast.lua) against the mock of the WoW UI API: which levels a
spell offers, what a click sends, the mark on the button, and who gets no picker (warlocks, spells without a slot).

    python tools/smoke_upcast.py
"""
import sys
from pathlib import Path

from lupa import lua51

sys.path.insert(0, str(Path(__file__).resolve().parent))
from smoke_treat_games import MOCK  # noqa: E402

ADDON = Path(__file__).resolve().parent.parent / "addon" / "DnD"

EXTRA = r'''
local base = CreateFrame
FRAMES = {}
function CreateFrame(kind, name, parent, template)
  local f = base(kind, name, parent, template)
  local mt = getmetatable(f)
  local idx = mt.__index
  f.over = false
  local function strings()
    return { SetPoint = function() end, SetTextColor = function() end, SetText = function(s, t) s.text = t end }
  end
  mt.__index = function(t, k)
    if k == "IsMouseOver" then return function(self) return self.over end end
    if k == "CreateFontString" then return function() return strings() end end
    if k == "HookScript" then return function(self, s, fn) rawset(self, "hook_" .. s, fn) end end
    if k == "SetAttribute" then return function(self, a, v) rawset(self, "attr_" .. a, v) end end
    return idx(t, k)
  end
  if name then _G[name] = f end
  table.insert(FRAMES, f)
  return f
end
GameTooltip = CreateFrame("Frame")
BOOKTYPE_SPELL = "spell"
NAMES = { [200111] = "Magic Missile", [200131] = "Fireball", [200101] = "Fire Bolt" }
function GetSpellInfo(id) return NAMES[id] end
function GetActionInfo(a) return "spell", 1, "spell", a end
function GetActionTexture() return "tex" end
function GetSpellLink() return nil end
function InCombatLockdown() return false end
HOOKS = {}
function ActionButton_Update() end
function hooksecurefunc(n, f) HOOKS[n] = f end
function strsplit(d, s) local out = {} for p in (s .. d):gmatch("(.-)%" .. d) do table.insert(out, p) end return unpack(out) end
SHEET = { class = "Wizard", slots = { { 4, 4 }, { 3, 3 }, { 0, 2 }, { 0, 0 }, { 0, 0 }, { 0, 0 } } }
ActionButton1 = CreateFrame("Button", "ActionButton1")
function Hover(id) ActionButton1.action = id ActionButton1.over = true ActionButton1.hook_OnEnter(ActionButton1) end
function Shown() local n = 0 for i = 1, 6 do local b = _G["DnDUpcastButton" .. i] if b and b.shown then n = n + 1 end end return n end
function Fly() return DnDUpcastFlyout.shown and true or false end
'''

FAILS = []


def check(cond, what):
    print(("ok    " if cond else "FAIL  ") + what)
    if not cond:
        FAILS.append(what)


def main():
    L = lua51.LuaRuntime(unpack_returned_tuples=True)
    L.execute(MOCK)
    L.execute(EXTRA)
    L.execute((ADDON / "DnDUpcast.lua").read_text(encoding="utf-8"))
    L.execute('DnD_UpcastSetup({ ["Magic Missile"] = { slot = 1 }, ["Fireball"] = { slot = 3 }, ["Fire Bolt"] = {} }, '
              'function() return SHEET end)')
    L.execute("Hover(200111)")
    check(L.eval("Fly()") and L.eval("Shown()") == 3, "Magic Missile at level 5: I, II and III")
    check(L.eval("DnDUpcastButton2.attr_spell") == "Magic Missile", "the numeral casts the spell")
    L.execute("DnDUpcastButton2.scripts.PreClick(DnDUpcastButton2)")
    check("upcast^200111^2" in str(L.eval("sent[#sent]")), "II: asks for a level 2 slot first")
    L.execute('DnD_Upcast("UC^200111^2")')
    check(L.eval('DnD_UpcastLevel("Magic Missile")') == 2, "picked: level 2")
    check(L.eval("DnDUpcast_Mark(ActionButton1).text") == "II", "the button shows it")
    L.execute('DnD_Upcast("UC")')
    check(L.eval('DnD_UpcastLevel("Magic Missile")') is None and L.eval("DnDUpcast_Mark(ActionButton1).text") == "", "used: the mark goes")
    L.execute("DnDUpcastFlyout:Hide() Hover(200131)")
    check(not L.eval("Fly()"), "Fireball: no higher slots at level 5, no picker")
    L.execute("Hover(200101)")
    check(not L.eval("Fly()"), "a cantrip: no picker")
    L.execute('SHEET.class = "Warlock" Hover(200111)')
    check(not L.eval("Fly()"), "a warlock's slots are all one level: no picker")
    print("upcast smoke:", "all good" if not FAILS else f"{len(FAILS)} FAILED")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
