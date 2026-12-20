# Lodestar – WoW Forever Map Addon Design Doc

Oct 12, 2026 · @Ludovico · Status: Draft

## Overview and goals

Lodestar is a World of Warcraft: Forever addon that puts level, faction and instance information on the world map. The name (working title MapLevels until Oct 12, 2026) refers to a guiding star: it points to where to go at the player's level. It is inspired by the zone-level display of the old Cartographer addon; matching Cartographer's full feature set is not a requirement.

**Goals**

- Show each zone's level range on the map, colored by how it compares to the player's level.
- Mark dungeon and raid entrances with their level ranges.
- Stay data-driven: zones added by Forever's expansions are added by editing a table, not code.

**Principles** (decided 2026-10-24, reasoning in `notes/brainstorm-2026-10-24-map-ux.md`)

- **Danger is graded, not forbidden.** The map makes a zone's threat readable before the player crosses its border; crossing a zone a little above your level is fine when you know it.
- **Facts are earned by discovery, like flight paths.** Zone level ranges are known from the start (safety); a zone's instances are revealed once the character has entered the zone, and an entrance's marker once the character has explored the sub-area holding it (see "Discovery" in Feature set).
- **No GPS.** Lodestar gives the facts a well-informed fellow player would share, never routes, paths, boat connections or travel instructions.

**Non-goals (MVP)**

- No quest-giver, vendor or resource-node database. *(Revised 2026-11-18: quests move out of the non-goals as a post-MVP feature, see "Quest tracking"; vendors and resource nodes stay out.)*
- No replacement of Blizzard's map frame; the addon only draws on top of it.
- No minimap changes.
- No coordinate display: Forever's map already shows cursor and player coordinates at its bottom left (seen during P3, Oct 12, 2026).
- Forever only: no support for Classic Era, Cataclysm Classic or Retail. The `.toc` lists only Forever's interface number.
- No integration or compatibility work with other map addons (Questie, HandyNotes and similar); Lodestar runs as the only addon. *(Exception decided 2026-11-18: QuestieDB, a data-only addon, as an optional quest source; see "Quest tracking".)*
- No localization: the client is English, so instance names, faction names and all addon text are English only.

**Success criteria**

1. **Loads cleanly.** With `/console scriptErrors 1`, no Lua errors at login, at `/reload`, when opening the map, or when switching between world, continent and zone maps. Checked on the beta and again on the live client.
2. **Zone labels.** Every zone row in `Zones.lua` with a range shows the large threat pin on its continent map when the map is maximized, in its fit color for the player's current level (see "Difficulty colors"), and no two pins touch; `/ls dump` reports no zone row without a range. *(Revised 2026-11-15, step 5.5: was a text label with each end colored. Revised 2026-12-02, step 5.7: the pin has no range tab; the range shows in the zone tooltip.)*
3. **Instance markers.** Every discovered entry in `Instances.lua` (see "Discovery") shows a marker on its zone map and on its continent map, and with the debug switch on every entry does; hovering one shows name, kind and level range.
4. **Zone tooltip.** Hovering a zone on a continent map shows its name, range, faction, how many of its areas the character has explored (step 5.8) and, once the zone has been entered, its instances; the tooltip hides when the cursor leaves the zone. *(Met 2026-12-02, step 5.7, P62; explored areas 2026-12-16, step 5.8, P69.)*
5. **Idle cost.** With the map closed, the addon has no `OnUpdate` handler running; `/ls debug` reports whether the map tick is active, so this can be checked in game.
6. **Threat markers.** On the small map, each zone bordering the player's zone shows a marker in its fit color (see "Difficulty colors"), and no others (the range shows in the zone tooltip since step 5.7); the maximized map shows no neighbor markers, because its ZoneLabels pins already show every zone in the same colors.
7. **Survives.** `/reload`, a level-up (labels and markers recolor), opening the map in combat (no errors, and no taint per P15), and `/ls toggle` of each module (off and back on without `/reload`, with overlays disappearing and reappearing immediately).

## Target client and API assumptions

Forever is a permanent Classic variant with a level cap of 60, launching on November 4, 2026; the beta runs from September 17 to October 21 ([Zockify](https://www.zockify.com/forever/), [Warcraft Wiki](https://warcraft.wiki.gg/wiki/Forever)). Its addon API is not documented yet, so everything below is an assumption to verify in game before writing code.

Lodestar is a hobby project, released for fun: the source is public on GitHub under the MIT license, test builds go to friends through GitHub Releases, and a CurseForge release is planned once the MVP is done. There is no deadline and no support commitment; it targets the English Forever client and runs best as the only map addon. Feedback and bugs go to GitHub Issues. *(Revised 2026-11-26: was personal use with no release on addon sites.)* The beta is the first place to probe and test, but the live client is just as valid after the beta closes, so there is no hard deadline; the beta days are simply used to learn as much as possible early.

| # | Assumption | Why it matters | Probe in game |
| --- | --- | --- | --- |
| A1 | The client uses a Classic-era addon environment (Lua 5.1, `.toc` file, SavedVariables) | Sets the `.toc` interface number and the allowed Lua features | `/dump (select(4, GetBuildInfo()))` |
| A2 | `C_Map` exists (`GetMapInfo`, `GetMapChildrenInfo`, `GetBestMapForUnit`, `GetPlayerMapPosition`) | The whole data model is keyed by uiMapID | `/dump C_Map and C_Map.GetBestMapForUnit("player")` |
| A3 | `WorldMapFrame` is a map canvas that accepts addon data providers and pins (`AddDataProvider`, `AcquirePin`), as in Classic Era | Decides how overlays are drawn: pins scale with zoom and are pooled and refreshed by Blizzard's map. Without it, the fallback is plain frames on the canvas | `/dump WorldMapFrame.AddDataProvider, WorldMapFrame.AcquirePin, WorldMapFrame.ScrollContainer` |
| A4 | Continent maps list their child zones, and each zone's rectangle on the continent can be queried | Gives label positions without hand-tuned coordinates. `GetMapChildrenInfo` returns only IDs, names and types, not positions; the rectangle comes from `GetMapRectOnMap` | `/dump C_Map.GetMapChildrenInfo(1415, 3)`, then `/dump C_Map.GetMapRectOnMap(1429, 1415)` (Elwynn Forest on Eastern Kingdoms) |
| A5 | The new zones (Mount Hyjal, Riverglades, Shen'dralas, Zephras Isle) have uiMapIDs | They need rows in the zone table | P5 lists the continents' children; P10: `/ls dump` on each continent map and on the Zephras Isle map |
| A6 | Blizzard's map does not already show zone levels | Avoids duplicating a native feature | Open the map and look |
| A7 | The client may know zone level ranges through `C_Map.GetMapLevels(uiMapID)` (returns player min and max level, then pet levels) | If present, level ranges come from the game and `Zones.lua` no longer has to be filled by hand | `/dump C_Map.GetMapLevels ~= nil`, then `/dump C_Map.GetMapLevels(1429)` |
| A8 | The zone under the cursor can be found from the cursor position (`ScrollContainer:GetNormalizedCursorPosition`, `C_Map.GetMapInfoAtPosition`) | The zone tooltip needs to know which zone is hovered; Classic Era maps show only a one-line name label on hover, not a tooltip the addon could extend | Hover a zone on a continent map and run `/dump C_Map.GetMapInfoAtPosition(WorldMapFrame:GetMapID(), WorldMapFrame.ScrollContainer:GetNormalizedCursorPosition())` (bind it to a macro so the cursor stays on the map) |

**Finding (P36, 2026-10-19):** Forever's Blizzard UI files load from `Mainline` folders (for example `Blizzard_GameTooltip/Mainline/GameTooltip.xml`), the retail version of the UI, not the Classic one. The APIs probed so far match Classic Era, but XML templates and Blizzard frame details can follow retail: check each one before relying on it.

A failed probe changes the design, not just a line of code, so run the design probes (P1-P9) in the "Beta verification checklist" section before writing code.

## Feature set

The MVP is four map overlays that read from one data table; v2 adds user-generated and exploration features.

**Two map sizes, two questions** (decided 2026-10-24). The small map (Map & Quest Log) answers the local question "from here, what is next door, and is it safe?": a threat marker on each zone bordering the player's zone, no text labels, and the tooltip on hover for any zone. The maximized map answers the global question "where on this continent fits me?": names and colored ranges on every zone, no markers and no tint. *(Revised 2026-11-09, built 2026-11-15 in step 5.5, P58: both maps show the same threat pin, the small map on the neighbors only and the maximized map, in a larger size, on every zone; no zone names on either, the Tooltip gives them on hover.)* Text labels left the small map because in the beta they could not be kept inside small zones; a marker is a fixed small shape at one point, so it fits where text did not. Since 2026-11-07 the small map shows no range labels; the threat markers came in step 5.4. *(Revised 2026-11-07: zone tints were dropped after P45-P51, see ThreatOverlay.)*

| Feature | Tier | Behavior | Needs |
| --- | --- | --- | --- |
| Zone level labels | MVP | The large threat pin (fit color; the range `min-max` was in its tab until step 5.7 and is now in the Tooltip) on each zone of the maximized continent maps, not the world map showing both continents; name and faction come from the Tooltip on hover. Built 2026-11-15 (step 5.5, P58); before that, text with the name and a `min-max` colored per end | Zone table, child-zone rectangles (`GetMapRectOnMap`), label anchors (see ZoneLabels) |
| Instance markers | MVP | Icon on each discovered dungeon or raid entrance with name and level range; tooltip on hover | Instance table, exploration API (probe on live) |
| Zone tooltip | MVP | Hover over a zone: level range, faction control, explored areas (`Explored 8/14`), and the instances inside it once the zone has been entered | Zone and instance tables, exploration API, achievement API (P68) |
| Threat markers | MVP | On the small continent map, a marker in the fit color (the range in the Tooltip since step 5.7) on each zone that shares a border with the player's current zone | Neighbor lists and marker positions in the zone table (see ThreatOverlay) |
| Waypoints and notes | v2 | Right-click to drop a pin; `/way x y` command; saved per account | SavedVariables |
| Unexplored areas | v2 | Tint sub-areas the character has not discovered yet | Exploration API (probe first) |
| Map look and feel | v2 | Opacity, scale and movable window | Frame hooks |
| Quest tracking | v2 | Quest givers on zone maps in four states (available, in the log, locked, completed), regardless of the player's level; per-zone counts on continent maps; the quest chains behind each dungeon. Proposed 2026-11-18, see "Quest tracking" | A quest source (QuestieDB first), completed-quest and quest-log APIs (probe first) |
| Zones off the continents | v2 | Show the level range on the zone's own map for zones no continent shows (Zephras Isle on the beta), if the live client still leaves them off the world map | Zone table |

**Discovery** (decided 2026-10-24). What Lodestar shows depends on what the character has done:

| The character has | Lodestar shows |
| --- | --- |
| Done nothing yet | Every zone's level range on the continent maps |
| Entered a zone | That zone's instances in the zone tooltip: name, kind and level range, no location |
| Explored the sub-area holding an entrance | That entrance's marker on the zone and continent maps |

- "Explored" is the game's own fog of war, read through `C_MapExplorationInfo` (P44). "Entered a zone" means at least one area of the zone's "Explore" achievement is explored (`ns.IsZoneEntered`; revised 2026-12-16, `notes/spec-fix-zone-entered.md`); Zephras Isle has no achievement, so there it means `GetExploredMapTextures(mapID)` returns at least one piece, which was the rule for every zone until P70 found zones with a piece on a character who never went there. An entrance's marker shows when `GetExploredAreaIDsAtPosition(mapID, vector)` returns area IDs at its position and its zone is entered. Lodestar keeps no record of its own. City maps have no fog of war (P59), so an entrance on a city map (Ragefire Chasm, the Stockade, Hall of Thanes, Ruins of Lordaeron) shows once the zone around the city has been entered, by the same test as the "Entered a zone" row (decided 2026-11-15).
- Raids follow the same rule as dungeons. *(Claude's call.)*
- If the exploration API cannot answer either question on live, the fallback is a per-character record in `LodestarDB` of zones entered, from `C_Map.GetBestMapForUnit("player")` on zone change; markers then appear once their zone is entered. *(Claude's call; needs a decision only if the probe fails.)*
- A debug switch, `/ls reveal`, shows everything regardless of discovery, so markers and data can still be checked in game. Session only, separate from `/ls debug` (verbose logging). *(Claude's call; name confirmed 2026-11-15 in `notes/spec-5.6-instances.md`.)*
- **Neighbor** means two zones share a border on the map, whether or not it can be walked across; "walkable" was rejected because it gives away where the passes are.
- Connection points between zones (passes, tunnels) and other orientation aids are parked until the user has played the live client for a while.
**Difficulty colors** follow the game's own convention: grey for trivial, green for easy, yellow for even, orange for challenging, red for too high.

- **Each end is colored on its own.** In a `min-max` label, `min` gets the color of its level and `max` gets the color of its level; the dash stays neutral (white). At level 21, Redridge `15-25` shows a green `15` and an orange `25`: the zone is open now, and its top end is still worth coming back for. A single-level zone shows one colored number. Instance markers and tooltips use the same rule.
- **One color per zone: the fit level** (decided 2026-11-09, for both maps). Where a zone gets a single color (the threat pin, on both maps), the color is that of the player's level clamped into the zone's range, `fit = min(max(playerLevel, min), max)`: below the zone it is the entry level (yellow, orange or red: how far above you), inside the range it is the player's own level (yellow: fits now), above the zone it is the top level (green or grey: how far you have outgrown it). Neither end alone works: at level 24 the top end paints Duskwood `18-34` red although it is the zone to be in, and the entry end paints Westfall `8-24` grey although its top is still yellow. A single-level zone uses that level. For a zone above the player the fit level is the entry level, so the small map's warnings are unchanged; only outgrown zones change, to their top end's green or grey. Game-independent, so it lives in `Logic.lua` with unit tests (`Logic.FitLevel(playerLevel, min, max)`; name decided in the step spec). Text that shows both ends (tooltips, instance markers) keeps the per-end rule above.
- **Client first.** Use the client's `GetQuestDifficultyColor(level)` when it exists, so the addon matches quest colors in the rest of the UI.
- **Fallback in `Logic.lua`**, used when the client function is missing and unit tested outside the game. It mirrors Blizzard's Classic quest-color logic, with `diff = level - playerLevel`:

| Condition | Color |
| --- | --- |
| `diff >= 5` | red |
| `diff >= 3` | orange |
| `diff >= -4` | yellow |
| `-diff <= greenRange` | green |
| otherwise | grey |

`greenRange` comes from the client's `GetQuestGreenRange()` when it exists. Otherwise it is derived from the Classic grey-level formula (`playerLevel <= 5`: nothing is grey; `6-39`: grey at or below `playerLevel - floor(playerLevel / 10) - 5`; `40` and up: grey at or below `playerLevel - floor(playerLevel / 5) - 1`), marked unverified until checked against the client at a few levels.

## Architecture

The addon is a small core plus independent modules, all sharing one namespace table. Think of the core as a game's service locator: modules register themselves, the core starts them, and no module calls another directly.

```mermaid
flowchart LR
  subgraph Sources
    Z[Data/Zones.lua]
    I[Data/Instances.lua]
    DB[(LodestarDB<br/>overrides)]
    API[Client C_Map API]
  end
  L[Logic.lua<br/>pure functions]
  C[Core.lua<br/>registry, events, map tick,<br/>GetZoneInfo, GetZoneRect]
  Z --> C
  I --> C
  DB --> C
  API --> C
  L --> C
  C --> ZL[ZoneLabels]
  C --> IN[Instances]
  C --> TT[Tooltip]
  ZL --> M[WorldMapFrame]
  IN --> M
  TT --> M
```

Modules draw on the map frame and talk only to the core, which merges the shipped data, the client's answers and the user's saved overrides.

```text
Lodestar/             # repo root, linked into Interface/AddOns as Lodestar
  Lodestar.toc        # metadata, load order, SavedVariables name
  Logic.lua            # pure functions, no WoW API calls: colors, lookup merge, projection, formatting
  Util.lua             # WoW-side helpers: safe-call wrapper, chat printing, color codes from Logic results
  Core.lua             # namespace, event dispatcher, module registry, DB init, map tick, zone rectangle cache
  Data/
    Zones.lua          # uiMapID -> level range, faction, type
    Instances.lua      # entrances: zone uiMapID, x, y on that zone's map, level range
  Modules/
    ZoneLabels.lua
    Instances.lua
    Tooltip.lua
    Waypoints.lua      # v2
  Pins.xml             # virtual pin templates (plain frames with a mixin) used by the map overlays
  Debug.lua            # /ls probe, /ls dump, the SavedVariables log and the copy window
  Options.lua          # slash commands, later a settings panel
  Media/               # textures the game loads, and nothing else (shipped as is)
  art/                 # working art: sources, traced masks, mockup renders; git-ignored, never shipped
  scripts/*.py         # art tooling (Pillow, local only): make_marker_art.py exports the pin textures, art_directions.py draws mockups
  tests/               # run.lua harness and *_spec.lua unit tests for Logic.lua (and Util.lua against fakes), run outside the game; not listed in the .toc
  scripts/check.ps1    # runs luacheck, then the tests; the one check command
  scripts/check-package.ps1  # checks a release zip (or built folder) against the .toc and the Media paths the code references
  .pkgmeta             # BigWigs packager config: package name, CHANGELOG.md as release notes, files left out of the zip
  .github/workflows/release.yml  # on a v* tag push, runs the packager and publishes the GitHub Release
  CHANGELOG.md         # the current release's notes only, for players; shipped in the zip
  tools/               # downloaded lua5.1.exe and luacheck.exe; git-ignored
  .claude/skills/       # project skills for Claude Code (lodestar-art and its style bible); not shipped
  .luacheckrc          # luacheck config: Lua 5.1, WoW globals, allowed Lodestar globals
  .gitignore           # ignores tools/
  LICENSE              # MIT
  notes/               # probe output (beta-probes.md), error logs, /ls dump output
  docs/                # this design doc
```

**Load order** in the `.toc`: `Logic.lua`, `Util.lua`, `Core.lua`, `Data\Zones.lua`, `Data\Instances.lua`, the `Modules\*.lua` files, `Pins.xml`, `Debug.lua`, `Options.lua`. `Logic.lua` comes first because everything else uses it; `Pins.xml` comes after the modules because its templates name the pin mixins the modules define. The game loads only the files listed in the `.toc`, so `tests/`, `scripts/`, `tools/`, `notes/` and `docs/` living in the addon folder is harmless.

**`Media/` holds only files the game loads** *(decided 2026-11-26, `notes/spec-release-pipeline.md`)*. Release zips are checked by `scripts/check-package.ps1` against the `.toc` and the `Media` paths the code references, so any other file in `Media/` fails the release check. Working art, and anything derived from Blizzard's art (the traced masks, now `art/traced/`), goes in the git-ignored `art/`.

`Pins.xml` exists because Blizzard's map creates pins from named XML templates; it holds templates only, with all behavior in the Lua modules. An XML template can only find its mixin by global name, so each pin mixin is a global named `Lodestar...PinMixin`.

**Rules**

- **One namespace.** Every file starts with `local addonName, ns = ...`; nothing is global except the SavedVariables table, slash command handlers, and names that Blizzard's templates require to be global: the `LodestarTooltip` frame, the `LodestarCopyFrame` frame (a global name lets Escape close it through `UISpecialFrames`), and the `Lodestar...PinMixin` tables used by `Pins.xml`. Every such global starts with `Lodestar` and is listed in `.luacheckrc`. Globals in Lua are like unscoped statics in C++: they leak into every other addon.
- **Module contract.** A module is a table with `OnEnable()` and `OnDisable()`, registered with `ns.RegisterModule(name, module)`. The core calls `OnEnable` on `PLAYER_LOGIN` for every module the user has not disabled. Core functions on `ns` use the dot form (`ns.RegisterEvent(...)`), since `ns` is a single namespace and needs no `self`; module methods use the colon (`function Module:OnEnable()`), since they work on their own module table.
- **Subscribe in `OnEnable`.** A module registers its events, map tick and data providers inside `OnEnable` and removes them in `OnDisable`, never at file load. File-load code runs whatever `LodestarDB.modules` says, so a module that subscribed there would keep reacting while disabled (seen in P22: a plain event handler kept firing with its test module disabled).
- **One event frame.** The core owns a single frame and dispatches events to subscribers; modules call `ns.RegisterEvent(name, handler)` instead of creating their own frames.
- **Overlays are map data providers.** Map overlays register with `WorldMapFrame:AddDataProvider` in `OnEnable` and unregister with `RemoveDataProvider` in `OnDisable`. Blizzard's map calls the provider only while the map is shown (on open and on every map change), so nothing runs while the map is closed. `WorldMapFrame` exists at `PLAYER_LOGIN` (P4), so the core installs its map hooks there with no `ADDON_LOADED` fallback; if the frame is ever missing, it prints an error and runs without the map tick.
- **Map tick.** The core owns one throttled `OnUpdate` handler that runs every 0.1 s, and only while `WorldMapFrame` is shown: it is set in the map's `OnShow` hook and cleared in `OnHide`. The throttle keeps only the remainder within one interval, so a long frame fires one tick rather than a burst of catch-up ticks; `ns.IsMapTickRunning()` reports whether it is active (P23). Modules that need to follow the cursor or the player subscribe with `ns.RegisterMapTick(handler)` instead of creating their own `OnUpdate` handlers. Tooltip uses it.
- **No libraries in the MVP.** Plain Lua 5.1, no Ace3. Revisit when the options panel is built.
- **No taint.** "Taint" is what happens when addon code touches Blizzard's UI in a way that later makes protected actions fail ("Interface action failed because of an AddOn"), usually in combat. So:
  - Never replace or reassign a Blizzard function, or a field on a Blizzard frame or mixin.
  - To react to Blizzard code, use `hooksecurefunc` (runs after a Blizzard function) or `frame:HookScript` (runs after a Blizzard script handler).
  - Call `SetScript` only on frames Lodestar created itself, never on Blizzard frames.
  - Data providers and pins added through `AddDataProvider` and `AcquirePin` are the supported way to draw on the map and count as allowed.
- **Safe calls.** Module entry points are wrapped so one module's error is reported and does not stop the others.

## Data model

All static game knowledge lives in plain Lua tables keyed by uiMapID, and user changes live in a separate override layer. Keying by uiMapID instead of zone name keeps the addon locale-proof; zone names are read at runtime from the client.

**Where the data comes from.** Both tables start from public Classic Era data (Warcraft Wiki zone pages and the Classic Era uiMapID list): zone IDs, factions, level ranges and dungeon entrance coordinates. Most of Forever's 1-60 world is expected to match vanilla, so the game is used to check that data and add what is new or changed, not to collect everything from scratch. Each row carries a trailing comment saying where it came from:

- `-- vanilla, unverified`: seeded from public data, not yet checked in game.
- `-- verified YYYY-MM-DD`: checked in game on that date (position, level range or both).
- `-- forever, YYYY-MM-DD`: new in Forever, recorded in game on that date.

**Zones** (`Data/Zones.lua`). The values below are examples only. `min` and `max` are optional when the client provides levels (see the lookup rule); `faction` and `kind` are always needed, because the client does not provide them.

```lua
local _, ns = ...
ns.Zones = {
  -- [uiMapID] = { [min, max,] faction, kind [, achievement] [, labelX, labelY] }
  [1429] = { min = 1,  max = 10, faction = "Alliance", kind = "zone" },  -- example
  [1411] = { min = 1,  max = 10, faction = "Horde",    kind = "zone" },  -- example
}
```

Field values (decided 2026-10-18, when the table was seeded): `faction` is `"Alliance"`, `"Horde"` or `"Contested"` (Moonglade counts as Contested), or `""` while still unknown (the Forever zones, to fill in from the game); `kind` is `"zone"` or `"city"`. `achievement` is the ID of the game's "Explore <zone>" achievement (P68, 2026-12-16), on every zone but Zephras Isle, which has none, and never on a city. The six capitals are `kind = "city"` with no `min`/`max`, so they get no label but the tooltip can still name them as cities. `tests/zones_spec.lua` checks every row against these rules and against the zone IDs `/ls dump` listed (P30).

**Level source** (decided 2026-10-19): `C_Map.GetMapLevels` returns zeros on the beta (P6), so `Zones.lua` is where labels get their ranges. They come from the beta's group finder (`C_LFGList` suggested ranges, P33) for the 41 zones it lists, marked `-- forever, group finder P33`. These are Forever's own numbers and wider than the vanilla ones (Elwynn 1-14 against 1-10); Eastern Plaguelands and Winterspring go to 63, above the level cap, and are stored as the client gives them. Moonglade, Deadwind Pass and Shen'dralas are not in the group finder and keep their earlier source. The table is a snapshot, so the ranges are re-checked on the live client; reading `C_LFGList` at runtime was considered and left out, since it needs more code and its activity `mapID` field is unprobed.

**Neighbors** (decided 2026-10-24, for the neighbor threat markers): each zone row gets an optional `neighbors` list of the uiMapIDs that share a border with it on the continent map, written by hand (facts). A unit test checks that the lists are symmetric and point at existing rows; the zone-shape grid (see "ThreatOverlay") can cross-check them. *(Done 2026-11-08: the lists come from the hover grids of both continents, where touching areas mean a border. The hover areas leave gaps on some painted borders, so the grid finds borders but cannot rule them out; five missing pairs were added from the map by eye, and a sixth, Dun Morogh-Badlands, on 2026-11-15. A border counts whether or not it can be walked across, as decided 2026-10-24.)*

`labelX` and `labelY` are optional, in the parent continent's normalized coordinates. Set them only where the rectangle center lands badly (for example an L-shaped zone, or a zone whose center sits in water); otherwise the label goes at the center of the zone's rectangle.

**Instances** (`Data/Instances.lua`).

```lua
ns.Instances = {
  -- { name, map = zone uiMapID, x, y (0-1 on that zone's map), min, max, kind = "dungeon" | "raid" }
  { name = "The Deadmines", map = 1436, x = 0.424, y = 0.726, min = 17, max = 26, kind = "dungeon" },
  { name = "Hall of Thanes", map = 1455, min = 13, max = 20, kind = "dungeon" },  -- entrance not found yet
}
```

Decided when the table was seeded (2026-10-19):

- **One row per instance**, including each wing (Scarlet Monastery, Dire Maul, Stratholme) and each instance inside Blackrock Mountain; rows behind one entrance share its position, and the Instances module groups markers at the same spot.
- **`x`/`y` and `min`/`max` are optional, each pair together.** A row without `x`/`y` (an entrance not yet found in game) gets no marker but still appears in its zone's tooltip; a row without levels shows no range.
- **Level source**: the beta's group finder lists dungeons with suggested ranges (`C_LFGList`, P33), including the Forever dungeons; those values are used where present. Raids (not in the beta's list) use the vanilla level 60.
- **Entrance source**: the game draws no dungeon entrances on Forever's maps and `GetDungeonEntrancesForMap` returns nothing (P32), and Warcraft Wiki gives entrance coordinates for almost no instance, so vanilla entrances were seeded from Claude's recall of Classic Era data, marked approximate; Forever entrances come from the game (P12). The map's own `Cursor:` readout shows the position under the mouse, so an entrance whose spot is known can be read without travel.
- `tests/instances_spec.lua` checks every row: unique name, known kind, a `map` that exists in `Zones.lua`, the pairs, positions between 0 and 1, levels 1-60.

- `map` is always the uiMapID of the **zone** that contains the entrance (map type 3), never a continent.
- `x` and `y` are normalized 0-1 positions on that zone's map: exactly what `C_Map.GetPlayerMapPosition` reports while standing at the entrance.
- If the game reports a smaller map at the entrance (a cave, or a sub-map such as Blackrock Mountain), record the position on the parent zone instead: open the zone's map and read the cursor position over the entrance, or walk to the cave mouth while the zone map still applies.
- Positions on other maps (continents) are never stored; they are projected at runtime (see "Map positions" below).
- There is no in-game override for instances: a wrong entrance is fixed by editing `Instances.lua` directly and shipping it in the next release.

**Map positions.** The core keeps one cache of zone rectangles, `ns.GetZoneRect(zoneID, mapID)`, which wraps `C_Map.GetMapRectOnMap` and returns `nil` when the zone does not appear on that map. The game does not return `nil` in that case but a rectangle of four zeros (P5, Zephras Isle on the world map), so any rectangle with `maxX <= minX` or `maxY <= minY` counts as "not on this map"; that check is a pure function in `Logic.lua` with a unit test. Both ZoneLabels and Instances use it. A point `(x, y)` on a zone's map is projected onto a parent map with:

```lua
-- Logic.lua: pure function, unit tested
function Logic.ProjectToParent(minX, maxX, minY, maxY, x, y)
  return minX + x * (maxX - minX), minY + y * (maxY - minY)
end
```

**SavedVariables** (`LodestarDB`, declared in the `.toc`).

```lua
LodestarDB = {
  version = 1,                       -- bump on schema change, migrate in Core.lua
  modules = { ZoneLabels = true, Instances = true, Tooltip = true },
  overrides = { zones = {} },        -- [uiMapID] = { min, max }; set in game with /ls zone, win over client and shipped data
  waypoints = {},                    -- [uiMapID] = { { x, y, note }, ... }  (v2)
  log = {},                          -- { { time, command, lines = { ... } }, ... }; last 50 entries, see "Getting output out of the game"
}
```

**Lookup rule.** `ns.GetZoneInfo(mapID)` builds the zone's info field by field, so each field comes from the best source that has it:

| Field | 1st source | 2nd source | 3rd source |
| --- | --- | --- | --- |
| `min`, `max` | User override | `C_Map.GetMapLevels(mapID)`, if the function exists and returns a minimum above 0 (on the beta it exists but returns four zeros for every zone, P6) | `Zones.lua` |
| `faction`, `kind`, `labelX`, `labelY` | User override | `Zones.lua` | none |

The result also records where the level range came from (`"override"`, `"client"` or `"table"`), so `/ls dump` and debug output can show it. A zone with no level range from any source shows no label, so missing data never raises an error. The merge itself lives in `Logic.lua` and takes the client's answer as a plain argument, so it can be unit tested without the game.

**Localization.** Zone names come from `C_Map.GetMapInfo`. Instance names are stored in English, which matches the English client; no locale table is planned (see Non-goals).

## Module specs

Each module is independent, can be disabled, and reads only from the data layer and the map frame.

**How map overlays draw.** ZoneLabels, Instances and Waypoints each follow the same pattern, which is how Blizzard's own map icons work:

- A data provider: a table made with `CreateFromMixins(MapCanvasDataProviderMixin)` that implements `RefreshAllData()` and `RemoveAllData()`. Blizzard calls `RefreshAllData` when the map opens and when it changes to another map.
- A pin template in `Pins.xml`: a virtual `Frame` with no base template, with a Lua mixin based on `MapCanvasPinMixin`. Forever's UI is Blizzard's Mainline (retail) code, which has no `MapCanvasPinTemplate`; its own pin templates inherit only POI-specific templates, so a plain frame with the mixin is the base (P36). `RefreshAllData` first calls `map:RemoveAllPinsByTemplate(template)`, then `map:AcquirePin(template, data)` for each item. The pin places itself with `self:SetPosition(x, y)` in the current map's normalized coordinates.
- Scaling with zoom is set per template with `SetScalingLimits`, so text and icons stay readable when zoomed in instead of growing with the map.
- The map owns the pin pools, so objects are reused across refreshes and no module keeps its own pool.
- **Which maps get overlays.** `RefreshAllData` first removes its pins, then checks the current map's `mapType` from `C_Map.GetMapInfo`. ZoneLabels draws only on continent maps (`Enum.UIMapType.Continent`); Instances draws on continent and zone maps (`Continent` and `Zone`). On the world map (`World`), the cosmic map and anything else, the providers draw nothing, because about 45 labels on the small world map would overlap heavily.

| Map | ZoneLabels | ThreatOverlay | Instances |
| --- | --- | --- | --- |
| World (both continents) | none | none | none |
| Continent, small | none | the player's neighbors | projected markers |
| Continent, maximized | large threat pin per zone (5.5) | none | projected markers |
| Zone | none | none | markers at stored positions |

Fallback if P3 fails (assumption A3): each module creates its own pool of frames parented to `WorldMapFrame.ScrollContainer.Child` and refreshes from a `hooksecurefunc(WorldMapFrame, "OnMapChanged", ...)` hook. The module specs below do not change; only this drawing layer does.

**ZoneLabels**

1. A data provider with one pin template, `LodestarThreatPinLargeTemplate` (see ThreatOverlay, "Look"), whose mixin `LodestarThreatPinMixin` in `Pins.lua` it shares with ThreatOverlay. *(Revised 2026-11-15, step 5.5: was a text label pin with its own mixin.)*
2. In `RefreshAllData`, if the current map is a continent, get its child zones with `C_Map.GetMapChildrenInfo(currentMapID, Enum.UIMapType.Zone)` and look up each in `ns.GetZoneInfo`.
3. Place each label at the zone's `labelX, labelY` if set, otherwise at its grid anchor once the grid exists (see "Label anchors" below), otherwise at the center of the zone's rectangle from `ns.GetZoneRect(zoneID, currentMapID)` (`(minX + maxX) / 2, (minY + maxY) / 2`). Set text to `min-max` with each end colored separately (see "Difficulty colors"), built as `|cffRRGGBBmin|r-|cffRRGGBBmax|r`. *(Revised 2026-11-09, built 2026-11-15 in step 5.5, P58: the label is the threat pin in its large size, colored by the fit level, with the neutral range in its tab (removed 2026-12-02, step 5.7) and no name; `notes/spec-5.5-pin-rework.md`, choice in `notes/label-style-exploration-2026-11-08.md`.)*
4. On `PLAYER_LEVEL_UP`, call the provider's `RefreshAllData` if the map is shown; otherwise do nothing, because the next map open refreshes anyway.

**Zones off the continents.** On the beta, Zephras Isle (2521) is a zone whose parent is the world map (947), and it has no placement there: `GetMapRectOnMap(2521, 947)` returns four zeros and the world map does not draw it. So no continent map shows it, ZoneLabels never labels it, and the zone tooltip can never hover it. It still gets a row in `Zones.lua`, so `/ls dump` and lookups know its range. This is a known MVP gap, to re-check on the live client after Nov 4, 2026, where the island may get a place on the world map; a label on the island's own zone map is a v2 option.

**Names on the maximized map** (decided 2026-10-19, P39; names dropped 2026-11-09, step 5.5): on the maximized map each label shows the zone name above its range; in the small Map & Quest Log window, the range alone, since names there overlap badly (zone details on hover come from the Tooltip). Since 2026-11-07 the small window shows no labels at all (see "Small map"). The map does not refresh data providers on maximize or minimize, so the module listens to the `EventRegistry` events `WorldMapMaximized` and `WorldMapMinimized` (P42) and refreshes (hooking `Maximize` and `Minimize` with `hooksecurefunc` broke the map in combat, P14); `AddDataProvider` does not draw on an open map either, so enabling the module refreshes when the map is shown. Remaining overlaps (Duskwood, Deadwind Pass, Swamp of Sorrows) were first meant for automatic collision handling; that is replaced by grid anchors (below). With the large pin (P58, 2026-11-15), five pairs touched on small zones; a more compact large pin and ten points moved with `/ls place` cleared them all, so collision handling stays unneeded.

**Small map** (decided 2026-10-24, done 2026-11-07): ZoneLabels draws on the maximized map only; the small map is for the threat markers.

**Label anchors** (decided 2026-10-24, revised 2026-11-07): every zone gets a hand-set `labelX, labelY`, shared by its label and its threat marker, read in game by hovering the spot and logging it with `/ls probe hover` (a macro on a key makes it one press per zone). Before that, and for any zone without one, the hover-area grid (P50) gives the point deepest inside its shape, the spot farthest from any border. It never lands in the sea or in the wrong arm of an L-shaped zone, so it replaces the rectangle center. The offline script that reads the grid writes these default anchors into the data.

Edge cases: a zone with no data shows no label; a zone with a single level shows `n`; if Blizzard draws permanent zone names on the continent map (note it during P9), offset labels below the name; otherwise center them. Test at both map sizes.

**Instances**

- A data provider with one icon pin template (the game's `Dungeon` or `Raid` atlas, P41); the pin's `OnMouseEnter` shows a tooltip with name, kind and level range. The pin reacts to the mouse moving over it but not to clicks, so clicks still reach the map (step 5.6, P59).
- *Built 2026-11-22 (step 5.6, `notes/spec-5.6-instances.md`, P60):* `Modules/Instances.lua` with `LodestarInstancePinTemplate` (`Pins.xml`) and `LodestarInstancePinMixin` (`Pins.lua`). The template has an `OnLoad` script only: for a pin with mouse motion on, `AcquirePin` asserts the pin has no `OnEnter`/`OnLeave` and sets its own, which call the mixin's `OnMouseEnter`/`OnMouseLeave` (P60). Markers are 24 x 24 on the small map (20 at first, 24 since 2026-12-02) and 32 x 32 on the maximized one (28 in P60, 32 after a trial on 2026-11-22; 34 was too much), so the module redraws on `WorldMapMaximized`/`WorldMapMinimized` (P42). The tooltip (`GameTooltip`) starts with the entrance map's name as its title, since `GameTooltip` draws line 1 in a larger font, then one line per instance: name in white, the range colored per end and the kind (`Logic.FormatInstanceDetail`). `/ls reveal` (session only, `ns.reveal`) shows every entrance with a position. Markers drew under the threat pins until 2026-12-20; see the frame level note below. Since step 5.7 the pins have no tab, and the entrances the tabs covered are readable (P62 check 5); a few markers still touch a skull's edge (Ahn'Qiraj, the Deadmines, Swamp of Sorrows), left to a pin placement pass.
- *Frame level (2026-12-20, P72-P73):* the map sets each pin's frame level from its level type at every acquire, and a pin with no type gets `PIN_FRAME_LEVEL_DEFAULT` (2000). On zone maps the explored-area art (`MapExplorationPinTemplate`, 2002) and the other full-map layers (fog of war 2006, quest and scenario areas 2007-2008, highlight 2009) sit above that, so explored areas painted over the markers. The instance pin's `OnLoad` now calls `UseFrameLevelType("PIN_FRAME_LEVEL_DUNGEON_ENTRANCE")` (2015), the level the map keeps for dungeon entrances. The threat pins keep the default level, so where a marker and a skull touch on a continent map the marker now draws on top. Kept on purpose (user, 2026-12-20): a door is a precise spot, a skull marks a whole zone; the pin placement pass moves touching pins apart anyway.
- In `RefreshAllData`, if the current map is a continent or a zone, then for each discovered entry in `ns.Instances` (see "Discovery"; every entry while the debug switch is on):
  - If `entry.map` is the current map, place the pin at `entry.x, entry.y` as is.
  - Otherwise, if `ns.GetZoneRect(entry.map, currentMapID)` returns a rectangle, place the pin at `Logic.ProjectToParent(minX, maxX, minY, maxY, entry.x, entry.y)` using that rectangle.
  - Otherwise, skip the entry: its zone is not on this map.
- Entrances sharing a position become one marker whose tooltip lists every instance behind it, one line each in data order (decided 2026-11-15, replacing a slight offset per marker: five icons on Blackrock Mountain were hard to hover). The raid icon shows only when every instance behind the door is a raid; Blackrock Mountain shows the dungeon icon.

**Tooltip**

Classic Era maps do not show a tooltip when hovering a zone, only a one-line name label at the top of the map, so Lodestar shows its own tooltip instead of extending Blizzard's.

- **Where:** continent maps only. On zone maps the whole map is one zone, and instance pins already have their own tooltips.
- **Finding the hovered zone:** on each map tick (see "Map tick" in Architecture), read the cursor with `WorldMapFrame.ScrollContainer:GetNormalizedCursorPosition()` and ask `C_Map.GetMapInfoAtPosition(currentMapID, x, y)`. Only redraw the tooltip when the hovered zone changes, so the tooltip is not rebuilt ten times a second.
- **Tooltip frame:** its own frame, `LodestarTooltip`, made with `CreateFrame("GameTooltip", "LodestarTooltip", UIParent, "GameTooltipTemplate")` and anchored to the cursor. It is separate from `GameTooltip`, so it never fights Blizzard or other addons over the shared tooltip. Instance pins keep using `GameTooltip`; while any pin on the map shows `GameTooltip` (its owner is inside `WorldMapFrame`: our instance pins, Blizzard's or another addon's), `LodestarTooltip` hides (2026-11-29).
- **Contents:**
  1. Zone name (from `C_Map.GetMapInfo`), with the game's Alliance or Horde icon at its right, top right of the tooltip (2026-11-29); for Contested both icons with a thin divider (2026-12-02), none while the faction is `""`.
  2. `Levels min-max`, each end colored as in "Difficulty colors"; `No level data` in grey when no source has a range.
  3. Faction: Alliance (blue), Horde (red) or Contested (white: yellow would read as a difficulty color, 2026-11-29).
  4. Explored areas (2026-12-16, step 5.8): `Explored 8/14` in white, `Explored` in green once every area is done; a count only, never the names of missing areas. Left out for cities.
  5. After a thin grey separator line (2026-11-29), instances in the zone (the entries of `ns.Instances` whose `map` equals the hovered zone's uiMapID, plus those of the city inside it: capitals have only a small hover area of their own on the continent, P61, so Dun Morogh lists Hall of Thanes; a city's own tooltip lists its own entrance), one line each with name, colored range and kind; the section is left out when there are none, and also when the character has not entered the zone yet, so an unvisited zone does not reveal how many instances it holds *(Claude's call)*.
- **Hide** when the cursor leaves the map canvas, moves over a part of the continent with no zone, or the map closes.
- Uses the same `ns.GetZoneInfo` lookup as ZoneLabels, so there is no second source of truth.
- *Built 2026-12-02 (step 5.7, `notes/spec-5.7-skull-pins-tooltip.md`, P61-P62):* `Modules/Tooltip.lua`. `LodestarTooltip` and one separator texture are created when the module loads; the map tick hides the tooltip unless the map is a continent, the cursor is over `WorldMapFrame.ScrollContainer` (`IsMouseOver`, so the quest log, title bar and continent selection hide it), no map pin shows `GameTooltip` (owner found by walking `GetParent` up to `WorldMapFrame`) and `GetMapInfoAtPosition` finds a zone or city. The tooltip is rebuilt when the hovered map changes, when `/ls reveal` changes and on `PLAYER_LEVEL_UP`; a `WorldMapFrame:HookScript("OnHide")` hides it when the map closes, since the tick stops with the map. Details as built:
  - **Lines:** the name as a double line with the faction icon on the right (`Logic.FactionIconMarkup`): the portrait's atlases `UI-HUD-UnitFrame-SmallCircle-Alliance`/`-Horde`, 20 high and 18 wide (the atlas ratio, P61 check 7), drawn 5 px right of their box so the emblems' empty margins do not widen the padding; Contested shows both, with a thin light grey divider between them (an inline 1-pixel texture, P61 check 8). Then `Levels` (`Logic.FormatLevelsLine`, left out for cities), the faction in `Logic.FactionColor` (left out while `""`), and the instances of `Logic.InstancesOfZone`.
  - **Explored** (built 2026-12-16, step 5.8, `notes/spec-5.8-tooltip-explored.md`, P68-P69): counts the finished areas of the zone's "Explore" achievement with `GetAchievementNumCriteria` and `GetAchievementCriteriaInfo`, formatted by `Logic.FormatExploredLine`. The areas are per character; the achievement's own completed flag is shared across the account and is never used. Counted when the tooltip is built, so a discovery shows the next time the zone is hovered.
  - **Entered:** the instance section shows once `ns.IsZoneEntered` (in `Core.lua`, shared with the Instances module) is true for the zone, or for a city the zone around it, or with `/ls reveal` on.
  - **Separator:** a 1-pixel `SetColorTexture(1, 1, 1, 0.3)` texture anchored from the empty double line's left text to its right text, so it spans the tooltip at the text padding; hidden at every rebuild, since `ClearLines` does not know about it (P61 check 6).
  - **Width and background:** a minimum width of 160 (`MIN_WIDTH`); the template's center image is translucent, so after every `Show` it is replaced by a white color texture at 0.95 alpha (`BG_ALPHA`), which keeps the template's tint (P62 check 10). Only `LodestarTooltip` changes; the instance markers' `GameTooltip` keeps the game's look.

**ThreatOverlay** (MVP since 2026-10-24; reasoning in `notes/brainstorm-2026-10-24-map-ux.md`)

*Decided 2026-11-22 (after P60, to build with the Tooltip step) and built 2026-12-02 (step 5.7, P62): the threat pin becomes the skull and disc only, without the range tab, on both maps. The range and the other details come from the zone Tooltip, which shows when the cursor is anywhere over the zone, the skull included; the threat pins stay mouse-free and get no tooltip of their own. This reverses the 2026-11-09 reason for the tab ("the numbers always explain the color"): the color answers "can I go there?" at a glance, the numbers are for planning and can wait for a hover. It also clears most entrances the tabs covered (P60 check 6). The pin and its range must not ship before the Tooltip, or ranges show nowhere; they shipped together. The "Look" below describes the pin as redrawn in art pass 1 (2026-12-08).*

- **What** (decided 2026-11-07, replacing zone tints): a marker on each zone listed in the `neighbors` of the player's current zone, on the small continent map only. The maximized map has none; its ZoneLabels show every zone (since step 5.5 with the same pin in a larger size). It follows map size through the same `WorldMapMaximized`/`WorldMapMinimized` events as ZoneLabels (P42). Hovering a zone still opens the Tooltip for details. Behavior rules (decided 2026-11-08, color revised 2026-11-09): the color is the zone's fit level (see "Difficulty colors"), which equals `min` for any zone above the player (from 2026-11-09 until step 5.7 a tab showed the range `min-max` beside it; since then the Tooltip does); the player's own zone gets no marker, since Blizzard's arrow marks it and the Tooltip gives its range; a city counts as the zone around it, with no special case (in Stormwind the markers are Elwynn's neighbors, and Elwynn itself has none; Darnassus shows nothing, as Teldrassil has no land neighbors), which needs a city-to-zone link in the zone table; nothing is drawn when the player's zone is not on the continent shown (in a dungeon, on Zephras Isle, or browsing the other continent), so an empty small map means "away"; unexplored neighbors are marked too, since ranges are safety information known from the start (brainstorm 2026-10-24); markers recolor on `PLAYER_LEVEL_UP`.
- **Look** (art pass 1, approved 2026-12-08 after 12 rounds of mockups on real screenshots, P66; `notes/spec-art-threat-pin.md`, "The approved pin"): a painted skull alone, no plate or disc, so it sits with the game's own painted icons (instance rings, city houses, the quest `?`). The skull raid marker is the reference for its idea (P67), redrawn, not traced: a round dome with small temple wings, angry eyes under a sloped brow, a triangular nose, three tooth gaps and a jaw that flares a little. Bone stained 60% toward the zone's fit color (see "Difficulty colors"; the colors stay the client's), painted depth with light from the top left, a 1 px warm ink outline and a soft drop shadow.
  *(Before art pass 1: from 2026-11-07 a flat skull in the fit color on a dark disc with a fit-colored outline, the plate giving every color the same contrast on the parchment (P51); from 2026-11-09 to 2026-12-02 a dark tab under the disc held the range `min-max`, sliced so it grew with the text, P57. Next to the native icons it looked flat, loud and too big.)*
- **Two sizes, one mixin** (`LodestarThreatPinMixin`, `Pins.lua`; `OnAcquired(min, max, x, y)` sets the fit color and position). Small map, `LodestarThreatPinTemplate`: skull 15 UI units (27 px at the user's scale, P65), between the instance ring and the quest `?`. Maximized map, `LodestarThreatPinLargeTemplate`: 17 units (31 px). Each size has its own textures, drawn one texture pixel per screen pixel, so the edges stay crisp; zoomed in they grow up to 1.2 and stay clean (P66).
- **Art:** our own textures, drawn and exported by `scripts/make_marker_art.py` (from the approved drawing in `scripts/art_directions.py`). The color is bone plus a share of the fit color, which one texture tinted by `SetVertexColor` (a multiply) cannot draw, so each size ships as two 64x64 layers: `threat-bone-<size>` (ARTWORK, pre-colored: outline, shadow, holes and the bone's untinted part) under `threat-tint-<size>` (OVERLAY, white, its alpha the fit color's share, tinted with `GetQuestDifficultyColor` in `OnAcquired`). Recombined in the five client colors they match the approved drawing within 2 of 255. How Lodestar art is made from now on: the `lodestar-art` skill (`.claude/skills/lodestar-art/`, with its style bible).
- **Position:** the zone's `labelX, labelY`, shared with ZoneLabels (see "Label anchors"). No automatic point is right everywhere: the hover-area grid's deepest point suits inland zones and drifts toward the sea on coasts, the rectangle center does the opposite, so every zone gets a hand-set point.
- **Why not zone tints** (P45-P51): Blizzard's highlight art can be fetched but not tinted, by blending or as a mask (P45, P48); grid masks from hover areas cover sea and overlap neighbors (P50); masks traced from the highlight art fit better but stay at the precision of Blizzard's own hover glow, which also bleeds past the borders (P51). Tints also clash with the map's painted greens and oranges. The tools from those tests stay in `scripts/` (`make_masks.py`, `trace_masks.py`).
- Pins come from `Pins.xml` as for the other overlays; one pin per marked zone, nothing created per refresh.

**Waypoints (v2)**

- Right-click on the map drops a pin stored in `LodestarDB.waypoints`.
- `/way x y [note]` adds a pin on the current map; `/way clear` removes pins on it.
- Pins are drawn by a data provider, like the other overlays.

**Combat and taint.** The addon touches only the map frame and its own frames, never secure action buttons, and follows the "No taint" rule in Architecture, so combat lockdown should not affect it. Verify in game with P14 and P15.

## Quest tracking (v2, proposed 2026-11-18)

**On hold (decided 2026-12-03).** The user already relies on the DungeonJournal addon for quests tied to dungeons, so that part (quest lists in the instance and zone tooltips, chains into dungeons, step 6) is dropped: Lodestar would only replicate it. Questie also does much of the remaining quest tracking, so the user is playing with Questie for a while before reassessing whether anything is left that only Lodestar should do (a candidate: per-zone counts of available quests on continent maps, if Questie does not already show them). If nothing is, M7 leaves the roadmap. The proposal below is kept as written until then.

**Why.** At higher levels, many quests, dungeon quests above all, sit at the end of long chains that start at much lower levels, often in another zone. The zone labels answer "where should I be?"; quest tracking answers "what have I done, what is open, and what am I missing?". Questie covers part of this, but Lodestar runs alone (see Non-goals) and the behavior here is tailored: the map's scope sets the detail, and chains are first-class.

**What the user decided (2026-11-18)**

- **Every quest, regardless of the player's level.** Quests above the player are shown as locked with the reason, not hidden, so a chain can be planned before it opens. Only quests the character can never take (other faction, race or class) are left out.
- **Detail follows what the map shows, not which window shows it**, the same rule as the zone labels. The small map is the windowed world map, which can show a zone or a continent, just like the maximized one:

| Map shows | Small (windowed) | Maximized |
| --- | --- | --- |
| World (both continents) | nothing | nothing |
| Continent | per-zone badge, compact: an icon and the number of available quests; the full counts in the tooltip | per-zone badge, full: for example "8 available · 2 chain starts" |
| Zone | a pin per quest giver in that zone | a pin per quest giver in that zone |

- **Same content on both sizes; only density changes.** The small map has about half the pixels, so badges are compact there and pins scale with the canvas (`SetScalingLimits`), as Blizzard's own pins do.
- **No minimap.** The "No minimap changes" non-goal still holds.

**Quest states** (Claude's proposal). Each quest the character can take is in one of four states, worked out by a pure function `Logic.QuestState(quest, ctx)` with unit tests, where `ctx` holds the player's level, the completed-quest set and the quest log:

| State | When | Look |
| --- | --- | --- |
| Available | Not done, not in the log, every prerequisite done, player level at or above the quest's minimum | Pin in the quest's difficulty color (see "Difficulty colors") |
| In the log | In the quest log | Distinct pin (for example a "?" shape), so it is not confused with a new quest |
| Locked | A prerequisite is missing, or the player is below the minimum level | Grey pin with a padlock; the tooltip names the reason ("Requires level 28" or "Requires: *quest name*") |
| Completed | Turned in | Dimmed pin with a check mark (decided 2026-11-18); a toggle hides completed quests |

Completed and locked pins are both muted, so they differ by shape (check mark or padlock), not only by color; the exact look is chosen from mockups in the step spec. *(Claude's call.)*

A quest made unavailable by a mutually exclusive one (breadcrumbs, class or faction choices) counts as completed for the chain logic and is never shown.

**Chains** (Claude's proposal). The quest table is a dependency graph, like targets in a build system. `Logic.ChainRoots(questID, ctx)`, pure and unit tested, walks the prerequisites backwards from a target quest and returns the first quests not yet done: the ones the player can act on now, or the earliest locked ones. Uses:

- **Instance markers and the zone tooltip** list the quests tied to each instance, with their state, so "what do I need before Scarlet Monastery?" is answered on the map that already shows the entrance.
- **Chain starts** count in the continent badges, so a low-level zone that still holds the start of a high-level chain stands out.
- **The pin tooltip** shows the quest's place in its chain ("Step 2 of 5, leads to *The Defias Brotherhood*").

**Data** (decided 2026-11-18). The client reports what the character has done, but not which quests exist, who gives them, where, or what they require; that is static data, as for zones and instances.

- **A seam between data and logic.** `Logic.QuestState`, `Logic.ChainRoots` and the QuestMap module work only on the neutral quest record below. A source adapter, `ns.QuestSource`, fills it (functions such as `Get(questID)` and `ForZone(uiMapID)`; exact names in the step spec). Like a platform layer in an engine: changing the source means writing one adapter, not touching the logic or the module.
- **First source: QuestieDB** ([github.com/Questie/QuestieDB](https://github.com/Questie/QuestieDB)), a data-only addon split out of Questie in September 2026, with a public API for other addons (`LibQuestieDB` and the `QuestDB`, `NpcDB` globals) and a contract version. It is installed next to Lodestar and declared with `## OptionalDeps: QuestieDB`. Lodestar ships none of its data, so QuestieDB's unclear license (see below) is never copied into this repo. Without QuestieDB, QuestMap stays off and says why; the rest of Lodestar is unaffected.
- **QuestieDB's coverage** (read from its repo on 2026-11-18; it changes fast): about 4,200 vanilla quests, with coordinates converted to Forever's maps on the assumption that nothing moved; about 750 Forever records (new or changed quests) from a data snapshot, with gaps its own docs list: about 626 quests without race restrictions (Forever's new races), a few broken quest-giver links, partial map coverage, and moved content not detected.
- **Handling the gaps:** a quest with no race restriction counts as "unknown" and is shown, since hiding a quest the player can take is worse than showing one they cannot. The completed-quest API stays the truth for completion, and the validator command (Steps) checks QuestieDB against the game while playing.
- **Later source, if needed: our own table** (`Data/Quests.lua`, the same record), built by an offline script from CMaNGOS classic-db (GPLv3, which means moving Lodestar to GPLv3), with spawn points converted to map positions using each zone's world bounds read in game (`C_Map.GetWorldPosFromMapPos`, to probe), and the Forever delta from the validator. Built only if QuestieDB hurts (breaking changes, memory, gaps) or to own the data.

The neutral quest record:

```lua
ns.Quests = {
  -- [questID] = { name, level, min, faction, start = { map, x, y }, pre = { questIDs, all needed },
  --               preAny = { questIDs, one is enough }, excl = { questIDs }, instance = "name" }
}
```

- Keyed by quest ID, the client's own identifier, as zones are keyed by uiMapID.
- `start.map` is the zone's uiMapID and `x, y` are normalized on that zone's map, the same convention as `Instances.lua`; continent positions are projected at runtime with `Logic.ProjectToParent`.
- English names, as for instances (no localization).
- In our own table, rows carry the same source comments as the other tables (`-- vanilla, unverified`, `-- verified YYYY-MM-DD`, `-- forever, YYYY-MM-DD`).
- **Licensing:** Questie and QuestieDB are not clean sources to copy from: their `LICENSE.md` files (checked 2026-11-18) say the projects never had a proper license, ask others to treat them as "all rights reserved" when in doubt, and let forks copy under GPLv3 while warning that not every historic contributor has agreed. Reading QuestieDB at runtime avoids copying; Lodestar stays MIT unless our own CMaNGOS table is built.
- **Size.** QuestieDB carries NPCs, items, objects and locales as well as quests, so its memory cost is probed before relying on it. Our own table, if built, would hold quests only and start inside the addon; it would move to a load-on-demand addon only if a probe measured a real cost.

**Module.** `QuestMap`, a data provider like the other overlays, with a quest pin template in `Pins.xml` and a badge pin for continent maps. Badges sit by the zone's `labelX, labelY`, next to the zone's threat pin when it has one; the exact offset is for the step spec. It refreshes on `QUEST_TURNED_IN`, `QUEST_ACCEPTED`, `QUEST_REMOVED` and `PLAYER_LEVEL_UP` (names to confirm) when the map is shown, and otherwise waits for the next map open, like ZoneLabels.

**Probes** (to be numbered in the step spec; evidence rule). Forever's UI is Mainline (P36), so check both the Classic and the Mainline name of each quest API.

1. **Completed quests:** `GetQuestsCompleted`, `C_QuestLog.IsQuestFlaggedCompleted(questID)`, `C_QuestLog.GetAllCompletedQuestIDs`; which exist, and whether they answer right after login.
2. **Quest log:** `GetNumQuestLogEntries` and `GetQuestLogTitle` (Classic; does it return the quest ID?) or `C_QuestLog.GetNumQuestLogEntries` and `C_QuestLog.GetInfo` (Mainline).
3. **Events:** `QUEST_ACCEPTED`, `QUEST_TURNED_IN`, `QUEST_REMOVED`, `QUEST_LOG_UPDATE`, `QUEST_DETAIL`; which fire and with which arguments.
4. **Quest dialog:** `GetQuestID()` while a quest dialog is open, for the in-game collection command.
5. **Character:** `UnitFactionGroup`, `UnitRace`, `UnitClass`, for the faction, race and class filters.
6. **Native markers:** whether Forever's map already shows quest givers or quest areas (as P9 did for zone levels), to avoid duplicating a native feature.
7. **Cost:** `UpdateAddOnMemoryUsage` and `GetAddOnMemoryUsage` with and without QuestieDB loaded.
8. **QuestieDB:** it loads on Forever with its Forever data, its contract version, and a lookup of one known quest through `QuestDB`. Its API is addon code we can read, but how it behaves on Forever is still checked in game.
9. **Quest IDs:** after turning in an early quest, its vanilla ID appears in the completed-quest list (Forever kept vanilla IDs).

**Steps** (milestone M7)

1. The probes above.
2. The `ns.QuestSource` seam and the QuestieDB adapter, checked on one chain into a dungeon (Westfall and the Deadmines is a good fit: the Defias chain ends inside the instance). The adapter's mapping from QuestieDB's fields to the neutral record is a pure function in `Logic.lua`, unit tested with a few recorded rows.
3. `Logic.QuestState` and `Logic.ChainRoots` with unit tests.
4. Quest pins on zone maps.
5. Continent badges, compact and full.
6. Quest lists in the instance and zone tooltips.
7. The validator command: when a quest dialog opens, log the quest ID and the player's position and compare them with the source; mismatches are worth reporting upstream to QuestieDB.

**Open questions**

- [ ] **Discovery.** "Facts are earned by discovery" holds back a zone's instances until the zone is entered. Do quest pins follow the same rule? A possible middle ground: badges (counts only) show for every zone, pins only for zones the character has entered.
- [ ] **No GPS.** A quest-giver pin is a place, like an entrance marker: the fact a fellow player would share ("the chain starts in Southshore"). Claude reads it as allowed as long as there are no routes, arrows or objective areas; confirm.
- [x] **Completed quests:** **shown as dimmed pins** (decided 2026-11-18), with a toggle to hide them.
- [x] **Data source:** **QuestieDB at runtime first, behind the `ns.QuestSource` seam; our own CMaNGOS table later if needed** (decided 2026-11-18). Lodestar stays MIT for now.

## Settings and slash commands

The MVP has no settings window; everything is a slash command, which is fast to build and easy to test. The command is `/ls`, with `/lodestar` as a longer alias.

| Command | Effect |
| --- | --- |
| `/ls` | Print the command list |
| `/ls toggle <module>` | Enable or disable a module (`ZoneLabels`, `ThreatOverlay`, `Instances`, `Tooltip`). Takes effect immediately: the core calls the module's `OnDisable` or `OnEnable`, which removes or adds its data provider and map tick subscription. The choice is saved in `LodestarDB.modules`; no `/reload` needed |
| `/ls zone <mapID\|here> <min> <max>` | Save a level-range override for a zone. `here` means the map currently shown on the world map frame (or the player's zone when the map is closed), so IDs do not have to be looked up |
| `/ls zone <mapID\|here> reset` | Remove that zone's override, so the client or table value applies again |
| `/ls overrides` | List every saved override with the client's and the table's value next to it, to spot overrides that are no longer needed |
| `/ls dump` | Print the current map's ID, name and child zones. For each zone, print the level range from `C_Map.GetMapLevels` and from `Zones.lua` side by side, flagging any mismatch or missing row. For each zone missing from `Zones.lua`, also print a ready-made Lua row, for example `[1440] = { min = 20, max = 30, faction = "", kind = "zone" },  -- Ashenvale, forever, 2026-10-14`, with the range from the client when it has one (otherwise `min` and `max` are left out), the faction left blank to fill in, and the zone name in the comment. The map is the one shown in the world map when it is open, otherwise the player's map; a zone map (such as Zephras Isle) also gets a row for itself |
| `/ls debug` | Toggle verbose logging to the chat frame. When turned on, also prints which modules are enabled and whether the map tick is running |
| `/ls probe` | Run the design probes that can be run from code (P1-P6 and P8) and print a pass, fail or value line for each |
| `/ls probe hover` | P7: report the zone under the cursor. Meant to be bound to a key through a macro, so the cursor can stay on the map |
| `/ls copy` | Open the copy window with the output of the last `/ls` command |
| `/ls log clear` | Empty `LodestarDB.log` |
| `/ls dev` | Toggle dev mode until `/reload`: dev commands run and `/ls` lists every command. Not listed in a release build (see below) |
| `/way x y [note]` | Add a waypoint on the current map (v2) |

**Player and dev commands** *(decided 2026-11-26, `notes/spec-release-pipeline.md`)*. Release builds list and run only `toggle`, `copy` and `log clear`; the rest are dev commands. Dev mode is always on in the unpackaged copy (a packager `--@debug@` block) and can be turned on in a release with `/ls dev`, which is not listed, toggles, and lasts until `/reload`, so a tester can help chase a bug; while it is on, `/ls` lists every command. `/ls debug` stays a separate switch for verbose logging, and is a dev command.

`/ls dump` is the most important command early on: it is how the seeded zone table gets checked against the game, and how new zones get added. A real options panel is a v2 task.

**Getting output out of the game.** WoW's chat window does not let you select or copy text, so every command that produces output for later use (`/ls probe`, `/ls dump`, `/ls overrides`, and errors caught by the safe-call wrapper) also sends it to two places:

1. **The log in SavedVariables.** Each output is appended to `LodestarDB.log` with a timestamp and the command that produced it, keeping the last 50 entries. The game writes SavedVariables to disk on `/reload` and on logout, to `WTF/Account/<ACCOUNT>/SavedVariables/Lodestar.lua` in the game folder, where Claude Code can read it directly. This is the route for big outputs: probes and dumps.
2. **The copy window.** `/ls copy` opens a small movable frame with a multi-line edit box holding the last output, already selected, so Ctrl+C copies it. Escape closes it. It is created on first use and is the quick route for one-off checks.

In code, a command collects its output as a list of lines and hands it over once with `ns.Emit(command, lines)`, which prints the lines, appends the log entry (the trim to 50 is the pure `Logic.AppendLog`) and keeps the entry as the last output for `/ls copy`; `ns.SafeCall` records caught errors the same way, without printing them twice.

Two cautions. The game reads SavedVariables at login and overwrites the file at logout, so the file must never be edited while the game runs; Claude Code only reads it. And the probe code lives in its own file (`Debug.lua`) that depends on nothing but the namespace, so `/ls probe` works on the very first build, before any module exists.

## Beta verification checklist

Run these probes in the Forever beta while it is open (until Oct 21, 2026), or on the live client afterwards, and record the raw output in `notes/beta-probes.md` in the repo so the coding session can read it. Before the addon exists, run P1-P9 as the `/dump` commands below and take screenshots, which Claude Code can read; from M2 on, `/ls probe` runs the same checks and writes them to the SavedVariables log (see "Getting output out of the game"), and Claude Code copies them into `notes/beta-probes.md`. Most items need no travel: they run from the world map or from wherever the character stands.

**Setup:** turn on Lua errors with `/console scriptErrors 1` before anything else.

Probes are numbered `P1`, `P2` and so on; the "Checks" column links each one to the assumption (`A1`-`A8`) in "Target client and API assumptions" that it verifies.

**Design probes.** Run these first; they need no addon and no travel, and a failure changes the design.

| # | Checks | Probe |
| --- | --- | --- |
| P1 | A1 | Record the interface number: `/dump (select(4, GetBuildInfo()))`, and use it in the `.toc` |
| P2 | A2 | Confirm `C_Map` exists: `/dump C_Map ~= nil`, then `/dump C_Map.GetMapInfo(C_Map.GetBestMapForUnit("player"))` and `/dump Enum.UIMapType` (map type numbers used to tell world, continent and zone maps apart) |
| P3 | A3 | Check the map canvas: `/dump WorldMapFrame.AddDataProvider, WorldMapFrame.AcquirePin, MapCanvasPinMixin ~= nil`; all three should be non-nil. Then open the map, run `/fstack`, and note the frame names under `WorldMapFrame` |
| P4 | A3 | Check whether the map is loaded at login: right after `/reload`, before opening the map, run `/dump WorldMapFrame ~= nil` |
| P5 | A4 | On each continent map, run `/dump C_Map.GetMapChildrenInfo(<continentID>, 3)` to list its zones, then `/dump C_Map.GetMapRectOnMap(<zoneID>, <continentID>)` for one zone, and check that the four numbers fall between 0 and 1 and match where the zone sits on the map |
| P6 | A7 | Check for client level data: `/dump C_Map.GetMapLevels ~= nil`, then `/dump C_Map.GetMapLevels(1429)` (not `f and f(...)`, which keeps only the first return value). Four zeros mean no data. If it returns ranges, compare a few zones against what the game shows elsewhere (quest levels, mob levels) before trusting it |
| P7 | A8 | Check zone hover: make a macro `/dump C_Map.GetMapInfoAtPosition(WorldMapFrame:GetMapID(), WorldMapFrame.ScrollContainer:GetNormalizedCursorPosition())`, bind it to a key, open a continent map, hover a zone and press the key; it should print that zone's info. Also note what Blizzard shows on hover (name label, tooltip, or nothing) |
| P8 | none (colors) | Check the difficulty-color functions: `/dump GetQuestDifficultyColor ~= nil, GetQuestGreenRange ~= nil`, then `/dump GetQuestGreenRange()` if it exists, then `/dump GetQuestDifficultyColor(UnitLevel("player") + 3)` (expect orange) |
| P9 | A6 | Check whether Blizzard's map already shows zone levels |

**Data probes.** These need the M2 skeleton (`/ls dump`) loaded; they check and fill the seeded tables.

| # | Checks | Probe |
| --- | --- | --- |
| P10 | A5 | Compare zone IDs against the seeded table: run `/ls dump` on each continent map (no travel needed). Note zones missing from the table, including the new ones (Mount Hyjal, Riverglades, Shen'dralas), and IDs that differ from vanilla. Zephras Isle is not on a continent: run `/ls dump` while standing on the island, where the map opens on it |
| P11 | data | Record level ranges only where they differ from the seeded table, or where `GetMapLevels` is missing; expanded zones may differ from vanilla |
| P12 | data | Record entrance positions for new dungeons and raids (Hall of Thanes and any others) by standing at the entrance and running `/dump C_Map.GetBestMapForUnit("player"), C_Map.GetPlayerMapPosition(C_Map.GetBestMapForUnit("player"), "player"):GetXY()`. If the map ID is not the zone (check with `/dump C_Map.GetMapInfo(<id>).mapType`, which should be 3), use the zone map's cursor position instead. Spot-check two or three vanilla entrances against the seeded coordinates, and travel to others only if those disagree |

**Other probes.** These check v2 options and behavior in combat. P14 and P15 only mean something once the overlays exist (M4), and are repeated at M5.

| # | Checks | Probe |
| --- | --- | --- |
| P13 | v2 | Check for an exploration API: `/dump C_MapExplorationInfo` |
| P14 | taint | Open the map in combat and confirm no errors appear |
| P15 | taint | Run `/console taintLog 1` and `/reload`. With Lodestar enabled, open and close the map in combat, then use an action bar ability while still in combat. Confirm chat shows no "Interface action failed because of an AddOn" message, and that `Logs/taint.log` (in the game folder, written on logout or `/reload`) has no lines blaming Lodestar. Turn logging off afterwards with `/console taintLog 0` |

**API probes.** These need no addon and should run before M2, while the beta is open; they confirm the globals and widget features the code will use (evidence rule). The exact commands are in `notes/beta-probes.md`.

| # | Checks | Probe |
| --- | --- | --- |
| P16 | M2 APIs | `CreateFrame`, `hooksecurefunc`, `UIParent`, `DEFAULT_CHAT_FRAME`, `UISpecialFrames`, `SlashCmdList`, `time`, `date`, `GetTime`; an event frame with `RegisterEvent` and `SetScript`; `HookScript` on the map's `OnShow`/`OnHide` and `hooksecurefunc` on `OnMapChanged`; a colored chat line; a test slash command (and that `/ls` and `/lodestar` are free); the copy window pieces (multi-line `EditBox`, `UIPanelScrollFrameTemplate`, `BasicFrameTemplateWithInset`, `BackdropTemplate`) |
| P17 | M4-M5 APIs | `CreateFromMixins`, `Mixin`, `MapCanvasDataProviderMixin`, `WorldMapFrame.RemoveDataProvider` and `RemoveAllPinsByTemplate`, `GameTooltip`, the pin methods `SetPosition` and `SetScalingLimits`, `C_Map.GetPlayerMapPosition`, and a tooltip made from `GameTooltipTemplate` |

Copy the tables into `notes/beta-probes.md` and tick each probe there as it is done, next to its raw output.

## Development workflow

Claude Code with the Zed editor is a good fit: an addon is plain text with no build step, so the loop is short. The one limit is that Claude Code cannot run the game, so you are the test harness. The workflow below is designed around that.

**Dev environment setup (milestone M1)**

Everything here is Windows, needs no installer, and keeps the tools out of git.

1. **Repo.** Clone the GitHub repo (created with the MIT `LICENSE`) or `git init` and add it as the remote, with a `.gitignore` containing `tools/`.
2. **Game link.** Create a junction so the game loads the addon straight from the repo: in PowerShell, `New-Item -ItemType Junction -Path "<WoW folder>\<Forever folder>\Interface\AddOns\Lodestar" -Target "D:\DEV\wow-lodestar"`. The junction must be named `Lodestar`, matching the `.toc` name. Record the exact game folder path in `notes/environment.md`, because the SavedVariables path depends on it too.
3. **Lua 5.1.** Download the Windows 64-bit binaries of Lua 5.1.5 from LuaBinaries and unzip them to `tools/lua/`. This is the same Lua version the game runs, so anything that works in the tests behaves the same in game.
4. **luacheck.** Download the standalone `luacheck.exe` from the luacheck GitHub releases into `tools/`. No LuaRocks needed.
5. **`.luacheckrc`.** In the repo root:

   ```lua
   std = "lua51"
   max_line_length = false
   exclude_files = { "tools/**" }
   -- Globals Lodestar writes (see the "One namespace" rule)
   globals = {
     "LodestarDB", "SLASH_LODESTAR1", "SLASH_LODESTAR2", "SlashCmdList",
     "LodestarTooltip", "LodestarCopyFrame",
     -- one line per pin mixin, e.g. "LodestarZoneLabelPinMixin",
   }
   -- WoW API the addon reads. Only APIs confirmed in notes/beta-probes.md (evidence rule);
   -- add each one here when a probe confirms it.
   read_globals = {
     "GetBuildInfo", "C_Map", "Enum", "WorldMapFrame", "MapCanvasPinMixin",
     "GetQuestDifficultyColor", "UnitLevel",
   }
   files["tests/**"] = { globals = { "describe", "it" } }  -- harness helpers
   ```

   This is the starting list from P1-P9. The API probes P16 (M2: frames, events, hooks, chat, slash commands, copy window) and P17 (M4-M5: mixins, data provider, pins, tooltip) confirmed the rest on 2026-10-13, and those names were added to `.luacheckrc` then. Any API not in the file is unconfirmed, and luacheck flags its use. `GetQuestGreenRange` stays out: P8 found it missing.

6. **Test runner.** `tests/run.lua` is a small harness (about 30 lines) with `describe(name, fn)`, `it(name, fn)` and `assert`-based checks. It loads `Logic.lua` the way the game does, with `assert(loadfile("Logic.lua"))("Lodestar", ns)`, then runs every `tests/*_spec.lua` file and prints passes, failures and a final count, exiting with code 1 on any failure. The spec files use `describe` and `it`, so they could move to `busted` later with almost no changes. A spec may also test a thin WoW-side helper such as `Util.lua` by setting fakes for the few WoW globals it touches (for example a `DEFAULT_CHAT_FRAME` whose `AddMessage` records lines) and loading the file itself; this checks Lodestar's side of the call only, so the in-game probe stays the evidence that the real API behaves.
7. **One check command.** `scripts/check.ps1` (kept in git) runs `tools/luacheck.exe .`, then `tools/lua/lua5.1.exe tests/run.lua`, and stops on the first failure. This is the single command Claude Code runs after every change. Only the downloaded binaries live in the ignored `tools/` folder.
8. **Editor help (Zed).** Install Zed's Lua extension (it runs lua-language-server) and clone Ketho's WoW API annotations, pinned to a tag, into `tools/wow-api`. The language server settings live in `.luarc.json` (Lua 5.1, the annotations folder), indentation in `.editorconfig`, and the check task and Lua tab size in `.zed/`, the only Zed-specific folder. Step-by-step setup: `notes/zed-setup.md`. This gives autocomplete, hover docs and typo warnings for the WoW API. The annotations describe Retail and Classic, not Forever, so a function that autocompletes is still only a candidate: the evidence rule below still decides what can be used, and differences found by probes are noted in `notes/beta-probes.md`.

M1 is done when `scripts/check.ps1` passes on a starter `Logic.lua` with one sample test, a deliberate global in a scratch file makes luacheck fail, the junction shows the repo's files inside the game's `AddOns` folder, and the editor shows WoW API completions in a `.lua` file. (M1 was first done with VS Code; the editor setup moved to Zed on 2026-10-14.)

**The loop**

1. Claude Code edits files and runs `scripts/check.ps1`; thanks to the junction from M1, the game already sees the edits.
2. You run `/reload` in game.
3. Run `/reload` once more after any `/ls` command whose output matters, so the SavedVariables log is written to disk; then tell Claude Code to read it from `WTF/Account/<ACCOUNT>/SavedVariables/Lodestar.lua`. For a quick check, use `/ls copy` and paste instead. For a Lua error outside the safe-call wrapper, a screenshot of the error popup works.
4. Commit when a milestone works.

**Releasing** *(2026-11-28, `notes/spec-release-pipeline.md`)*. Rewrite `CHANGELOG.md` with the new release's entry only (Claude drafts from the commits, you edit), run `scripts/check.ps1`, commit and push. Then tag and push the tag (`git tag v0.2.0`, `git push origin v0.2.0`): the `Release` workflow runs the BigWigs packager, which sets the `.toc` version from the tag, comments out the `--@debug@` block (so dev mode is off), builds `Lodestar-<tag>.zip` and publishes the GitHub Release with `CHANGELOG.md` as its notes. A tag containing `beta` or `alpha` becomes a pre-release. Finally, download the zip (`gh release download <tag>`) and run `scripts/check-package.ps1` on it; if it fails, delete the release (`gh release delete <tag> --cleanup-tag`), fix, and tag again. To test a build in game without touching the repo, follow "Testing a release zip" in `notes/environment.md`. A local dry run with no upload: clone the packager into `tools/packager` and run `release.sh -d -z` from Git Bash (no `zip` there, so check the built folder).

**Keep the game out of the critical path**

- **Pure-logic file.** Put game-independent code (difficulty color, data lookup, override merge, zone-to-parent projection, coordinate formatting) in `Logic.lua` with no WoW calls. It is unit tested outside the game with `tests/run.lua` and a standalone Lua 5.1.
- **Static analysis.** Run `luacheck` with a WoW globals config; it catches accidental globals and typos, which are the most common Lua bug for C++ developers.
- **Evidence rule.** Claude Code must not guess an API. If a function is not confirmed in `notes/beta-probes.md`, it asks you to probe it first.
- **API reference** *(revised 2026-12-20)*. The community mirror of Blizzard's UI source, [Gethe/wow-ui-source](https://github.com/Gethe/wow-ui-source), has a `forever` branch (and `forever_ptr`), kept up to date by a bot from the client's own exported Lua and XML. Read it to learn how Forever's default UI works (map canvas, data providers, pin frame levels, templates) and, in `Blizzard_APIDocumentation`, which C API functions exist and what they take. It is a reading reference, not evidence: it says what to probe and shortens the guesswork, but an API is confirmed only by a probe in `notes/beta-probes.md`, since the snapshot can lag the client and C-side behavior is not in the Lua. The code is Blizzard's: never copy it into the repo.

**Lua for C++ developers**

| C++ habit | Lua reality |
| --- | --- |
| Variables are local by default | Variables are global unless declared `local`; always write `local` |
| `nullptr` | `nil`; only `nil` and `false` are falsy, and `0` is truthy |
| Arrays start at 0 | Tables start at 1; `#t` is the length |
| `!=` | `~=` |
| Classes | Tables, optionally with metatables; modules here are plain tables |
| `namespace` | One table passed to every file via `local addonName, ns = ...` |
| Compile errors | None; mistakes show up at runtime, hence luacheck |

**Suggested `CLAUDE.md` rules**

```markdown
- Lua 5.1 only. Always declare variables `local`. No new globals.
- One shared namespace: `local addonName, ns = ...`.
- Game-independent logic goes in Logic.lua with no WoW API calls.
- Use only APIs listed in notes/beta-probes.md; otherwise ask me to probe.
- Read in-game output from WTF/Account/<ACCOUNT>/SavedVariables/Lodestar.lua; never edit that file.
- Map overlays are data providers with pins from Pins.xml; never create frames or FontStrings inside OnUpdate or per map refresh.
- Never replace or reassign Blizzard functions or fields; use hooksecurefunc or HookScript. SetScript only on our own frames.
- No libraries (Ace3 etc.) without asking.
- After every change run scripts/check.ps1 (luacheck + tests); fix failures before reporting done.
- When an API is confirmed or used, add it to read_globals in .luacheckrc.
```

## Milestones, risks and open questions

There is no hard deadline. The aim is to use the beta (until Oct 21, 2026) for as many probes and tests as possible, and to have the MVP running for launch on Nov 4, 2026 if it fits; anything left over continues on the live client.

**Milestones**

1. **M0, probes:** the design probes P1-P9 are done and their output (screenshots or transcribed values) is saved in `notes/beta-probes.md`. In parallel, outside the game, seed `Zones.lua` and `Instances.lua` from public Classic Era data, every row marked `-- vanilla, unverified`.
2. **M1, dev environment:** git repo, game junction, Lua 5.1, luacheck, `.luacheckrc`, the test runner, `scripts/check.ps1` and the editor setup are done, as described in "Dev environment setup". Can run in parallel with M0.
3. **M2, skeleton:** `.toc`, core, module registry, `Debug.lua` (`/ls probe`, `/ls dump`, the log and `/ls copy`) run in game with no errors, and Claude Code can read the log from the SavedVariables file.
4. **M3, data:** `/ls dump` output is used to check the seeded tables, add the new zones and dungeons, and fix any differences; checked rows are re-marked as verified.
5. **M4, overlays:** ZoneLabels works on the continent maps.
6. **M5, MVP complete:** Instances, Tooltip and ThreatOverlay work (threat markers on the small map, decided 2026-11-07 after P45-P51), ZoneLabels moves to the maximized map with hand-placed anchors (done 2026-11-08, step 5.3), and all seven success criteria in the Overview pass. *(Steps 5.1-5.7 built by 2026-12-02: Instances in 5.6, the Tooltip with skull-only threat pins in 5.7.)*
7. **M6, v2:** waypoints, unexplored areas and map look and feel, in the order the API allows.
8. **M7, quest tracking:** the steps in "Quest tracking", starting with the quest probes and a one-zone data slice. Starts after the MVP (M5); its order against M6 is open. *(On hold since 2026-12-03: dungeon quests dropped for DungeonJournal; the rest reassessed after a while of play with Questie, see "Quest tracking".)*

**Risks**

| Risk | Impact | Mitigation |
| --- | --- | --- |
| Beta ends before all probes and data checks are done | Some rows stay unverified a little longer | Low impact: the tables start from vanilla data, and the remaining checks continue on the live client |
| API differs from the assumptions | Overlay approach needs rework | Design probes P1-P9 first; if `GetMapRectOnMap` is missing, fill `labelX, labelY` by hand for every zone (read off the map's native cursor coordinates while hovering each zone's center) |
| Beta data changes before launch or in later phases | Wrong level ranges | Prefer `C_Map.GetMapLevels` when it exists, so the client stays the source of truth; data-driven tables and user overrides otherwise; re-verify at launch |
| Blizzard ships zone levels natively | Duplicated feature | P9; keep the instance and coordinate features, which are separate |
| Overlay clutter on small maps | Labels overlap zone names or each other | No overlays on the world map; offset below Blizzard's names if it draws them; `labelX, labelY` for problem zones; per-module toggles |

**Open questions**

- [x] Which client language do you play in? **English**, so no locale table is needed (see Non-goals).
- [x] Is this for personal use, or will you publish it on a site such as CurseForge? ~~Personal use; no release on addon sites.~~ **Revised 2026-11-26: released for fun.** Test builds go to friends through GitHub Releases, then CurseForge once the MVP is done; feedback and bugs through GitHub Issues. Dev commands (`/ls probe`, `dump`, `place`, `reveal` and similar) are hidden behind a debug flag in player builds. All art in `Media/` is original; nothing is taken from the game's files, which CurseForge requires. The source is public on GitHub under the **MIT license** (`LICENSE` in the repo root). Seed data taken from Warcraft Wiki is limited to facts (IDs, level ranges, coordinates); no wiki text and no Blizzard UI source is copied into the repo.
- [ ] Should v2 start with waypoints or unexplored-area highlighting?
- [x] Live probes for 2026-10-24's decisions, specified as P43-P47 in `notes/spec-5.0-live-probes.md`: what `C_MapExplorationInfo` returns (answered, P44); whether Blizzard's zone highlight art can be fetched for any zone and tinted (fetched yes, tinted no, P45); whether a texture loads from the addon folder (yes, with alpha, P46). Grid sampling is fast enough to run in one go (P47).
- [x] Is "Best zone for your level" still wanted? **No** (2026-10-24): the colored range labels on the maximized map answer "where on this continent fits me?", and the row was removed from the feature set.
- [ ] Parked until a few weeks of live play: connection points between zones, and which orientation information the map actually fails to give.
- [ ] Quest tracking: the open questions in "Quest tracking", "Open questions" (Discovery, No GPS; completed quests and data source decided 2026-11-18).
