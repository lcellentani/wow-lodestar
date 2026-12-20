local addonName, ns = ...

LodestarThreatPinMixin = CreateFromMixins(MapCanvasPinMixin)

function LodestarThreatPinMixin:OnAcquired(min, max, x, y)
  local fit = ns.Logic.FitLevel(UnitLevel("player"), min, max)
  local color = GetQuestDifficultyColor(fit)

  self.Tint:SetVertexColor(color.r, color.g, color.b)

  self:SetPosition(x, y)
  self:SetScalingLimits(1, 1.0, 1.2)
end

-- AcquirePin calls this; the inherited one calls SetPassThroughButtons,
-- which is blocked in combat (P14). Our pins ignore the mouse, so skip it.
function LodestarThreatPinMixin:CheckMouseButtonPassthrough() -- luacheck: ignore 212/self
end

local KIND_ATLAS = { dungeon = "Dungeon", raid = "Raid" } -- P41

LodestarInstancePinMixin = CreateFromMixins(MapCanvasPinMixin)

-- Once per pin, from the template's OnLoad: hover works, clicks reach the map (P59).
-- The map sets the frame level from the pin's type at each acquire; the default (2000)
-- sat under the explored-area art (2002), which hid markers on zone maps, so the pin
-- takes the dungeon entrance level (2015), above the map's art layers (P72).
function LodestarInstancePinMixin:OnLoad()
  self:SetMouseMotionEnabled(true)
  self:SetMouseClickEnabled(false)

  self:UseFrameLevelType("PIN_FRAME_LEVEL_DUNGEON_ENTRANCE")
end

-- group comes from Logic.GroupByPosition; x, y are already projected by the module;
-- size is the marker's side for the map size shown (SIZE_SMALL or SIZE_LARGE in
-- Modules/Instances.lua).
function LodestarInstancePinMixin:OnAcquired(group, x, y, size)
  self.group = group
  self:SetSize(size, size)
  self.Icon:SetAtlas(KIND_ATLAS[ns.Logic.GroupKind(group.entries)])
  self:SetPosition(x, y)
  self:SetScalingLimits(1, 1.0, 1.2)
end

-- One line per instance behind the door; colors are read now, so a level-up needs no refresh.
function LodestarInstancePinMixin:OnMouseEnter()
  GameTooltip:SetOwner(self, "ANCHOR_RIGHT")
  local info = C_Map.GetMapInfo(self.group.map)
  if info then
    GameTooltip:AddLine(info.name)
  end
  for _, row in ipairs(self.group.entries) do
    local detail = ns.Logic.FormatInstanceDetail(row.min, row.max, row.kind, ns.LevelColorCode)
    GameTooltip:AddDoubleLine(row.name, detail, 1, 1, 1, 1, 1, 1)
  end
  GameTooltip:Show()
end

function LodestarInstancePinMixin:OnMouseLeave() -- luacheck: ignore 212/self
  GameTooltip:Hide()
end

-- AcquirePin calls this; the inherited one calls SetPassThroughButtons,
-- which is blocked in combat (P14). OnLoad already turned clicks off, so skip it.
function LodestarInstancePinMixin:CheckMouseButtonPassthrough() -- luacheck: ignore 212/self
end
