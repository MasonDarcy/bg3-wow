"""Screenshots of the treat minigames, rendered offline: runs addon/DnD/DnDGames*.lua in lupa (Lua 5.1) against a mock
of the WoW UI API that records every frame, texture and font string - where it's anchored, its size, image, texture
coordinates, colour, alpha, blend mode and draw layer - then lays them out the way WoW does and composites the game
panel into a PNG with PIL. For iterating on the games' art and layout without starting the client.

    python tools/preview_games.py                    every game, easy and hard, at 1.5 s: data/previews/<kind>.png
    python tools/preview_games.py lock dial --at 3   just those, 3 seconds in
    python tools/preview_games.py --sheet            and a contact sheet of them all: data/previews/_all.png

What it can't show: WoW's own UI textures (Interface\\Buttons\\..., tooltips: a flat stand-in), its fonts (Georgia and
Arial stand in for Morpheus and Friz Quadrata), animation between frames (one moment per shot), and the HIGHLIGHT
layer (only drawn under the mouse in game).
"""
import argparse
import math
import sys
from pathlib import Path

from lupa import lua51
from PIL import Image, ImageChops, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
ADDON = ROOT / "addon" / "DnD"
OUT = ROOT / "data" / "previews"
SCREEN = (1280, 960)                          # UIParent, in WoW's units (y up from the bottom)
LAYERS = {"BACKGROUND": 0, "BORDER": 1, "ARTWORK": 2, "OVERLAY": 3, "HIGHLIGHT": 4}
FONTS = {"morpheus": r"C:\Windows\Fonts\georgiab.ttf", "friz": r"C:\Windows\Fonts\arialbd.ttf"}

MOCK = r'''
local now, cx, cy = 100, 0, 0
sent, played, FILES, OBJS = {}, {}, {}, {}
function SetNow(t) now = t end
function SetCursor(x, y) cx, cy = x, y end
local seq = 0
local function obj(kind, parent)
  seq = seq + 1
  local o = { kind = kind, parent = parent, scripts = {}, shown = true, alpha = 1, points = {}, seq = seq,
              layer = "ARTWORK", level = parent and ((parent.level or 0) + 1) or 0, scale = 1, coords = { 0, 1, 0, 1 },
              vr = 1, vg = 1, vb = 1, va = 1, blend = "BLEND" }
  table.insert(OBJS, o)
  return setmetatable(o, { __index = function(t, k)
    local m = {
      SetScript = function(self, n, f) self.scripts[n] = f end,
      GetScript = function(self, n) return self.scripts[n] end,
      HookScript = function(self, n, f) self.scripts[n] = f end,
      Show = function(self) self.shown = true; if self.scripts.OnShow then self.scripts.OnShow(self) end end,
      Hide = function(self) local was = self.shown; self.shown = false; if was and self.scripts.OnHide then self.scripts.OnHide(self) end end,
      IsShown = function(self) return self.shown end,
      IsVisible = function(self) return self.shown end,
      SetShown = function(self, v) if v then self:Show() else self:Hide() end end,
      SetAlpha = function(self, a) self.alpha = a end,
      GetAlpha = function(self) return self.alpha end,
      SetScale = function(self, s) self.scale = s end,
      GetScale = function(self) return self.scale end,
      GetEffectiveScale = function() return 1 end,
      GetLeft = function(self) return rawget(self, "L") or 0 end, GetTop = function(self) return rawget(self, "T") or 300 end,
      GetRight = function(self) return rawget(self, "R") or 0 end, GetBottom = function(self) return rawget(self, "B") or 0 end,
      GetCenter = function(self) return 0, 0 end,
      GetFrameLevel = function(self) return self.level end,
      SetFrameLevel = function(self, l) self.level = l end,
      SetFrameStrata = function(self, s) self.strata = s end,
      CreateTexture = function(self, name, layer) local t = obj("tex", self) t.layer = layer or "ARTWORK" return t end,
      CreateFontString = function(self, name, layer, tmpl) local t = obj("text", self) t.layer = layer or "OVERLAY"
        t.font, t.size = "friz", (tmpl == "GameFontHighlightSmall" or tmpl == "GameFontNormalSmall") and 10 or 12
        t.tr, t.tg, t.tb = 1, 1, 1
        if tmpl == "GameFontNormal" or tmpl == "GameFontNormalSmall" or tmpl == "GameFontNormalLarge" then t.tr, t.tg, t.tb = 1, 0.82, 0 end
        return t end,
      SetDrawLayer = function(self, l) self.layer = l end,
      SetTexture = function(self, f, g, b, a) if type(f) == "number" then self.color = { f, g, b, a or 1 } self.file = nil
        else self.file = f self.color = nil end end,
      GetTexture = function(self) return rawget(self, "file") end,
      SetTexCoord = function(self, ...) self.coords = { ... } end,
      SetVertexColor = function(self, r, g, b, a) self.vr, self.vg, self.vb, self.va = r, g, b, a or 1 end,
      SetGradientAlpha = function(self, o, r1, g1, b1, a1, r2, g2, b2, a2) self.grad = { o, a1, a2 } self.vr, self.vg, self.vb = r1, g1, b1 end,
      SetBlendMode = function(self, b) self.blend = b end,
      SetDesaturated = function(self, d) self.desat = d end,
      SetWidth = function(self, w) self.w = w end, SetHeight = function(self, h) self.h = h end,
      SetSize = function(self, w, h) self.w, self.h = w, h end,
      GetWidth = function(self) return rawget(self, "w") or 0 end, GetHeight = function(self) return rawget(self, "h") or 0 end,
      ClearAllPoints = function(self) self.points = {} end,
      SetPoint = function(self, p, a, b, c, d)
        local rel, rp, x, y
        if type(a) == "number" then rel, rp, x, y = nil, p, a, b
        elseif a == nil then rel, rp, x, y = nil, p, 0, 0
        elseif type(b) == "number" then rel, rp, x, y = a, p, b, c
        else rel, rp, x, y = a, b or p, c or 0, d or 0 end
        if type(rel) == "string" then rel = _G[rel] end
        self.points[p] = { rel = rel, rp = rp, x = x or 0, y = y or 0 } end,
      SetAllPoints = function(self, rel) self.points = { ALL = { rel = rel } } end,
      SetParent = function(self, p) self.parent = p end,
      GetParent = function(self) return rawget(self, "parent") end,
      SetText = function(self, s) self.text = s local fs = rawget(self, "fontstring") if fs then fs.text = s end end, GetText = function(self) return rawget(self, "text") end,
      SetFormattedText = function(self, f, ...) self.text = string.format(f, ...) end,
      SetFont = function(self, f, size) self.font = f:lower():find("morpheus") and "morpheus" or "friz" self.size = size end,
      SetTextColor = function(self, r, g, b) self.tr, self.tg, self.tb = r, g, b end,
      SetJustifyH = function(self, j) self.justify = j end,
      GetStringWidth = function(self) local t = rawget(self, "text") return (t and #tostring(t) or 0) * (rawget(self, "size") or 12) * 0.5 end,
      GetStringHeight = function(self) return rawget(self, "size") or 12 end,
      SetBackdrop = function(self, b) self.backdrop = b end,
      SetBackdropColor = function(self, r, g, b, a) self.bd = { r, g, b, a or 1 } end,
      SetBackdropBorderColor = function(self, r, g, b, a) self.bdb = { r, g, b, a or 1 } end,
      SetNormalTexture = function(self, t) if type(t) == "table" then self.normal = t end end,
      GetNormalTexture = function(self) return rawget(self, "normal") or obj("tex", self) end,
      SetHighlightTexture = function(self, t) end,
      SetPushedTexture = function(self, t) end,
      SetFontString = function(self, fs) self.fontstring = fs end,
      GetFontString = function(self) return rawget(self, "fontstring") end,
      EnableMouse = function() end, EnableMouseWheel = function() end, SetMovable = function() end,
      RegisterForDrag = function() end, RegisterForClicks = function() end, RegisterEvent = function() end,
      Enable = function(self) self.disabled = false end, Disable = function(self) self.disabled = true end,
      IsEnabled = function(self) return not rawget(self, "disabled") end,
      SetMinMaxValues = function() end, SetValue = function() end, SetStatusBarTexture = function() end,
      SetStatusBarColor = function() end,
    }
    return m[k] or function() end
  end })
end
UIParent = obj("frame") UIParent.w, UIParent.h = 1280, 960 UIParent.isRoot = true
function CreateFrame(kind, name, parent, tmpl)
  local f = obj("frame", parent or UIParent)
  f.template = tmpl
  if tmpl == "UIPanelCloseButton" then f.w, f.h = 32, 32 f.placeholder = "close" end
  if tmpl == "UIPanelButtonTemplate" then f.placeholder = "button" end
  if name then _G[name] = f end
  return f
end
function GetTime() return now end
function GetCursorPosition() return cx, cy end
function PlaySound() end
function PlaySoundFile(f) table.insert(FILES, f) end
function SendAddonMessage(p, m) table.insert(sent, m) end
function UnitName() return "Me" end
function GetItemIcon() return "Interface\\Icons\\INV_Misc_Coin_02" end
function IsShiftKeyDown() return false end
tinsert, tremove, wipe = table.insert, table.remove, function(t) for k in pairs(t) do t[k] = nil end return t end
UISpecialFrames, SlashCmdList = {}, {}
function strsplit(sep, s)
  local out = {}
  for p in string.gmatch(s .. sep, "(.-)" .. sep:gsub("%^", "%%^")) do table.insert(out, p) end
  return unpack(out)
end
DnD_API = { Sfx = function(c) table.insert(played, c) return true end, Muted = function() return true end }
'''

DRIVER = r'''
function Tick(sec)
  local steps = math.max(1, math.floor(sec / 0.02 + 0.5))
  local dt = sec / steps
  for i = 1, steps do
    SetNow(GetTime() + dt)
    local f = DnDGame:GetScript("OnUpdate")
    if f and DnDGame:IsShown() then f(DnDGame, dt) end
  end
end
'''


# ---------------------------------------------------------------- the recorded objects, as plain Python
class Obj:
    """one recorded frame / texture / font string: its raw fields (never the mock's methods), links by object"""

    def __getattr__(self, k):
        return None


def snapshot(lua):
    tables = list(lua.eval("OBJS").values())
    seq_of = {}
    objs = []
    for t in tables:
        o = Obj()
        raw = dict(t.items())                 # pairs(): the raw fields, no __index
        o.__dict__.update({k: v for k, v in raw.items() if lua_type(v) != "function"})
        seq_of[id(t)] = o
        objs.append((t, raw, o))
    by_seq = {o.seq: o for _, _, o in objs}

    def link(tbl):
        if tbl is None or lua_type(tbl) != "table":
            return None
        sq = dict(tbl.items()).get("seq")
        return by_seq.get(sq)
    for t, raw, o in objs:
        o.parent = link(raw.get("parent"))
        pts = {}
        if raw.get("points") is not None:
            for p, a in dict(raw["points"].items()).items():
                ad = dict(a.items())
                po = Obj()
                po.rel = link(ad.get("rel"))
                po.rp, po.x, po.y = ad.get("rp"), ad.get("x") or 0, ad.get("y") or 0
                pts[p] = po
        o.points = pts
        for k in ("coords", "color", "bd", "grad"):
            v = raw.get(k)
            if v is not None and lua_type(v) == "table":
                setattr(o, k, list(v.values()))
    return [o for _, _, o in objs]


def lua_type(v):
    return getattr(lua51, "lua_type")(v)


# ---------------------------------------------------------------- layout
POINT = {"TOPLEFT": (0, 1), "TOP": (0.5, 1), "TOPRIGHT": (1, 1), "LEFT": (0, 0.5), "CENTER": (0.5, 0.5),
         "RIGHT": (1, 0.5), "BOTTOMLEFT": (0, 0), "BOTTOM": (0.5, 0), "BOTTOMRIGHT": (1, 0)}


class Layout:
    """WoW's anchoring, enough of it: rects as (left, bottom, right, top), y up"""

    def __init__(self, objs):
        self.objs = objs
        self.cache = {}

    def rect(self, o):
        key = o.seq
        if key in self.cache:
            return self.cache[key]
        self.cache[key] = (0, 0, 0, 0)                       # (a cycle resolves to nothing rather than recursing)
        r = self._rect(o)
        self.cache[key] = r
        return r

    def _rect(self, o):
        if o.isRoot:
            return (0, 0, SCREEN[0], SCREEN[1])
        pts = o.points or {}
        parent = o.parent
        if "ALL" in pts:
            rel = pts["ALL"].rel or parent
            return self.rect(rel)
        w, h = o.w or 0, o.h or 0
        if o.kind == "text" and (not o.w):
            w, h = text_size(o)
        elif o.kind == "text" and not o.h:
            h = text_size(o)[1]
        anchors = []
        for p, a in pts.items():
            rel = a.rel or parent
            if rel is None:
                continue
            rl, rb, rr, rt = self.rect(rel)
            fx, fy = POINT.get(a.rp, (0.5, 0.5))
            ax, ay = rl + fx * (rr - rl) + (a.x or 0), rb + fy * (rt - rb) + (a.y or 0)
            anchors.append((p, ax, ay))
        if not anchors:
            return (0, 0, 0, 0)
        xs = {POINT[p][0]: ax for p, ax, ay in anchors if p in POINT}
        ys = {POINT[p][1]: ay for p, ax, ay in anchors if p in POINT}
        if 0 in xs and 1 in xs:
            left, right = xs[0], xs[1]
        else:
            fx, ax = next(iter(xs.items()))
            left = ax - fx * w
            right = left + w
        if 0 in ys and 1 in ys:
            bottom, top = ys[0], ys[1]
        else:
            fy, ay = next(iter(ys.items()))
            bottom = ay - fy * h
            top = bottom + h
        return (left, bottom, right, top)


def font(kind, size):
    try:
        return ImageFont.truetype(FONTS.get(kind, FONTS["friz"]), max(6, int(size)))
    except OSError:
        return ImageFont.load_default()


def strip_codes(s):
    """|cAARRGGBB...|r colour codes and |T...|t textures out of a WoW string (colour kept per run would be nicer)"""
    out, i = [], 0
    while i < len(s):
        if s[i] == "|" and i + 1 < len(s):
            c = s[i + 1]
            if c == "c":
                i += 10
                continue
            if c == "r":
                i += 2
                continue
            if c in "Tt":
                j = s.find("|t", i + 2)
                i = j + 2 if j >= 0 else len(s)
                continue
            if c == "n":
                out.append("\n")
                i += 2
                continue
        out.append(s[i])
        i += 1
    return "".join(out)


def text_size(o):
    s = strip_codes(str(o.text or ""))
    f = font(o.font, o.size or 12)
    lines = s.split("\n") or [""]
    w = max((f.getlength(l) for l in lines), default=0)
    return w, (o.size or 12) * 1.2 * len(lines)


# ---------------------------------------------------------------- drawing
_images = {}


def load_image(path):
    """a texture path as the addon names it -> a PIL image (None for WoW's own textures)"""
    p = str(path).replace("\\", "/")
    low = p.lower()
    if not low.startswith("interface/addons/dnd/"):
        return None
    rel = p[len("Interface/AddOns/DnD/"):]
    for cand in (ADDON / rel, ADDON / (rel + ".tga"), ADDON / (rel + ".blp")):
        if cand.is_file():
            if cand not in _images:
                try:
                    _images[cand] = Image.open(cand).convert("RGBA")
                except Exception:
                    _images[cand] = None
            return _images[cand]
    return None


def effective_alpha(o):
    a = o.alpha if o.alpha is not None else 1
    p = o.parent
    while p is not None:
        a *= p.alpha if p.alpha is not None else 1
        if not p.shown:
            return 0
        p = p.parent
    return a


def visible(o):
    if not o.shown:
        return False
    p = o.parent
    while p is not None:
        if not p.shown:
            return False
        p = p.parent
    return True


def frame_level(o):
    if o.kind == "frame":
        return o.level or 0
    return (o.parent.level or 0) if o.parent is not None else 0


def render(objs, box, scale=1.0):
    """the region box (left, bottom, right, top) of the screen into an image"""
    lay = Layout(objs)
    l0, b0, r0, t0 = box
    W, H = int((r0 - l0) * scale), int((t0 - b0) * scale)
    img = Image.new("RGBA", (W, H), (22, 20, 18, 255))
    items = []
    for o in objs:
        if not visible(o):
            continue
        if o.kind == "frame" and (o.bd is not None or o.placeholder):
            items.append(((frame_level(o), -1, o.seq), o))
        elif o.kind in ("tex", "text"):
            if o.layer == "HIGHLIGHT":
                continue
            items.append(((frame_level(o), LAYERS.get(o.layer, 2), o.seq), o))
    items.sort(key=lambda x: x[0])
    for _, o in items:
        l, b, r, t = lay.rect(o)
        if r - l < 0.5 or t - b < 0.5:
            continue
        x, y = (l - l0) * scale, (t0 - t) * scale
        w, h = (r - l) * scale, (t - b) * scale
        a = effective_alpha(o)
        if a <= 0.003:
            continue
        if o.kind == "frame":
            if o.bd is not None:
                c = o.bd
                ins = 20 * scale if o.backdrop is not None else 0
                layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
                ImageDraw.Draw(layer).rectangle([x + ins, y + ins, x + w - ins, y + h - ins],
                                                fill=tuple(int(v * 255) for v in c[:3]) + (int(c[3] * 255 * a),))
                img.alpha_composite(layer)
            if o.placeholder == "close":
                ImageDraw.Draw(img).text((x + w / 2 - 4, y + h / 2 - 7), "x", fill=(200, 40, 30, 255), font=font("friz", 14 * scale))
            continue
        if o.kind == "text":
            s = strip_codes(str(o.text or ""))
            if not s:
                continue
            f = font(o.font, (o.size or 12) * scale)
            col = (int(o.tr * 255), int(o.tg * 255), int(o.tb * 255), int(255 * a))
            d = ImageDraw.Draw(img)
            lines = s.split("\n")
            lh = (o.size or 12) * 1.2 * scale
            ty = y + (h - lh * len(lines)) / 2
            for line in lines:
                lw = f.getlength(line)
                j = o.justify or "CENTER"
                tx = x if j == "LEFT" else (x + w - lw if j == "RIGHT" else x + (w - lw) / 2)
                d.text((tx + 1, ty + 1), line, fill=(0, 0, 0, int(200 * a)), font=f)
                d.text((tx, ty), line, fill=col, font=f)
                ty += lh
            continue
        # a texture
        if o.color is not None:
            c = o.color
            src = Image.new("RGBA", (max(1, int(w)), max(1, int(h))), tuple(int(v * 255) for v in c[:3]) + (int(c[3] * 255),))
        else:
            im = load_image(o.file) if o.file else None
            if im is None and o.file and "white8x8" in str(o.file).lower():
                im = Image.new("RGBA", (8, 8), (255, 255, 255, 255))   # WoW's plain white, tinted by the vertex colour
            if im is None:
                if o.file and "Icons" in str(o.file):
                    src = Image.new("RGBA", (max(1, int(w)), max(1, int(h))), (190, 160, 70, 255))
                else:
                    continue
            else:
                cc = list(o.coords or [0, 1, 0, 1])
                iw, ih = im.size
                if len(cc) == 8:                       # rotated coords: the corners UL, LL, UR, LR of a quad in the sheet
                    ulx, uly, llx, lly, urx, ury, lrx, lry = cc
                    quad = [ulx * iw, uly * ih, llx * iw, lly * ih, lrx * iw, lry * ih, urx * iw, ury * ih]
                    src = im.transform((max(1, int(round(w))), max(1, int(round(h)))), Image.QUAD, quad, Image.BILINEAR)
                    cc = None
            if im is not None and cc is not None:
                ul, ur, vt, vb = (cc + [0, 1, 0, 1])[:4]
                crop = im.crop((int(min(ul, ur) * iw), int(min(vt, vb) * ih),
                                max(int(min(ul, ur) * iw) + 1, int(max(ul, ur) * iw)),
                                max(int(min(vt, vb) * ih) + 1, int(max(vt, vb) * ih))))
                if ur < ul:
                    crop = crop.transpose(Image.FLIP_LEFT_RIGHT)
                if vb < vt:
                    crop = crop.transpose(Image.FLIP_TOP_BOTTOM)
                src = crop.resize((max(1, int(round(w))), max(1, int(round(h)))), Image.LANCZOS)
        if (o.vr, o.vg, o.vb) != (1, 1, 1):
            rch, gch, bch, ach = src.split()
            rch = rch.point(lambda v, k=o.vr: int(v * k))
            gch = gch.point(lambda v, k=o.vg: int(v * k))
            bch = bch.point(lambda v, k=o.vb: int(v * k))
            src = Image.merge("RGBA", (rch, gch, bch, ach))
        alpha = a * (o.va if o.va is not None else 1)
        if alpha < 1:
            rch, gch, bch, ach = src.split()
            src = Image.merge("RGBA", (rch, gch, bch, ach.point(lambda v, k=alpha: int(v * k))))
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        # (ADD: pasted as is, so its alpha is applied once - by the multiply below - as WoW does)
        layer.paste(src, (int(round(x)), int(round(y))), None if o.blend == "ADD" else src)
        if o.blend == "ADD":
            rgb = ImageChops.multiply(layer.convert("RGB"), Image.merge("RGB", [layer.split()[3]] * 3))
            img = Image.merge("RGBA", (*ImageChops.add(img.convert("RGB"), rgb).split(), img.split()[3]))
        else:
            img.alpha_composite(layer)
    return img


# ---------------------------------------------------------------- driving the games
def runtime():
    L = lua51.LuaRuntime(unpack_returned_tuples=True)
    L.execute(MOCK)
    for f in ("DnDSkin.lua", "DnDGames.lua", "DnDGames2.lua", "DnDGames3.lua", "DnDTavern.lua"):
        p = ADDON / f
        if p.is_file():
            L.execute(p.read_text(encoding="utf-8"))
    L.execute(DRIVER)
    return L


def kinds():
    """every game: the built-in seven (GAMES in DnDGames.lua) and the ones the other files register"""
    import re
    src = "".join((ADDON / f).read_text(encoding="utf-8") for f in ("DnDGames.lua", "DnDGames2.lua", "DnDGames3.lua"))
    table = src[src.index("local GAMES = {"):src.index("}", src.index("song = {"))]
    built_in = re.findall(r"^\s+([a-z_]+) = \{", table, re.M)
    registered = re.findall(r'DnD_RegisterGame\("([a-z_]+)"', src)
    return sorted(set(built_in + registered))


def shot(kind, level=0, at=1.5, scale=1.0, end=None, after=1.0):
    """end: "win" / "lose" ends the game at `at` (as a Win / Lose would) and shoots `after` seconds later"""
    L = runtime()
    L.execute(f'DnD_TreatGame(7, "{kind}", {level}, 4242, 118)')
    L.execute(f"Tick({at})")
    if end:
        L.execute('DnDGameKit.Win("Shot.", 200, 150)' if end == "win" else 'DnDGameKit.Lose("Shot.")')
        L.execute(f"Tick({after})")
    objs = snapshot(L)
    panel_seq = dict(L.eval("DnDGame").items())["seq"]
    panel = next(o for o in objs if o.seq == panel_seq)
    lay = Layout(objs)
    l, b, r, t = lay.rect(panel)
    pad = 6
    return render(objs, (l - pad, b - pad, r + pad, t + pad), scale)


# the tavern table (DnDTavern.lua), as the server's messages leave it: python tools/preview_games.py --tavern [scenes]
TAVERN_SCENES = {
    "t_menu": ["GO^Innkeeper Belm^dice,cards^6000^52345^1^2500"],
    "t_dice": ["GO^Innkeeper Belm^dice,cards^3000^52345^1",
               "GS^dice^500^yours^4,4,2^6,3,1^0^0^Belm rolls a pair of 4s. You roll 10.^2"],
    "t_dice_won": ["GO^Innkeeper Belm^dice,cards^3000^52345^1",
                   "GS^dice^500^done^4,4,2^6,6,6^1^0^Your triple 6s against Belm's a pair of 4s.^1"],
    "t_cards": ["GO^Innkeeper Belm^dice,cards^3000^52345^1", "GS^cards^1000^yours^40,?^9,26^17^0^Hit or stand?^2"],
    "t_cards_lost": ["GO^Innkeeper Belm^dice,cards^3000^52345^1", "GS^cards^1000^done^40,30^9,26,44^27^0^27 - bust.^-1"],
    "t_drink": ["GO^Brewer Hilda^drink^3000^52345^0",
                "GS^drink^500^yours^2^1^0^Dwarven Whiskey^0^Next round: Dwarven Whiskey.^2"],
}
TAVERN_TICK = """
for i = 1, %d do SetNow(GetTime() + 0.02) local f = DnDTavern:GetScript("OnUpdate") if f then f(DnDTavern, 0.02) end end
"""


def tavern_shot(msgs, at=1.0, scale=1.0):
    L = runtime()
    for m in msgs:
        L.execute('DnD_Tavern("%s")' % m)
        L.execute(TAVERN_TICK % 3)
    L.execute(TAVERN_TICK % int(at / 0.02))
    objs = snapshot(L)
    seq = dict(L.eval("DnDTavern").items())["seq"]
    panel = next(o for o in objs if o.seq == seq)
    l, b, r, t = Layout(objs).rect(panel)
    return render(objs, (l - 6, b - 6, r + 6, t + 6), scale)


def tavern_main():
    out = Path(OUT)
    out.mkdir(parents=True, exist_ok=True)
    want = [a for a in sys.argv[1:] if not a.startswith("--")] or list(TAVERN_SCENES)
    shots = []
    for k in want:
        im = tavern_shot(TAVERN_SCENES[k])
        im.convert("RGB").save(out / f"{k}.png")
        shots.append(im)
        print(out / f"{k}.png")
    cols = 3
    tw = 600
    th = int(shots[0].height * tw / shots[0].width)
    sheet = Image.new("RGB", (cols * tw, math.ceil(len(shots) / cols) * th), (12, 11, 10))
    for i, im in enumerate(shots):
        sheet.paste(im.convert("RGB").resize((tw, th), Image.LANCZOS), ((i % cols) * tw, (i // cols) * th))
    sheet.save(out / "_tavern.png")
    print(out / "_tavern.png")


def main():
    if "--tavern" in sys.argv:
        return tavern_main()
    ap = argparse.ArgumentParser()
    ap.add_argument("kinds", nargs="*")
    ap.add_argument("--at", type=float, default=1.5)
    ap.add_argument("--hard", action="store_true", help="the hard version (level 1) only")
    ap.add_argument("--sheet", action="store_true")
    ap.add_argument("--win", type=float, metavar="S", help="end with a win, shoot S seconds later")
    ap.add_argument("--lose", type=float, metavar="S", help="end with a loss, shoot S seconds later")
    ap.add_argument("--out", default=str(OUT))
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    ks = a.kinds or kinds()
    made = []
    for k in ks:
        try:
            end = "win" if a.win is not None else "lose" if a.lose is not None else None
            im = shot(k, 1 if a.hard else 0, a.at, end=end, after=a.win if a.win is not None else a.lose or 0)
        except Exception as e:  # a game that won't open offline: say so, keep going
            print(f"{k}: {str(e).splitlines()[0][:120]}")
            continue
        p = out / f"{k}{'_hard' if a.hard else ''}.png"
        im.convert("RGB").save(p)
        made.append((k, im))
        print(p)
    if a.sheet and made:
        tw = 420
        th = int(made[0][1].height * tw / made[0][1].width) + 18
        cols = 5
        rows = math.ceil(len(made) / cols)
        sheet = Image.new("RGB", (cols * tw, rows * th), (12, 11, 10))
        d = ImageDraw.Draw(sheet)
        for i, (k, im) in enumerate(made):
            t = im.convert("RGB").resize((tw, th - 18), Image.LANCZOS)
            sheet.paste(t, ((i % cols) * tw, (i // cols) * th))
            d.text(((i % cols) * tw + 6, (i // cols) * th + th - 16), k, fill=(230, 210, 160), font=font("friz", 13))
        p = out / "_all.png"
        sheet.save(p)
        print(p)


if __name__ == "__main__":
    sys.exit(main())
