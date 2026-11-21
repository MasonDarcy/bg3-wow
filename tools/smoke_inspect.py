"""Offline smoke test for the inspect panel's minimap eye (addon/DnD/DnDInspect.lua) against the mock of the WoW UI API:
click it to watch, and the panel follows the target - asks the server on every new creature, again (throttled) as a
target's health changes, shows "nothing to inspect" instead of closing - and stops when clicked again or closed.

    python tools/smoke_inspect.py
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
    if k == "CreateFontString" then
      return function() local fs = base("Frame") fs.GetHeight = function() return 12 end return fs end
    end
    if k == "HookScript" then
      return function(self, n, fn)
        local old = self.scripts[n]
        self.scripts[n] = function(...) if old then old(...) end fn(...) end
      end
    end
    return idx(t, k)
  end
  table.insert(FRAMES, f)
  return f
end
TargetFrame, Minimap, GameTooltip, UIErrorsFrame = CreateFrame("Frame"), CreateFrame("Frame"), CreateFrame("Frame"), CreateFrame("Frame")
Minimap.GetCenter = function() return 0, 0 end
DnDSaved = {}
TARGET = nil            -- nil, or { name =, dead = }
function UnitExists(u) return u == "target" and TARGET ~= nil end
function UnitIsPlayer() return false end
function UnitIsDead(u) return u == "target" and TARGET ~= nil and TARGET.dead end
local un = UnitName
function UnitName(u) if u == "target" then return TARGET and TARGET.name end return un(u) end
function Fire(event, arg)
  for _, f in ipairs(FRAMES) do if f.scripts.OnEvent then f.scripts.OnEvent(f, event, arg) end end
end
function Tick(dt)
  for _, f in ipairs(FRAMES) do if f.scripts.OnUpdate and f ~= DnDInspectButton then f.scripts.OnUpdate(f, dt) end end
end
function Asks() local n = 0 for _, m in ipairs(sent) do if m == "inspect" then n = n + 1 end end return n end
function Reply(name)
  DnD_Inspect("IH^" .. name .. "^Beast^2^Nature +4: 14 vs DC 12^a score of 17 would tell you more")
  DnD_Inspect("IL^Looks^hurt")
  DnD_Inspect("IL^Armour Class^13")
  DnD_Inspect("IE")
end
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
    L.execute((ADDON / "DnDInspect.lua").read_text(encoding="utf-8"))
    state = L.eval("function() local s, t, n = DnDInspect_State() return {s, t, n} end")

    def st():
        v = state()
        return v[1], v[2], v[3]

    asks = L.eval("Asks")
    click = L.eval("function() DnDInspectButton.scripts.OnClick(DnDInspectButton, 'LeftButton') end")

    check(not st()[0], "the panel starts closed")
    click()
    shown, tier, _ = st()
    check(shown and tier == -1, "watching with nothing targeted: the panel opens on 'nothing to inspect'")
    check(asks() == 0, "and asks the server nothing")
    check(L.eval("DnDSaved.inspectWatch") is True, "watching is remembered for the character")

    L.execute('TARGET = { name = "Rockjaw Raider" } Fire("PLAYER_TARGET_CHANGED")')
    check(asks() == 1, "a new creature targeted: asked at once")
    L.execute('Reply("Rockjaw Raider")')
    shown, tier, n = st()
    check(shown and tier == 2 and n == 2, "the reply fills the panel")

    L.execute('Fire("UNIT_HEALTH", "target") Fire("UNIT_HEALTH", "target") Fire("UNIT_HEALTH", "party1")')
    check(asks() == 1, "health changes wait for the throttle")
    L.execute("Tick(0.2)")
    check(asks() == 1, "not yet at 0.2 s")
    L.execute("Tick(0.4)")
    check(asks() == 2, "one more read for any number of health changes in half a second")

    L.execute('TARGET.dead = true Fire("UNIT_HEALTH", "target")')
    shown, tier, _ = st()
    check(shown and tier == -1, "the target dies: still open, nothing to inspect")

    L.execute('TARGET = nil Fire("PLAYER_TARGET_CHANGED")')
    shown, tier, _ = st()
    check(shown and tier == -1, "no target: still open, nothing to inspect")

    click()
    check(not st()[0], "clicked again: the panel closes")
    check(L.eval("DnDSaved.inspectWatch") is False, "and watching is off")
    L.execute('TARGET = { name = "Frostmane Seer" } Fire("PLAYER_TARGET_CHANGED")')
    check(asks() == 2 and not st()[0], "not watching, closed: a new target asks nothing")

    click()
    check(asks() == 3, "watching with a creature targeted: asked at once")
    L.execute('Reply("Frostmane Seer") DnDInspect:Hide()')
    check(L.eval("DnDSaved.inspectWatch") is False, "closing the panel stops watching")

    L.execute('DnDSaved.inspectWatch = true Fire("PLAYER_ENTERING_WORLD")')
    check(L.eval("DnDSaved.inspectWatch") is True and asks() == 4, "a remembered watch resumes at login")

    print("smoke_inspect: " + ("all ok" if not FAILS else f"{len(FAILS)} failed"))
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
