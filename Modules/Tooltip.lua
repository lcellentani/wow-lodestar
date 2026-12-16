local addonName, ns = ...

-- Zone Tooltip (notes/spec-5.7-skull-pins-tooltip.md, notes/spec-5.8-tooltip-explored.md):
-- on continent maps, small and maximized, LodestarTooltip follows the cursor over zones and
-- cities with the name and faction icon, the level range, the faction, how many of the
-- zone's areas this character explored and, once the zone was entered, its instances (its
-- city's included). Hidden off the canvas, over sea, while a map pin shows GameTooltip, and
-- when the map closes. Rebuilt only when the hovered map changes, on a level-up and when
-- /ls reveal changes.

-- Faction icon, 20 high; the width keeps the atlas's ratio, 24 wide by 27 high
-- (P61 check 7). Inline atlas markup takes the height first: |A:<atlas>:<height>:<width>|a.
local ICON_HEIGHT = 20
local ICON_WIDTH = math.floor(ICON_HEIGHT * 24 / 27 + 0.5) -- 18
-- Draws the icons this many pixels right without moving their box, so the emblems' empty
-- margins don't add to the tooltip's right padding (P61 check 8).
local ICON_SHIFT = 5
-- Between the two icons of a Contested zone: a 1-pixel line from our white texture, about
-- 2/3 of the icon height, light grey (r, g, b 0-255 in the last three fields). Drawn 1 px
-- right of its box so it sits centered between the emblems, plus the icons' shift
-- (P61 check 8).
local DIVIDER = "|TInterface\\AddOns\\Lodestar\\Media\\probe-white:14:1:" .. (1 + ICON_SHIFT)
  .. ":0:64:64:0:64:0:64:200:200:200|t"
-- Narrowest tooltip, so short ones (Deadwind Pass, Contested) don't look cramped.
-- SetMinimumWidth works on our tooltip (P61 check 7); the value is tuned in game.
local MIN_WIDTH = 160
-- Background opacity. The template's center is the atlas Tooltip-NineSlice-Center, translucent
-- in the image itself (alpha 1 on both the texture and its tint), so the map showed through.
-- A white color texture in its place keeps the NineSlice tint (0.09, 0.09, 0.18) and takes
-- this alpha (P62, 2026-12-02; 0.95 chosen in game, 0.9 also fine).
local BG_ALPHA = 0.95
local GREY = 0.5
local COMPLETED_GREEN = { r = 0.25, g = 0.75, b = 0.25 }

-- Created once, here; the tick only fills and shows them (P17, P61 check 6).
local tooltip = CreateFrame("GameTooltip", "LodestarTooltip", UIParent, "GameTooltipTemplate")
local separator = tooltip:CreateTexture(nil, "ARTWORK")
separator:SetColorTexture(1, 1, 1, 0.3)
separator:SetHeight(1)
separator:Hide()

local Tooltip = {}
local enabled = false
local hideHookAdded = false
local shownID     -- the map whose lines the tooltip holds, nil while hidden
local shownReveal -- ns.reveal when those lines were built

local function HideTooltip()
  shownID = nil
  separator:Hide()
  tooltip:Hide()
end

-- True while a pin on the map shows GameTooltip: its owner leads up to WorldMapFrame
-- (P61 check 5). Covers our instance markers and any other map pin, with no flag per pin.
local function IsMapTooltipShown()
  if not GameTooltip:IsShown() then
    return false
  end
  local frame = GameTooltip:GetOwner()
  while frame ~= nil do
    if frame == WorldMapFrame then
      return true
    end
    frame = frame:GetParent()
  end
  return false
end

-- The zone or city under the cursor on a continent map, or nil when the Tooltip should hide.
local function HoveredMapID()
  local mapID = WorldMapFrame:GetMapID()
  local mapInfo = mapID and C_Map.GetMapInfo(mapID)
  if mapInfo == nil or mapInfo.mapType ~= Enum.UIMapType.Continent then
    return nil
  end
  -- Off the canvas: the quest log, the title bar, the continent selection (P61 check 1).
  if not WorldMapFrame.ScrollContainer:IsMouseOver() or IsMapTooltipShown() then
    return nil
  end
  local x, y = WorldMapFrame.ScrollContainer:GetNormalizedCursorPosition()
  local hovered = C_Map.GetMapInfoAtPosition(mapID, x, y)
  if hovered == nil or hovered.mapID == mapID then
    return nil
  end
  return hovered.mapID
end

-- The separator runs from the empty line's left text to its right text: both sit on the
-- same line, so the two anchors agree on height, and the right text ends at the padding
-- (P61 check 6).
local function AddSeparatorLine(lineCount)
  tooltip:AddDoubleLine(" ", " ")
  separator:ClearAllPoints()
  separator:SetPoint("LEFT", _G["LodestarTooltipTextLeft" .. lineCount])
  separator:SetPoint("RIGHT", _G["LodestarTooltipTextRight" .. lineCount])
  separator:Show()
end

-- Explored and total areas of a zone's "Explore" achievement; nil without one. Counts the
-- areas because the achievement's own completed flag is shared across the account (P68).
local function CountExplored(achievementID)
  if achievementID == nil then
    return nil
  end
  local done = 0
  local total = GetAchievementNumCriteria(achievementID)
  for i = 1, total do
    local _, _, completed = GetAchievementCriteriaInfo(achievementID, i)
    if completed then
      done = done + 1
    end
  end
  return done, total
end

local function Build(mapID)
  local row = ns.Zones[mapID]
  local isCity = row ~= nil and row.kind == "city"
  local info = ns.GetZoneInfo(mapID)
  local mapInfo = C_Map.GetMapInfo(mapID)
  local name = mapInfo and mapInfo.name or tostring(mapID)
  local lines = 0

  tooltip:SetOwner(UIParent, "ANCHOR_CURSOR")
  tooltip:SetMinimumWidth(MIN_WIDTH) -- every build, in case the template resets it on hide
  tooltip:ClearLines()
  separator:Hide() -- ClearLines does not know about it (P61 check 6)

  -- 1. Name, with the faction icon top right; both icons for Contested.
  local icons = ns.Logic.FactionIconMarkup(info.faction, ICON_WIDTH, ICON_HEIGHT, ICON_SHIFT, DIVIDER)
  if icons ~= nil then
    tooltip:AddDoubleLine(name, icons)
  else
    tooltip:AddLine(name)
  end
  lines = lines + 1

  -- 2. Levels, white, each end in its difficulty color; cities have none.
  if not isCity then
    local levels = ns.Logic.FormatLevelsLine(info.min, info.max, ns.LevelColorCode)
    if info.min == nil then
      tooltip:AddLine(levels, GREY, GREY, GREY)
    else
      tooltip:AddLine(levels, 1, 1, 1)
    end
    lines = lines + 1
  end

  -- 3. Faction, left out while it is "" (Forever zones not filled in yet) or unknown.
  do
    local r, g, b = ns.Logic.FactionColor(info.faction)
    if r ~= nil then
      tooltip:AddLine(info.faction, r, g, b)
      lines = lines + 1
    end
  end

  -- 4. Areas this character explored; no line for cities and Zephras Isle (P68).
  if row ~= nil then
    local done, total = CountExplored(row.achievement)
    local text, isCompleted = ns.Logic.FormatExploredLine(done, total)

    if text ~= nil then
      local r, g, b = 1, 1, 1
      if isCompleted then
        r, g, b = COMPLETED_GREEN.r, COMPLETED_GREEN.g, COMPLETED_GREEN.b
      end

      tooltip:AddLine(text, r, g, b)
      lines = lines + 1
    end
  end

  -- 5. Instances, once the zone (for a city, the zone around it) was entered.
  local zoneID = isCity and row.zone or mapID
  if ns.reveal or ns.IsZoneEntered(zoneID) then
    local rows = ns.Logic.InstancesOfZone(ns.Instances, ns.Zones, mapID)
    if #rows > 0 then
      lines = lines + 1
      AddSeparatorLine(lines)
      for _, instance in ipairs(rows) do
        local detail = ns.Logic.FormatInstanceDetail(instance.min, instance.max, instance.kind, ns.LevelColorCode)
        tooltip:AddDoubleLine(instance.name, detail, 1, 1, 1, 1, 1, 1)
      end
    end
  end

  tooltip:Show()
  -- After Show: a rebuild puts the template's translucent center back (P62).
  tooltip.NineSlice.Center:SetColorTexture(1, 1, 1, BG_ALPHA)
  shownID = mapID
  shownReveal = ns.reveal
end

-- Runs while the map is open (Core's 0.1 s tick).
local function OnMapTick()
  local mapID = HoveredMapID()
  if mapID == nil then
    if shownID ~= nil then
      HideTooltip()
    end
    return
  end
  if mapID ~= shownID or shownReveal ~= ns.reveal or not tooltip:IsShown() then
    Build(mapID)
  end
end

-- Colors follow the player's level; the event's arguments are not probed (P40).
local function OnLevelUp()
  if shownID ~= nil then
    Build(shownID)
  end
end

function Tooltip:OnEnable() -- luacheck: ignore 212/self
  enabled = true
  ns.RegisterMapTick(OnMapTick)
  ns.RegisterEvent("PLAYER_LEVEL_UP", OnLevelUp)

  -- The tick stops with the map, so closing it would leave the Tooltip up (P16).
  if not hideHookAdded then
    WorldMapFrame:HookScript("OnHide", function()
      if enabled then
        HideTooltip()
      end
    end)
    hideHookAdded = true
  end
end

function Tooltip:OnDisable() -- luacheck: ignore 212/self
  enabled = false
  ns.UnregisterMapTick(OnMapTick)
  ns.UnregisterEvent("PLAYER_LEVEL_UP", OnLevelUp)
  HideTooltip()
end

ns.RegisterModule("Tooltip", Tooltip)
