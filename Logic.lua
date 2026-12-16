local addonName, ns = ...

local Logic = {}
ns.Logic = Logic

-- Local helpers

local function copy(t)
  if type(t) ~= "table" then
    return t
  end

  local result = {}
  for k, v in pairs(t) do
    result[k] = copy(v)
  end
  return result
end

-- Public APIs

function Logic.ParseCommand(msg)
  local args = {}
  local command = ""
  for word in string.gmatch(msg, "%S+") do
    if command == "" then
      command = string.lower(word)
    else
      args[#args + 1] = word
    end
  end
  return command, args
end

function Logic.FindName(names, input)
  if input == nil then
    return nil
  end

  local lowerInput = string.lower(input)
  for _, name in ipairs(names) do
    if string.lower(name) == lowerInput then
      return name
    end
  end

  return nil
end

function Logic.FormatCoords(x, y)
  if x == nil or y == nil then
    return nil
  end

  return string.format("%.1f, %.1f", x * 100, y * 100)
end

function Logic.IsRectOnMap(minX, maxX, minY, maxY)
  return minX ~= nil and maxX ~= nil and minY ~= nil and maxY ~= nil and maxX > minX and maxY > minY
end

-- Caller checks Logic.IsRectOnMap first; no nil checks here.
function Logic.ProjectToParent(minX, maxX, minY, maxY, x, y)
  local parentX = minX + x * (maxX - minX)
  local parentY = minY + y * (maxY - minY)

  return parentX, parentY
end

function Logic.GreyLevel(playerLevel)
  if playerLevel <= 5 then
    return 0
  elseif playerLevel <= 39 then
    return playerLevel - math.floor(playerLevel / 10) - 5
  else
    return playerLevel - math.floor(playerLevel / 5) - 1
  end
end

function Logic.DifficultyKey(level, playerLevel)
  local diff = level - playerLevel
  if diff >= 5 then
    return "red"
  elseif diff >= 3 then
    return "orange"
  elseif diff >= -4 then
    return "yellow"
  elseif level > Logic.GreyLevel(playerLevel) then
    return "green"
  else
    return "grey"
  end
end

function Logic.MergeDefaults(saved, defaults)
  for k, v in pairs(defaults) do
    if saved[k] == nil then
      saved[k] = copy(v)
    elseif type(v) == "table" and type(saved[k]) == "table" then
      Logic.MergeDefaults(saved[k], v)
    end
  end
  return saved
end

function Logic.IsModuleEnabled(moduleSettings, name)
  return moduleSettings[name] ~= false
end

function Logic.Throttle(accumulated, elapsed, interval)
  local sum = accumulated + elapsed
  if sum >= interval then
    return true, sum % interval
  end
  return false, sum
end

function Logic.AppendLog(log, entry, max)
  log[#log + 1] = entry
  while #log > max do
    table.remove(log, 1)
  end
  return log
end

function Logic.FormatOutput(entry)
  local parts = {}
  parts[#parts + 1] = tostring(entry.time) .. " /ls " .. tostring(entry.command)
  for _, line in ipairs(entry.lines) do
    parts[#parts + 1] = line
  end

  return table.concat(parts, "\n")
end

function Logic.FormatZoneRow(mapID, name, minLevel, maxLevel, today)
  if minLevel ~= nil and minLevel > 0 then
    return string.format(
      "[%d] = { min = %d, max = %d, faction = \"\", kind = \"zone\" },  -- %s, forever, %s",
      mapID,
      minLevel,
      maxLevel,
      name,
      today
    )
  else
    return string.format(
      "[%d] = { faction = \"\", kind = \"zone\" },  -- %s, forever, %s",
      mapID,
      name,
      today
    )
  end
end

function Logic.FindKey(t, value)
  if t == nil then
    return nil
  end

  for k, v in pairs(t) do
    if v == value then
      return k
    end
  end
end

function Logic.FormatProbe(id, status, detail)
  local displayStatus = status == "fail" and "FAIL" or status
  return id .. " " .. displayStatus .. ": " .. detail
end

function Logic.FormatEntrance(x, y)
  return string.format("x = %.3f, y = %.3f", x, y)
end

function Logic.MergeZoneInfo(row, override, clientMin, clientMax)
  local info = {}

  if override and override.min and override.max then
    info.min = override.min
    info.max = override.max
    info.source = "override"
  elseif clientMin and clientMin > 0 and clientMax then
    info.min = clientMin
    info.max = clientMax
    info.source = "client"
  elseif row and row.min then
    info.min = row.min
    info.max = row.max
    info.source = "table"
  end

  info.faction = (override and override.faction) or (row and row.faction)
  info.kind = (override and override.kind) or (row and row.kind)
  info.labelX = (override and override.labelX) or (row and row.labelX)
  info.labelY = (override and override.labelY) or (row and row.labelY)

  return info
end

function Logic.ColorCode(r, g, b)
  return string.format(
    "|cff%02x%02x%02x",
    math.floor(r * 255 + 0.5),
    math.floor(g * 255 + 0.5),
    math.floor(b * 255 + 0.5)
  )
end

-- min and max come together (MergeZoneInfo); no nil check for max.
function Logic.FormatLevelRange(min, max, codeFor)
  if min == nil then
    return nil
  end

  if min == max then
    return codeFor(min) .. min .. "|r"
  end

  return codeFor(min) .. min .. "|r-" .. codeFor(max) .. max .. "|r"
end

function Logic.LabelPosition(info, minX, maxX, minY, maxY)
  if info.labelX ~= nil and info.labelY ~= nil then
    return info.labelX, info.labelY
  end

  return (minX + maxX) / 2, (minY + maxY) / 2
end

function Logic.GridLines(cells)
  local fractions = {}
  for i = 1, cells - 1 do
    fractions[i] = i / cells
  end
  return fractions
end

function Logic.SetPlacement(overrides, zoneID, x, y)
  local row = overrides[zoneID] or {}
  overrides[zoneID] = row
  row.labelX = x
  row.labelY = y
end

function Logic.ClearPlacement(overrides, zoneID)
  local row = overrides[zoneID]
  if row == nil then
    return
  end

  row.labelX = nil
  row.labelY = nil

  if next(row) == nil then
    overrides[zoneID] = nil
  end
end

function Logic.ClearAllPlacements(overrides)
  local zoneIDs = {}

  for zoneID in pairs(overrides) do
    zoneIDs[#zoneIDs + 1] = zoneID
  end

  local count = 0
  for _, zoneID in ipairs(zoneIDs) do
    local row = overrides[zoneID]
    if row.labelX ~= nil or row.labelY ~= nil then
      count = count + 1
    end
    Logic.ClearPlacement(overrides, zoneID)
  end
  return count
end

-- The zone whose neighbors get threat markers, or nil (away).
function Logic.PlayerZone(zones, mapID, isMicro, parentID)
  if mapID == nil then
    return nil
  end

  local row = zones[mapID]
  if row then
    if row.kind == "zone" then
      return mapID
    elseif row.kind == "city" then
      return row.zone
    end
  end

  if isMicro then
    local parent = zones[parentID]
    if parent and parent.kind == "zone" then
      return parentID
    end
  end

  return nil
end

-- The player's level clamped into the zone's range, for the difficulty color; nil when the zone has no range.
function Logic.FitLevel(playerLevel, min, max)
  if min == nil then
    return nil
  end

  return math.min(math.max(playerLevel, min), max or min)
end

function Logic.GroupByPosition(entries)
  local groupsByKey = {}
  local groups = {}

  for _, row in ipairs(entries) do
    if row.x and row.y then
      local key = row.map .. ":" .. row.x .. ":" .. row.y
      local group = groupsByKey[key]
      if group == nil then
        group = { map = row.map, x = row.x, y = row.y, entries = {} }
        group.entries[#group.entries + 1] = row
        groups[#groups + 1] = group
        groupsByKey[key] = group
      else
        group.entries[#group.entries + 1] = row
      end
    end
  end

  return groups
end

function Logic.GroupKind(entries)
  if #entries == 0 then
    return "dungeon"
  end
  for _, row in ipairs(entries) do
    if row.kind ~= "raid" then
      return "dungeon"
    end
  end
  return "raid"
end

local KIND_LABELS = { dungeon = "Dungeon", raid = "Raid" }

function Logic.FormatInstanceDetail(min, max, kind, codeFor)
  local list = {}

  -- nil (no levels) adds nothing, so the kind stands alone
  list[#list + 1] = Logic.FormatLevelRange(min, max, codeFor)
  list[#list + 1] = KIND_LABELS[kind]

  return table.concat(list, " ")
end

function Logic.InstancesOfZone(instances, zones, mapID)
  local list = {}

  for _, row in ipairs(instances) do
    local zone = zones[row.map]
    if row.map == mapID or zone and zone.kind == "city" and zone.zone == mapID then
      list[#list + 1] = row
    end
  end

  return list
end

local FACTION_COLORS = {
  Alliance = { r = 0.25, g = 0.55, b = 1 },
  Horde = { r = 1, g = 0.25, b = 0.2 },
  Contested = { r = 1, g = 1, b = 1 },
}

function Logic.FactionColor(faction)
  local color = FACTION_COLORS[faction]
  if color == nil then
    return nil
  end
  return color.r, color.g, color.b
end

local FACTION_ICONS = {
  Alliance = "UI-HUD-UnitFrame-SmallCircle-Alliance",
  Horde = "UI-HUD-UnitFrame-SmallCircle-Horde",
}

function Logic.FactionIcon(faction)
  return FACTION_ICONS[faction]
end

local function atlasMarkup(atlas, width, height, offsetX)
  return "|A:" .. atlas .. ":" .. height .. ":" .. width .. ":" .. offsetX .. ":0|a"
end

function Logic.FactionIconMarkup(faction, width, height, offsetX, divider)
  local atlas = Logic.FactionIcon(faction)
  if atlas ~= nil then
    return atlasMarkup(atlas, width, height, offsetX)
  elseif faction == "Contested" then
    local alliance = atlasMarkup(Logic.FactionIcon("Alliance"), width, height, offsetX)
    local horde = atlasMarkup(Logic.FactionIcon("Horde"), width, height, offsetX)
    return alliance .. divider .. horde
  end
  return nil
end

function Logic.FormatLevelsLine(min, max, codeFor)
  if min == nil then
    return "No level data"
  end
  return "Levels " .. Logic.FormatLevelRange(min, max, codeFor)
end

function Logic.FormatExploredLine(done, total)
  if total == nil or total == 0 then
    return nil
  end

  local isComplete = done == total
  local text = "Explored"
  if not isComplete then
    text = text .. " " .. done .. "/" .. total
  end

  return text, isComplete
end

-- done, total: the zone's explored areas and their number, nil or 0 without an achievement.
-- pieces: its uncovered map pieces, trusted only when there are no areas to count: the game
-- reports a piece in some zones the character never visited (P70).
function Logic.IsZoneEntered(done, total, pieces)
  if total ~= nil and total > 0 then
    return done > 0
  end
  return pieces > 0
end

function Logic.IsCommandRunnable(access, devMode)
  local playerOrHidden = access == "player" or access == "hidden"
  return playerOrHidden or devMode == true
end

function Logic.IsCommandListed(access, devMode)
  return access == "player" or devMode == true
end
