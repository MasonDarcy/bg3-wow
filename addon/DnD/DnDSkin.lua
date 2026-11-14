-- DnD panel skin: the gold dragon frame (Kibyra's Dragon HUDs, games/frame.tga) as a nine-slice around any frame, and
-- gold buttons (games/button.tga). Used by the treat minigames and the tavern table. Art: tools/make_tavern_sprites.py.

local G = "Interface\\AddOns\\DnD\\games\\"
local SW, SH = 1024, 512                                  -- frame.tga; the frame itself is 688x384 at (0,0)
-- source rectangles (x0, y0, x1, y1): corners keep their shape, edges stretch
local CUT = { l = 130, r = 530, t = 120, b = 264, w = 688, h = 384 }

-- where the gold rail runs in the art (measured): top 47-59, bottom 354-373, left 39-51, right 638-661 of 688x384
local RAIL = { top = 53, bottom = 384 - 363, left = 45, right = 688 - 650 }

-- k: how big the art is drawn (1 = the pixel art 1:1). The frame's own backdrop (if any) is set to stop under the
-- middle of the rail. Returns the inset that keeps content inside the rail.
function DnD_DragonFrame(f, k)
    k = k or 0.55
    local holder = CreateFrame("Frame", nil, f)
    holder:SetAllPoints(f)
    holder:SetFrameLevel(f:GetFrameLevel() + 20)          -- over the content, so the dragons can curl over its edge
    local function piece(x0, y0, x1, y1)
        local t = holder:CreateTexture(nil, "OVERLAY")
        t:SetTexture(G .. "frame.tga")
        t:SetTexCoord(x0 / SW, x1 / SW, y0 / SH, y1 / SH)
        return t
    end
    local c = CUT
    local L, R, T, B = c.l * k, (c.w - c.r) * k, c.t * k, (c.h - c.b) * k
    local tl = piece(0, 0, c.l, c.t)
    tl:SetPoint("TOPLEFT") tl:SetWidth(L) tl:SetHeight(T)
    local tr = piece(c.r, 0, c.w, c.t)
    tr:SetPoint("TOPRIGHT") tr:SetWidth(R) tr:SetHeight(T)
    local bl = piece(0, c.b, c.l, c.h)
    bl:SetPoint("BOTTOMLEFT") bl:SetWidth(L) bl:SetHeight(B)
    local br = piece(c.r, c.b, c.w, c.h)
    br:SetPoint("BOTTOMRIGHT") br:SetWidth(R) br:SetHeight(B)
    local top = piece(c.l, 0, c.r, c.t)
    top:SetPoint("TOPLEFT", tl, "TOPRIGHT") top:SetPoint("BOTTOMRIGHT", tr, "BOTTOMLEFT")
    local bottom = piece(c.l, c.b, c.r, c.h)
    bottom:SetPoint("TOPLEFT", bl, "TOPRIGHT") bottom:SetPoint("BOTTOMRIGHT", br, "BOTTOMLEFT")
    local left = piece(0, c.t, c.l, c.b)
    left:SetPoint("TOPLEFT", tl, "BOTTOMLEFT") left:SetPoint("BOTTOMRIGHT", bl, "TOPRIGHT")
    local right = piece(c.r, c.t, c.w, c.b)
    right:SetPoint("TOPLEFT", tr, "BOTTOMLEFT") right:SetPoint("BOTTOMRIGHT", br, "TOPRIGHT")
    if f.SetBackdrop then
        f:SetBackdrop({ bgFile = "Interface\\Tooltips\\UI-Tooltip-Background", tile = true, tileSize = 16,
            insets = { left = RAIL.left * k, right = RAIL.right * k, top = RAIL.top * k, bottom = RAIL.bottom * k } })
        f:SetBackdropColor(0.05, 0.04, 0.03, 0.96)
    end
    return 60 * k, holder
end

-- the rail's insets at scale k (for a hand-placed background, like the tavern's felt)
function DnD_DragonRail(k)
    return RAIL.left * k, RAIL.right * k, RAIL.top * k, RAIL.bottom * k
end

-- a gold button with a label; onClick(self)
function DnD_GoldButton(parent, label, w, h, onClick)
    local b = CreateFrame("Button", nil, parent)
    b:SetWidth(w or 132)
    b:SetHeight(h or 40)
    local n = b:CreateTexture(nil, "ARTWORK")
    n:SetTexture(G .. "button.tga")
    n:SetTexCoord(0, 282 / 512, 0, 93 / 256)
    n:SetAllPoints(b)
    b:SetNormalTexture(n)
    local hl = b:CreateTexture(nil, "HIGHLIGHT")
    hl:SetTexture(G .. "button.tga")
    hl:SetTexCoord(0, 282 / 512, 128 / 256, (128 + 93) / 256)
    hl:SetAllPoints(b)
    b:SetHighlightTexture(hl)
    local fs = b:CreateFontString(nil, "OVERLAY")
    fs:SetFont("Fonts\\FRIZQT__.TTF", 12, "")
    fs:SetTextColor(0.22, 0.12, 0.04)
    fs:SetShadowColor(1, 0.9, 0.55, 0.6)
    fs:SetShadowOffset(0, -1)
    fs:SetPoint("CENTER", 0, 1)
    b.label = fs
    b:SetFontString(fs)
    b:SetText(label or "")
    b:SetScript("OnClick", function(self)
        PlaySound("igMainMenuOptionCheckBoxOn")
        if onClick then onClick(self) end
    end)
    b:SetScript("OnEnable", function(self) self:GetNormalTexture():SetVertexColor(1, 1, 1) fs:SetTextColor(0.22, 0.12, 0.04) end)
    b:SetScript("OnDisable", function(self) self:GetNormalTexture():SetVertexColor(0.45, 0.45, 0.45) fs:SetTextColor(0.3, 0.3, 0.3) end)
    return b
end
