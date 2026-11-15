"""Offline smoke test for the tavern table (addon/DnD/DnDSkin.lua + DnDTavern.lua) against a mock of the WoW UI API:
feeds it the server's messages for each game, clicks its buttons and checks what it sends back.

    python tools/smoke_tavern.py
"""
import sys
from pathlib import Path

from lupa import lua51

sys.path.insert(0, str(Path(__file__).resolve().parent))
from smoke_treat_games import MOCK  # noqa: E402

ADDON = Path(__file__).resolve().parent.parent / "addon" / "DnD"

EXTRA = r'''
BUTTONS = {}
local base = CreateFrame
function CreateFrame(kind, name, parent, template)
  local f = base(kind, name, parent, template)
  f.w, f.h = 0, 0
  local mt = getmetatable(f)
  local idx = mt.__index
  mt.__index = function(t, k)
    local m = {
      SetWidth = function(self, w) assert(type(w) == "number" and w == w, "width") self.w = w end,
      SetHeight = function(self, h) assert(type(h) == "number" and h == h, "height") self.h = h end,
      GetWidth = function(self) return self.w end, GetHeight = function(self) return self.h end,
      SetNormalTexture = function(self, tx) self.normal = tx end,
      GetNormalTexture = function(self) return self.normal end,
      SetText = function(self, s) self.text = s end, GetText = function(self) return self.text end,
      Click = function(self) if self.scripts.OnClick then self.scripts.OnClick(self) end end,
    }
    return m[k] or idx(t, k)
  end
  if kind == "Button" then table.insert(BUTTONS, f) end
  return f
end
function Btn(label)
  for _, b in ipairs(BUTTONS) do if b.text == label and b.shown then return b end end
  error("no visible button '" .. label .. "'")
end
function Tick(sec)
  for i = 1, math.floor(sec / 0.02) do
    SetNow(GetTime() + 0.02)
    local f = DnDTavern:GetScript("OnUpdate")
    if f and DnDTavern:IsShown() then f(DnDTavern, 0.02) end
  end
end
'''


def main():
    L = lua51.LuaRuntime(unpack_returned_tuples=True)
    L.execute(MOCK)
    L.execute(EXTRA)
    for f in ("DnDSkin.lua", "DnDTavern.lua"):
        L.execute((ADDON / f).read_text(encoding="utf-8"))
    steps = [
        ('DnD_Tavern("GO^Innkeeper Belm^dice,cards^3000^50000") Tick(0.3)', None),
        ('DnD_TavernBet(500) Btn("Highroll"):Click()', "tav^play^dice^500"),
        ('DnD_Tavern("GS^dice^500^yours^2,3,4^1,1,5^0^0^Belm rolls 9.^2") Tick(1)', None),
        # select the third die by clicking where it is drawn (x +72 from the middle, y = inset + 222 from the top)
        ('local P = DnDTavern; P.GetLeft = function() return 0 end; P.GetTop = function() return 410 end; '
         'P.GetEffectiveScale = function() return 1 end; SetCursor(300 + 72, 410 - (0.55 * 60 + 222)); '
         'P.scripts.OnMouseUp(P) Btn("Reroll"):Click()', "tav^act^reroll^4"),
        ('DnD_Tavern("GS^dice^500^done^2,3,4^1,1,6^1^0^Your pair against 9.^1") Tick(1) Btn("Again"):Click()', "tav^play^dice^500"),
        ('DnD_Tavern("GS^dice^500^yours^6,6,1^2,3,5^0^0^^2") Tick(1) Btn("Stand"):Click()', "tav^act^stand"),
        ('DnD_Tavern("GS^dice^500^done^6,6,1^2,3,5^0^0^lost^-1") Btn("Other games"):Click() Btn("Thane\'s Twenty-One"):Click()',
         ["tav^menu", "tav^play^cards^500"]),
        ('DnD_Tavern("GS^cards^500^yours^36,?^20,4^8^0^Hit or stand?^2") Tick(1) Btn("Hit"):Click()', "tav^act^hit"),
        ('DnD_Tavern("GS^cards^500^yours^36,?^20,4,47^19^0^Hit or stand?^2") Tick(1) Btn("Palm a card"):Click()', "tav^act^cheat"),
        ('DnD_Tavern("GS^cards^500^done^36,24^20,4,47^19^1^19 vs 17^1") Tick(1)', None),
        ('DnD_Tavern("GO^Ragnar Thunderbrew^drink^3000^50000") DnD_TavernBet(1000) Btn("Drinking Contest"):Click()', "tav^play^drink^1000"),
        ('DnD_Tavern("GS^drink^1000^yours^0^0^0^Thunder Ale^0^Two mugs.^2") Tick(0.5) Btn("Drink!"):Click()', "tav^act^drink"),
        ('DnD_Tavern("GS^drink^1000^yours^1^1^0^Dark Stout^0^Next round.^2") Tick(1) Btn("Spittoon"):Click()', "tav^act^cheat"),
        ('DnD_Tavern("GS^drink^1000^yours^2^1^1^Dwarven Whiskey^1^Next.^2") Tick(1) Btn("Concede"):Click()', "tav^act^concede"),
        ('DnD_Tavern("GS^drink^1000^done^2^1^1^Dwarven Whiskey^1^You push it away.^-1") Tick(1) Btn("Leave"):Click()', "tav^leave"),
        ('DnD_Tavern("GO^Edris^^3000^50000") Tick(0.2)', None),
        ('DnD_Tavern("GX")', None),
    ]
    bad = 0
    for code, want in steps:
        L.execute("sent = {}")
        try:
            L.execute(code)
            sent = list(L.eval("sent").values())
            ok = want is None or sent == (want if isinstance(want, list) else [want])
        except Exception as e:  # noqa: BLE001
            ok, sent = False, [str(e).splitlines()[0]]
        bad += not ok
        print(f"{'OK  ' if ok else 'FAIL'} {code[:70]:70} -> {sent}")
    print("tavern smoke:", "all good" if not bad else f"{bad} failed")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
