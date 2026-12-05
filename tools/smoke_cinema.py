"""Offline smoke test for the cinematics' client half (addon/DnD/DnDCinema.lua) against a small stub of the WoW API:
a scene puts up its letterbox and subtitles, and the player's own camera and name settings come back when it ends -
after a /reload in the middle of it, after a disconnect, and when Escape gets no answer from the server. The stub knows
only the settings (CVars) the real client/Wow.exe has, and errors on any other, as the client does.

    python tools/smoke_cinema.py
"""
import sys
from pathlib import Path

from lupa import lua51

ROOT = Path(__file__).resolve().parent.parent
SRC = (ROOT / "addon" / "DnD" / "DnDCinema.lua").read_text(encoding="utf-8")
# the settings the addon may touch, and which of them this client has: read from client/Wow.exe when it's here (a
# setting it lacks is an error in game: cameraZoomSpeed, a newer client's, once cost the scene its subtitles)
CANDIDATES = ["cameraDistanceMax", "cameraDistanceMaxFactor", "cameraSmoothStyle", "cameraZoomSpeed",
              "cameraDistanceMoveSpeed", "cameraDistanceSmoothSpeed", "UnitNameNPC", "UnitNameOwn",
              "UnitNameFriendlyPlayerName"]
EXE = ROOT / "client" / "Wow.exe"
if EXE.exists():
    _exe = EXE.read_bytes()
    KNOWN = [k for k in CANDIDATES if k.encode() in _exe]
else:
    KNOWN = [k for k in CANDIDATES if k != "cameraZoomSpeed"]     # (3.3.5's, as found in its Wow.exe)
STUBS = r"""
now = 0
function GetTime() return now end
cvars = cvars or { cameraDistanceMax = "15", cameraDistanceMaxFactor = "2", cameraSmoothStyle = "1",
    cameraDistanceMoveSpeed = "8.33", cameraDistanceSmoothSpeed = "8.33", UnitNameNPC = "1", UnitNameOwn = "1",
    UnitNameFriendlyPlayerName = "1" }
function GetCVar(k)
    if not known[k] then error("Couldn't find CVar named '" .. k .. "'") end
    return cvars[k] or "0"
end
function SetCVar(k, v)
    if not known[k] then error("Couldn't find CVar named '" .. k .. "'") end
    cvars[k] = tostring(v)
end
sent = {}
function SendAddonMessage(prefix, msg) sent[#sent + 1] = msg end
function UnitName() return "Hero" end
function GetScreenHeight() return 768 end
function GetScreenWidth() return 1366 end
function SetView() end
function CameraZoomIn() end
function CameraZoomOut() end
function Screenshot() end
frames = {}
local function newFrame()
    local f = { scripts = {}, alpha = 1, shown = true }
    function f:SetScript(name, fn) self.scripts[name] = fn end
    function f:GetScript(name) return self.scripts[name] end
    function f:SetAlpha(a) self.alpha = a end
    function f:GetAlpha() return self.alpha end
    function f:Show() self.shown = true end
    function f:Hide() self.shown = false end
    function f:IsShown() return self.shown end
    function f:GetFrameLevel() return 1 end
    function f:SetText(t) self.text = t end
    function f:GetText() return self.text end
    function f:CreateTexture() return newFrame() end
    function f:CreateFontString() return newFrame() end
    function f:UnregisterAllEvents() end
    setmetatable(f, { __index = function() return function() end end })
    frames[#frames + 1] = f
    return f
end
function CreateFrame() return newFrame() end
WorldFrame = newFrame()
UIParent = newFrame()
SlashCmdList = {}
"""

def runtime(saved=None, cvars=None):
    L = lua51.LuaRuntime(unpack_returned_tuples=True)
    g = L.globals()
    L.execute("known = {}")
    for k in KNOWN:
        g.known[k] = True
    if cvars is not None:
        L.execute("cvars = {}")
        for k, v in cvars.items():
            g.cvars[k] = v
    L.execute(STUBS)
    if saved is not None:
        L.execute("DnDSaved = { cinemaCvars = {} }")
        for k, v in saved.items():
            g.DnDSaved.cinemaCvars[k] = v
    L.execute(SRC)
    return L

def tick(L, secs):
    L.execute(f"now = now + {secs}")
    for f in list(L.globals().frames.values()):
        fn = f.scripts["OnUpdate"]
        if fn:
            fn(f, secs)

def table(t):
    return {k: t[k] for k in t} if t else None

fails = 0
def check(ok, what):
    global fails
    print(("ok    " if ok else "FAIL  ") + what)
    fails += not ok

print("the client's settings: " + ", ".join(KNOWN) + ("" if EXE.exists() else " (no client/Wow.exe: 3.3.5's)"))

# 0. the picture: the letterbox up, the interface away, a line of dialogue on screen, and all of it gone at the end
L = runtime()
L.globals().DnD_Cinema("KI^start^Thornfeast Eve")
root = [f for f in L.globals().frames.values() if f.scripts["OnKeyDown"]][0]
check(root.shown, "the letterbox is up")
check(not L.globals().UIParent.shown, "the interface is away")
L.globals().DnD_Cinema("KI^say^Elder^Sit, little ones.")
tick(L, 1)
def text(f):
    t = f.text
    return t if isinstance(t, str) else ""     # (an unset field: the stub frame's catch-all function)


said = [f for f in L.globals().frames.values() if "Sit, little ones." in text(f)]
check(said and said[0].alpha > 0.9, "a line of dialogue is on screen, with its speaker")
L.globals().DnD_Cinema("KI^say^^The night before Thornfeast.")
tick(L, 1)
check(any(text(f) == "The night before Thornfeast." and f.alpha > 0.9 for f in L.globals().frames.values()),
      "and the narrator's")
L.globals().DnD_Cinema("KI^zoom^20^1000")
L.globals().DnD_Cinema("KI^end")
check(not root.shown and L.globals().UIParent.shown, "at the end: the letterbox down, the interface back")
check(L.globals().cvars.cameraDistanceMax == "15", "and the player's camera")

# 1. a scene, a /reload in the middle, the scene picked up again and ended: the player's own settings come back
L = runtime()
L.globals().DnD_Cinema("KI^start^Thornfeast Eve")
check(L.globals().cvars.UnitNameNPC == "0", "names over heads off while it plays")
saved = table(L.globals().DnDSaved.cinemaCvars)
check(saved and saved["UnitNameNPC"] == "1", "the player's own settings kept in DnDSaved")
reload_cvars = table(L.globals().cvars)
L = runtime(saved=saved, cvars=reload_cvars)               # (/reload: the cvars stay as they were, DnDSaved comes back)
L.globals().DnD_Cinema("KI^start^Thornfeast Eve^resume")
L.globals().DnD_Cinema("KI^end")
c = L.globals().cvars
check(c.UnitNameNPC == "1" and c.cameraDistanceMax == "15", "after a /reload mid-scene: the player's settings, not the scene's")
check(L.globals().DnDSaved.cinemaCvars is None, "and nothing left saved")

# 2. Escape and no answer: the addon ends it itself
L = runtime()
L.globals().DnD_Cinema("KI^start^Thornfeast Eve")
root = [f for f in L.globals().frames.values() if f.scripts["OnKeyDown"]][0]
root.scripts["OnKeyDown"](root, "ESCAPE")
check("cine^skip" in list(L.globals().sent.values()), "Escape asks the server to skip")
tick(L, 2)
check(L.globals().cvars.UnitNameNPC == "0", "two seconds on, still waiting for the server")
tick(L, 3)
check(L.globals().cvars.UnitNameNPC == "1", "no answer after four: the scene ends here, settings back")
check(L.globals().UIParent.shown, "and the interface is back")

# 3. logged in with a scene's settings still on (a disconnect mid-scene), and no scene coming: put back after 10 s
L = runtime(saved={"UnitNameNPC": "1", "cameraDistanceMax": "15"}, cvars={"UnitNameNPC": "0", "cameraDistanceMax": "50"})
for f in L.globals().frames.values():
    if f.scripts["OnEvent"]:
        f.scripts["OnEvent"](f, "PLAYER_ENTERING_WORLD")
tick(L, 5)
check(L.globals().cvars.UnitNameNPC == "0", "five seconds after login: waiting (the server may pick a scene up)")
tick(L, 6)
check(L.globals().cvars.UnitNameNPC == "1" and L.globals().cvars.cameraDistanceMax == "15", "ten: the player's settings back")

# 4. ...but a scene the server picks up again in that time keeps them for its end
L = runtime(saved={"UnitNameNPC": "1"}, cvars={"UnitNameNPC": "0"})
for f in L.globals().frames.values():
    if f.scripts["OnEvent"]:
        f.scripts["OnEvent"](f, "PLAYER_ENTERING_WORLD")
L.globals().DnD_Cinema("KI^start^Thornfeast Eve^resume")
tick(L, 11)
check(L.globals().cvars.UnitNameNPC == "0", "picked up again: still the scene's while it plays")
L.globals().DnD_Cinema("KI^end^skipped")
check(L.globals().cvars.UnitNameNPC == "1", "and the player's when it ends")
print("FAILED" if fails else "all passed")
sys.exit(1 if fails else 0)
