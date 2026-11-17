-- The server engages each fight's creatures as the client's "boss1".."boss4" units (DndCombat.cpp SyncBossUnits), so the
-- turn bar's portraits can target exactly the creature they show (DnD.lua RenderOrder). WoW's own boss frames would show
-- them too: they stay hidden.
for i = 1, 4 do
    local f = _G["Boss" .. i .. "TargetFrame"]
    if f then
        if UnregisterUnitWatch then pcall(UnregisterUnitWatch, f) end
        f:UnregisterAllEvents()
        f:Hide()
    end
end
