"""Offline smoke test for the throw bar (addon/DnD/DnDThrow.lua) against the mock of the WoW UI API: the server's list
(split over two messages), the buttons it makes, what a click sends, and the empty bar.

    python tools/smoke_throw.py
"""
import sys
from pathlib import Path

from lupa import lua51

sys.path.insert(0, str(Path(__file__).resolve().parent))
from smoke_treat_games import MOCK  # noqa: E402

ADDON = Path(__file__).resolve().parent.parent / "addon" / "DnD"

EXTRA = r'''
FRAMES = {}
local base = CreateFrame
function CreateFrame(kind, name, parent, template)
  local f = base(kind, name, parent, template)
  local mt = getmetatable(f)
  local idx = mt.__index
  mt.__index = function(t, k)
    if k == "SetText" then return function(self, s) self.text = s end end
    if k == "GetText" then return function(self) return self.text end end
    return idx(t, k)
  end
  table.insert(FRAMES, f)
  return f
end
UIErrorsFrame, GameTooltip = CreateFrame("Frame"), CreateFrame("Frame")
DnDSaved = {}
TARGET = true
function UnitExists(u) return u == "target" and TARGET end
function UnitIsPlayer() return false end
function UnitIsDead() return false end
function GetItemInfo(e) return "Item " .. tostring(e) end
function Buttons()
  local out = {}
  for _, f in ipairs(FRAMES) do if rawget(f, "t") and f.shown then table.insert(out, f) end end
  return out
end
function ClickEntry(e)
  for _, b in ipairs(Buttons()) do if rawget(b, "t").entry == e then b.scripts.OnClick(b) return true end end
  return false
end
function LastSent() return sent[#sent] end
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
    L.execute((ADDON / "DnDThrow.lua").read_text(encoding="utf-8"))
    state = L.eval("function() local s, n = DnDThrow_State() return {s, n} end")

    L.execute("DnD_ToggleThrow()")
    check(state()[1] is True and L.eval("LastSent()") == "throwlist", "opened: shown, and it asks for the list")
    L.execute('DnD_ThrowList("TL^2139:1:m:::6:18:0:^5741:3:j:1d4:Bludgeoning:6:18:0:^more")')
    check(state()[2] == 0, "a list that goes on waits for the rest")
    L.execute('DnD_ThrowList("TL+^33846:1:j:0:Bludgeoning:3:9:0:net^16005:2:g:::18:18:100:")')
    check(state()[2] == 4, "both parts: four things to throw")
    check(len(list(L.eval("Buttons()").values())) == 4, "four buttons")
    L.execute("ClickEntry(5741)")
    check(L.eval("LastSent()") == "throw^5741", "a rock clicked: throw^5741")
    L.execute("ClickEntry(2139)")
    check(L.eval("LastSent()") == "throw^main", "the main hand clicked: throw^main")
    L.execute("TARGET = false")
    n = len(list(L.eval("sent").values()))
    L.execute("ClickEntry(16005)")
    check(len(list(L.eval("sent").values())) == n, "no target: nothing sent")
    L.execute('DnD_ThrowList("TL")')
    check(state()[2] == 0 and len(list(L.eval("Buttons()").values())) == 0, "nothing left: an empty bar")
    L.execute("DnD_ToggleThrow()")
    check(state()[1] is False and L.eval("DnDSaved.throwOpen") is False, "closed, and remembered closed")

    print("smoke_throw: " + ("all ok" if not FAILS else f"{len(FAILS)} failed"))
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
