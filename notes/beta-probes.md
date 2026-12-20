# Beta probes

Raw in-game output for the probes in the design doc's "Beta verification checklist". Tick a probe when its output is recorded here. An API counts as confirmed (evidence rule) only once its output is in this file.

Client: World of Warcraft: Forever (beta until 2026-10-21, live from 2026-11-04).

**Setup, once:** `/console scriptErrors 1` so Lua errors show as popups. An error is a valid result: screenshot it.

Before the addon exists, run the `/dump` lines below (copy them from here and paste into chat with Ctrl+V) and take screenshots; Claude Code transcribes them here. If `/dump` itself is missing, use `/run print(<expression>)` instead and note it under P1.

## Status

| # | Checks | Status | Date | Client build |
| --- | --- | --- | --- | --- |
| P1 | A1 | [x] | 2026-10-12 | beta, interface 16001 |
| P2 | A2 | [x] | 2026-10-12 | beta, interface 16001 |
| P3 | A3 | [x] | 2026-10-12 | beta, interface 16001 |
| P4 | A3 | [x] | 2026-10-12 | beta, interface 16001 |
| P5 | A4 | [x] | 2026-10-12 | beta, interface 16001 |
| P6 | A7 | [x] | 2026-10-12 | beta, interface 16001 |
| P7 | A8 | [x] | 2026-10-12 | beta, interface 16001 |
| P8 | colors | [x] | 2026-10-12 | beta, interface 16001 |
| P9 | A6 | [x] | 2026-10-12 | beta, interface 16001 |
| P10 | A5 | [x] | 2026-10-18 | beta; `Data/Zones.lua` built from the dump, checked by `tests/zones_spec.lua` |
| P11 | data | [x] | 2026-10-19 | closed: zone ranges come from the group finder (P33), not from checks zone by zone |
| P12 | data | [ ] | 2026-10-21 | beta, in progress (Deadmines added) |
| P13 | v2 | [x] | 2026-10-20 | beta |
| P14 | taint | [x] | 2026-10-20 | beta; passed on run 3, after the hook fix (P42) |
| P15 | taint | [x] | 2026-10-20 | beta; passed on run 3, no new `taint.log` |
| P16 | M2 APIs | [x] | 2026-10-13 | beta |
| P17 | M4-M5 APIs | [x] | 2026-10-13 | beta |
| P18 | A1, load | [x] | 2026-10-13 | beta |
| P19 | M2 chat, safe calls | [x] | 2026-10-14 | beta |
| P20 | M2 SavedVariables defaults | [x] | 2026-10-15 | beta |
| P21 | M2 event dispatcher | [x] | 2026-10-16 | beta, after client patch, interface 16001 |
| P22 | M2 module registry | [x] | 2026-10-16 | beta |
| P23 | M2 map tick | [x] | 2026-10-16 | beta |
| P24 | M2 slash commands | [x] | 2026-10-16 | beta |
| P25 | M2 toggle, debug | [x] | 2026-10-17 | beta |
| P26 | login vs /reload chat order | [x] | 2026-10-21 | beta |
| P27 | M2 output and log | [x] | 2026-10-18 | beta |
| P28 | copy window methods (no addon) | [x] | 2026-10-18 | beta |
| P29 | M2 copy window | [x] | 2026-10-18 | beta |
| P30 | M2 /ls dump | [x] | 2026-10-18 | beta |
| P31 | M2 /ls probe | [x] | 2026-10-19 | beta |
| P32 | dungeon entrance API | [x] | 2026-10-19 | beta |
| P33 | group finder activities (levels) | [x] | 2026-10-19 | beta, Alliance character |
| P34 | M2 /ls probe here | [x] | 2026-10-19 | beta |
| P35 | M4 zone info, colors in /ls probe hover | [x] | 2026-10-19 | beta |
| P36 | pin hooks, pin template, label fonts | [x] | 2026-10-19 | beta |
| P37 | M4 ZoneLabels test pin | [x] | 2026-10-19 | beta |
| P38 | M4 ZoneLabels labels | [x] | 2026-10-19 | beta |
| P39 | M4 label names on the maximized map | [x] | 2026-10-19 | beta |
| P40 | level-up event | [x] | 2026-10-20 | beta |
| P41 | dungeon and raid icons (atlases) | [x] | 2026-10-20 | beta |
| P42 | map size events (EventRegistry) | [x] | 2026-10-20 | beta |
| P43 | addon loads on the live client | [x] | 2026-11-05 | live, interface 16001 |
| P44 | exploration API returns | [x] | 2026-11-05 | live |
| P45 | zone highlight art | [x] | 2026-11-05 | live; can be fetched, cannot tint zones |
| P46 | texture from the addon folder | [x] | 2026-11-05 | live |
| P47 | grid sampling speed | [x] | 2026-11-05 | live |
| P48 | highlight art as a mask | [x] | 2026-11-06 | live; masks work, the art cannot be one |
| P49 | re-checks of beta results | [ ] | 2026-11-06 | live; Dalaran portal open |
| P50 | grid masks on the map | [x] | 2026-11-06 | live; draw well, fit fails |
| P51 | traced masks on the map | [x] | 2026-11-07 | live; fit passes, yellow too weak |
| P52 | combat API | [x] | 2026-11-07 | live |
| P53 | placement tool | [x] | 2026-11-07 | live; all checks pass (8-9 on 2026-11-08) |
| P54 | threat markers | [~] | 2026-11-08, 2026-12-02 | live; 1-8 pass (6 in Stormwind; Undercity's ID still to confirm); 9 pending |
| P55 | small fonts | [x] | 2026-11-08 | live; SmallOutline is 10 pt with no outline |
| P56 | large fonts (16 pt range) | [x] | 2026-11-09 | live; 16 pt plain and OUTLINE both work |
| P57 | stretching the tab texture | [x] | 2026-11-09 | live; `SetTextureSliceMargins` works |
| P58 | threat pins on both maps | [~] | 2026-11-15 | live; 1-8 pass, overlaps fixed; 9 pending |
| P59 | instance marker APIs | [x] | 2026-11-15 | live; all present, motion-only mouse works in combat; no fog of war in Stormwind |
| P60 | instance markers | [~] | 2026-11-22 | live; 1-8 pass after two fixes; 9 and the city rule's negative case pending |
| P61 | zone Tooltip APIs | [x] | 2026-11-29, 2026-12-02 | live; all pass; cities have small hover areas; faction icons are the portrait atlases `UI-HUD-UnitFrame-SmallCircle-*`; checks 6 (`ClearLines`, separator layout), 7 (icon size, two icons, minimum width) and 8 (Contested divider, icon offsets) added and passed 2026-12-02 |
| P62 | skull pins and zone Tooltip | [~] | 2026-12-01, 2026-12-02 | live; 1-8 and 10 pass; 9 in part (Tooltip at a level-up pending in play, `notes/todo-p62-pending-checks.md`) |
| P64 | zone PvP status API | [x] | 2026-12-02 | live; `GetZonePVPInfo` is nil; `C_PvP.GetZonePVPInfo` returns `friendly, false, Alliance` in Stormwind but nothing in open-world zones (Burning Steppes, Redridge): not usable for `faction` |
| P65 | map pin sizes and scale (art pass 1) | [x] | 2026-12-07 | live; every map pin has effective scale 0.64 at minimum zoom (1 UI unit = 1.8 px at 3840x2160); Blizzard pins keep one size on both maps; our disc is the largest visible icon |
| P67 | skull raid marker as a style reference (art pass 1) | [x] | 2026-12-07 | live; `Interface\TargetingFrame\UI-RaidTargetingIcon_8` loads (file ID 137008); bone-white painted skull with a cool violet edge |
| P68 | zone exploration achievements | [x] | 2026-12-16 | live; per-area criteria with a completed flag (Badlands 8 of 14); an "Explore" achievement for every zone except Zephras Isle; the achievement's completed flag is account-wide, its areas are per character, also when another character finished it: count the areas, ignore the flag |
| P69 | explored areas in the zone Tooltip | [x] | 2026-12-16 | live; all pass; the count follows a new discovery and is per character |
| P70 | zones that read as entered without a visit | [x] | 2026-12-16 | live; the fog of war reports one uncovered piece in Elwynn Forest, Alterac Mountains and Moonglade on a character who never went there, so The Stockade and City of Dalaran show too early; fixed in `notes/spec-fix-zone-entered.md` |
| P71 | the zone-entered fix in game | [x] | 2026-12-16 | live; all pass on both characters |
| P72 | instance markers hidden on zone maps | [x] | 2026-12-20 | live; the explored-area art (level 2002) covers our markers (2000); `PIN_FRAME_LEVEL_DUNGEON_ENTRANCE` gives 2015, above it |
| P73 | the instance frame level fix in game | [x] | 2026-12-20 | live; all pass |

## Confirmed APIs

APIs whose output is recorded below. Each one also goes into `read_globals` in `.luacheckrc` when used.

| API | Probe | Notes |
| --- | --- | --- |
| `GetBuildInfo` | P1 | 4th return is the interface number (16001) |
| `print` | P1 | prints to the General chat tab |
| `/dump` | P1 | built-in slash command, works |
| `C_Map` | P2 | table exists |
| `C_Map.GetBestMapForUnit` | P2 | `"player"` in Stormwind returns 1453 |
| `C_Map.GetMapInfo` | P2 | returns `mapType`, `mapID`, `name`, `parentMapID`, `flags` |
| `WorldMapFrame.AddDataProvider` | P3 | function |
| `WorldMapFrame.AcquirePin` | P3 | function |
| `MapCanvasPinMixin` | P3 | exists |
| `C_Map.GetMapChildrenInfo` | P5 | `(1415, 3)` returns 26 entries with `mapType`, `mapID`, `name`, `parentMapID`, `flags` |
| `C_Map.GetMapRectOnMap` | P5 | `(childID, parentID)` returns minX, maxX, minY, maxY, normalized 0-1 on the parent map |
| `C_Map.GetMapLevels` | P6 | exists; returns 0, 0, 0, 0 for 1429, 1433 and 2548 (no level data on the beta) |
| `WorldMapFrame:GetMapID` | P7 | returns the shown map's uiMapID |
| `WorldMapFrame.ScrollContainer:GetNormalizedCursorPosition` | P7 | returns the cursor's x, y on the shown map |
| `C_Map.GetMapInfoAtPosition` | P7 | `(mapID, x, y)` returns the child map info under that point |
| `GetQuestDifficultyColor` | P8 | `(level)` returns a color table `{r, g, b, font}`, then a lighter second table; orange at player level + 3 |
| `UnitLevel` | P8 | `("player")` |
| `WorldMapFrame` | P3, P4 | exists at login, before the map is first opened |
| `Enum.UIMapType` | P2 | Cosmic 0, World 1, Continent 2, Zone 3, Dungeon 4, Micro 5, Orphan 6 |
| `CreateFrame` | P16 | `"Frame"` with `RegisterEvent` and `SetScript("OnEvent")`; `"EditBox"` with `SetMultiLine`, `HighlightText`, `SetAutoFocus`; templates `UIPanelScrollFrameTemplate`, `BasicFrameTemplateWithInset`, `BackdropTemplate` |
| `hooksecurefunc` | P16 | `(WorldMapFrame, "OnMapChanged", fn)` works; fires before `OnShow` when the map opens |
| `WorldMapFrame:HookScript` | P16 | `"OnShow"` and `"OnHide"` |
| `UIParent` | P16 | table |
| `DEFAULT_CHAT_FRAME:AddMessage` | P16 | renders `\|cffRRGGBB...\|r`; in `/run` lines typed into chat, write `\|` as `\124` |
| `UISpecialFrames` | P16 | table |
| `SlashCmdList`, `SLASH_<NAME>1` | P16 | registration works; `/ls` and `/lodestar` are free |
| `time`, `date`, `GetTime` | P16 | `date("%Y-%m-%d %H:%M:%S")` returns local time |
| `CreateFromMixins`, `Mixin` | P17 | functions |
| `MapCanvasDataProviderMixin` | P17 | table |
| `WorldMapFrame.RemoveDataProvider`, `WorldMapFrame.RemoveAllPinsByTemplate` | P17 | functions |
| `MapCanvasPinMixin.SetPosition`, `MapCanvasPinMixin.SetScalingLimits` | P17 | functions |
| `C_Map.GetPlayerMapPosition` | P17 | function (output checked in P12) |
| `GameTooltip` | P17 | table |
| `CreateFrame("GameTooltip", name, UIParent, "GameTooltipTemplate")` | P17 | creates `<name>TextLeft1` and friends |
| `pcall` | P19 | catches addon errors without a popup; the message starts with `Interface/AddOns/Lodestar/<file>:<line>:` |
| Frame methods (`SetSize`, `SetPoint`, `SetMovable`, `EnableMouse`, `RegisterForDrag`, `StartMoving`, `StopMovingOrSizing`, `Show`, `IsShown`) | P28 | on a `BasicFrameTemplateWithInset` frame; its `.TitleText` has `SetText` |
| `ScrollFrame:SetScrollChild` | P28 | on a `UIPanelScrollFrameTemplate` scroll frame |
| EditBox methods (`SetText`, `SetFocus`, `SetFontObject`, `SetWidth`) | P28 | no character limit seen at about 360 characters (P29) |
| `ChatFontNormal` | P28 | global font object |
| Script names `OnDragStart`, `OnDragStop`, `OnEscapePressed` | P28 | `SetScript` accepts them |
| `GetQuestGreenRange` | P8 | **missing** |
| `WorldMapFrame.ScrollContainer:IsMouseOver` | P61 | `true` over the map canvas (zones, sea, threat pins), `false` over the quest log, title bar and continent selection |
| Atlases `UI-HUD-UnitFrame-SmallCircle-Alliance`, `-Horde` | P61 | the portrait's faction icons; inline in tooltip text as `\|A:<atlas>:16:16\|a` |
| `GameTooltip:IsShown`, `GameTooltip:GetOwner`, frame `GetParent` | P61 | the owner of a map pin's tooltip leads to `WorldMapFrame` through `GetParent`; `GetOwner` is `nil` once the tooltip hides |
| Tooltip `ClearLines`, `AddDoubleLine`; frame `CreateTexture`; texture `SetColorTexture`, `SetHeight`, `SetPoint` to a font string | P61 | `ClearLines` leaves only the lines added after it and does not touch our own textures; a 1-pixel texture anchored `LEFT` to `<name>TextLeftN` and `RIGHT` to `<name>TextRightN` of an empty double line spans the tooltip from padding to padding, centered on that line |
| `C_Texture.GetAtlasInfo` fields; tooltip `SetMinimumWidth` | P61 | `width`, `height`, `file` and the tex coords: the two `SmallCircle` faction atlases are 24 wide, 27 high, both in file 8036209; `SetMinimumWidth(220)` widens a two-line tooltip to 220 |
| `GetPhysicalScreenSize`, `GetCVar`, `UIParent:GetEffectiveScale`, `UIParent:GetScale` | P65 | `3840, 2160`; `GetCVar("uiScale")` `"1.000000"`, `GetCVar("useUiScale")` `"0"`; effective scale 0.64 with the setting off |
| `WorldMapFrame.pinPools`, `WorldMapFrame:EnumeratePinsByTemplate`, pool `EnumerateActive` | P65 | one pool per template name; read from `/run` to list and measure the map's pins |
| Region `GetDebugName`, `GetEffectiveScale`, `GetWidth`, `GetHeight`, `GetAtlas`, `GetTexture`; frame `GetRegions`; pin `normalizedX`, `normalizedY` | P65 | work on map pins and their textures; `GetAtlas` is `nil` for file textures, `GetTexture` gives the file ID |

## Design probes (no addon needed)

### P1: interface number (A1)

```
/dump (select(4, GetBuildInfo()))
```

Result (2026-10-12, beta; screenshot `screenshots/Screenshot 2026-10-12 182304.png`):

```
hello
Dump: value=(select(4, GetBuildInfo()))
[1]=16001
```

- Interface number **16001**: use `## Interface: 16001` in the `.toc`.
- `/dump` exists and prints to the General chat tab; `/run print(...)` also works.
- The first run only showed Blizzard's "custom scripts" warning and did not execute; after allowing scripts, rerunning worked.

### P2: C_Map exists (A2)

```
/dump C_Map ~= nil
/dump C_Map.GetMapInfo(C_Map.GetBestMapForUnit("player"))
/dump Enum.UIMapType
```

Result (2026-10-12, beta):

```
/dump C_Map ~= nil
[1]=true

/dump C_Map.GetMapInfo(C_Map.GetBestMapForUnit("player"))
[1]={
  mapType=3,
  mapID=1453,
  name="Stormwind City",
  parentMapID=1415,
  flags=0
}
```

- `C_Map.GetBestMapForUnit` and `C_Map.GetMapInfo` work (screenshot 182631). Stormwind City is 1453, mapType 3, parent 1415 (Eastern Kingdoms): all the same as Classic Era.

```
/dump Enum.UIMapType      (screenshot 183047)
[1]={
  Dungeon=4,
  Orphan=6,
  Zone=3,
  Continent=2,
  Cosmic=0,
  Micro=5,
  World=1
}
```

- Same values as Classic Era. Use the names (`Enum.UIMapType.Zone`), not the numbers, in code.

### P3: map canvas and pins (A3)

```
/dump WorldMapFrame.AddDataProvider, WorldMapFrame.AcquirePin, MapCanvasPinMixin ~= nil
```

All three should be non-nil. Then open the map, run `/fstack`, hover the map and note the frame names under `WorldMapFrame` (screenshot).

Result (2026-10-12, beta; screenshot 183309):

```
Dump: value=WorldMapFrame.AddDataProvider, WorldMapFrame.AcquirePin, MapCanvasPinMixin ~= nil
[1]=<function>,
[2]=<function>,
[3]=true
```

- The map canvas supports data providers and pins, as in Classic Era: the overlay design (data providers + `Pins.xml`) holds.

`/fstack` frame names (screenshot 183458, map open on Stormwind City, cursor over the map):

```
HIGH
  <500> WorldMapFrame.BorderFrame.NineSlice
  <3>   WorldMapFrame.ScrollContainer.1c794946450
  <2>   WorldMapFrame.BorderFrame
MEDIUM
  <2920> <2009> <2008> <2007> <2002>  WorldMapFrame.ScrollContainer.Child.<unnamed>   (pins)
  <3>   WorldMapFrame.ScrollContainer.Child.1c7a7be8580 (+ one child)
  <3>   WorldMapFrame.ScrollContainer.Child
  <3>   WorldMapFrame.ScrollContainer.Child.TiledBackground
  <2>   WorldMapFrame.ScrollContainer
  <2>   WorldMapFrame.OverscrollBG (.Texture, .TopLeftVignette)
  <1>   WorldMapFrame
  <1>   WorldMapFrameBg
  <0>   UIParent
SOURCE
  Interface/AddOns/Blizzard_WorldMap/Blizzard_WorldMap.xml:85
```

- Structure matches the Classic Era / Wrath map canvas: `WorldMapFrame.ScrollContainer.Child` holds the pins, `WorldMapFrame.BorderFrame` is the frame chrome.
- The map is defined by the Blizzard addon `Blizzard_WorldMap` (relevant to P4: it may load on demand).
- The window is the combined "Map & Quest Log" (quest list on the right) with breadcrumb navigation (World > Eastern Kingdoms > Stormwind City).
- **The native map already shows coordinates**: bottom-left of the map, "Cursor: 41.9, 20.5" and "Player: 69.6, 74.1". This overlaps the planned Coords module.
- Zone name labels on the map are drawn by Blizzard (e.g. "Elwynn Forest" on the Stormwind map).

### P4: map loaded at login (A3)

Right after `/reload`, before opening the map:

```
/dump WorldMapFrame ~= nil
```

Result (2026-10-12, beta; after `/reload`, map not opened):

```
[1]=true
```

- `WorldMapFrame` exists right after login, before the map is opened: `Blizzard_WorldMap` is loaded at login, so map modules can register their data providers on `PLAYER_LOGIN`. Keep the `ADDON_LOADED` fallback in the core anyway; it costs nothing.

### P5: continent children and zone rectangles (A4)

Continent IDs below are Classic Era values (1414 Kalimdor, 1415 Eastern Kingdoms); this probe also checks they still hold.

```
/dump C_Map.GetMapChildrenInfo(1415, 3)
/dump C_Map.GetMapRectOnMap(1429, 1415)
/dump C_Map.GetMapChildrenInfo(1414, 3)
/dump C_Map.GetMapRectOnMap(1411, 1414)
```

1429 is Elwynn Forest, 1411 is Durotar. The four rectangle numbers should fall between 0 and 1 and match where the zone sits on the continent map.

The `/dump` of a children list is too long for the chat history (about 7 lines per entry, history keeps ~128 lines). Use one line per child instead:

```
/run for _,c in ipairs(C_Map.GetMapChildrenInfo(1415,3)) do print(c.mapID,c.name,c.mapType,c.flags) end
```

Result (2026-10-12, beta):

`/dump C_Map.GetMapChildrenInfo(1415, 3)` returned 26 entries; only the last one was still in the chat history (screenshot 184145):

```
[26]={
  mapType=3,
  mapID=2548,
  name="Riverglades",
  parentMapID=1415,
  flags=2
}
```

- `C_Map.GetMapChildrenInfo` works. Riverglades (new Forever zone) is mapID 2548, a zone of Eastern Kingdoms. `flags=2` differs from Stormwind's `flags=0` (meaning unknown yet).

Full list with the one-line `/run` loop (screenshots 184605, 184617, 184629, 184636; columns: mapID, name, mapType, flags):

```
1416 Alterac Mountains 3 2
1417 Arathi Highlands 3 2
1418 Badlands 3 2
1419 Blasted Lands 3 2
1420 Tirisfal Glades 3 2
1421 Silverpine Forest 3 2
1422 Western Plaguelands 3 2
1423 Eastern Plaguelands 3 2
1424 Hillsbrad Foothills 3 2
1425 The Hinterlands 3 2
1426 Dun Morogh 3 2
1427 Searing Gorge 3 2
1428 Burning Steppes 3 2
1429 Elwynn Forest 3 2
1430 Deadwind Pass 3 2
1431 Duskwood 3 2
1432 Loch Modan 3 2
1433 Redridge Mountains 3 2
1434 Stranglethorn Vale 3 2
1435 Swamp of Sorrows 3 2
1436 Westfall 3 2
1437 Wetlands 3 2
1453 Stormwind City 3 0
1455 Ironforge 3 0
1458 Undercity 3 0
2548 Riverglades 3 2
```

- 26 entries. 1416-1437 and the three capitals (1453, 1455, 1458) are the Classic Era IDs; Riverglades (2548) is the only addition.
- All are mapType 3, including the capitals. `flags` is 2 for every outdoor zone and 0 for the three capitals; the bit's meaning is not known, so do not rely on it.

```
/dump C_Map.GetMapRectOnMap(1429, 1415)      (screenshot 184943)
[1]=0.41092681884766,
[2]=0.50953030586243,
[3]=0.65651535987854,
[4]=0.75514841079712
```

- Four numbers between 0 and 1. Read as (minX, maxX, minY, maxY), Elwynn spans x 41-51 %, y 66-76 % of the Eastern Kingdoms map: bottom center, where it is. The other plausible order (left, top, right, bottom) would make it 25 % wide by 25 % tall, far too big.
- Order confirmed (2026-10-12, by eye, no screenshot): on the Eastern Kingdoms map, the native cursor coordinates read about x 41 at Elwynn's west edge and y 75 at its south edge. **`GetMapRectOnMap` returns minX, maxX, minY, maxY.**

Kalimdor children, one-line `/run` loop on 1414 (2026-10-12, typed by the user from the chat output; the user confirmed every ID after Ashenvale matches the Classic Era value):

```
1411 Durotar 3 2
1412 Mulgore 3 2
1413 The Barrens 3 2
1438 Teldrassil 3 2
1439 Darkshore 3 2
1440 Ashenvale 3 2
1441 Thousand Needles 3 2
1442 Stonetalon Mountains 3 2
1443 Desolace 3 2
1444 Feralas 3 2
1445 Dustwallow Marsh 3 2
1446 Tanaris 3 2
1447 Azshara 3 2
1448 Felwood 3 2
1449 Un'Goro Crater 3 2
1450 Moonglade 3 2
1451 Silithus 3 2
1452 Winterspring 3 2
1454 Orgrimmar 3 0
1456 Thunder Bluff 3 0
1457 Darnassus 3 0
2482 Mount Hyjal 3 2
2652 Shen'dralas 3 2
```

- 23 entries: the 21 Classic Era zones and capitals with their Classic Era IDs, plus Mount Hyjal (2482) and Shen'dralas (2652, not in the design doc).
- Zephras Isle is not a child of either continent; it may be its own map or not in the beta yet.

Zephras Isle, character standing on the island (2026-10-12, beta; screenshot 193517). `GetMapInfo` of the player's map, then the parent chain printed by a `/run` loop (mapID, name, mapType, parentMapID):

```
[1]={
  mapType=3,
  mapID=2521,
  name="Zephras Isle",
  parentMapID=947,
  flags=2
}
2521 Zephras Isle 3 947
947 Azeroth 1 0
```

- **Zephras Isle is mapID 2521, a zone (mapType 3) whose parent is the world map Azeroth (947, mapType 1)**, not a continent. It has no continent map, so the "labels on continent maps" rule does not cover it.
- Azeroth (947) is the top of the chain (parent 0), same ID as Classic Era.
- The world map (Azeroth) does not show Zephras Isle anywhere (user observation, 2026-10-12, no screenshot).

```
/dump C_Map.GetMapRectOnMap(2521, 947)      (screenshot 193851)
[1]=0,
[2]=0,
[3]=0,
[4]=0
```

- **A map with no placement on its parent returns a rectangle of four zeros, not nil.** Code must treat an all-zero rectangle as "not on this map".
- The Zephras Isle zone map exists (breadcrumb "World > Zephras Isle", screenshot 193851): an island with Thendal Village, Ruins of Ban'aethal, Shen'dar Village, Shrine of Akir, Falaath Village, Valan…. Native coordinates work there.
- Navigation: the world map has no clickable area for Zephras Isle, but the island's map is reachable from the breadcrumb: the dropdown next to a continent ("Kalimdor") lists the children of World, "Eastern Kingdoms, Kalimdor, Zephras Isle" (2026-10-12, screenshot 235204). This corrects an earlier note that the map had to be closed and reopened. It confirms Zephras Isle is a sibling of the continents under World (947), not a child of Kalimdor.

```
/dump C_Map.GetMapRectOnMap(1411, 1414)      (screenshot 185708)
[1]=0.51709777116776,
[2]=0.66078054904938,
[3]=0.4480282664299,
[4]=0.59171110391617
```

- Durotar spans x 52-66 %, y 45-59 % of the Kalimdor map (minX, maxX, minY, maxY): the east coast, middle height, where it is. Consistent with the Elwynn result.


### P6: client level data (A7)

The design doc said `C_Map.GetLodestar` (an error from the MapLevels to Lodestar rename, fixed 2026-10-12); the Classic function is `C_Map.GetMapLevels`.

```
/dump C_Map.GetMapLevels and C_Map.GetMapLevels(1429)
```

If it returns ranges, compare a few zones against quest and mob levels before trusting it.

Result (2026-10-12, beta):

```
/dump C_Map.GetMapLevels and C_Map.GetMapLevels(1429)
[1]=0
```

- `C_Map.GetMapLevels` exists (otherwise the result would be nil).
- Probe flaw: `a and f()` keeps only the first return value, so only playerMinLevel (0) is shown. Follow-up without `and`:

```
/dump C_Map.GetMapLevels(1429)
/dump C_Map.GetMapLevels(1433)
/dump C_Map.GetMapLevels(2548)
```

Follow-up results (screenshot 190321):

```
/dump C_Map.GetMapLevels(1429)
[1]=0,
[2]=0,
[3]=0,
[4]=0
```

- Elwynn Forest: all four values 0, so the client has no level range for it.
- Redridge Mountains (1433) and Riverglades (2548): also all four values 0 (reported by the user, no screenshot).
- **A7 is false on the beta**: `GetMapLevels` exists but returns no level data, for vanilla or new zones. Level ranges come from `Zones.lua`. Re-check on the live client after Nov 4, 2026.

### P7: zone under the cursor (A8)

Make a macro with this text, bind it to a key, open a continent map, hover a zone and press the key:

```
/dump C_Map.GetMapInfoAtPosition(WorldMapFrame:GetMapID(), WorldMapFrame.ScrollContainer:GetNormalizedCursorPosition())
```

Also note what Blizzard shows on hover: name label, tooltip, or nothing.

Result (2026-10-12, beta; macro "probe" on key 0, Eastern Kingdoms map open, cursor over Elwynn Forest; screenshot 191010):

```
[1]={
  mapType=3,
  mapID=1429,
  name="Elwynn Forest",
  parentMapID=1415,
  flags=2
}
```

- `WorldMapFrame:GetMapID`, `WorldMapFrame.ScrollContainer:GetNormalizedCursorPosition` and `C_Map.GetMapInfoAtPosition` all work: the hovered zone can be found from the cursor.

Blizzard hover behavior:

- Zone map (Elwynn Forest, cursor over Northshire; screenshot 191151): Blizzard shows the hovered sub-area's name ("Northshire Valley") as a large label at the top left of the map. No tooltip near the cursor.
- Continent map (Eastern Kingdoms, breadcrumb "World > Eastern Kingdoms"; screenshots 191458, 191506): hovering a zone shows its name as the same top-left label ("Dun Morogh"), and the zone appears lighter than its neighbors (likely a hover highlight). Capitals are drawn as small house icons; hovering the Ironforge icon shows "Ironforge" in the label. No tooltip near the cursor.
- Conclusion: Blizzard shows only a one-line name label (plus a highlight) on hover, as in Classic Era. Lodestar's own zone tooltip does not duplicate anything.

Blizzard hover behavior:

### P8: difficulty colors

```
/dump GetQuestDifficultyColor, GetQuestGreenRange and GetQuestGreenRange()
/dump GetQuestDifficultyColor(UnitLevel("player") + 3)
```

The second line should be orange.

Result (2026-10-12, beta, character level 18; screenshot 191846):

```
Dump: value=GetQuestDifficultyColor, GetQuestGreenRange and GetQuestGreenRange()
[1]=<function [GetQuestDifficultyColor]>

Dump: value=GetQuestDifficultyColor(UnitLevel("player") + 3)
[1]={
  b=0.25,
  font="QuestDifficulty_VeryDifficult",
  g=0.5,
  r=1
},
[2]={
  b=0.44,
  font="QuestDifficulty_VeryDifficult",
  g=0.75,
  r=1
}
```

- `GetQuestDifficultyColor` exists. For level + 3 it returns orange (`r=1, g=0.5, b=0.25`, font `QuestDifficulty_VeryDifficult`) as the first value, and a second, lighter orange table (`r=1, g=0.75, b=0.44`, same font), likely the highlight color.
- `GetQuestGreenRange` is **missing**: `/dump GetQuestGreenRange == nil` returned `[1]=true` (reported by the user, no screenshot). The `Logic.lua` fallback derives the green range from the Classic grey-level formula; it is only used if `GetQuestDifficultyColor` is missing, which it is not.
- `UnitLevel("player")` works.

### P9: native zone levels (A6)

Open the world map, look at continent and zone maps, and hover zones. Does Blizzard already show level ranges anywhere? Screenshot what you see.

Result (2026-10-12, beta): **no native zone levels anywhere** on the map.

- Continent map, zone map and hover label show zone names only (screenshots 183458, 191151, 191333, 191458, 191506).
- Breadcrumb zone dropdown (Eastern Kingdoms, screenshot 192117): the 26 zones of P5, in alphabetical order, names only, no levels.
- A6 holds: Lodestar's level labels do not duplicate a native feature.

## Data probes (need the M2 skeleton)

### P10: zone IDs vs seeded table (A5)

`/ls dump` on each continent map. Note missing zones (Mount Hyjal 2482, Riverglades 2548, Shen'dralas 2652) and IDs that differ from vanilla. Zephras Isle (2521) is not on a continent: run `/ls dump` while standing on the island.

Result:

Part 1 (2026-10-18, beta, through `/ls dump`; full output under P30): the client's zone IDs. Eastern Kingdoms has 26 zones and Kalimdor 23, the same IDs and names as P5; Zephras Isle (2521) is a zone under the world map with no child zones. Every vanilla ID matches Classic Era; the Forever additions are Riverglades (2548), Mount Hyjal (2482), Shen'dralas (2652) and Zephras Isle (2521). Part 2, comparing these with `Data/Zones.lua`, waits until that table is seeded (M0).

Part 2 (2026-10-18): `Data/Zones.lua` was seeded from these rows, so its IDs match the client by construction; `tests/zones_spec.lua` fails if a dumped zone is missing or an extra one appears.

### P11: level ranges

Only ranges that differ from the seeded table, or all of them if `GetMapLevels` is missing.

Result:

### P12: new instance entrances

At each entrance:

```
/dump C_Map.GetBestMapForUnit("player"), C_Map.GetPlayerMapPosition(C_Map.GetBestMapForUnit("player"), "player"):GetXY()
```

If the map is not a zone map, check with `/dump C_Map.GetMapInfo(<id>).mapType` (should be 3) and use the zone map's cursor position instead.

Line used from 2026-10-19 (prints map ID, name, type and position in one go):

```
/run local m=C_Map.GetBestMapForUnit("player") local i=C_Map.GetMapInfo(m) local x,y=C_Map.GetPlayerMapPosition(m,"player"):GetXY() print(m,i.name,i.mapType,x,y)
```

| Instance | Map ID | x | y | Notes |
| --- | --- | --- | --- | --- |
| Hall of Thanes | 1455 Ironforge (type 3) | 0.28077 | 0.47070 | 2026-10-19, beta, standing in front of the dungeon's meeting stone (screenshot 010643; first reported as the portal, corrected by the user); the zone is Ironforge, not Dun Morogh |
| Excavation Site: Wetlands | 1437 Wetlands (type 3) | 0.53649 | 0.65965 | 2026-10-19, beta, standing at the dungeon's **meeting stone**, not the portal (screenshot 012839); "Discovered Thelgen Rock" on arrival, so the portal is likely in or by the Thelgen Rock cave; the level 18 character could not go further |
| The Stockade (vanilla) | 1453 Stormwind City (type 3) | 0.53353 | 0.70861 | 2026-10-19, beta, at the dungeon's meeting stone, which stands just outside the door of the building that holds the prison (screenshot 013104; user), so it marks the entrance well. The seeded approximate value (Claude's recall, 0.405, 0.559) was about 0.13 and 0.15 off, so recalled entrances can be badly wrong: check each one in game before trusting its marker |
| Ragefire Chasm (vanilla) | 1454 Orgrimmar (type 3) | 0.51230 | 0.48991 | 2026-10-19, beta, Horde character at the dungeon's meeting stone (screenshot 014823). The seeded approximate value (0.513, 0.500) was close, within 0.001 and 0.010 |
| City of Dalaran | 1416 Alterac Mountains (type 3) | 0.089 | 0.577 | 2026-10-19, beta, at the dungeon's meeting stone, read with `/ls probe here` (P34; screenshot 190032), so three decimals only. Confirms the zone assumed when seeding: Alterac Mountains, not Hillsbrad Foothills. The user reached it by travelling from Southshore, since the portal was gone |
| Ruins of Lordaeron | 1458 Undercity (type 3) | 0.70740 | 0.17820 | 2026-10-19, beta, Horde character standing in front of the dungeon's meeting stone (screenshot 015445; first reported as the portal, corrected by the user). The entrance is in Undercity, not in Tirisfal Glades as the guides said |
| The Deadmines (vanilla) | 1436 Westfall (type 3) | 0.416 | 0.723 | 2026-10-21, beta, at the dungeon's meeting stone, read with `/ls probe here` (screenshot 003829). The seeded value (Warcraft Wiki, 0.424, 0.726) was close, within 0.008 and 0.003 |
| Wailing Caverns (vanilla) | 1413 The Barrens (type 3) | 0.469 | 0.357 | 2026-12-06, beta, at the dungeon's meeting stone, read with `/ls probe here` (log 22:48:41). The seeded approximate value (0.460, 0.365) was close, within 0.009 and 0.008 |
| Uldaman (vanilla) | 1418 Badlands (type 3) | 0.491 | 0.135 | 2026-12-15, live, at the dungeon's meeting stone (subzone The Maker's Terrace), read with `/ls probe here` (log 23:16:42, screenshot probes-000). The seeded approximate value (0.424, 0.186) was off by 0.067 and 0.051. The door itself was not measured |
| The Drowned City | 1434 Stranglethorn Vale (type 3) | 0.217 | 0.277 | 2026-12-20, live, at the dungeon's meeting stone, read with `/ls probe here` (log 16:50:07, screenshot probes-001, with the group finder open on The Drowned City). Confirms the zone the guides gave. The door itself was not measured |

- City of Dalaran: the user's portal to Dalaran was no longer available on 2026-10-19 (probably disabled); the meeting stone was reached over land the same evening (row above).
- From 2026-10-19 on, readings use `/ls probe here` (P34) instead of the `/run` line: same values, rounded to three decimals, and saved in the log.

## Other probes

### P13: exploration API (v2)

Run as one line from `notes/beta-final-checklist.md` (presence only, so the output fits the chat):

```
/dump C_MapExplorationInfo ~= nil, C_MapExplorationInfo and C_MapExplorationInfo.GetExploredMapTextures ~= nil
```

Result (2026-10-20, beta; screenshot 235300):

```
[1]=true, [2]=true
```

- `C_MapExplorationInfo.GetExploredMapTextures` exists, so the v2 "unexplored areas" idea has an API to start from. Its return values are not probed; that waits for v2 on the live client.

### P14: map in combat (after M4, repeat at M5)

Open the map in combat; no errors should appear.

Result:

2026-10-20, run 1 (beta): failed. Opening the map with `M` in combat (quest log side panel shown) raised a Blizzard error. Lodestar is not in its stack, but the P15 log shows Lodestar taint in the same fight:

```
Message: attempt to call a nil value
[Interface/AddOns/Blizzard_WorldMap/QuestLogOwnerMixin.lua]:137: in function 'SetDisplayState'
[Interface/AddOns/Blizzard_WorldMap/Blizzard_WorldMap.lua]:384
[C]: in function 'Show'
[.../UIParentPanelManager.lua]:498: in function 'SetUIPanel'
[C]: in function 'SetAttribute'
[.../UIParentPanelManager.lua]:900: in function 'ShowUIPanel'
[Interface/AddOns/Blizzard_WorldMap/QuestLogOwnerMixin.lua]:115: in function 'SetDisplayState'
[Interface/AddOns/Blizzard_WorldMap/Blizzard_WorldMap.lua]:1430: in function 'ToggleWorldMap'
Locals: displayState=3 (DISPLAY_STATE_OPEN_MINIMIZED_WITH_LOG), hasSynchronizedDisplayState=false
```

Whether this error comes from our taint or is a beta bug is open: re-run after the P15 fix.

2026-10-20, run 2 (beta, with the `CheckMouseButtonPassthrough` override from P15): failed. The same error, now with the map maximized (`displayState=4`, `QuestLogOwnerMixin.lua:125`). Control test: with Lodestar disabled at character select, the same steps raise no error, so Lodestar causes it.

In Blizzard's retail source (read, not copied), the two failing lines are the calls `self:Maximize()` (125, maximized state) and `self:Minimize()` (137, small map with log) in `SetDisplayState`. Those are the two methods `Modules/ZoneLabels.lua` hooks with `hooksecurefunc`, so the hooks are the main suspect. Retail's `Maximize` and `Minimize` also fire `EventRegistry` events `WorldMapMaximized` and `WorldMapMinimized`; P42 probes them as a hook-free replacement.

2026-10-20, run 3 (beta, `ZoneLabels.lua` listens to `WorldMapMaximized`/`WorldMapMinimized` through `EventRegistry` instead of hooking, P42): **passed**. Map opened in combat with the quest log panel and maximized, minimized and closed; no error popup, no "Interface action failed" in chat. Out of combat, names still follow the window size at once.

### P15: taint log (after M4, repeat at M5)

`/console taintLog 1`, `/reload`, then open and close the map in combat and use an action bar ability while still in combat. No "Interface action failed because of an AddOn" message, and no Lodestar lines in `Logs/taint.log`. Afterwards `/console taintLog 0`.

Result:

2026-10-20, run 1 (beta): failed. `Logs/taint.log` (4968 lines), distinct messages:

```
184 An action was blocked in combat because of taint from Lodestar - Frame:SetPassThroughButtons()
 92 Execution tainted by Lodestar while reading field CheckMouseButtonPassthrough - Blizzard_MapCanvas.lua:331 WorldMapFrame:AcquirePin()
 92 Execution tainted by Lodestar while reading field ShouldMouseButtonBePassthrough - MapCanvas_DataProviderBase.lua:295 Frame:CheckMouseButtonPassthrough()
```

Every stack goes through `ZoneLabels.lua:47` (`WorldMapFrame:AcquirePin` in `RefreshAllData`), reached from the map's `OnMapChanged` (368 times) and from our `Maximize`/`Minimize` hook, `ZoneLabels.lua:63` (184 times).

Cause: `AcquirePin` calls `pin:CheckMouseButtonPassthrough()`, which our pin inherits from `MapCanvasPinMixin` through a mixin table built by addon code, so the read is tainted. That method calls `SetPassThroughButtons`, which is protected in combat, so it is blocked. Our pins have `enableMouse="false"` and need no pass-through buttons.

2026-10-20, run 2 (beta, after adding an empty `LodestarZoneLabelPinMixin:CheckMouseButtonPassthrough`): the game did not rewrite `Logs/taint.log` (still the 21:57 file from run 1, while `General.log` shows the run's reloads at 22:40), which suggests no taint was logged. Not conclusive, since the old file stayed; it was renamed to `Logs/taint-2026-10-20-run1.log` so the next run shows a fresh file only if there is taint.

2026-10-20, run 3 (beta, both fixes in): **passed**. After the run's reloads (23:13 to 23:23 in `General.log`) no new `Logs/taint.log` exists. Run 1 shows the client writes the file when there is taint, so no file means nothing was logged.

## API probes (before M2)

Globals and widget features the code will use that P1-P9 did not cover. Each line fits in the chat box (255 characters); copy and paste it as is. `type(x)` keeps the output short: `function`, `table` or `nil`. Frames made by these `/run` lines live until the next `/reload`.

### P16: core APIs for M2 (events, hooks, chat, slash command, copy window)

a. Globals exist; expect `function, function, table, table, table, table`:

```
/dump type(CreateFrame), type(hooksecurefunc), type(UIParent), type(DEFAULT_CHAT_FRAME), type(UISpecialFrames), type(SlashCmdList)
```

b. Time functions for the log; expect `function, function`, the current date and time, `function`:

```
/dump type(time), type(date), date("%Y-%m-%d %H:%M:%S"), type(GetTime)
```

c. Event frame; then target or untarget something. Expect `event PLAYER_TARGET_CHANGED` in chat:

```
/run local f = CreateFrame("Frame"); f:RegisterEvent("PLAYER_TARGET_CHANGED"); f:SetScript("OnEvent", function(_, e) print("event", e) end)
```

d. Map hooks; then open the map, click into another map, and close it. Expect `map OnShow`, `map changed <id>`, `map OnHide`:

```
/run WorldMapFrame:HookScript("OnShow", function() print("map OnShow") end); WorldMapFrame:HookScript("OnHide", function() print("map OnHide") end)
/run hooksecurefunc(WorldMapFrame, "OnMapChanged", function(self) print("map changed", self:GetMapID()) end)
```

e. Colored chat line; expect "Lodestar" in green. Write `|` as `\124` in `/run` lines (see the result):

```
/run DEFAULT_CHAT_FRAME:AddMessage("\124cff33ff99Lodestar\124r probe: colored text")
```

f. Slash commands. First type `/ls` and then `/lodestar` on their own: both should be unknown commands, so the names are free. Then register a test command and run `/lsprobe hello`; expect `slash ok: hello`:

```
/run SLASH_LSPROBE1 = "/lsprobe"; SlashCmdList.LSPROBE = function(msg) print("slash ok:", msg) end
```

g. Copy window building blocks; each line should print `true` for every value:

```
/run local e = CreateFrame("EditBox", nil, UIParent); print("EditBox", e.SetMultiLine ~= nil, e.HighlightText ~= nil, e.SetAutoFocus ~= nil)
/run local s = CreateFrame("ScrollFrame", nil, UIParent, "UIPanelScrollFrameTemplate"); print("ScrollTemplate", s.ScrollBar ~= nil)
/run local f = CreateFrame("Frame", nil, UIParent, "BasicFrameTemplateWithInset"); f:Hide(); print("BasicTemplate", f.CloseButton ~= nil)
/run local b = CreateFrame("Frame", nil, UIParent, "BackdropTemplate"); print("Backdrop", b.SetBackdrop ~= nil)
```

Result:

a. (2026-10-13, beta; screenshot 231116)

```
Dump: value=type(CreateFrame), type(hooksecurefunc), type(UIParent), type(DEFAULT_CHAT_FRAME), type(UISpecialFrames), type(SlashCmdList)
[1]="function",
[2]="function",
[3]="table",
[4]="table",
[5]="table",
[6]="table"
```

- All six exist with the expected types.

b. (2026-10-13, beta; screenshot 231243)

```
Dump: value=type(time), type(date), date("%Y-%m-%d %H:%M:%S"), type(GetTime)
[1]="function",
[2]="function",
[3]="2026-10-13 23:12:34",
[4]="function"
```

- `time`, `date` and `GetTime` exist; `date` takes a format string and returns local time, so log entries can carry a readable timestamp.

c. (2026-10-13, beta; reported by the user, no screenshot): after targeting an NPC, chat printed `event PLAYER_TARGET_CHANGED`.

- A frame made with `CreateFrame("Frame")` receives events through `RegisterEvent` and `SetScript("OnEvent", ...)`: the core's single event frame works as designed.

d. (2026-10-13, beta; screenshot 231834; map opened in Stormwind, then up to Eastern Kingdoms, then closed)

```
map changed 1453
map OnShow
map changed 1415
map OnHide
```

- `WorldMapFrame:HookScript("OnShow" / "OnHide", ...)` and `hooksecurefunc(WorldMapFrame, "OnMapChanged", ...)` both work, with no error: the beta's map has an `OnMapChanged` method, so the P3 fallback in the design doc holds.
- **Order on open: `OnMapChanged` fires before `OnShow`.** The map picks the player's map (1453, Stormwind City) first, then shows. Code that runs on map change must not assume the map tick (started in `OnShow`) is already running.
- Navigating to the continent fired `OnMapChanged` with 1415 (Eastern Kingdoms); `self:GetMapID()` inside the hook returns the new map.

e. (2026-10-13, beta; screenshots 232039, 232212)

- First run with a literal `|` in the `/run` line: chat printed `|cff33ff99Lodestar|r probe: colored text` as plain text. **The chat box doubles every `|` typed or pasted into it** (to stop fake links), so the color code arrives as `||c...` and shows literally. This affects only text typed into chat, not addon files.
- Rerun with `\124` (Lua's byte escape for `|`) instead of `|`: "Lodestar" in green, then "probe: colored text" in the default color. `DEFAULT_CHAT_FRAME:AddMessage` works and renders `|cffRRGGBB...|r` color codes.
- For future probes: any `/run` line with a color code or link must write `|` as `\124`.

f. (2026-10-13, beta; screenshots 232414, 232513)

```
/ls          -> Type '/help' for a listing of a few commands.
/lodestar    -> Type '/help' for a listing of a few commands.
/lsprobe hello  (after registering it)
slash ok: hello
```

- `/ls` and `/lodestar` are unknown to the game: both names are free for Lodestar.
- Registering through `SLASH_<NAME>1` and `SlashCmdList.<NAME>` works; the handler gets the text after the command (`hello`).

g. (2026-10-13, beta; screenshot 232728)

```
EditBox true true true
ScrollTemplate true
BasicTemplate true
Backdrop true
```

- `CreateFrame("EditBox")` has `SetMultiLine`, `HighlightText` and `SetAutoFocus`; the templates `UIPanelScrollFrameTemplate` (has `.ScrollBar`), `BasicFrameTemplateWithInset` (has `.CloseButton`) and `BackdropTemplate` (has `SetBackdrop`) all exist. Every piece of the copy window is available.

P16 conclusion: every API M2 needs (core event frame, map hooks, chat output, slash commands, log timestamps, copy window) works on the beta. One gotcha: `|` must be written `\124` in `/run` lines typed into chat.

### P17: overlay APIs for M4-M5

Checked now because there is no client between the beta's end (Oct 21) and launch (Nov 4).

a. Mixins, map and tooltip globals; expect `function, function, table, function, function, table`:

```
/dump type(CreateFromMixins), type(Mixin), type(MapCanvasDataProviderMixin), type(WorldMapFrame.RemoveDataProvider), type(WorldMapFrame.RemoveAllPinsByTemplate), type(GameTooltip)
```

b. Pin methods and player position; expect `function, function, function`:

```
/dump type(MapCanvasPinMixin.SetPosition), type(MapCanvasPinMixin.SetScalingLimits), type(C_Map.GetPlayerMapPosition)
```

c. Own tooltip from the Blizzard template; expect `GameTooltipTemplate true true`:

```
/run local t = CreateFrame("GameTooltip", "LodestarProbeTip", UIParent, "GameTooltipTemplate"); print("GameTooltipTemplate", t.AddLine ~= nil, _G.LodestarProbeTipTextLeft1 ~= nil)
```

Result:

a. (2026-10-13, beta; screenshot 232908)

```
Dump: value=type(CreateFromMixins), type(Mixin), type(MapCanvasDataProviderMixin), type(WorldMapFrame.RemoveDataProvider), type(WorldMapFrame.RemoveAllPinsByTemplate), type(GameTooltip)
[1]="function",
[2]="function",
[3]="table",
[4]="function",
[5]="function",
[6]="table"
```

- All six exist with the expected types: overlays can build their data provider with `CreateFromMixins(MapCanvasDataProviderMixin)`, add and remove it, and clear their pins by template; `GameTooltip` is available for instance pins.

b. (2026-10-13, beta; screenshot 232949)

```
Dump: value=type(MapCanvasPinMixin.SetPosition), type(MapCanvasPinMixin.SetScalingLimits), type(C_Map.GetPlayerMapPosition)
[1]="function",
[2]="function",
[3]="function"
```

- Pins can place themselves (`SetPosition`) and limit how they scale with zoom (`SetScalingLimits`), as the module specs assume. `C_Map.GetPlayerMapPosition` exists, which P12 (instance entrances) needs.

c. (2026-10-13, beta; screenshot 233038)

```
GameTooltipTemplate true true
```

- `CreateFrame("GameTooltip", name, UIParent, "GameTooltipTemplate")` works and creates the template's named lines (`<name>TextLeft1`): Lodestar's own `LodestarTooltip` can be built this way.

P17 conclusion: every overlay API the M4-M5 module specs use exists on the beta.

### P18: first load and PLAYER_LOGIN (M2 step 2.1)

`Lodestar.toc` (`## Interface: 16001`, files `Logic.lua`, `Core.lua`) through the junction; `Core.lua` registers `PLAYER_LOGIN` on its own frame and prints a line using `GetBuildInfo` and `ns.Logic.FormatCoords`.

Result (2026-10-13, beta; screenshot 234728, after logging in):

```
Lodestar loaded (interface 16001), test: 50.0, 50.0
```

- The game loads the addon from the junction with interface 16001 (A1 holds: `.toc`, Lua 5.1 environment).
- `PLAYER_LOGIN` fires once the character is in the world, before the login chat messages (code of conduct, guild message of the day).
- Files listed in the `.toc` share the `ns` table: `Core.lua` called `FormatCoords` from `Logic.lua`.
- Character select, AddOn List (screenshot 235033): Lodestar is listed and enabled with "Load out of date AddOns" unticked, so 16001 matches the client. The icon next to the name is a red question mark, the placeholder shown when the `.toc` has no `## IconTexture:` line (cosmetic, optional).

### P19: chat printing and safe calls (M2 step 2.2)

`Util.lua` added to the `.toc` after `Logic.lua`, with `ns.Print(...)` (green `Lodestar:` prefix through `DEFAULT_CHAT_FRAME:AddMessage`) and `ns.SafeCall(fn, ...)` (`pcall`, prints caught errors in red). `Core.lua` printed the hello through `ns.Print`, then ran two temporary test calls: one raising `error("SafeCall test")`, one returning `a + b, "x"` for `2, 3`.

Result (2026-10-14, beta; screenshot 234230, after `/reload`):

```
Lodestar: loaded (interface 16001), test: 50.0, 50.0
Lodestar: Error: Interface/AddOns/Lodestar/Core.lua:10: SafeCall test
Lodestar: true 5 x
```

- `|cff33ff99` (prefix) and `|cffff4040` (`Error:`) render as colors from an addon file; no `\124` needed outside chat input.
- `pcall` catches the error: no error popup, and the next line still runs.
- Error messages name the file as `Interface/AddOns/Lodestar/<file>:<line>:`, with forward slashes. The long line wraps in the chat frame.
- `SafeCall` passes on all of the function's return values (`true 5 x`).

### P20: SavedVariables defaults (M2 step 2.3)

`Core.lua` holds a local `DEFAULTS` table (the design doc schema, `version = 1`). On `PLAYER_LOGIN` it runs `LodestarDB = ns.Logic.MergeDefaults(LodestarDB or {}, DEFAULTS)`, sets `ns.db = LodestarDB` and prints the DB version. Spec: `notes/spec-2.3-saved-variables.md`.

Result (2026-10-15, beta; screenshots 202121 and 202321):

```
Lodestar: loaded (interface 16001), db v1
```

After `/run LodestarDB.modules.Tooltip = false`, `/reload`, `/dump LodestarDB.modules`:

```
Dump: value=LodestarDB.modules
[1]={
  ZoneLabels=true,
  Tooltip=false,
  Instances=true
}
```

`WTF/Account/<ACCOUNT>/SavedVariables/Lodestar.lua` after logout:

```lua
LodestarDB = {
["modules"] = {
["ZoneLabels"] = true,
["Tooltip"] = false,
["Instances"] = true,
},
["log"] = {
},
["version"] = 1,
["waypoints"] = {
},
["overrides"] = {
["zones"] = {
},
},
}
```

- SavedVariables are loaded by `PLAYER_LOGIN`: a value set before `/reload` is there when the handler runs, and the merge keeps it.
- The game writes the file at logout as plain Lua with `["key"] =` syntax, empty tables included, in no fixed key order. Claude Code can read it from the path in `notes/environment.md`.
- `/dump` evaluates a Lua expression: `/dump LodestarDB.modules: Tooltip` fails with "function arguments expected" (`:` is method-call syntax).

### P21: event dispatcher (M2 step 2.4a)

`Core.lua` dispatches every event from its one frame to sets of handlers (`ns.RegisterEvent`, `ns.UnregisterEvent`; `PLAYER_LOGIN` itself goes through the dispatcher). Temporary test: two handlers on `PLAYER_TARGET_CHANGED`, A unregisters itself on its 2nd call, B on its 1st; when the set is empty, the core calls `eventFrame:UnregisterEvent`. Spec: `notes/spec-2.4-core-dispatch.md`.

Result (2026-10-16, beta after the client patch; screenshots 084859, 085045; `/reload`, then four target changes):

```
Lodestar: loaded (interface 16001), db v1
Lodestar: test handler A: PLAYER_TARGET_CHANGED
Lodestar: test handler B: PLAYER_TARGET_CHANGED
Lodestar: test handler A: PLAYER_TARGET_CHANGED
```

- The interface number is still 16001 after the 2026-10-16 client patch.
- One event reaches every handler in the set; a handler can unregister itself during dispatch.
- `frame:UnregisterEvent` exists: the 3rd and 4th target changes printed nothing and raised no error.
- `/reload` resets all Lua state: the test handlers are registered again and the sequence starts over.

### P22: module registry (M2 step 2.4b)

`ns.RegisterModule(name, module)` at file load; on `PLAYER_LOGIN`, after the DB merge, every module with `Logic.IsModuleEnabled(ns.db.modules, name)` gets `OnEnable` through `ns.SafeCall`. Temporary test modules: TestA prints, TestB raises `error("boom")`.

Result (2026-10-16, beta; screenshots 085045, 085549):

```
Lodestar: loaded (interface 16001), db v1
Lodestar: Error: Interface/AddOns/Lodestar/Core.lua:91: boom
Lodestar: TestA enabled
```

After `/run LodestarDB.modules.TestA = false` and `/reload`:

```
Lodestar: loaded (interface 16001), db v1
Lodestar: Error: Interface/AddOns/Lodestar/Core.lua:91: boom
```

- A module's error is caught and printed; the other modules still start, with no error popup.
- Modules start on `PLAYER_LOGIN`, before the game's login messages (code of conduct, guild message of the day).
- `false` in `LodestarDB.modules` skips the module; the SavedVariables file kept `["TestA"] = false` as an extra key next to the defaults.
- Order between modules is not fixed (`pairs`): TestB ran before TestA here.

### P23: map tick (M2 step 2.4c)

On `PLAYER_LOGIN` the core hooks `WorldMapFrame:HookScript("OnShow" / "OnHide", ...)`: `OnShow` resets the accumulator, sets a `tickRunning` flag and `eventFrame:SetScript("OnUpdate", OnUpdate)`; `OnHide` clears both. `OnUpdate(_, elapsed)` runs the tick handlers (`ns.RegisterMapTick`) at most once per 0.1 s, throttled by `Logic.Throttle` (keeps `sum % interval`, so a lag spike fires one tick, not a burst). Temporary test: a tick handler printing every 10th call; the hooks print `ns.IsMapTickRunning()`.

Result (2026-10-16, beta; screenshots 200419, 200556; map opened for a few seconds, closed, opened again, closed):

```
Lodestar: loaded (interface 16001), db v1
Lodestar: OnShow - map tick running: true
Lodestar: map tick 10
Lodestar: map tick 20
Lodestar: map tick 30
Lodestar: map tick 40
Lodestar: OnHide - map tick running: false
Lodestar: OnShow - map tick running: true
Lodestar: map tick 50
Lodestar: map tick 60
Lodestar: map tick 70
Lodestar: map tick 80
Lodestar: OnHide - map tick running: false
```

- The hooks fire on every open and close, and the tick restarts on each open. The test counter is never reset, so it carries on from 40; only the throttle's accumulator is reset in `OnShow`.

- `SetScript("OnUpdate", fn)` on our own frame runs `fn` every frame with the elapsed seconds; `SetScript("OnUpdate", nil)` stops it.
- The tick reaches the registered handler while the map is open and stops when it closes: no `OnUpdate` cost with the map closed (doc success criterion 5).
- Rate: slightly under 10 per second at high frame rates, since six 1/60 s frames sum to just under 0.1 in floating point (smoke test outside the game); "at most once per 0.1 s" as designed.

### P24: slash commands and help (M2 step 2.5a)

`Options.lua` sets `SLASH_LODESTAR1 = "/ls"`, `SLASH_LODESTAR2 = "/lodestar"` and `SlashCmdList.LODESTAR = ns.RunCommand`. `ns.RunCommand` splits the text with `Logic.ParseCommand` (command lowercased, args keep case), prints the sorted help for an empty command, an error for an unknown one, and otherwise runs the handler through `ns.SafeCall`. Temporary test command: `echo`, printing its args joined with ` | `. Spec: `notes/spec-2.5-slash-commands.md`.

Result (2026-10-16, beta; screenshot 225400; fresh login, then `/ls`, `/lodestar`, `/ls   ECHO  Hello   World`, `/ls nope`):

```
Lodestar: /ls echo <words...> - print each word separated by |
Lodestar: /ls echo <words...> - print each word separated by |
Lodestar: Hello | World
Lodestar: Error: unknown command "nope", type /ls for help
```

- `/ls` and `/lodestar` both reach the handler, with the text after the command as the first argument.
- The command matches case-insensitively, extra spaces collapse, and the args keep their case.
- A lone `|` followed by a space or at the end of a line renders as a plain `|` in the chat frame: only `|` followed by an escape letter (`|c`, `|r`, ...) is special.
- After this fresh login the hello line came after the guild message of the day, while P18, P21 and P22 saw it before the login messages. Those were probably fresh logins too (the user usually starts the game from scratch), so the difference is not login vs `/reload`; P26 checks it. Until then, nothing may rely on the order of login chat lines.

### P25: module toggle and debug (M2 step 2.5b)

Core tracks running modules (`runningModules`, marked only when `OnEnable` succeeds) and exposes `ns.GetModuleNames`, `ns.IsModuleRunning` and `ns.SetModuleEnabled` (saves `ns.db.modules[name]`, calls `OnEnable`/`OnDisable` only on a state change). `Options.lua` registers `toggle` (module name through `Logic.FindName`, case-insensitive) and `debug` (session-only `ns.debug`, lists module states and `ns.IsMapTickRunning()`). Temporary test module `TestA` printing `TestA on` / `TestA off`. Spec: `notes/spec-2.5-slash-commands.md`.

Result (2026-10-17, beta; screenshots 003544, 003709, 003857, 004310, 004418):

```
Lodestar: loaded (interface 16001), db v1
Lodestar: TestA on
Lodestar: TestA off                      <- /ls toggle testa
Lodestar: TestA: off
Lodestar: TestA on                       <- /ls toggle TestA
Lodestar: TestA: on
Lodestar: debug on                       <- /ls debug, map closed
Lodestar: TestA: on
Lodestar: map tick running: false
Lodestar: debug off                      <- /ls debug, map open
Lodestar: debug on                       <- /ls debug, map open
Lodestar: TestA: on
Lodestar: map tick running: true
Lodestar: /ls toggle <module> - turn a module on or off. Modules: TestA.   <- /ls toggle
```

- Toggling calls `OnDisable` and `OnEnable` at runtime, and the module name matches case-insensitively.
- `ns.IsMapTickRunning()` reports the map state correctly (false with the map closed, true with it open).
- Persistence: after `/ls toggle TestA` (off) and `/reload`, no `TestA on` at login; the SavedVariables file held `["TestA"] = false`.
- Default: after `/run LodestarDB.modules.TestA = nil` (`/dump LodestarDB.modules` showed only the three default modules) and `/reload`, `TestA on` printed again: a module with no saved setting is enabled.
- The first cleanup `/run` did not take effect (file still had `TestA = false`); the second, checked with `/dump`, did. Check a `/run` edit with `/dump` before relying on it.
- Chat order data point for P26: in the first screenshot (after `/reload`) the hello line came after the guild message of the day.

### P26: login vs /reload chat order

P24 saw the Lodestar hello line after the guild message of the day on a fresh login; P18, P21 and P22 saw it before the login messages. Check whether the order depends on how the UI loads.

1. Exit the game completely, start it, log in; screenshot the chat.
2. Run `/reload`; screenshot the chat.
3. Repeat both once more.

Record for each run whether the hello line comes before or after the code-of-conduct line and the guild message of the day. Nothing in the design depends on the answer; it only tells whether login output can be expected at a fixed place in chat.

Data point (2026-10-18, P27 screenshot 193029, after `/reload`): the hello line came after the guild message of the day.

Result (2026-10-21, beta; screenshots 010332, 010343), one run of each:

```
Logout and login (screenshot 010332):
Lodestar: loaded (interface 16001), db v1
Remember to act responsibly, ... In-Game Code of Conduct ...
Guild Message of the Day: "..."

/reload (screenshot 010343):
Guild Message of the Day: "..."
Lodestar: loaded (interface 16001), db v1
```

- **The order depends on how the UI loads.** On a login the hello line comes first, before the code-of-conduct line and the guild message of the day; after `/reload` it comes after the guild message (and the code-of-conduct line is not shown). This matches every earlier data point (P18, P21, P22 on logins; P24 and P27 after reloads, P24 likely misread as a fresh login).
- Nothing in the design depends on it; login output just has no fixed place in chat.

### P27: output and log (M2 step 2.6a)

`Util.lua` adds `ns.Record(command, lines)` (keeps the entry as last output and, once `ns.db` exists, appends `{ time, command, lines }` to `ns.db.log` through `Logic.AppendLog`, capped at 50), `ns.Emit(command, lines)` (prints each line, then records), `ns.GetLastOutput()`, and makes `ns.SafeCall` record caught errors as command `"error"`. `Debug.lua` registers `/ls log clear`. Temporary test commands: `emit` (two lines) and `boom` (`error("boom test")`). Spec: `notes/spec-2.6-debug.md`.

Result (2026-10-18, beta; screenshots 193029, 193320):

```
Lodestar: line one                                                  <- /ls emit
Lodestar: line two
Lodestar: Error: Interface/AddOns/Lodestar/Debug.lua:34: boom test  <- /ls boom
Lodestar: log cleared (2 entries)                                   <- /ls log clear, after /reload
```

- After `/reload`, the SavedVariables file held both entries in order: `emit` (`time = "2026-10-18 19:30:07"`, lines `line one`, `line two`) and `error` (`time = "2026-10-18 19:30:15"`, line `Interface/AddOns/Lodestar/Debug.lua:34: boom test`).
- After `/ls log clear` and `/reload`, the file held `["log"] = {}`: replacing `ns.db.log` with a new table is saved, since `ns.db` is `LodestarDB`.
- `date("%Y-%m-%d %H:%M:%S")` gives local time in that format.
- The error message carries the file path and line number (`Debug.lua:34:`) added by `error` at level 1.
- The game writes SavedVariables only on `/reload` or logout: the file did not change between the commands and the next `/reload`, so check the file's time before reading it.

### P28: copy window methods (M2 step 2.6b, no addon)

Checks the frame methods the copy window needs beyond P16g. Lines from `notes/spec-2.6-debug.md`, 2.6b.

Part 1 result (2026-10-18, beta; screenshots 194058, 194720):

```
Frame1 true true true true      <- SetSize, SetPoint, SetMovable, EnableMouse
Frame2 true true true true      <- RegisterForDrag, StartMoving, StopMovingOrSizing, .TitleText
Scroll true true                <- SetScrollChild, SetPoint
EditBox true true true true true  <- SetText, SetFocus, SetFontObject, SetWidth, ChatFontNormal
```

- Every method exists; `ChatFontNormal` is a global font object. Added to `.luacheckrc`.
- **The chat box cuts typed lines at 255 characters.** The first attempt used one 284-character `Frame` line: it printed nothing and showed no error (script errors are not displayed on this client). Split into `Frame1` and `Frame2`, both passed. Keep every `/run` line under 255 characters.

Part 2 result (2026-10-18, beta; screenshot 195553):

```
Frame3 true true true           <- Show, IsShown, TitleText:SetText
DragScripts ok                  <- SetScript with OnDragStart and OnDragStop
EscapeScript ok                 <- SetScript with OnEscapePressed on an EditBox
```

- `Show`, `IsShown` and `SetText` on the template's `TitleText` exist.
- `SetScript` accepts `OnDragStart`, `OnDragStop` (Frame) and `OnEscapePressed` (EditBox): an unknown script name would have raised an error and skipped the print.

P28 conclusion: every API the copy window in the 2.6b spec uses is confirmed on the beta.

### P29: copy window (M2 step 2.6b)

`Logic.FormatOutput(entry)` builds the copy text: a header `"<time> /ls <command>"`, then the entry's lines, joined with `"
"`. `Debug.lua` creates `LodestarCopyFrame` on the first `/ls copy` (`BasicFrameTemplateWithInset`, 520 by 360, centered, draggable, registered in `UISpecialFrames`), with a `UIPanelScrollFrameTemplate` scroll frame whose child is a multi-line `EditBox` (`ChatFontNormal`, width 476, `OnEscapePressed` hides the frame). `/ls copy` prints `nothing to copy yet` without an output, otherwise shows the frame, sets the text, selects it and focuses it; when open, it refreshes. Temporary test command: `emit` with `line 1` to `line 40`. Spec: `notes/spec-2.6-debug.md`.

Result (2026-10-18, beta; screenshot 215205; steps as in the spec, reported by the user as passing):

- The window opens with the title `Lodestar: last output`, the header `2026-10-18 21:51:48 /ls emit` and the lines, all selected; the scroll bar appears since 41 lines are taller than the window.
- Ctrl+C and a paste into Claude Code gave the header and exactly `line 1` to `line 40`: a plain `CreateFrame("EditBox")` has no character limit at this size (about 360 characters), and the line breaks survive the copy.
- Dragging moves the window; `/ls copy` reopens it where it was left (the frame is reused).
- Escape with the cursor in the text closes it through `OnEscapePressed`, and Enter then opens chat normally: the hidden edit box releases the keyboard.
- Escape after clicking the title bar (text not focused) closes it through `UISpecialFrames`; the close button closes it.
- `/ls copy` with the window open refreshes it to the newer output.

### P30: `/ls dump` (M2 step 2.6c)

`Logic.FormatZoneRow(mapID, name, minLevel, maxLevel, today)` builds a `Zones.lua` row (`min`/`max` only when the client has a range above 0; comment `-- <name>, forever, <date>`); `Logic.FindKey(t, value)` turns `info.mapType` into its `Enum.UIMapType` name. `/ls dump` takes the shown map when the world map is open (`WorldMapFrame:GetMapID()`), otherwise the player's map (`C_Map.GetBestMapForUnit("player")`), then emits the map line, its child zones (`C_Map.GetMapChildrenInfo(mapID, Enum.UIMapType.Zone)`, sorted by ID) with their client levels (`C_Map.GetMapLevels`), and one row per child, plus one for the map itself when it is a zone. Spec: `notes/spec-2.6-debug.md`.

Result (2026-10-18, beta; read from the SavedVariables log after `/reload`; Stormwind, then the world map open on each map):

```
23:35:09  map 1453 Stormwind City, Zone (player's map)     zones: 0   1 row (itself)
23:35:31  map 1415 Eastern Kingdoms, Continent (shown map)  zones: 26  26 rows
23:35:40  map 1414 Kalimdor, Continent (shown map)          zones: 23  23 rows
23:35:48  map 2521 Zephras Isle, Zone (shown map)           zones: 0   1 row (itself)
```

- Both branches work: map closed gives the player's map, map open gives the shown map.
- **Chat accepts typing while the world map is open**: `/ls dump` runs on whatever map is browsed, from anywhere, no travel and no macro needed.
- The child lists match P5 exactly (IDs and names, including the capitals).
- `client levels: none` for every zone: `GetMapLevels` still returns zeros on the beta (P6), so every row leaves out `min` and `max`.
- `/ls copy` after the four dumps showed the Zephras Isle dump: the copy window holds the last output.
- The dump of Zephras Isle reached through the breadcrumb dropdown gives the island's own row, so it needs no visit.

All 50 zone rows (26 + 23 + Zephras Isle), de-duplicated and sorted by ID (the starting point for seeding `Data/Zones.lua`; `faction` and the level ranges still to fill in):

```lua
[1411] = { faction = "", kind = "zone" },  -- Durotar, forever, 2026-10-18
[1412] = { faction = "", kind = "zone" },  -- Mulgore, forever, 2026-10-18
[1413] = { faction = "", kind = "zone" },  -- The Barrens, forever, 2026-10-18
[1416] = { faction = "", kind = "zone" },  -- Alterac Mountains, forever, 2026-10-18
[1417] = { faction = "", kind = "zone" },  -- Arathi Highlands, forever, 2026-10-18
[1418] = { faction = "", kind = "zone" },  -- Badlands, forever, 2026-10-18
[1419] = { faction = "", kind = "zone" },  -- Blasted Lands, forever, 2026-10-18
[1420] = { faction = "", kind = "zone" },  -- Tirisfal Glades, forever, 2026-10-18
[1421] = { faction = "", kind = "zone" },  -- Silverpine Forest, forever, 2026-10-18
[1422] = { faction = "", kind = "zone" },  -- Western Plaguelands, forever, 2026-10-18
[1423] = { faction = "", kind = "zone" },  -- Eastern Plaguelands, forever, 2026-10-18
[1424] = { faction = "", kind = "zone" },  -- Hillsbrad Foothills, forever, 2026-10-18
[1425] = { faction = "", kind = "zone" },  -- The Hinterlands, forever, 2026-10-18
[1426] = { faction = "", kind = "zone" },  -- Dun Morogh, forever, 2026-10-18
[1427] = { faction = "", kind = "zone" },  -- Searing Gorge, forever, 2026-10-18
[1428] = { faction = "", kind = "zone" },  -- Burning Steppes, forever, 2026-10-18
[1429] = { faction = "", kind = "zone" },  -- Elwynn Forest, forever, 2026-10-18
[1430] = { faction = "", kind = "zone" },  -- Deadwind Pass, forever, 2026-10-18
[1431] = { faction = "", kind = "zone" },  -- Duskwood, forever, 2026-10-18
[1432] = { faction = "", kind = "zone" },  -- Loch Modan, forever, 2026-10-18
[1433] = { faction = "", kind = "zone" },  -- Redridge Mountains, forever, 2026-10-18
[1434] = { faction = "", kind = "zone" },  -- Stranglethorn Vale, forever, 2026-10-18
[1435] = { faction = "", kind = "zone" },  -- Swamp of Sorrows, forever, 2026-10-18
[1436] = { faction = "", kind = "zone" },  -- Westfall, forever, 2026-10-18
[1437] = { faction = "", kind = "zone" },  -- Wetlands, forever, 2026-10-18
[1438] = { faction = "", kind = "zone" },  -- Teldrassil, forever, 2026-10-18
[1439] = { faction = "", kind = "zone" },  -- Darkshore, forever, 2026-10-18
[1440] = { faction = "", kind = "zone" },  -- Ashenvale, forever, 2026-10-18
[1441] = { faction = "", kind = "zone" },  -- Thousand Needles, forever, 2026-10-18
[1442] = { faction = "", kind = "zone" },  -- Stonetalon Mountains, forever, 2026-10-18
[1443] = { faction = "", kind = "zone" },  -- Desolace, forever, 2026-10-18
[1444] = { faction = "", kind = "zone" },  -- Feralas, forever, 2026-10-18
[1445] = { faction = "", kind = "zone" },  -- Dustwallow Marsh, forever, 2026-10-18
[1446] = { faction = "", kind = "zone" },  -- Tanaris, forever, 2026-10-18
[1447] = { faction = "", kind = "zone" },  -- Azshara, forever, 2026-10-18
[1448] = { faction = "", kind = "zone" },  -- Felwood, forever, 2026-10-18
[1449] = { faction = "", kind = "zone" },  -- Un'Goro Crater, forever, 2026-10-18
[1450] = { faction = "", kind = "zone" },  -- Moonglade, forever, 2026-10-18
[1451] = { faction = "", kind = "zone" },  -- Silithus, forever, 2026-10-18
[1452] = { faction = "", kind = "zone" },  -- Winterspring, forever, 2026-10-18
[1453] = { faction = "", kind = "zone" },  -- Stormwind City, forever, 2026-10-18
[1454] = { faction = "", kind = "zone" },  -- Orgrimmar, forever, 2026-10-18
[1455] = { faction = "", kind = "zone" },  -- Ironforge, forever, 2026-10-18
[1456] = { faction = "", kind = "zone" },  -- Thunder Bluff, forever, 2026-10-18
[1457] = { faction = "", kind = "zone" },  -- Darnassus, forever, 2026-10-18
[1458] = { faction = "", kind = "zone" },  -- Undercity, forever, 2026-10-18
[2482] = { faction = "", kind = "zone" },  -- Mount Hyjal, forever, 2026-10-18
[2521] = { faction = "", kind = "zone" },  -- Zephras Isle, forever, 2026-10-18
[2548] = { faction = "", kind = "zone" },  -- Riverglades, forever, 2026-10-18
[2652] = { faction = "", kind = "zone" },  -- Shen'dralas, forever, 2026-10-18
```

### P31: `/ls probe` (M2 step 2.6d)

`Logic.FormatProbe(id, status, detail)` builds `"<id> <status>: <detail>"` with `fail` written `FAIL`. `Debug.lua` keeps a `PROBES` list (P1-P6 and P8, each a function returning status and detail) and runs each through `pcall`, so a probe that raises an error becomes a `FAIL` line; a summary line counts the failures. `/ls probe hover` reports the zone under the cursor (P7). Spec: `notes/spec-2.6-debug.md`.

Result (2026-10-19, beta, level 18 character in Stormwind; screenshots 002050, 002229, 002311; also read from the SavedVariables log):

```
P1 pass: interface 16001
P2 pass: player map 1453 Stormwind City, Zone
P3 pass: data providers and pins available
P4 pass: WorldMapFrame loaded
P5 pass: Eastern Kingdoms 26 zones, Kalimdor 23 zones, Elwynn rect ok
P6 info: Elwynn Forest client levels: none
P8 pass: level 21 is orange (QuestDifficulty_VeryDifficult)
probes: 7, failed: 0
P7 info: cursor 48.1, 70.2 on 1415: 1429 Elwynn Forest     <- /ls probe hover, map open on Eastern Kingdoms
open the world map first                                   <- /ls probe hover, map closed
```

- Every line matches the manual probes (P1-P8) and the counts from P30: the code-run probes agree with the hand-run ones on the beta.
- Hover works by typing `/ls probe hover`, moving the cursor onto the zone, then pressing Enter; no macro needed. The cursor position (48.1, 70.2) falls inside Elwynn's rectangle from P5 (x 41-51 %, y 66-76 %).
- A mistyped `/ls prove` printed `Error: unknown command "prove", type /ls for help` (the 2.5 registry's error path).
- To repeat on the live client after Nov 4: `/ls probe`, the hover check, then `/reload` and compare with this section.

### P32: dungeon entrance API (seeding `Data/Instances.lua`)

Classic Era draws dungeon entrances on zone maps through `C_EncounterJournal.GetDungeonEntrancesForMap(uiMapID)`; if Forever returned data, entrance names and positions could be read from the game instead of seeded by hand.

```
/dump C_EncounterJournal ~= nil, C_EncounterJournal and C_EncounterJournal.GetDungeonEntrancesForMap ~= nil
/dump C_EncounterJournal.GetDungeonEntrancesForMap(1436)
/dump C_EncounterJournal.GetDungeonEntrancesForMap(1415)
```

Result (2026-10-19, beta, character in Stormwind; screenshots 003041, 003331, 003525):

```
[1]=true, [2]=true     <- the table and the function exist
[1]={}                 <- Westfall (1436)
[1]={}                 <- Eastern Kingdoms (1415)
```

- **`GetDungeonEntrancesForMap` exists but returns an empty table**, even for Westfall, which has The Deadmines: the same pattern as `GetMapLevels` (P6). Not usable for entrances; not added to `.luacheckrc`.
- A first `/run` loop over the Westfall result printed nothing, consistent with the empty table.
- **The Westfall map shows no dungeon entrance icon** near Moonbrook (screenshot 003525, user has been in The Deadmines). Only quest markers are drawn.
- The map's native readout at the bottom left shows `Cursor: x, y` (percent on the shown map) and `Player: x, y (map)`, so an entrance's position can be read by hovering its spot on the zone map, without travel; `/ls probe hover` gives the same numbers into the log.
- Consequence: vanilla entrances are seeded from public data; the Forever dungeons' entrances need P12 (stand at the entrance, or hover a known spot on the zone map).

### P33: group finder activities (level ranges from the client)

Classic Era's Looking for Group tool lists activities with suggested level ranges (`C_LFGList`). If Forever has it, the client gives level ranges for dungeons, and for the Forever dungeons no public source covers.

```
/dump C_LFGList ~= nil, C_LFGList and C_LFGList.GetAvailableActivities ~= nil
/run local a = C_LFGList.GetAvailableActivities(); print(#a)
/dump C_LFGList.GetActivityInfoTable(C_LFGList.GetAvailableActivities()[1])
/run local a=C_LFGList.GetAvailableActivities() for i=1,24 do local t=C_LFGList.GetActivityInfoTable(a[i]) print(i,t.fullName,t.minLevelSuggestion,t.maxLevelSuggestion,t.maxNumPlayers) end
```

(the last line repeated for 25-48 and 49-71)

Result (2026-10-19, beta, level 18 Alliance character in Stormwind; screenshots 004239, 004356, 004446, 004506):

- `C_LFGList` and `GetAvailableActivities` exist; **71 activities**.
- `GetActivityInfoTable(id)` returns a table with `fullName`, `shortName`, `minLevelSuggestion`, `maxLevelSuggestion`, `minLevel`, `maxNumPlayers`, `mapID`, `categoryID`, `groupFinderActivityGroupID`, `difficultyID`, `displayType`, `filters`, `orderIndex`, `ilvlSuggestion`, `allowCrossFaction`, `useDungeonRoleExpectations`, `redirectedDifficultyID`, `useHonorLevel`, `showQuickJoinToast` and the flags `isHeroicActivity`, `isMythicActivity`, `isMythicPlusActivity`, `isNormalActivity`, `isPvpActivity`, `isRatedPvpActivity`, `isCurrentRaidActivity`. Activity 1 is `Custom` with all zeros.

All 71 (index, fullName, minLevelSuggestion, maxLevelSuggestion, maxNumPlayers):

```
 1 Custom 0 0 0
 2 Alterac Mountains 28 44 0
 3 Silverpine Forest 8 24 0
 4 Tirisfal Glades 1 14 0
 5 Eastern Plaguelands 53 63 0
 6 Western Plaguelands 48 60 0
 7 Hinterlands 38 54 0
 8 Hillsbrad Foothills 18 34 0
 9 Arathi Highlands 28 44 0
10 Badlands 33 50 0
11 Searing Gorge 43 60 0
12 Burning Steppes 48 60 0
13 Redridge Mountains 13 30 0
14 Swamp of Sorrows 33 50 0
15 Blasted Lands 43 60 0
16 Stranglethorn Vale 28 50 0
17 Wetlands 18 34 0
18 Loch Modan 8 24 0
19 Dun Morogh 1 14 0
20 Duskwood 18 34 0
21 Westfall 8 24 0
22 Elwynn Forest 1 14 0
23 Zephras Isle 1 14 0
24 Mount Hyjal 55 60 0
25 Winterspring 53 63 0
26 Azshara 43 60 0
27 Felwood 46 60 0
28 Ashenvale 18 34 0
29 Darkshore 8 24 0
30 Teldrassil 1 14 0
31 Silithus 53 60 0
32 Un'Goro Crater 45 60 0
33 Tanaris 38 54 0
34 Dustwallow Marsh 33 50 0
35 Riverglades 33 54 0
36 Feralas 38 54 0
37 Durotar 1 14 0
38 Mulgore 1 14 0
39 The Barrens 8 30 0
40 Stonetalon Mountains 13 32 0
41 Thousand Needles 23 40 0
42 Desolace 28 44 0
43 Hall of Thanes 13 20 5
44 City of Dalaran 28 35 5
45 Ruins of Lordaeron 15 22 5
46 Excavation Site: Wetlands 26 33 5
47 Stratholme (Service Gate) 58 60 5
48 Upper Blackrock Spire 59 60 10
49 Scarlet Monastery - Library 33 41 5
50 Scarlet Monastery - Cathedral 38 46 5
51 Scarlet Monastery - Armory 36 44 5
52 Stratholme (Main Gate) 58 60 5
53 Dire Maul (North) 56 60 5
54 Dire Maul (West) 56 60 5
55 Dire Maul (East) 54 60 5
56 Lower Blackrock Spire 55 60 5
57 Blackrock Depths 52 60 5
58 Sunken Temple 50 60 5
59 Maraudon 46 55 5
60 Zul'Farrak 44 54 5
61 Uldaman 41 51 5
62 Razorfen Downs 37 46 5
63 Scarlet Monastery - Graveyard 30 38 5
64 Razorfen Kraul 29 38 5
65 Gnomeregan 29 38 5
66 Wailing Caverns 15 24 5
67 Scholomance 58 60 5
68 Deadmines 17 26 5
69 Shadowfang Keep 20 30 5
70 Blackfathom Deeps 24 32 5
71 Stormwind Stockades 24 32 5
```

- **41 zone activities** (players 0), each with Forever's suggested range. They are wider than the Classic wiki ranges seeded in `Data/Zones.lua` (Elwynn 1-14 vs 1-10, Westfall 8-24 vs 10-20) and include the Forever zones: Zephras Isle 1-14, Mount Hyjal 55-60, Riverglades 33-54. Missing: Moonglade, Deadwind Pass, Shen'dralas and the six capitals. Decided 2026-10-19: zone labels use these ranges; `Data/Zones.lua` was updated with all 41 (see the design doc's Zones "Level source").
- **29 dungeons** (players 5, Upper Blackrock Spire 10), one activity per wing (Scarlet Monastery x4, Dire Maul x3, Stratholme x2). Four Forever dungeons are in the beta: Hall of Thanes 13-20, City of Dalaran 28-35, Ruins of Lordaeron 15-22, Excavation Site: Wetlands 26-33.
- **Missing**: Ragefire Chasm for the Alliance character; a Horde character's list has it as `Ragefire Chasm 13 18` (2026-10-19, screenshot 014906), so the group finder lists faction dungeons only to their faction. Also missing: all raids (the guides say raids unlock on 2026-12-09), and the Forever dungeons the guides list but the beta lacks (The Drowned City, Krol'dok Stronghold, Alcaz Island Prison, Blackmaw Hold, Shaper's Terrace).
- Only `minLevelSuggestion`, `maxLevelSuggestion`, `maxNumPlayers` and `fullName` were read per activity; `mapID` was 0 for `Custom` and is not yet checked for a dungeon.
- Not used in addon code yet, so not added to `.luacheckrc`; Claude seeds `Data/Instances.lua` levels from this table.

### P34: `/ls probe here` (M2 step 2.6e)

`/ls probe here` reports the character's own map and position as one `P12 info` line, with a ready-made `x = ..., y = ...` fragment for `Data/Instances.lua` (`Logic.FormatEntrance`, three decimals). It replaces the long `/run` line of P12. Spec: `notes/spec-2.6-debug.md`.

Result (2026-10-19, beta; screenshots 183343, 183529, 190032):

```
P12 info: player 4.7, 57.3 on 1437 Wetlands, Zone: x = 0.047, y = 0.573          <- by Menethil Harbor's docks
P12 info: player 8.9, 57.7 on 1416 Alterac Mountains, Zone: x = 0.089, y = 0.577 <- City of Dalaran meeting stone
```

- **Matches the game's readout**: at Menethil the world map's `Player: 4.7, 57.3` (screenshot 183529) is the same as the readable part of the line.
- **Copy window**: `/ls copy` after the Dalaran reading gave `2026-10-19 19:00:24 /ls probe` and the line above, so readings land in the output kept for `/ls copy` (and the log).
- The spec's comparison at an already measured meeting stone (Hall of Thanes) was not repeated; the match with the map readout covers the same thing, since the `/run` line read the same `GetPlayerMapPosition`.
- The copy header says `/ls probe`, not `/ls probe here`: `Emit` is given the command name only, as for `hover`.
- No "not a zone map" case seen yet (both readings on zone maps).

### P35: zone info and colored ranges (M4 step 4.1)

Spec: `notes/spec-4.1-zone-info.md`. Two parts: the client's difficulty colors (for the fallback table and the `DifficultyKey` rule), then the hover check of 4.1b.

**Difficulty colors** (2026-10-19, beta, level 18 character in Stormwind; screenshots 191328, 191438, 191456, 191512, 191700):

```
/dump GetQuestDifficultyColor(UnitLevel("player") + 5)
/dump GetQuestDifficultyColor(UnitLevel("player"))
/dump GetQuestDifficultyColor(UnitLevel("player") - 4)
/dump GetQuestDifficultyColor(1)
/run local p=UnitLevel("player") for d=-12,0 do local c=GetQuestDifficultyColor(p+d) print(d,p+d,c.font,c.r,c.g,c.b) end
```

| Key | Font | First color `r, g, b` | Second (lighter) `r, g, b` | Source |
| --- | --- | --- | --- | --- |
| red | `QuestDifficulty_Impossible` | 1, 0.1, 0.1 | 1, 0.4, 0.4 | level + 5 |
| orange | `QuestDifficulty_VeryDifficult` | 1, 0.5, 0.25 | 1, 0.75, 0.44 | level + 3 (P8) |
| yellow | `QuestDifficulty_Difficult` | 1, 0.82, 0 | 1, 1, 0.1 | own level, level - 4 |
| green | `QuestDifficulty_Standard` | 0.25, 0.75, 0.25 | not read | the loop, level - 5 |
| grey | `QuestDifficulty_Trivial` | 0.5, 0.5, 0.5 | 0.7, 0.7, 0.7 | level 1 |

The loop (player level 18), diff and level:

```
-12 to -6 (levels 6-12)  Trivial    0.5 0.5 0.5
-5        (level 13)     Standard   0.25 0.75 0.25
-4 to 0   (levels 14-18) Difficult  1 0.82 0
```

- **Yellow reaches 4 levels below, not 2**: Forever's rule is `diff >= -4` for yellow, where the design doc's fallback (Classic's rule) said `diff >= -2`. `Logic.DifficultyKey` and its tests change to match (spec 4.1a).
- **Grey at or below 12 at level 18**, as `Logic.GreyLevel(18) = 18 - 1 - 5 = 12` says: the grey formula holds at this level; checked at one level only.
- So at level 18 green is a single level (13). Not checked: above the player (+1, +2 yellow, +4 orange are assumed from P8's +3 orange and +5 red).
- The five first colors become `FALLBACK_COLORS` in `Util.lua` (4.1b). Labels use the client's own colors anyway, since `GetQuestDifficultyColor` exists.

**Hover check** (2026-10-19, beta, level 18 character; screenshot 222659). `/ls probe hover` with the world map on Eastern Kingdoms:

```
P7 info: cursor 39.0, 0.0 on 1415: no zone
P7 info: cursor 45.7, 70.3 on 1415: 1429 Elwynn Forest, 1-14 (table)        <- 1 grey, 14 yellow
P7 info: cursor 54.8, 70.2 on 1415: 1433 Redridge Mountains, 13-30 (table)  <- 13 green, 30 red
P7 info: cursor 46.6, 30.2 on 1415: 1416 Alterac Mountains, 28-44 (table)   <- both red
```


- Every color matches the client's bands at level 18: 12 and below grey, 13 green, 14-18 yellow (the loop above), and red from 23 (level + 5). Redridge's 13 is the single green level, so the wider yellow band (`DifficultyKey` change in 4.1a) and the client agree in game.
- Source `table` everywhere, as expected: `GetMapLevels` still returns zeros (P6) and no override is saved.
- Not hovered in game: a city (Stormwind, `no level data`) and Burning Steppes. Both were checked outside the game the same evening with the real `Logic.lua`, `Util.lua`, `Core.lua` and `Data/Zones.lua` and stubbed WoW functions, which also showed the fallback colors (`GetQuestDifficultyColor` removed) giving the same result as the client at level 18.
- The SavedVariables log (after the next `/reload`, 22:27) has the same four lines with the raw codes: grey `|cff808080`, yellow `|cffffd100`, green `|cff40bf40`, red `|cffff1a1a`, the client's P35 colors through `Logic.ColorCode`.

### P36: pin hooks, pin template, label fonts (M4 step 4.2a)

The pieces the ZoneLabels pin needs that P3 and P17 did not cover. Spec: `notes/spec-4.2-zone-labels.md`.

Result (2026-10-19, beta; screenshots 223511, 223636, 223914):

```
/dump type(MapCanvasPinMixin.OnAcquired), type(MapCanvasPinMixin.SetScalingLimits), type(MapCanvasDataProviderMixin.RefreshAllData), type(MapCanvasDataProviderMixin.RemoveAllData)
[1]="function", [2]="function", [3]="function", [4]="function"

/dump C_XMLUtil and C_XMLUtil.GetTemplateInfo("MapCanvasPinTemplate")
empty result

/dump type(GameFontHighlightOutline), type(GameFontNormalOutline)
[1]="table", [2]="table"

/dump C_XMLUtil ~= nil, C_XMLUtil and C_XMLUtil.GetTemplateInfo("GameTooltipTemplate")
[1]=true,
[2]={ inherits="SharedTooltipTemplate", type="GameTooltip", keyValues={ { key="supportsDataRefresh", type="boolean", value="true", keyType="string" } },
      height=0, width=0, sourceLocation="Interface/AddOns/Blizzard_GameTooltip/Mainline/GameTooltip.xml:4" }

/run for _,n in ipairs({"MapCanvasPinTemplate","AreaPOIPinTemplate","DungeonEntrancePinTemplate"}) do local t=C_XMLUtil.GetTemplateInfo(n) print(n, t and t.type, t and t.inherits, t and t.sourceLocation) end
MapCanvasPinTemplate nil nil nil
AreaPOIPinTemplate Frame LegendHighlightableMapPoiPinTemplate, BaseSuperTrackableMapPoiPinTemplate Interface/AddOns/Blizzard_SharedMapDataProviders/AreaPOIDataProvider.xml:5
DungeonEntrancePinTemplate Frame LegendHighlightableMapPoiPinTemplate, BaseSuperTrackableMapPoiPinTemplate Interface/AddOns/Blizzard_SharedMapDataProviders/DungeonEntranceDataProvider.xml:5
```

- The pin hook `OnAcquired`, `SetScalingLimits`, and the provider's `RefreshAllData` and `RemoveAllData` exist.
- `GameFontHighlightOutline` and `GameFontNormalOutline` exist: font objects for the label text.
- **`MapCanvasPinTemplate` does not exist.** `C_XMLUtil.GetTemplateInfo` works (it finds `GameTooltipTemplate`), so its `nil` for that name is real. Blizzard's own map pins are `Frame` templates that inherit only POI-specific templates (legend highlight, super-tracking), not a common pin base. Lodestar's pin template is therefore a plain virtual `Frame` with its mixin; the design doc and spec 4.2 are changed.
- **Forever's Blizzard UI is the Mainline (retail) code**: `GameTooltip.xml` loads from `Blizzard_GameTooltip/Mainline/`. The APIs probed so far match Classic Era, but templates and frame details can follow retail, so each one is checked before use (design doc, "Target client and API assumptions").
- `C_XMLUtil.GetTemplateInfo(name)` is a handy probe for any template: it returns `type`, `inherits` and `sourceLocation`. Not used in addon code, so not in `.luacheckrc`.

### P37: ZoneLabels test pin (M4 step 4.2a)

`Modules/ZoneLabels.lua` adds a data provider that, on a continent map, acquires one pin from `LodestarZoneLabelPinTemplate` (`Pins.xml`: a plain virtual `Frame` with the mixin, no base template, P36) with the text `TEST` at 0.5, 0.5. Spec: `notes/spec-4.2-zone-labels.md`.

Result (2026-10-19, beta, level 18 character in Stormwind; screenshots 225843, 225851, 225859, 225923, 225954; script errors on):

- Eastern Kingdoms and Kalimdor: `TEST` at the center of each, white with an outline. Switching between them moves it, so the map calls `RefreshAllData` on a map change.
- Zone maps (Elwynn Forest, Zephras Isle) and the world map: no `TEST`. Zephras Isle is reached from the same breadcrumb dropdown as the continents but is a zone map (P5), so the provider is right to skip it.
- Clicking the zone under `TEST` zooms into it: the pin does not take the mouse (`enableMouse="false"`).
- Zooming in keeps the text about the same size while the map grows (`SetScalingLimits(1, 1.0, 1.2)`).
- `/ls toggle ZoneLabels` off removes the pin on the next map open; on brings it back, no `/reload`: `RemoveDataProvider` and `AddDataProvider` work at runtime.
- No errors.
- So a pin template with no base template works with the map's pin pool on Forever: the overlay design holds (assumption A3 in practice, not only by function names).
- For 4.3: the text is small next to Blizzard's lettering; Blizzard draws small building icons on the continent maps (one sits just under the center), so real labels may meet some of them.

### P38: ZoneLabels, one label per zone (M4 step 4.2b)

`RefreshAllData` labels every child zone of the shown continent that has a range (`ns.GetZoneInfo`, `Logic.FormatLevelRange`) and a rectangle on it (`ns.GetZoneRect`, cached), at `Logic.LabelPosition` (the rectangle center unless `labelX, labelY` are set). Spec: `notes/spec-4.2-zone-labels.md`.

Result (2026-10-19, beta, level 18 character; screenshots 232203, 232213, 232235):

- **Eastern Kingdoms: 23 labels**, one per zone, none on Stormwind, Ironforge or Undercity (26 children minus the 3 capitals).
- **Kalimdor: 19 labels**, none on the three capitals or Shen'dralas (no range); Teldrassil's island and Mount Hyjal labeled.
- **Colors** match level 18 (P35): Stonetalon 13-32 and Redridge 13-30 green to red, Wetlands and Hillsbrad 18-34 yellow to red, the 1-14 and 8-24 zones grey at the low end.
- **Zone map** (Elwynn Forest): no labels (`Westfall` at its top is Blizzard's hover name).
- Same counts as the smoke test outside the game the same evening (real Lua files, P5's child lists, stubbed rectangles): 23, 19, 0.

Problems for step 4.3:

- **Overlapping labels** where a small zone's rectangle center lands near a neighbor's: Searing Gorge 43-60 and Badlands 33-50; Duskwood 18-34 and Deadwind Pass 55-60; Felwood 46-60 and Moonglade 55-60 (Moonglade lies inside Felwood's rectangle).
- **Labels on Blizzard's capital icons** in the zones that hold a capital: Tirisfal Glades (Undercity), Dun Morogh (Ironforge), Durotar (Orgrimmar), Mulgore (Thunder Bluff), Teldrassil (Darnassus). Readable, but crowded.
- The player arrow is drawn above the labels (Elwynn's `1` hidden under it): expected wherever the player stands; no change planned.
- Fix in the design: `labelX, labelY` in `Data/Zones.lua` for the zones above, read off the map's `Cursor:` readout.

### P39: zone names on the maximized map (M4 step 4.3, first iteration)

Names plus ranges were tried on every label after P38. In the small Map & Quest Log window they overlapped badly (screenshots 233840, 233848); on the maximized map they read well (233953), since the labels keep their screen size while the map doubles. Shrinking every label with `SetScalingLimits(1, 0.75, 1.0)` made them hard to read on the maximized map (234149) and was reverted. Decided with the user: **names only on the maximized map**, ranges only in the small window; zone details on hover come from the M5 Tooltip. Hand-placed `labelX, labelY` were rejected for now: they need upkeep if maps change.

Code written by Claude at the user's request for fast iteration (2026-10-19): `Pins.xml` gets a `Name` FontString anchored above `Label` (`relativeKey="$parent.Label"`), with `Label` centered on the pin; `RefreshAllData` passes the zone name only when `WorldMapFrame:IsMaximized()`.

Result (2026-10-19, beta, level 18 character; screenshots 234400, 234638, 234649, 235131, 235651, 235658):

```
/dump type(WorldMapFrame.IsMaximized), WorldMapFrame:IsMaximized()
[1]="function", [2]=false        <- small window; true when maximized (user)

/dump type(WorldMapFrame.Maximize), type(WorldMapFrame.Minimize)
[1]="function", [2]="function"
```

- `WorldMapFrame:IsMaximized()` exists and tells the two window sizes apart.
- **The map does not refresh data providers on maximize or minimize**: names appeared only after a continent switch. Fixed with `hooksecurefunc(WorldMapFrame, "Maximize" / "Minimize", ...)`, installed once, which calls `RefreshAllData` while the module is enabled and the map shown; names now follow the window size at once.
- **`AddDataProvider` does not draw on a map that is already open**: after `/ls toggle ZoneLabels` off and on with the map open, labels came back only after a continent switch. `OnEnable` now calls `RefreshAllData` when the map is shown, and `OnDisable` calls `RemoveAllData` before `RemoveDataProvider`; toggling now works at once in both sizes.
- The ranges sit at the zone centers in both sizes; names hang above them on the maximized map.
- Still overlapping: Duskwood, Deadwind Pass and Swamp of Sorrows (both sizes); Searing Gorge and Badlands (small window). Candidate fix: automatic collision handling (nudge or hide), not hand-placed positions.

### P40: the level-up event (M4 step 4.3 leftover, refresh on level-up)

Registering an unknown event raises an error on this client, so `pcall` tells whether the event exists; the made-up name is the control.

```
/run local f=CreateFrame("Frame") print("PLAYER_LEVEL_UP", pcall(f.RegisterEvent, f, "PLAYER_LEVEL_UP"))
```

```
/run local f=CreateFrame("Frame") print("LODESTAR_FAKE_EVENT", pcall(f.RegisterEvent, f, "LODESTAR_FAKE_EVENT"))
```

Result (2026-10-20, beta; screenshot 235126):

```
PLAYER_LEVEL_UP true true
LODESTAR_FAKE_EVENT false Frame:RegisterEvent(): Frame:RegisterEvent(): Attempt to register unknown event "LODESTAR_FAKE_EVENT"
```

- `PLAYER_LEVEL_UP` exists. The control fails, so the check is meaningful: the client rejects unknown event names.
- Its arguments (the new level first, in retail) are not probed; reading `UnitLevel("player")` in the handler avoids depending on them.

### P41: icons for dungeon and raid markers (M5, Instances)

```
/dump C_Texture ~= nil, C_Texture.GetAtlasInfo("Dungeon") ~= nil, C_Texture.GetAtlasInfo("Raid") ~= nil
```

```
/run local t=UIParent:CreateTexture() print("SetAtlas", t.SetAtlas ~= nil)
```

Result (2026-10-20, beta; screenshot 235228):

```
[1]=true, [2]=true, [3]=true
SetAtlas true
```

- `C_Texture.GetAtlasInfo` exists and knows the atlases `Dungeon` and `Raid`.
- Textures have `SetAtlas`. Not yet seen: how the two atlases look on the map (first M5 in-game check).

### P42: map size events, a hook-free replacement for the `Maximize`/`Minimize` hooks (P14 run 2)

Run out of combat, Lodestar loaded:

```
/dump EventRegistry ~= nil, EventRegistry and EventRegistry.RegisterCallback ~= nil
```

```
/run EventRegistry:RegisterCallback("WorldMapMaximized", function() print("WorldMapMaximized") end, "LodestarP42") EventRegistry:RegisterCallback("WorldMapMinimized", function() print("WorldMapMinimized") end, "LodestarP42")
```

Result (2026-10-20, beta; screenshot 231753), then maximize and minimize the map several times:

```
[1]=true, [2]=true
WorldMapMaximized
WorldMapMinimized
WorldMapMaximized
WorldMapMinimized
WorldMapMaximized
```

- `EventRegistry:RegisterCallback(event, func, owner)` exists.
- `WorldMapMaximized` and `WorldMapMinimized` fire once per size change, in order.

### P43: the addon loads on the live client (M5 step 5.0)

`/console scriptErrors 1`, then `/dump (select(4, GetBuildInfo()))` and `/ls`. Result (2026-11-05, live; screenshot 165938):

```
Lodestar: loaded (interface 16001), db v1
Dump: value=(select(4, GetBuildInfo()))
[1]=16001
```

- The live client's interface number is `16001`, the same as the beta, so `Lodestar.toc` needs no change.
- `/ls` lists all its commands.
- Found here: the help line shows `/ls probe [hoverere]`, because `Debug.lua`'s `PROBE_USAGE` holds `hover|here` and the chat frame reads `|h` as an escape code.

### P44: what `C_MapExplorationInfo` returns (M5 step 5.0)

Commands in `notes/spec-5.0-live-probes.md`. Result (2026-11-05, live; level 1 Undead in Tirisfal Glades, screenshots 174051, 174112, 174242):

```
Step 1: [1]=true, [2]=true, [3]=true
Step 2: [1]=1, [2]=0
Step 3: [1]={
  hitRect={ top=366, right=411, left=279, bottom=488 },
  fileDataIDs={ [1]=7958240 },
  offsetX=227, textureHeight=256, textureWidth=256, offsetY=328,
  isDrawOnTopLayer=false, isShownByMouseOver=false
}
Step 4, where the character stood: [1]={ [1]=154 }
Step 4, middle of Tanaris: empty result
Step 5, before and after "Discovered Cold Hearth Manor": [1]=1, [2]=0, then [1]=2, [2]=0
```

- `C_MapExplorationInfo.GetExploredMapTextures`, `C_MapExplorationInfo.GetExploredAreaIDsAtPosition` and `CreateVector2D` exist.
- Step 2: the character's zone has one explored piece, unvisited Tanaris none. The game does not reveal maps without exploring them, so "entered a zone = any explored piece" holds and "Discovery" uses the game's fog of war, not a record of Lodestar's own.
- Step 4: `GetExploredAreaIDsAtPosition(mapID, vector)` returns a table of area IDs for an explored point and nothing for an unexplored one.
- Step 5 (screenshot 175402): the count grows as soon as the game announces the discovery, so the API follows exploration live within a session.
- Step 3's field names are recorded for tier 2 and v2; step 4 makes them unnecessary for markers.
- Not seen yet: a marker test at a real entrance. Most vanilla entrances are approximate, so a point near an area's edge could read as unexplored.

### P45: Blizzard's zone highlight art (M5 step 5.0)

Commands in `notes/spec-5.0-live-probes.md`. Result (2026-11-05, live; Elwynn Forest on Eastern Kingdoms, never visited by the character; screenshots 175937, 180636, 180656):

```
/dump C_Map.GetMapHighlightInfoAtPosition ~= nil
[1]=true
137138 nil 1 0.66686654090881 0.098603487014771 0.098633050918579 0.41092681884766 0.65651535987854
MOD
```

- `C_Map.GetMapHighlightInfoAtPosition(mapID, x, y)` answers for a zone that is neither hovered nor visited. Its eight values: file ID, atlas ID (`nil` here), two texture coordinates, then size and top-left position as fractions of the map.
- The art has no alpha: a soft, blurry zone shape on an opaque black square. With the default blend it draws a dark rectangle holding a dim red shape; with `MOD` the rectangle goes almost fully black. Neither can tint a zone, so the spec's multiply idea fails for this art.

Additive test on the map (screenshots 181446, 181516, 181416, 181422). A frame on `WorldMapFrame.ScrollContainer.Child` at level 2950, placed from the fractions above, holding the art with `SetBlendMode("ADD")` and red `SetVertexColor`:

```
[1]=true, [2]=true, [3]=98.800720214844, [4]=65.886871337891, [5]=2950, [6]=true, [7]="ADD"
```

- With `ADD` the black square disappears, but the zone only looks slightly more shaded, barely visible.
- The same frame with `SetColorTexture(1,0,0,0.5)` and `BLEND` shows a clear red rectangle over Elwynn Forest: the position and size fractions, the frame level and alpha tinting on the map all work.
- Conclusion: tier 1 is out. `ADD` can only brighten, and the parchment is already bright, so it cannot turn a zone red; `BLEND` and `MOD` show the black square. ThreatOverlay needs shapes with an alpha channel (tier 2), and the green comparison was skipped as unnecessary.
- The function still gives each zone's bounding box as map fractions.

### P46: a texture from the addon folder (M5 step 5.0)

Command in `notes/spec-5.0-live-probes.md`. Result (2026-11-05, live; screenshot 182002): chat printed `true`, and a yellow disc with soft edges appeared.

- `SetTexture("Interface\AddOns\Lodestar\Media\probe-white")` loads a `.tga` from the addon folder and returns `true`.
- The alpha channel loads (soft edges, no square), and `SetVertexColor` colors a white mask. Tier 2 masks can ship.

### P47: grid sampling speed (M5 step 5.0)

Commands in `notes/spec-5.0-live-probes.md`, plus a count of what the same loop returns. Result (2026-11-05, live; 100 x 100 grid on Eastern Kingdoms, 1415; screenshots 182210, 182348):

```
/dump debugprofilestop ~= nil
[1]=true
8.4445999860764
2317 27 54
```

- `debugprofilestop` exists. 10,000 lookups took 8.4 ms, one run.
- The count line reads: 2317 points returned a map, 27 different maps, 54 points in Elwynn Forest (1429). The other points returned nothing, so sea points are `nil` and the speed is partly theirs.
- A 128 x 128 grid (16,384 points) should take about 14 ms by simple scaling, so it can run in one go; no spreading over frames and no freeze warning needed.

### P48: Blizzard's art as a mask (M5 step 5.0, added 2026-11-06)

Commands in `notes/spec-5.0-live-probes.md`. Result (2026-11-06, live; solid red `SetColorTexture(1,0,0,0.8)` over Elwynn Forest, on a level 1 character on Zephras Isle; screenshots 185936, 190009, 190023):

- Step 1 printed `true true` (screenshot 190146), and the art values match P45 on this other character.
- Control: `CreateMaskTexture`, `AddMaskTexture` and the mask's `SetTexture` work. With `Media/probe-white` as the mask, the red shows as a soft-edged oval over Elwynn Forest.
- Test: with `SetTexture(LSH[1])` and `SetTexCoord` on the same mask, the red fills the whole rectangle.
- Masks read alpha, and the art's alpha is solid everywhere. Tier 1 is closed: fetched art cannot give a tinted zone shape by blending or masking.
- Seen in the control: the frame at level 2950 draws over the `14` label, and red text under a red tint is hard to read. ThreatOverlay must stay under ZoneLabels, as the doc says.

### P49: re-checks of beta results (M5 step 5.0, added 2026-11-06)

Commands in `notes/spec-5.0-live-probes.md`. Result (2026-11-06, live; level 1-2 character on Zephras Isle; screenshots 190938, 190845; the rest read from `LodestarDB.p49` in the SavedVariables file):

```
P1 pass: interface 16001
P2 pass: player map 2521 Zephras Isle, Zone
P3 pass: data providers and pins available
P4 pass: WorldMapFrame loaded
P5 pass: Eastern Kingdoms 26 zones, Kalimdor 23 zones, Elwynn rect ok
P6 info: Elwynn Forest client levels: none
P8 pass: level 12 is orange (QuestDifficulty_VeryDifficult)
probes: 7, failed: 0
P7 info: cursor 46.9, 69.8 on 1415: 1429 Elwynn Forest, 1-14 (table)
levels = 0, 0, 0, 0     (GetMapLevels 1429)
entrances = {}          (GetDungeonEntrancesForMap 1436)
zephras = 10            (GetExploredMapTextures 2521, count)
lfg = 76 rows
```

- `/ls probe` passes unchanged. `GetMapLevels` and `GetDungeonEntrancesForMap` are still empty on live: `Data/Zones.lua` and `Data/Instances.lua` stay the source.
- Group finder: all 71 beta rows are unchanged, so `Data/Zones.lua` needs no change. Five rows are new:

```
The Drowned City 35 42 5
Krol'dok Stronghold 40 47 5
Alcaz Prison 48 55 5
Blackmaw Hold 55 60 5
The Shaper's Terrace 58 60 5
```

- Four of them replace the guide values in `Data/Instances.lua`, two with the client's name. Blackmaw Hold is a new row (43 instances now); its zone, Azshara, comes from guides, not from the client.
- Zephras Isle has exploration data (10 pieces), so "Discovery" can work there. Not known: whether a character that never visited it reads 0.
- The world map still shows no player arrow and no Zephras Isle area for a character on the island (screenshot 190845).
- Not run: the Dalaran portal, which needs a character that can reach it.

### P50: grid masks on the map (M5 step 5.1)

Commands in `notes/spec-5.1-grid-mask-slice.md`. Result (2026-11-06, live; screenshots 194754, 194801, 194822). Elwynn Forest with Stormwind City (red), Wetlands (green) and Silverpine Forest (yellow), 256 x 256 grid, 0.45 opacity:

- Drawing works: `.tga` masks from `scripts/make_masks.py` load after a client restart, sit in the right place, and scale with the map on the small and maximized sizes.
- Layering works: frame level 1000 on `WorldMapFrame.ScrollContainer.Child` is above the map art and under the labels, which stay on top. Red range text on the red zone is the weakest case.
- Color reads clearly at 0.45. The lighter 0.5 `SetAlpha` step shows no clear difference between the screenshots, so tint strength is still open.
- **Fit fails.** `GetMapInfoAtPosition` hover areas are not the painted zones: they cover sea and overlap neighbors. Silverpine Forest fills a wide block of sea to its west, Wetlands a block to its northwest and part of Dun Morogh, and Elwynn Forest a block to its west. A filled tint makes this obvious, and no grid size fixes it.

### P51: traced masks on the map (M5 step 5.2)

Commands in `notes/spec-5.2-traced-mask-slice.md`. Capture 2026-11-07 (screenshots 114916, 114931, 114948); draw on a client restarted after the masks were built (screenshots 115420, 115428, 115441, 115906, 115920).

- Capture works: `C_Map.GetMapHighlightInfoAtPosition` art drawn on a magenta frame, one PNG per zone, then `scripts/trace_masks.py`. The art is dim (brightest pixel 28-51 of 255) but has a clean edge.
- **Fit passes.** Elwynn Forest (red) and Wetlands (green) follow the painted borders with no sea and no spill into neighbors. Silverpine Forest (blue) sits on its zone too, maybe slightly narrow at the south; its first draw was about 9 pixels west because Claude's chat message gave the grid mask's x (0.34766) instead of the traced one (0.35654).
- Color: at 0.45, red, green and blue read clearly; **yellow barely shows** on the yellow parchment. At 0.25, green still reads but red is faint. A shape drawn twice (about 0.7) is strong and still leaves the map legible.
- Labels stay on top and readable; red range text on the red zone is the weakest case.
- Masks derive from Blizzard's art and live only in the git-ignored `Media/traced/`.
- The art itself limits precision (user, screenshots 120831, 120841, 120845, 120856): Blizzard's own hover highlight bleeds past the painted borders, Wetlands into Loch Modan and toward Arathi Highlands, Silverpine Forest past its edge. A threshold only trades missing thin parts against spill, so traced masks reach at best Blizzard's hover precision, not the painted borders.

### P52: combat API (M5 step 5.3)

Commands in `notes/spec-5.3-placement-tool.md`. Result (2026-11-07, live; screenshot 164105):

```
/dump InCombatLockdown ~= nil, InCombatLockdown()
[1]=true, [2]=false
PLAYER_REGEN_ENABLED false     <- end of a fight already running when the frame was registered
PLAYER_REGEN_DISABLED false    <- a new fight starts
PLAYER_REGEN_ENABLED false     <- it ends
```

- `InCombatLockdown`, `PLAYER_REGEN_DISABLED` and `PLAYER_REGEN_ENABLED` exist.
- `PLAYER_REGEN_DISABLED` fires **before** the lockdown starts: `InCombatLockdown()` is still `false` in its handler. So a handler on it can still hide frames and change mouse settings safely.
- During a fight (screenshot 164608: `PLAYER_REGEN_DISABLED false`, then `/dump InCombatLockdown ~= nil, InCombatLockdown()` gives `[1]=true, [2]=true`, then `PLAYER_REGEN_ENABLED false`): `InCombatLockdown()` is `true` once the fight is under way, so the tool can refuse to turn on in combat.

### P53: the placement tool (M5 step 5.3)

Checklist in `notes/spec-5.3-placement-tool.md`. Result (2026-11-07, live; screenshots 190717, 191939, 192006; points read from the SavedVariables file):

- Works: the hint with the map closed; "not in combat" in a fight; grid lines (0.12 too faint, 0.25 good); left click places and moves a point, right click removes it; the Stormwind City hint; Kalimdor (Thousand Needles placed); "placement off: map closed"; after `/reload` the points come back.
- The placeholder markers (threat-colored disc, dark tab with the minimum level, zone name) show the footprint at small-map size; names crowd where zones are close (Western and Eastern Plaguelands, Searing Gorge and Badlands).
- 40 zones placed in this session, both continents. Not placed: Deadwind Pass (1430), Swamp of Sorrows (1435), Shen'dralas (2652); Zephras Isle (2521) has no continent map, so it needs none.
- 2026-11-08 (user report): starting a fight with the tool on turns it off, and after `/ls place` turns it off, clicks reach the map again. All P53 checks pass.
- 2026-11-08: Deadwind Pass and Swamp of Sorrows placed (42 points), copied into `Data/Zones.lua` as `labelX, labelY` (3 decimals). Shen'dralas (2652) is a small area between Mulgore and Feralas (screenshot 162515); placed after a `/reload` (43 points in all).

### P54: the threat markers (M5 step 5.4)

Checklist in `notes/spec-5.4-threat-markers.md`. Result (2026-11-08, live, after a client restart; level 1 Paladin in Deathknell, Tirisfal Glades; screenshots 194816, 194838, 194902, 194907, 194950):

- 1 passes: on the small Eastern Kingdoms map, markers on Silverpine Forest (8), Alterac Mountains (28) and Western Plaguelands (48), the three `neighbors` of Tirisfal Glades (1420); none on Tirisfal itself. Each sits on its zone's hand-placed point.
- 2 passes: all three red, as `GetQuestDifficultyColor` gives at level 1 for 8, 28 and 48 (5 or more levels above the player). The skull, outline and tab edge share the color; the textures load.
- 3 passes: maximized, no markers, range labels on every zone.
- 4 passes: Kalimdor and the world map show no markers.
- 7 passes: `/ls toggle ThreatOverlay` prints off/on/off, markers gone when off.
- 8 passes (user report): a fight with the small map open on Eastern Kingdoms, no error or blocked-action message, markers stay visible. Switching to Kalimdor and back during the fight hides and redraws them as expected (pins acquired and released in combat without error).
- Look tuned on 2026-11-08 (screenshots 200747-201628): 10 pt number (P55), plates 18 x 18 and 20 x 14 inside a 2-pixel outline (a 1-pixel outline was tried and dropped), and the skull redrawn from the mockup's shape. A changed texture file with the same name loads on `/reload`; only new files need a client restart (P46).
- 6 passes, in Stormwind instead of Undercity (2026-12-02, live, Alliance character inside Stormwind City; screenshot 212335): the small Eastern Kingdoms map shows skulls on Burning Steppes, Redridge Mountains, Duskwood, Deadwind Pass and Westfall, the five `neighbors` of Elwynn Forest (1429), and none on Elwynn. So the city rule works and Stormwind City's row (1453, `zone = 1429`) is right. Undercity's ID (1458) is still unconfirmed and needs a Horde character.
- 5 passes (2026-12-02, live, user report): walking from Elwynn Forest into Redridge Mountains with the small map open, the skulls switched to Redridge's neighbors at the border. In Riverglades (2548; screenshot 230335) the small map shows four skulls, Badlands, Burning Steppes (red), Redridge Mountains and Swamp of Sorrows, and none on Riverglades: its `neighbors` list holds in game. For the placement pass: the Redridge skull there touches a quest `?` icon. In Silverpine Forest (2026-12-02, screenshot 234757): skulls on Tirisfal Glades (grey), Alterac Mountains and Hillsbrad Foothills (yellow), none on Silverpine, as its `neighbors` list says. For the placement pass: the Tirisfal skull overlaps Blizzard's Undercity city icon. Riverglades' faction: see P64.
- Pending: 9 (level-up recolor; at level 4 the Silverpine 8 should turn orange).

### P55: small font objects (M5 step 5.4, the marker's level number)

```
/run for _,n in ipairs({"GameFontHighlightOutline","GameFontHighlightSmallOutline","GameFontHighlightSmall","NumberFontNormalSmall","SystemFont_Shadow_Small"}) do local p,s,fl=_G[n]:GetFont() print(n,s,fl) end
```

Result (2026-11-08, live; screenshot 200438; an earlier run, 200259, printed only the file because `f and f:GetFont()` keeps one value):

```
GameFontHighlightOutline 12 OUTLINE
GameFontHighlightSmallOutline 10
GameFontHighlightSmall 10
NumberFontNormalSmall 12 OUTLINE
SystemFont_Shadow_Small 10
```

- All five exist. All use `Fonts\FRIZQT__.TTF` except `NumberFontNormalSmall` (`Fonts\ARIALN.TTF`).
- `GameFontHighlightSmallOutline` is 10 pt and, despite its name, has **no** `OUTLINE` flag on Forever. On the marker's dark tab the number still reads (screenshot 200438: 8, 28, 48), so it is used there.
- The same screenshot shows the 1-pixel outline (plates 18 x 18 and 18 x 11 inside 20 x 20 and 20 x 13).

### P56: large fonts (new pins, the 16 pt range)

The new pins show the range at 16 pt (`notes/label-style-exploration-2026-11-08.md`, "Current choice"). Lines 1-3 list the size and flags of candidate font objects; lines 4-5 set 16 pt on a FontString directly and draw two sample texts above the screen center, outlined and plain. `/reload` clears them.

```
/run for _,n in ipairs({"GameFontHighlightLarge","GameFontNormalLarge","GameFontHighlightHuge","GameFontNormalHuge"}) do local f=_G[n] if f then local _,s,fl=f:GetFont() print(n,s,fl) else print(n,"nil") end end
```

```
/run for _,n in ipairs({"SystemFont_Large","SystemFont_Shadow_Large","SystemFont_Huge1","NumberFontNormalLarge"}) do local f=_G[n] if f then local _,s,fl=f:GetFont() print(n,s,fl) else print(n,"nil") end end
```

```
/run for _,n in ipairs({"Game16Font","Game18Font","Fancy16Font","SystemFont_Shadow_Huge1"}) do local f=_G[n] if f then local _,s,fl=f:GetFont() print(n,s,fl) else print(n,"nil") end end
```

```
/run local t=UIParent:CreateFontString(nil,"OVERLAY") print(t:SetFont("Fonts\\FRIZQT__.TTF",16,"OUTLINE"),t:GetFont()) t:SetPoint("CENTER",0,80) t:SetText("18-34 outline")
```

```
/run local t=UIParent:CreateFontString(nil,"OVERLAY") print(t:SetFont("Fonts\\FRIZQT__.TTF",16,""),t:GetFont()) t:SetPoint("CENTER",0,50) t:SetText("18-34 plain")
```

Result (2026-11-09, live, screenshots 175403 and 175444):

| Font object | Size | Flags |
| --- | --- | --- |
| `GameFontHighlightLarge`, `GameFontNormalLarge` | 16 | none |
| `GameFontHighlightHuge`, `GameFontNormalHuge` | 20 | none |
| `SystemFont_Large`, `SystemFont_Shadow_Large` | 16 | none |
| `SystemFont_Huge1`, `SystemFont_Shadow_Huge1` | 20 | none |
| `NumberFontNormalLarge` | 16 | `OUTLINE` |
| `Game16Font`, `Fancy16Font` | 16 | none |
| `Game18Font` | 18 | none |

- All twelve exist. "none" means `print` showed no third value (empty flags).
- `FontString:SetFont("Fonts\\FRIZQT__.TTF", 16, "OUTLINE")` and the same with `""` both draw correctly (screenshot 175444: "18-34 outline" and "18-34 plain"). The return values of `SetFont` were not in the screenshot; the drawn text is the evidence.
- So a 16 pt range has two routes: `GameFontHighlightLarge` (16 pt, plain, white, like the 10 pt pin font) or `SetFont` with an explicit size. The dark tab needs no outline, as on the small pin (P55).
- Earlier lines 4-5 in this file had single backslashes; fixed to the doubled form the user ran.

### P57: stretching the tab texture (new pins, a range is wider than one level)

Line 1 checks for the nine-slice texture methods. Lines 2-3 draw `threat-tab` 96 x 30 below the screen center in orange, sliced (corners keep their 9-pixel radius) and plain (corners stretch), to compare. If slicing is missing, the fallback is three textures with `SetTexCoord` (used in P48). `/reload` clears them.

```
/run local t=UIParent:CreateTexture() print(t.SetTextureSliceMargins~=nil,t.SetTextureSliceMode~=nil,t.SetTexCoord~=nil)
```

```
/run local t=UIParent:CreateTexture(nil,"OVERLAY") t:SetTexture("Interface\\AddOns\\Lodestar\\Media\\threat-tab") t:SetTextureSliceMargins(9,9,9,9) t:SetSize(96,30) t:SetPoint("CENTER",0,-40) t:SetVertexColor(1,0.5,0.25)
```

```
/run local t=UIParent:CreateTexture(nil,"OVERLAY") t:SetTexture("Interface\\AddOns\\Lodestar\\Media\\threat-tab") t:SetSize(96,30) t:SetPoint("CENTER",0,-80) t:SetVertexColor(1,0.5,0.25)
```

Result (2026-11-09, live, screenshot 175541):

- Line 1 printed `true true true` (rerun, screenshot 175812): `SetTextureSliceMargins`, `SetTextureSliceMode` and `SetTexCoord` all exist on textures. Line 2 drew the sliced tab without an error. `SetTextureSliceMode` is not needed: the default stretches the middle.
- Sliced (upper, 96 x 30): the corners keep a tight round radius of about 9 pixels and the long edges stay straight and crisp.
- Plain (lower): the corners stretch into wide, soft ovals, as expected.
- So one sliced `threat-tab` texture per layer (edge and plate) covers any range width; no `SetTexCoord` three-piece fallback is needed. The margins are in texture pixels (9 of the 64 x 32 art).

### P58: the threat pins on both maps (M5 step 5.5)

Checklist in `notes/spec-5.5-pin-rework.md`. Result (2026-11-15, live, after a client restart; other addons off; level 1 Paladin in Tirisfal Glades, screenshots 193627, 193640, 193706; then a level 19 character in Dun Morogh, screenshots 194038, 194053):

- 1 passes: on the small map, pins on Silverpine (`8-24`), Alterac (`28-44`) and Western Plaguelands (`48-60`); the tab fits each range with round corners, the shadow shows under disc and tab.
- 2 passes: all three red at level 1.
- 3 passes: maximized, a large pin on every zone with a range on both continents, at its hand-placed point; no names or old text labels; none on Shen'dralas. All three `1-14` zones on Eastern Kingdoms (Tirisfal, Dun Morogh, Elwynn) are yellow at level 1: inside their range.
- 4, overlaps on the maximized map (the large pin is about 61 pixels high and the tab wide): Eastern Kingdoms, Hillsbrad's skull on Alterac's tab; Swamp of Sorrows' skull on Redridge's tab; Blasted Lands' skull on Swamp of Sorrows' tab; Duskwood's and Deadwind Pass's tabs side by side, touching. Near-touching: Dun Morogh's tab and Searing Gorge's skull, Searing Gorge's tab and Burning Steppes' skull. Kalimdor: Darkshore's tab touches the corner of Felwood's tab; everything else has room. Fix decided 2026-11-15: a more compact large pin first (`Pins.xml` numbers), then `/ls place` for what still collides.
- 5-8 pass (user report): the sets swap on maximize and minimize with no leftovers; each `/ls toggle` removes only its own pins; zoom grows them a little and they stay sharp; no error or blocked action in combat with either map size.
- Fit colors at level 19 (not a checklist item, confirms `Logic.FitLevel` with `GetQuestDifficultyColor`): small map in Dun Morogh, Wetlands `18-34` and Loch Modan `8-24` yellow (inside), Searing Gorge `43-60` red. Kalimdor: the `1-14` zones green (fit 14, 5 below), Darkshore, Ashenvale, Stonetalon and the Barrens yellow (inside), Thousand Needles `23-40` orange (fit 23, 4 above), the rest red.
- Compact large pin (2026-11-15, tab 28 high, room 7; screenshots 194923, 194932): text centered, corners round. Duskwood/Deadwind Pass and Dun Morogh/Searing Gorge now clear. Still touching, so their points move next (`/ls place`): Alterac/Hillsbrad, Redridge/Swamp of Sorrows, Swamp of Sorrows/Blasted Lands, Darkshore/Felwood (tab corners), Searing Gorge/Burning Steppes (just).
- Points moved with `/ls place` (2026-11-15, screenshots 195500, 195837): Alterac, Hillsbrad, Burning Steppes, Duskwood, Swamp of Sorrows, Blasted Lands, Teldrassil, Darkshore, Thousand Needles, Felwood; copied into `Data/Zones.lua` from the SavedVariables file. No pins touch on either continent; check 4 passes.
- Pending: 9 (level-up recolor with the map open), shared with P54 check 9 (`notes/todo-p54-pending-checks.md`).
- The XML anchors the disc parts and the text to the pin's center and writes the `OVERLAY` layer first, so `TabEdge` can anchor to `Range` (spec updated); the tab sizes to the text as intended.

### P59: instance marker APIs (M5 step 5.6)

Commands in `notes/spec-5.6-instances.md`. Result (2026-11-15, live, other addons off; screenshots 201611, 201615, 201959, 202249):

- 1: `true true true true true true`: `GameTooltip` has `SetOwner`, `AddLine`, `AddDoubleLine` and `Hide`; frames have `SetMouseMotionEnabled` and `SetMouseClickEnabled`.
- 2: both atlases draw at 20 x 20. `Dungeon` is a blue swirl with an orange rim, `Raid` a green swirl; told apart by color. Not yet seen on the parchment.
- 3: run twice mid-fight: `combat true` both times, no blocked-action message; hovering the frame printed `enter` each time. A frame with mouse motion on and clicks off can be made and hovered in combat.
- 4: Stormwind City (1453) is map type 3 (Zone), and its rectangle on Eastern Kingdoms (1415) is x 0.406-0.455, y 0.659-0.708: the Stockade, stored on the city map, projects onto the continent.
- 5: `GetExploredAreaIDsAtPosition(1453, (0.534, 0.709))` gave an empty result with a character that had been in Stormwind: the city map has no fog of war, so the fog rule cannot reveal the Stockade.
- 6: `GetExploredAreaIDsAtPosition(1426, (0.243, 0.398))` gave `{ 133 }` with the level 19 character: Gnomeregan's approximate entrance reads as explored.

### P60: the instance markers (M5 step 5.6)

Checklist in `notes/spec-5.6-instances.md`. Result (2026-11-22, live, other addons off; a Stormwind character; screenshots 014355, 014819, 015031, 015307, 015331, 015538, 015548, 015602, 015611, 020138, 020152):

- 1 failed at first: opening the map in Stormwind raised `Blizzard_MapCanvas.lua:309: assertion failed!` from `AcquirePin`. For a pin with mouse motion on, `AcquirePin` asserts the pin has no `OnEnter`/`OnLeave` script and sets its own, which call the mixin's `OnMouseEnter`/`OnMouseLeave`. The template had both scripts; removed, it keeps `OnLoad` only. After `/reload`: passes, markers only on explored entrances.
- 2 passes: `/ls reveal` prints `reveal on`/`reveal off`; every entrance with a position shows on both continents; Blackrock Mountain and Scarlet Monastery are one marker each; turning reveal off hides the unexplored ones on the open map.
- 3 passes after a change: lines in data order, names white, ranges colored per end, kind after each; Zul'Gurub `60 Raid`; the tooltip hides on leave. `GameTooltip` draws its first line in a larger title font, so the first instance stood out; the tooltip now starts with the entrance map's name (`C_Map.GetMapInfo(group.map).name`) as its title (decided with the user).
- 4 passes: left click on a continent marker opens the zone under it, right click on a zone map goes back up.
- 5 passes: Blackrock Mountain on the Burning Steppes map at the mountain's foot; the Stockade on the Stormwind City map (at its measured meeting stone) and on Eastern Kingdoms; with reveal off the Stockade shows for a character who has been in Elwynn Forest. Not tested: a character who never entered a city's zone (expected: no marker).
- 6, look: the `Dungeon` icon is a small teal ring on the parchment, readable on the small map, too small on the maximized one next to the 30 px threat discs, so markers are 28 x 28 there (20 on the small map; the module passes the size to the pin and redraws on `WorldMapMaximized`/`WorldMapMinimized`). Markers draw under the threat pins; covered or half covered on the maximized map: Shadowfang Keep, the Deadmines, Excavation Site: Wetlands (all under a tab), Uldaman, the Sunken Temple, the two Ahn'Qiraj raids, Onyxia's Lair. Ruins and Temple of Ahn'Qiraj also overlap each other. Draw order left open: the threat pins lose their tab (decided 2026-11-22, design doc ThreatOverlay), which clears most of these. Trial the same day (screenshots 100739, 100748, 100756): 32 x 32 kept, 34 too much; Naxxramas and Stratholme sit close in Eastern Plaguelands but separate when the map is zoomed in.
- 7 passes: `/ls toggle Instances` removes only the markers and brings them back on the open map.
- 8 passes: in combat, small and maximized map, hovering markers and resizing: no error, no blocked action.
- 9 pending: vanilla entrance positions are checked in play, as characters reach them (`notes/todo-p60-pending-checks.md`).

### P61: zone Tooltip APIs (M5 step 5.7)

Commands in `notes/spec-5.7-skull-pins-tooltip.md`.

- 1 passes (2026-11-29, live; Chattynator on, which does not affect the result; small map, the command in a macro on a key; screenshot 103739): `WorldMapFrame.ScrollContainer:IsMouseOver()` printed `true` over a zone, `false` over the quest log panel, `false` over the title bar, `false` over the continent selection, `true` over the map where no zone is, `true` over the Arathi Highlands threat pin's skull. The canvas test hides the Tooltip over the panels around the map, the continent selection included; over sea and edges `GetMapInfoAtPosition` decides; the mouse-free skull counts as canvas.
- 2 passes (2026-11-29, live; screenshot 104230): a `GameTooltip` made from `GameTooltipTemplate` with `SetOwner(UIParent, "ANCHOR_CURSOR")` follows the cursor with no help and draws above the world map, small and maximized. On a zone map it overlaps a quest pin's own tooltip; this led to the "any map tooltip wins" rule (check 5).
- 3 passes (2026-11-29, live; `/ls probe hover` on a key, small map, cursor placed by Blizzard's area title; screenshots 112243, 112717, 112736, 112912, 113259, 113908, 114031, 114103). Every capital has a hover area of its own on its continent; each is small, with the zone all around it:

| City | Continent | Returned as the city at | Zone next to it |
| --- | --- | --- | --- |
| Stormwind City 1453 | 1415 | 44.4, 70.3 | Elwynn Forest at 48.0, 71.8 |
| Ironforge 1455 | 1415 | 47.8-48.0, 53.2-53.4 | Dun Morogh at 47.6, 53.2 and 47.9, 53.5 |
| Undercity 1458 | 1415 | 45.0, 24.2 and 45.5, 24.3 | Tirisfal Glades at 44.7, 23.8 and 46.3, 23.8 |
| Darnassus 1457 | 1414 | 39.5-40.6, 10.6-12.3 | Teldrassil from x 41.0 |
| Thunder Bluff 1456 | 1414 | 46.1-46.3, 57.2 | Mulgore at 46.1, 56.5 and 47.3, 58.1 |
| Orgrimmar 1454 | 1414 | 57.7-58.3, 45.4-46.5 | Durotar from about y 47.3 |

  Ironforge's area is a few pixels, Darnassus and Orgrimmar about 1 % of the map each way. Blizzard's area title and `GetMapInfoAtPosition` do not always change at the same spot near a city's edge (title on the city, lookup on the zone, a pixel or two apart): the title likely uses another test. Over our Deadmines marker the lookup still returns 1436 Westfall. Over the Wetlands threat pin's skull (cursor 53.4, 47.2; the pin sits at `labelX, labelY` 53.3, 46.8) the lookup returns 1437 Wetlands: the mouse-free skull lets the zone under it through. Led to the zone Tooltip listing its city's entrances too (spec 5.7, "Cities").
- 4 passes (2026-11-29, live, PvP on; screenshots 114728, 114940, 115026, 115403, 115640, 115958, 120126).
  - The first portrait probe read `PlayerFrameContentContextual.PVPIcon`: an object, `GetAtlas` and `GetTexture` both `nil`. `/fstack` over the portrait's lion shows Forever's own layout: `PlayerFrame.PlayerFrameContent.PlayerFrameContentMain.PvpBackgroundIcon`, next to `LevelBackgroundCircle`. It is a `Texture` with atlas `UI-HUD-UnitFrame-SmallCircle-Alliance` (file 8036209).
  - `C_Texture.GetAtlasInfo` knows `UI-HUD-UnitFrame-SmallCircle-Alliance` and `-Horde` (`true true`); inline in a tooltip line with `\124A:<atlas>:16:16\124a` both draw at the same size, cleanly cropped: the lion banner and the red Horde symbol, readable at 16 px.
  - Also tried: the Mainline atlases `UI-HUD-UnitFrame-Player-PVP-AllianceIcon` / `-HordeIcon` exist and draw inline (gold-rimmed crest, dark red disc, not what the portrait shows). The Classic files `Interface\TargetingFrame\UI-PVP-Alliance` / `-Horde` hold the same crest and disc in about the top-left 60 % of the file, so inline at 16 px with `\124T...\124t` the emblem shrinks to a dot.
- 5 passes (2026-11-29, live, continent map, the command in a macro on a key; screenshot 120420): over one of our instance markers `tip true nil inMap true 3` (the owner is an unnamed pin three parents below `WorldMapFrame`), over an empty spot `tip false nil inMap false 0` (the owner is cleared when the tooltip hides). No Blizzard pin with a tooltip was found on the continent maps. `GameTooltip:IsShown`, `GameTooltip:GetOwner` and `GetParent` work: the zone Tooltip can tell a map pin's tooltip from anything else.
- 6 passes (2026-12-02, live, out of the map; added while writing Task 3.2; screenshots 001151, 001218, 001253). A tooltip from `GameTooltipTemplate` with `Elwynn`, an empty double line (`AddDoubleLine(" ", " ")`) and `The Stockade` / `24-32 Dungeon` shows the empty line as a gap. A texture made with `CreateTexture(nil, "ARTWORK")`, `SetColorTexture(1, 1, 1, 0.3)`, `SetHeight(1)`, anchored `LEFT` to `LodestarProbeTipTextLeft2` and `RIGHT` to `LodestarProbeTipTextRight2`, draws a thin grey line across the tooltip, centered in the gap, from the left text padding to the right one: the empty line's right text sits at the right padding. After `ClearLines` and one `AddLine`, the tooltip shows only that line, and the separator stays shown where it was, now outside the smaller tooltip: `ClearLines` does not know about it, so the module hides it on every rebuild. Text added with no color draws in the default gold.
- 7 passes (2026-12-02, live, out of the map, on `LodestarTooltip`; asked after the first look at the Tooltip; screenshots 002527, 002545, 002624, 002654, 002720). `C_Texture.GetAtlasInfo` for `UI-HUD-UnitFrame-SmallCircle-Horde` and `-Alliance` returns `width=24`, `height=27`, `file=8036209`, tex coords (Horde left 0.976, right 0.9995, top 0.0557, bottom 0.1084; Alliance top 0.00098, bottom 0.0537) and a `rawSize` vector of 48, 54: the atlases are not square, so `16:16` squashed them slightly. Inline `\124A:<atlas>:N:N\124a` at 16, 20 and 24 all draw cleanly; the user chose about 24. Two atlases in one right text (Alliance then Horde, 16 each) sit side by side and read well. `SetMinimumWidth(220)` on a two-line tooltip (`Deadwind Pass`, `Contested`) makes it 220 wide, text left-aligned; 220 felt too wide, so the module keeps the width in a constant to tune in game.
- 8 passes (2026-12-02, live, out of the map, on `LodestarTooltip`, four rounds; screenshots 003518, 003828, 004116, 004536, 004556, 004615). The Contested icon block is Alliance atlas, a divider, Horde atlas, in one right text. The divider is an inline texture from our `Media/probe-white`, 1 wide, light grey (`200:200:200` in the vertex color fields), drawn with the full `|T<path>:<height>:<width>:<offsetX>:<offsetY>:64:64:0:64:0:64:<r>:<g>:<b>|t` form.
  - At 24 by 27 the icons nearly touch the top border; 20 high (18 wide, the atlas ratio) clears it.
  - Spaces around the divider left the icons too far from it; with none, the icons' own transparent margins give a small gap. The Horde emblem has more empty margin on its left than the Alliance banner on its right, so the divider draws 1 px right of its box to sit centered.
  - Atlas markup takes offsets too, `|A:<atlas>:<height>:<width>:<offsetX>:<offsetY>|a`; they move the drawn icon without moving its box. The emblems' empty margins added to the tooltip's right padding; shifting every piece of the block right by the same amount keeps its gaps and closes that. 3 px was close; the user asked for 2 more, so the module uses 5 (icons 5, divider 1 + 5).
  - Inline icons scale with the font of their line: the same `20:18` atlas draws larger on the tooltip's first line (title font) than on the second. The real icons are on the name line, so the probes from round 4 draw there.

### P62: skull-only threat pins and the zone Tooltip (M5 step 5.7)

Checklist in `notes/spec-5.7-skull-pins-tooltip.md`.

- 1 passes (live, other addons off; screenshots 2026-12-01 234958 and 235005, 2026-12-02 184054): Kalimdor and Eastern Kingdoms maximized, Eastern Kingdoms small. Each pin is a colored skull on a dark disc with a thin edge, no tab and no number, in the fit colors (red, yellow, grey). On the small map only the neighbors of the player's zone have one; on the maximized maps every zone. Positions as before. Some points could sit better; the user leaves a placement pass for a separate task after this step, outside the plan.
- 2 passes (2026-12-02, live): the Tooltip shows over a zone and over its skull, follows the cursor, shows over the player's own zone, and changes when the cursor moves from one zone to the next. It hides over the quest log, the title bar, the continent drop-down and the open sea, and comes back over a zone; it closes with the map and does not come back on reopening until the cursor is over a zone.
- 3 passes (2026-12-02, live, small Eastern Kingdoms map; screenshots 184632, 184642): over the Westfall skull, `LodestarTooltip` shows `Westfall` with the Alliance icon, `Levels 8-24`, `Alliance` in blue, the separator and `The Deadmines 17-26 Dungeon`. Over the Deadmines marker only the marker's `GameTooltip` shows (`Westfall`, `The Deadmines 17-26 Dungeon`), never both. For check 10: the Deadmines marker sits half under the Westfall skull, and the separator looks centered in its gap.
- 4 passes (2026-12-02, live; P14/P15 repeat for M5, `taintLog 1` then `/reload`): in a fight, small map open with hovers over a zone, a skull and a marker and an ability cast with the map open; the same on the maximized map; then the map closed, the fight ended, the map opened and closed once more, `taintLog 0`, `/reload`. No error popup and no "Interface action failed" message; no `Logs/taint.log` was written (there was none before the run). The log was turned off before the last `/reload`, and no ability was cast after closing the map, so a short rerun followed (`taintLog 1`, `/reload`, a fight with the map opened, hovered and closed, an ability cast after closing while still in combat, `/reload`, `taintLog 0`): no error, no blocked action, and still no `taint.log`.
- 5 passes (2026-12-02, live, reveal on, maximized map; screenshots 191711, 191719): with the tabs gone, the entrances P60 check 6 found covered are readable on both continents (the user's look: everything correct). For check 10, markers still touching a skull's edge: the Ahn'Qiraj raid marker at the lower left of the Silithus skull, a dungeon marker at the edge of the Swamp of Sorrows skull, the Deadmines beside the Westfall skull, and possibly one at the left edge of the Desolace skull; markers draw under the skulls. Moonglade's Tooltip in the same screenshot shows the Contested icons with the divider.
- 6 passes (2026-12-02, live, reveal on; screenshots 192001, 192016, 192049, 192119, 192130). Over Stormwind City's own area: `Stormwind City` with the Alliance icon, no `Levels` line, `Alliance` in blue, the separator, `The Stockade 24-32 Dungeon`. Over Elwynn Forest: `Levels 1-14`, `Alliance`, the separator, the Stockade, no Deadmines. Over Dun Morogh: Gnomeregan and Hall of Thanes. Ironforge's own area, found on the maximized map zoomed in: `Ironforge`, `Alliance`, the separator, Hall of Thanes; hovering the Hall of Thanes marker there shows only its own tooltip (`Ironforge`, `Hall of Thanes 13-20 Dungeon`). The marker sits right next to Blizzard's Ironforge city icon, so telling the two apart needs the zoom; accepted (the door is in the city, at its measured meeting stone, P12). The tooltip background is translucent: pins under it show through dimly, as with any `GameTooltip`.
- 7 passes (2026-12-02, live): with reveal off, a zone this character never entered shows its name, levels and faction with no separator and no instances; `/ls reveal` with the cursor still on it adds the separator and the instances at once, and a second `/ls reveal` removes them.
- 10, background (2026-12-02, live, asked after check 6; screenshots 192752, 193205, 193329, 193612, 194008): the zone Tooltip's background let the map show through, and the user asked for it more solid. `LodestarTooltip.NineSlice` exists with `SetCenterColor`; its `Center` texture has the tint 0.09, 0.09, 0.18 at alpha 1 (`GetVertexColor`), `GetAlpha` 1, atlas `Tooltip-NineSlice-Center` (file 4185455): the transparency is in the image itself, so `SetCenterColor` with alpha 1 would change nothing. `Center:SetColorTexture(1, 1, 1, a)` replaces the image with a solid one and keeps the tint: navy at 1, map faintly through at 0.95 (chosen), 0.9 also fine. A rebuild (`SetOwner`, lines, `Show`) puts the template's image back, so the module sets it after every `Show` (`BG_ALPHA` in `Modules/Tooltip.lua`); confirmed in game: 0.95 holds over zone changes and after closing and reopening the map. The marker tooltip is Blizzard's `GameTooltip` and stays as the game draws it.
- 8 passes (2026-12-02, live): with the map open, `/ls toggle Tooltip` hides the zone Tooltip and hovering shows nothing while the pins and markers stay; a second `/ls toggle Tooltip` brings it back on the next hover.
- 9 in part: the skulls' recolor on a level-up was seen with a Horde Paladin before this step (pins still with their tab); the fit-color code in `OnAcquired` is unchanged. The zone Tooltip's rebuild at a level-up is pending in play (`notes/todo-p62-pending-checks.md`).
- 10, the rest (2026-12-02, live; screenshot 194556): the separator sits centered in its gap (checks 3 and 6); Alliance blue, Horde red (The Barrens) and Contested white read well on the dark background, and Contested shows both icons with the divider (check 5, Moonglade); the disc sizes, 22 small and 30 maximized, are fine without the tab; no disagreement seen between Blizzard's area title and the Tooltip near city edges, and no pin drawing its own tooltip frame next to ours. Markers still touching a skull's edge (check 5) and some skull points go to a placement pass, a separate task after this step. Follow-up named: that placement pass.

### P63: the release pipeline (release step)

Steps in `notes/spec-release-pipeline.md` ("P63: the step in game"); tasks in `notes/plan-release-pipeline.md`.

- 1 passes (2026-11-27, junction copy, other addons off): `C_AddOns` exists and `C_AddOns.GetAddOnMetadata("Lodestar", "Version")` returns `0.1.0` (the `.toc` value). The older global `GetAddOnMetadata` is `nil`. The login line reads the version through `C_AddOns.GetAddOnMetadata`.
- 2, local dry run (2026-11-28, packager `v2` at `01e8631`, Git Bash, `release.sh -d -z`): passes.
  - Prerequisites: `git`, `curl`, `unzip` present; `zip` and `jq` missing (`jq` is only for uploads and `release.json`), so the zip step was skipped and the built `Lodestar/` folder checked. `svn`/`hg` not needed (no externals).
  - Interface 16001 is known to the packager: `Build type: non-retail version-forever alpha non-debug`, `Game version: 1.60.1`, no errors or warnings. `release.json` is only written on upload; the code gives it `"flavor": "forever", "interface": 16001`.
  - `scripts/check-package.ps1` on the folder passes (26 files, 9 Media files referenced). The `.toc` reads `## Version: v0.1.0-test-22-g8cb368e`; in `Core.lua` the `@debug@` block is commented out (`--[==[@debug@ ... --@end-debug@]==]`).
  - Zip name: the default template appends the game type for non-retail builds, giving `Lodestar-<tag>-forever.zip` (seen with a stand-in `zip` that printed its arguments). The workflow now passes `-n "{package-name}-{project-version}:{project-version}"`, which gives `Lodestar-<tag>.zip` with the plain version as label.
- 2, released zip (2026-11-28, `v0.2.0-beta1`, run 46165432737, 12 s): passes. `scripts/check-package.ps1` on `Lodestar-v0.2.0-beta1.zip`: 26 files, 9 Media files referenced. The packaged `.toc` reads `## Version: v0.2.0-beta1`; the `@debug@` block in `Core.lua` is commented out. The release is a pre-release with the `CHANGELOG.md` entry as notes, and `release.json` reads `"flavor": "forever", "interface": 16001`.
- 3 passes (2026-11-28, release zip extracted in place of the junction, other addons off): the login line reads `Lodestar: v0.2.0-beta1 loaded`, with no interface or db details (`screenshots/Screenshot 2026-11-28 173533.png`).
- 4 passes (same screenshot): `/ls` lists `copy`, `log clear` and `toggle` only; `/ls probe` gives `Error: unknown command "probe", type /ls for help`.
- 5 passes (same screenshot, then `screenshots/Screenshot 2026-11-28 173608.png`): `/ls dev` prints `dev mode on until /reload; type /ls for all commands`, `/ls` then lists all 9 commands (`dev` included) and `/ls probe` runs (7 probes, 0 failed). A second `/ls dev` prints `dev mode off` and `/ls` is back to the 3 player commands. `/ls dev` then `/reload`: the login line is again `v0.2.0-beta1 loaded` and `/ls` lists the 3 player commands.
- 6 passes (junction restored): the login line reads `Lodestar: @project-version@ loaded (interface 16001), db v1` with no "no access level" warning (`screenshots/Screenshot 2026-11-28 173733.png`). `/ls` with no `/ls dev` lists all 9 commands (reported by the user, no screenshot).

### P64: zone PvP status API (Riverglades' faction)

Asked 2026-12-02 to read a zone's faction in game instead of guessing it, starting with Riverglades (2548, `faction = ""`). Result (2026-12-02, live, Alliance character, user report):

- `/dump GetZonePVPInfo()`: `attempt to call a nil value`. The global does not exist on Forever (Mainline UI).
- `/dump C_PvP ~= nil, C_PvP and C_PvP.GetZonePVPInfo ~= nil`: `true, true`.
- `/dump C_PvP.GetZonePVPInfo()` in Burning Steppes (first reported as Riverglades; the map showed Burning Steppes at 78.3, 77.5, screenshot 225720) and in Redridge Mountains, both contested in `Data/Zones.lua` (group finder P33): empty result both times. Riverglades itself not reached yet.
- So the function exists but returns nothing, even in a zone that should be contested; likely Retail behaviour outside War Mode. It cannot fill `faction`, so `faction` stays hand-set data. Not added to `.luacheckrc`.
- The zone banner on entering a zone shows only the name, with no faction line.
- The minimap's zone name is the same gold in Riverglades, Redridge Mountains (screenshots 230013, 230151) and Elwynn Forest (2026-12-02, user report, an Alliance zone for an Alliance character): the color does not tell the faction either. In Stormwind City the same name is green (2026-12-02, user report): cities seem to carry a status while open-world zones show the default gold, friendly or not. `/dump C_PvP.GetZonePVPInfo()` in Stormwind City (screenshot 231745): `[1]="friendly", [2]=false, [3]="Alliance"` (pvpType, isFFA, faction, as on Retail). So the API works but only cities have a status on Forever; it adds nothing to `Data/Zones.lua`, where cities already carry their faction. Ironforge (2026-12-02, user report): the minimap name is green, and the zone banner on entering is green with an `(Alliance Territory)` subtitle; open-world zones' banners show only the name. `/dump C_PvP.GetZonePVPInfo()` there gives the same `friendly`, `false`, `Alliance` as Stormwind. Just outside, in Dun Morogh: empty result, a gold minimap name and a white zone title in the middle of the screen; inside the cities that title is green for every subzone. Silverpine Forest, a Horde zone (hostile to this Alliance character): gold minimap name and white title, like the friendly and contested zones. The character is on a **PvE-ruleset** realm (Forever rulesets: PvE, PvP, RP PvE, RP PvP). Likely cause, not probed: as on Retail with War Mode off, open-world zones carry no PvP status on PvE realms, while cities do; a PvP-ruleset character may get `friendly`/`hostile`/`contested` everywhere. Either way `faction` in `Data/Zones.lua` means whose land a zone is (towns, guards, flight paths, quest givers), not PvP flagging, so it stays hand-set data. So the client's own UI shows the same split as the API. Riverglades set to Contested by the user's decision, since every neighbor is Contested. Confirmed the same day by Wowhead (zone 16591, "Territory: Contested", added in patch 1.60.1); Wowhead gives level 36-44 against the group finder's 33-54 (P33), which stays the range source.

### P65: map pin sizes and scale (art pass 1)

Commands in `notes/spec-art-threat-pin.md`, "P65: measurements". Run 2026-12-07, live, Lodestar alone, Alliance level 35 in Southshore (Hillsbrad Foothills), fullscreen 3840x2160, map never zoomed; screenshots in `screenshots/p65/` (`p65-01` to `p65-08-maxi-clean`).

- 1 passes (`p65-01`): `WorldMapFrame.pinPools`, `WorldMapFrame.EnumeratePinsByTemplate`, `GetPhysicalScreenSize`, `GetCVar`, `UIParent.GetEffectiveScale` all non-nil.
- 2 passes (`p65-02`): `GetPhysicalScreenSize()` 3840, 2160. `UIParent:GetEffectiveScale()` and `GetScale()` 0.64, `uiScale` `"1.000000"`, `useUiScale` `"0"`. With the setting off the client would give 768 / 2160 = 0.36; 0.64 looks like Mainline's lowest allowed scale. One UI unit at scale 0.64 is 0.64 * 2160 / 768 = 1.8 screen pixels.
- 3 passes (`p65-03a`, `p65-03b`): `C_Texture.GetAtlasInfo("Dungeon")` and `("Raid")`: `width` 32, `height` 32, `rawSize` 50 x 50, both in file 1121272 (a sheet about 1024 px wide), left 0.1982, right 0.2471; Dungeon top 0.3135, bottom 0.3623; Raid top 0.3643, bottom 0.4131 (just below Dungeon). The source art is drawn larger (50) than its nominal size (32).
- 4 passes (`p65-04`, `p65-04-quest`): pins on the small Eastern Kingdoms map: `FogOfWarPinTemplate`, `MapExplorationPinTemplate`, `GroupMembersPinTemplate`, `QuestBlobPinTemplate`, `MapHighlightPinTemplate`, `ScenarioBlobPinTemplate` 1 each (map layers and the player arrow); `LodestarThreatPinTemplate` 4, `LodestarInstancePinTemplate` 8, `AreaPOIPinTemplate` 3 (the city houses: Undercity, Ironforge, Stormwind), `QuestPinTemplate` 0. A quest ready to turn in shows a `?` on the continent map while it is the selected quest: with Letter to Stormpike selected, `QuestPinTemplate` 1, at Ironforge.
- 5 skipped: the step 6 names line identified the house and the `?` without `/fstack`.
- 6 passes (small map; `p65-06-threat`, `-instance`, `-areapoi`, `-quest`, `-names`). Every texture has effective scale 0.64, like `UIParent`: at minimum zoom the canvas does not scale pins. Sizes in UI units (on screen = x 1.8):
  - `LodestarThreatPinTemplate`: `ShadowDisc` 64, `DiscEdge` 22, `Disc` 18, `Skull` 14, as in `Pins.xml`.
  - `LodestarInstancePinTemplate`: `Icon` 24.
  - `AreaPOIPinTemplate` (first pin at 0.448, 0.239, Undercity): `Texture` and `HighlightTexture` 16, no atlas, file 136441 (an icon sheet); `SuperTrackGlow` 32 (`UI-QuestPoi-OuterGlow`), `SuperTrackMarker` 32 (`Waypoint-MapPin-Tracked`).
  - `QuestPinTemplate` (0.492, 0.516, Ironforge): `NormalTexture` 32 (`UI-QuestPoi-QuestNumber-SuperTracked`, file 5320937), `PushedTexture` 32 (`UI-QuestPoi-QuestNumber-Pressed-SuperTracked`), `HighlightTexture` 32 (`UI-QuestPoi-InnerGlow`), `Glow` 64 and `LinkGlow` 75 (`UI-QuestPoi-OuterGlow`).
  - The names line was extended on the spot to print `GetTexture` too (246-248 characters), since the house uses a file, not an atlas.
- Visible art, measured on `p65-06-names` at 4x (about +-2 px): our disc ~40 px (fills its 39.6 px box), the `?` ~34 px of a 57.6 px box, the house ~26 px of 28.8, the ring ~22 px of 43.2. Our disc is the largest visible icon on the small map. The `?` is the closest native look: a saturated yellow disc with a dark outline, slightly shaded and with a softer, less regular edge than ours.
- 7 passes (maximized map; `p65-07`): effective scale still 0.64. `LodestarThreatPinLargeTemplate`: `ShadowDisc` 64, `DiscEdge` 30 (54 px), `Disc` 24, `Skull` 20 (36 px). `AreaPOIPinTemplate` and `QuestPinTemplate` report the same sizes as on the small map: Blizzard's icons keep one size while the map art grows. Our pins grow by choice (disc 22 to 30, ring 24 to 32), so on the maximized map our disc is about 1.6 times the `?` and twice the house. `LodestarInstancePinTemplate` not run (its size is set in `Modules/Instances.lua`).
- 8 passes (`p65-08-small`, `p65-08-maxi`, and `-clean` versions taken after `/ls toggle ThreatOverlay` and `/ls toggle ZoneLabels`, both turned back on): full 3840x2160, not zoomed, Letter to Stormpike selected. The maximized shot shows all five fit colors. The clean shots differ from the others only where the skulls were, so the backgrounds line up for compositing.

### P66: the new threat pin in game (art pass 1)

Checklist in `notes/spec-art-threat-pin.md`, "P66: the new pin in game"; textures and `Pins.xml` from `a277ac7`, `Pins.lua` from `60ef815`. Run 2026-12-08, live, Alliance level 35 in Stranglethorn Vale, fullscreen 3840x2160, client restarted. **Questie and the user's other addons loaded** (art checks only; nothing here needs Lodestar alone, and no error appeared). Screenshots in `screenshots/p66/`: small map Eastern Kingdoms, maximized Eastern Kingdoms and Kalimdor, each also fully zoomed after a `/reload` (`-zoomed`). Measured on crops at true size, 2-3x.

- 1 passes: painted skulls load, no missing-texture squares, no Lua error in the chat.
- 2 passes: small map skull about 27 px wide (15 UI units at 1.8 px), between the ring and the `?`, on the same points as before.
- 3 passes: all five fit colors seen (grey, yellow, orange, red on Eastern Kingdoms; green in central Kalimdor and, after the zoomed shots, in Eastern Kingdoms), each reading as its color and matching the approved mockup. Orange is the lightest (peach), as on the mockup.
- 4 passes: maximized map skull about 31 px (17 UI units), same look.
- 5 passes: found at a glance on yellow, green and orange zones and over the continent lettering; red stops the eye on the small map even among Questie's icons; the ink outline keeps orange readable on orange zones.
- 6 passes: fully zoomed, the skulls grow to about 37 px (the 1.2 limit) and stay clean: a little softer, no stair steps, no fringe around the outline or the shadow.
- 7 passes: the user's verdict (goal 1): next to the rings, houses and quest icons the skulls belong to the same map.
- 8 passes: after `/reload` the same pins and colors, no error.
- 9 pending: level-up recolor, in play (as P54/P58/P62 check 9).
- Seen, for the placement pass: on the maximized Eastern Kingdoms map a red and a yellow skull sit on Questie icons (Questie's, not Lodestar's markers).

### P67: the skull raid marker as a style reference (art pass 1)

Asked by the user in round 8 of the threat pin art pass (`notes/spec-art-threat-pin.md`): get the pin closer to the game's skull raid marker. Run 2026-12-07, live, out of combat, map closed; screenshot `screenshots/p67/p67-skull-icon.png`. Lines (APIs from P46, P61, P65):

```
/run local b=UIParent:CreateTexture(nil,"BACKGROUND") b:SetColorTexture(.2,.2,.2) b:SetSize(300,300) b:SetPoint("CENTER")
```

```
/run local t=UIParent:CreateTexture(nil,"OVERLAY") t:SetTexture("Interface\\TargetingFrame\\UI-RaidTargetingIcon_8") t:SetSize(256,256) t:SetPoint("CENTER") print(t:GetTexture())
```

- Passes: the file loads on Forever and prints file ID `137008`; the sheet fallback (`UI-RaidTargetingIcons` with tex coords) was not needed.
- Style facts, measured on the screenshot (the art itself is Blizzard's: a reference only, never copied or traced): about square (422 x 442 px at 256 UI units). A broad dome almost the full width; cheekbones jutting out as points at nose level; a sharp step in to a square jaw about 62% of the width, with three narrow tooth gaps open at the bottom edge; large eye sockets slanted down toward the nose; an inverted-V nose.
- Paint: bone white (234, 233, 226) with cream shadows (202, 192, 163) and warm brown in the deepest gaps (35, 30, 18); volume from light and dark planes (lit dome and cheekbones, shadow under the brows and around the nose). The edge is a cool blue-violet, dark outside (about 66, 62, 112) and lavender inside (up to 155, 145, 215), not black.


### P68: zone exploration achievements (Tooltip exploration line)

For showing in the zone Tooltip how much of a zone the character has explored. Run 2026-12-16, live, on a level 38 Alliance character in Ironforge (`screenshots/p68/p68-000.png`, `p68-001.png`) and a level 6 Horde character in Tirisfal Glades (`p68-002.png`, `p68-003.png`, `p68-004.png`).

1. Functions exist:

```
/dump GetCategoryList~=nil, GetCategoryNumAchievements~=nil, GetAchievementInfo~=nil, GetAchievementNumCriteria~=nil, GetAchievementCriteriaInfo~=nil
```

2. Exploration achievements (ID, name, completed):

```
/run for _,c in ipairs(GetCategoryList()) do for i=1,(GetCategoryNumAchievements(c)) do local d,n,_,k=GetAchievementInfo(c,i) if n and n:find("Explore") then print(d,n,k) end end end
```

3. One zone's areas (765 = Badlands):

```
/run local a=765 for i=1,GetAchievementNumCriteria(a) do local n,_,d=GetAchievementCriteriaInfo(a,i) print(i,n,d) end
```

4. Steps 1-3 on the level 6 character, who has never been to Badlands.

5. On the level 6 character, the areas of a zone only the other character finished (776 = Elwynn Forest):

```
/run local a=776 for i=1,GetAchievementNumCriteria(a) do local n,_,d=GetAchievementCriteriaInfo(a,i) print(i,n,d) end
```

6. On the level 6 character, who earned it (expected from the annotations: `wasEarnedByMe`, `earnedBy`, `isStatistic`):

```
/dump select(13, GetAchievementInfo(776))
```

7. On the level 6 character, a zone it is exploring (768 = Tirisfal Glades):

```
/run local a=768 for i=1,GetAchievementNumCriteria(a) do local n,_,d=GetAchievementCriteriaInfo(a,i) print(i,n,d) end
```

- Step 1 passes: all five `true`.
- Step 2: 43 zone achievements, one for every zone in `Data/Zones.lua` except Zephras Isle, plus Explore Azeroth 62053, Explore Eastern Kingdoms 62353, Explore Kalimdor 62355 and Explorer 62382.
- Completed on this character: Hillsbrad Foothills 772, Loch Modan 779, Wetlands 841, Duskwood 778, Westfall 802, Redridge Mountains 780, Dun Morogh 627, Elwynn Forest 776.
- Not completed, Eastern Kingdoms: Alterac Mountains 760, Arathi Highlands 761, Badlands 765, Blasted Lands 766, Burning Steppes 775, Deadwind Pass 777, Eastern Plaguelands 771, The Hinterlands 773, Riverglades 62354, Searing Gorge 774, Silverpine Forest 769, Stranglethorn Vale 781, Swamp of Sorrows 782, Tirisfal Glades 768, Western Plaguelands 770.
- Not completed, Kalimdor: Ashenvale 845, Azshara 852, The Barrens 750, Darkshore 844, Desolace 848, Durotar 728, Dustwallow Marsh 850, Felwood 853, Feralas 849, Moonglade 855, Mount Hyjal 62356, Mulgore 736, Shen'dralas 63684, Silithus 856, Stonetalon Mountains 847, Tanaris 851, Teldrassil 842, Thousand Needles 846, Un'Goro Crater 854, Winterspring 857.
- Step 3: 14 named areas, 8 completed. The Maker's Terrace, where this character stood on 2026-12-15 (P12), reads `true`.
- Step 4: the list of achievements reads the same on both characters, with the same eight zones completed, so the achievement's completed flag is account-wide. The 14 Badlands areas all read `false` on the level 6 character (8 `true` on the other), so the areas of an unfinished achievement are per character.
- Step 5: all 12 Elwynn Forest areas read `false` on the level 6 character, although the achievement reads completed. The areas are per character in every case seen, so counting them is right and the achievement's completed flag must not be used.
- Step 6: `false`, the first name of the character who earned it, `false`: matches `wasEarnedByMe`, `earnedBy`, `isStatistic`. Not needed for the count.
- Step 7: Tirisfal Glades 3 of 16 (Cold Hearth Manor, Deathknell, Brill).
- A zone's list can include its city as one area (Stormwind City in Elwynn Forest, Undercity in Tirisfal Glades).
- Not known yet: whether a flag changes as soon as its area is discovered (a check in `notes/spec-5.8-tooltip-explored.md`).

### P69: explored areas in the zone Tooltip (step 5.8)

Checks from `notes/spec-5.8-tooltip-explored.md`. Run 2026-12-16, live, Eastern Kingdoms map: level 38 Alliance character, maximized (`screenshots/p69/p69-000.png` to `p69-002.png`); level 6 Horde character, maximized (`p69-003.png`, `p69-004.png`) and small (`p69-005.png`).

- 1 passes: Badlands reads `Explored 8/14` in white, the same count as P68.
- 2 passes: Elwynn Forest reads `Explored` in green, no numbers, on the level 38 character, and `Explored 0/12` in white on the level 6 one, although the account has the achievement.
- 3 passes: Stormwind City has no explored line; name, faction and The Stockade are unchanged. Zephras Isle cannot be hovered: it is reached only from the map's drop-down menu, so it never gets a Tooltip (user).
- 4 passes: on the level 6 character Tirisfal Glades read `Explored 3/16` (`p69-005.png`, 23:14), then `Explored 4/16` (`p69-007.png`, 23:19) after the area east of Brill was discovered (circled on the zone map, `p69-006.png`).
- 5 passes: with instances below, the separator sits between the explored line and the instances (Badlands, Elwynn Forest), and in its usual place without the line (Stormwind City). Loch Modan, with no instances, ends on the explored line with no separator.
- Seen along the way: at its measured position (P12, 2026-12-15) Uldaman's marker sits just above the Badlands threat pin, close to touching it; for the pin placement pass.

### P70: zones that read as entered without a visit

Found in the P69 screenshots: on the level 6 Horde character the Elwynn Forest Tooltip lists The Stockade, and the map shows markers for The Stockade and City of Dalaran, although Elwynn Forest reads 0 of 12 areas explored. `/ls reveal` was not on: Gnomeregan, the Deadmines and Shadowfang Keep have no marker. The rules (design doc, "Discovery") are `GetExploredMapTextures(1429)` having a piece, and `GetExploredAreaIDsAtPosition` returning an area at Dalaran's position. The character has never been to either place (user, 2026-12-16), so the two calls must be returning something there without a visit. To run on that character:

1. Explored pieces of Elwynn Forest, Alterac Mountains, Dun Morogh, Badlands:

```
/run for _,m in ipairs({1429,1416,1426,1418}) do local t=C_MapExplorationInfo.GetExploredMapTextures(m) print(m, t and #t) end
```

2. Areas at Dalaran's position:

```
/dump C_MapExplorationInfo.GetExploredAreaIDsAtPosition(1416, CreateVector2D(0.089, 0.577))
```

Result (2026-12-16, live, level 6 Horde character; screenshot `screenshots/p69/p69-008.png`):

```
1429 1
1416 1
1426 nil
1418 nil
[1]={ [1]=279 }
```

- Elwynn Forest (1429) and Alterac Mountains (1416) each have one uncovered piece, and Dalaran's position reads as explored (area 279), although the character never went there. Dun Morogh (1426) and Badlands (1418) have none.
- So P44's "entered a zone = any explored piece" does not hold everywhere: it was checked only against Tanaris. Lodestar's code does what its rule says; the rule is wrong for these zones.
- An unexplored zone returns `nil`, not an empty table (left open in P44 and P59).
- The "Explore" achievement's areas are right here: Elwynn Forest reads 0 of 12 (P68, P69).
- Every map from 1411 to 1458 with an uncovered piece, on the same character (`p69-009.png`):

```
/run for m=1411,1458 do local t=C_MapExplorationInfo.GetExploredMapTextures(m) if t and #t>0 then print(m,#t) end end
```

```
1416 1
1420 5
1429 1
1450 1
```

- Tirisfal Glades (1420) is where the character plays. Moonglade (1450) is a third zone like Elwynn Forest and Alterac Mountains; it holds no instance, so nothing shows too early there. The Forever zones (2482, 2521, 2548, 2652) are outside this range and not checked.
- Not known: why these pieces are uncovered.

### P71: the zone-entered fix in game

Checks from `notes/spec-fix-zone-entered.md`. Run 2026-12-16, live, both continents, small and maximized map, on the level 6 Horde and the level 38 Alliance character; screenshots in `screenshots/p71/`, named by level, continent (`e`, `k`) and map size.

- 1 passes: on the level 6 character Eastern Kingdoms has one marker, Ruins of Lordaeron; The Stockade and City of Dalaran are gone. Kalimdor has none.
- 3, markers pass: on the level 38 character Eastern Kingdoms has the same ten visible markers as before the fix (`p69-001.png`), The Stockade and City of Dalaran included (Hall of Thanes sits under the player arrow in both). Kalimdor has five: Blackfathom Deeps, Maraudon, Wailing Caverns, Razorfen Kraul, Razorfen Downs (no earlier screenshot to compare). The user confirms that the markers on both continents match the instances this character discovered by walking up to their meeting stones.
- 5 passes: all eight maps draw, with no error shown.
- Also settles P60's city rule: The Stockade, Hall of Thanes and Ragefire Chasm stay hidden on the continent map for a character who never entered their zones.
- 2, the Tooltip half of 3, and 4 pass (confirmed by the user, no screenshots): no instances listed for Elwynn Forest and Stormwind City on the level 6 character, five for Tirisfal Glades; Badlands still shows its count and Uldaman on the level 38 one; `/ls reveal` shows every entrance.

### P72: instance markers hidden on zone maps

Reported 2026-12-20, live, Alliance character in Stormwind City: on zone maps the dungeon markers the character discovered do not show (The Drowned City on Stranglethorn Vale, The Deadmines on Westfall), while Zul'Gurub's raid marker on Stranglethorn Vale does. The same markers show on the Eastern Kingdoms map, and dungeons inside cities show on the city maps (The Stockade, Hall of Thanes). Same result with only Lodestar enabled. Screenshots `screenshots/probes/probes-002` to `probes-010`.

- Not discovery: `C_MapExplorationInfo.GetExploredAreaIDsAtPosition` gives `{104}` at The Drowned City (0.217, 0.277) and `{19}` at Zul'Gurub (0.537, 0.172) on map 1434 (`probes-005`).
- The marker exists: hovering its spot shows its tooltip (`probes-006`). `EnumeratePinsByTemplate("LodestarInstancePinTemplate")` lists The Drowned City and Zul'Gurub with the same values: visible, alpha 1, frame level 2000, 24x24, strata MEDIUM, effective alpha 1 (`probes-007`, `-009`). Their icons are the same too: visible, atlas `Dungeon` or `Raid`, alpha 1, layer ARTWORK, width 24; same for The Stockade on Stormwind City, which shows (`probes-008`).
- Covered: `SetFrameStrata("TOOLTIP")` on the markers makes The Drowned City's ring appear (`probes-009`).
- What covers it: the pins under the cursor at The Drowned City (`pinPools`, `EnumerateActive`, `IsMouseOver`, `probes-010`), all visible, MEDIUM, 1002 wide (the whole map) except ours: `MapExplorationPinTemplate` 2002, `FogOfWarPinTemplate` 2006, `QuestBlobPinTemplate` 2007, `ScenarioBlobPinTemplate` 2008, `MapHighlightPinTemplate` 2009, `GroupMembersPinTemplate` 2920; `LodestarInstancePinTemplate` 2000. Our marker takes the lowest level and the explored-area art is drawn over it; continent and city maps have no such art over the markers. Why Zul'Gurub's marker escapes is not known (likely transparent art at its spot).
- The same check over markers that show gives the same list, levels and widths: Zul'Gurub on Stranglethorn Vale (`probes-011`) and The Stockade on Stormwind City (`probes-012`). So every zone and city map carries these full-map layers above our 2000; a marker shows only where none of them paints an opaque pixel at its spot, and the explored art at The Drowned City's spot does: setting the `MapExplorationPinTemplate` pins' alpha to 0 makes the ring appear (2026-12-20, user, no screenshot). The same check in other zones brings back their hidden dungeon markers too.
- `IsMouseOver` on regions works from `/run` (new).
- Frame level manager (`probes-013`): `WorldMapFrame.GetPinFrameLevelsManager`, and `UseFrameLevelType` and `ApplyFrameLevel` on `LodestarInstancePinMixin` (inherited from `MapCanvasPinMixin`), all exist. The manager holds `definitions`, `topMostDefinition`, `minLevel`, `maxLevel` and the functions `GetValidFrameLevel`, `GetFrameLevelStart`, `GetFrameLevelRange`, `AddFrameLevel`, `AddDefinition`, `InsertFrameLevelAbove`, `InsertFrameLevelBelow`, `SetOverride`, `ClearOverride`, `ValidateContiguous`, `Initialize`. `GetValidFrameLevel` gives `PIN_FRAME_LEVEL_DEFAULT` 2000 (our markers' level today), `PIN_FRAME_LEVEL_FOG_OF_WAR` 2006, `PIN_FRAME_LEVEL_DUNGEON_ENTRANCE` 2015, `PIN_FRAME_LEVEL_AREA_POI` 2023.
- Fix chosen: the instance pin takes the `PIN_FRAME_LEVEL_DUNGEON_ENTRANCE` type (2015, above every covering layer up to the highlight at 2009, the level the map keeps for dungeon entrances). In-game check: P73.

### P73: the instance frame level fix in game

Checks from P72's fix: `LodestarInstancePinMixin:OnLoad` calls `UseFrameLevelType("PIN_FRAME_LEVEL_DUNGEON_ENTRANCE")` (`4273f40`). Run 2026-12-20, live, after a `/reload`; all pass (user, no screenshots).

1. Passes: The Drowned City shows on Stranglethorn Vale and The Deadmines on Westfall, as do the other discovered zone dungeons.
2. Passes: every marker reports frame level 2015.
3. Passes: continent and city markers look as before (Eastern Kingdoms, Stormwind City).
4. Passes: hover shows the tooltip; a click still opens the zone on a continent and goes back up on a zone map.
5. Passes: in combat, opening, resizing and hovering give no error and no blocked action.

- `UseFrameLevelType` on a `MapCanvasPinMixin` pin, set once in `OnLoad`, is applied by the map at acquire (confirmed by check 2).
