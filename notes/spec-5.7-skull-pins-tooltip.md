# M5 step 5.7: skull-only threat pins and the zone Tooltip

Status: Done 2026-12-02 (P62 passed; the Tooltip's level-up rebuild is left to play, `notes/todo-p62-pending-checks.md`). Written 2026-11-22. Two decisions confirmed by the user the same day: the Tooltip follows the cursor, and the work is split as in step 5.6 (below). The three open questions at the end were answered on 2026-11-29, and P61 passed the same day. Plan: `notes/plan-5.7-skull-pins-tooltip.md`; built through its Phase 3, and the P62 checklist written, on 2026-12-02. Probe numbers reserved: **P61** (API checks, before any code) and **P62** (the step in game).
Design doc reference: "Feature set" (Two map sizes, Discovery), "Difficulty colors", "Tooltip" and "ThreatOverlay" (Module specs, including the 2026-11-22 note), "Map tick" and "No taint" (Architecture).

## What this step is for

Success criterion 4 (zone tooltip) and the 2026-11-22 ThreatOverlay decision, shipped together. The threat pin keeps the answer to "can I go there?" (the fit color) and drops the numbers; hovering anywhere over a zone answers "what is it exactly?" (name, range, faction, instances). The two ship as one step because a pin without its tab and without the Tooltip shows ranges nowhere.

What should be true afterwards, in game:

1. On both continent maps and both map sizes, threat pins are a colored skull on a dark disc, no tab, no range text. Same positions, same colors, same rules for which zones get one as today.
2. Hovering any zone on a continent map, the skull included, shows `LodestarTooltip` at the cursor with the zone's name, level range, faction and (once the zone was entered) its instances. Moving to another zone changes the tooltip; leaving the zones, the map canvas, or closing the map hides it.
3. Hovering an instance marker shows only the marker's own tooltip (`GameTooltip`), never both.
4. No error and no blocked action in combat (P14/P15 style check).
5. Entrances the tabs used to cover (P60 check 6: Shadowfang Keep, Maraudon, the AQ marker, Onyxia's Lair...) are readable.

## Non-goals

- **Zone maps.** No Tooltip there: the whole map is one zone, and Blizzard's area labels already show sub-areas.
- **The world map** (both continents) gets neither pins nor Tooltip, as today.
- **Quest information** in the Tooltip: M7.
- **New art.** The skull and disc textures from step 5.5 stay; only the tab, its edge and its shadow leave.
- **Draw order changes** between instance markers and threat pins: left as is, re-checked in P62 now that the tabs are gone (open since P60).
- **Pin size changes.** Disc 22 small, 30 maximized stay; P62 looks at whether they still read well without the tab, and a change would be its own small follow-up.
- **Zone shapes.** The Tooltip follows Blizzard's hover areas (`GetMapInfoAtPosition`), which spill over sea and borders (P50). Accepted: it matches Blizzard's own hover glow.

## Decisions

### Threat pins

- **One pin, no tab** (design doc ThreatOverlay, 2026-11-22). The pin keeps its skull, disc, disc edge and disc shadow; the `Tab`, `TabEdge`, `ShadowTab` textures and the `Range` font string go. The pin is still anchored at the disc's center, so `labelX, labelY` do not move.
- **Mouse-free, as now.** The pin gets no tooltip of its own; because it ignores the mouse, `GetMapInfoAtPosition` under it still finds the zone, so hovering the skull shows the zone's Tooltip (checked in P61).
- **Still on the same zones:** neighbors only on the small map, every zone on the maximized one; recolor on `PLAYER_LEVEL_UP`. `OnAcquired` still needs `min, max` for the fit color, only no longer prints them.
- The retired textures and the `tab` / `shadowSide` slice values in `ns.ThreatPinStyle` go too, with their art files and the parts of `scripts/make_marker_art.py` that draw them.

### Tooltip: when it shows

- **Where:** continent maps (`mapType` Continent), small and maximized. Not on the world map or zone maps.
- **Which zone:** on each map tick (0.1 s), `WorldMapFrame.ScrollContainer:GetNormalizedCursorPosition()` then `C_Map.GetMapInfoAtPosition(mapID, x, y)` (P7 on the beta, used on live in P50). The Tooltip is rebuilt only when the hovered map ID changes, and once more on `PLAYER_LEVEL_UP` (colors).
- **Hidden** when: no map info under the cursor (sea, edges); the cursor is not over the map canvas (`ScrollContainer:IsMouseOver()`, to confirm in P61: the quest log beside the small map, the title bar, menus over the map); a pin on the map shows `GameTooltip` (instance markers and others, below); the map closes; the module is toggled off; the map changes.
- **Any map tooltip wins** (decided 2026-11-29, replaces an instance-only flag). While `GameTooltip` is shown and its owner sits inside `WorldMapFrame` (walk `GetParent` up from `GameTooltip:GetOwner()`), `LodestarTooltip` hides. This covers our instance markers, Blizzard's own pins and other addons' pins (Questie in M7) with no code per pin type, and the instance pins need no hover flag. Pins that draw their own tooltip frame are not covered; P62 looks for any. P61 check 5.
- **Hovered zone is the player's zone:** shows like any other zone (it has no threat pin, so the Tooltip is the only place its range shows on the small map).
- **Cities** (P61 check 3, decided 2026-11-29): all six capitals have a hover area of their own on the continent, but a small one (Ironforge a few pixels), so the cursor over a painted city mostly finds the zone. Both cases are handled. Over the city's area: the city's name, no range line (cities have none), its faction and its own entrance (the Stockade...). Over the zone: the zone's instances **and those of its city** (the city row's `zone` field in `Data/Zones.lua`), so Dun Morogh lists Hall of Thanes and Durotar lists Ragefire Chasm.

### Tooltip: what it shows

- **Frame:** `LodestarTooltip`, `CreateFrame("GameTooltip", "LodestarTooltip", UIParent, "GameTooltipTemplate")` (P17), created once when the module loads, never per tick. `SetOwner(UIParent, "ANCHOR_CURSOR")` so it follows the mouse (confirmed 2026-11-22; to check in P61 that it moves with the cursor without our help).
- **Lines,** in this order:
  1. The zone's name (`C_Map.GetMapInfo(id).name`), in the tooltip's title font. For an Alliance or Horde zone the line is a double line with the game's faction icon as its right text, inline at 16 px, so the icon sits top right. The icon is the one the player portrait shows (decided 2026-11-29): the atlas `UI-HUD-UnitFrame-SmallCircle-Alliance` or `UI-HUD-UnitFrame-SmallCircle-Horde`, inline as `|A:<atlas>:16:16|a` (P61 check 4). No icon for Contested (the game has none) or `""`.
  2. `Levels 18-34` on one line (decided 2026-11-29), `Levels` in white and each end of the range colored for the player's level (`Logic.FormatLevelRange` with `ns.LevelColorCode`, as the instance tooltip); `No level data` in grey when no source has one (Shen'dralas). Left out for cities.
  3. The faction: `Alliance` in blue, `Horde` in red, `Contested` in white (decided 2026-11-29: yellow would match the difficulty yellow on the line above); left out while the faction is `""` (Forever zones not filled in yet).
  4. The instances, after an empty line with a thin grey separator drawn across it (decided 2026-11-29, see "Separator" below): one line per row of `ns.Instances` whose `map` is the hovered map or, for a zone, a city whose `zone` is that zone (see "Cities"), in data order; name on the left in white, `Logic.FormatInstanceDetail` on the right: the same look as the instance pin tooltip. Rows without `x`/`y` are listed too (design doc Data model). The section is left out when there are none, and when the zone has not been entered (`GetExploredMapTextures(zone)` empty, P44; for a city the zone around it), unless `/ls reveal` is on. An unvisited zone does not tell how many instances it holds.
- **Separator:** one texture on `LodestarTooltip`, created once when the module loads, `SetColorTexture(1, 1, 1, 0.3)` (P50), 1 px tall. Left and right anchored to the tooltip's edges (inset to the text padding), so it spans the tooltip whatever its width; vertically centered on the empty line's font string (`LodestarTooltipTextLeftN`, P17). Shown only with the instance section; hidden at the start of every rebuild, since `ClearLines` does not know about it. P62 checks that it sits centered in the gap.
- **Changed 2026-12-02** after the first look in game (P61 check 7): the faction icon keeps the atlas's ratio (24 wide by 27 high; it was 16 by 16, slightly squashed) and draws 20 high, 18 wide; **Contested shows both icons**, Alliance then Horde, with a thin light grey divider between them, no spaces; every piece of the icon block is drawn 5 px right of its box so the emblems' empty margins do not widen the right padding (P61 check 8). The markup is built by a new tested `Logic.FactionIconMarkup` (user's code), the divider string by the module; the tooltip has a minimum width, `MIN_WIDTH` in the module, tuned in game.
- **One source of truth:** ranges and faction from `ns.GetZoneInfo`, as the pins. The "entered a zone" test moves out of `Modules/Instances.lua` into one shared helper so both modules ask the same question.

### Code split (confirmed 2026-11-22, as in step 5.6)

- **User:** the `Logic.lua` functions and their tests; the `Pins.lua` change (tab removal in `LodestarThreatPinMixin:OnAcquired`).
- **Claude:** `Pins.xml`, the art script and retired files, `Modules/Tooltip.lua`, the shared "entered" helper, `.toc`, `.luacheckrc`, design doc, CLAUDE.md status.

Logic functions (names are suggestions; the user may rename):

- `Logic.InstancesOfZone(instances, zones, mapID)`: the rows whose `map` is `mapID`, or is a city whose `zones[map].zone` is `mapID`, in data order, as a new list. For a city's own ID it returns just the city's rows. Hint: like `GroupByPosition`'s loop, without the grouping; test with a small made-up `zones` table holding one zone and its city.
- `Logic.FactionColor(faction)`: `r, g, b` for `"Alliance"` (`0.25, 0.55, 1.0`), `"Horde"` (`1.0, 0.25, 0.2`), `"Contested"` (`1, 1, 1`); `nil` for `""` or anything else. The blue and red are hand-picked, not a Blizzard constant (none is probed); P62 looks at them in game. Hint: one local table keyed by faction.
- `Logic.FactionIcon(faction)`: the atlas name for `"Alliance"` (`UI-HUD-UnitFrame-SmallCircle-Alliance`) and `"Horde"` (`UI-HUD-UnitFrame-SmallCircle-Horde`), `nil` for `"Contested"`, `""` or anything else. Same shape as `FactionColor`.
- Possibly `Logic.FormatLevelsLine(min, max, codeFor)` returning `Levels 18-34` or `No level data`, if the user prefers that tested rather than in the module.

## Open questions

1. ~~Faction colors.~~ Decided 2026-11-29: blue Alliance, red Horde, white Contested, plus the game's faction icon top right (see "Tooltip: what it shows"). Mock: https://claude.ai/artifact/Y4TBQSgqH4oaDCX9esAj3p
2. ~~Levels line shape.~~ Decided 2026-11-29: one line, `Levels 18-34`, as in the design doc.
3. ~~Instance section header.~~ Decided 2026-11-29: no heading; a thin grey line across the empty line before the instances (options in the mock above).

## P61: API checks (before any code)

Out of combat. Each line alone. Some need the map open with the cursor somewhere: bind them to a key with a macro, as for P7.

1. The canvas knows whether the mouse is over it. Macro on a key; press it with the cursor over a zone, then over the quest log beside the small map, then over the map's title bar. Expect `true`, `false`, `false`:

```
/run print("over canvas", WorldMapFrame.ScrollContainer:IsMouseOver())
```

2. A cursor-anchored tooltip of our own follows the mouse. Run it, move the mouse around, then open the map (small and maximized): the line should follow the cursor and draw above the map. Screenshot, please.

```
/run local t=LodestarProbeTip or CreateFrame("GameTooltip","LodestarProbeTip",UIParent,"GameTooltipTemplate") t:SetOwner(UIParent,"ANCHOR_CURSOR") t:AddLine("Lodestar probe") t:Show()
```

Then hide it:

```
/run LodestarProbeTip:Hide()
```

3. What the hover lookup returns over a capital and over a pin. Eastern Kingdoms map, your `/ls probe hover` key: cursor over Stormwind City, over Ironforge, over Undercity; then over a threat pin's skull. Same on Kalimdor over Orgrimmar, Thunder Bluff and Darnassus. Expect a city ID (1453, 1455, 1458...) or the zone around it; over the skull, the zone under it.

4. The faction icon. Turn PvP on so the portrait shows its icon. First, what the portrait draws it with (atlas name, file):

```
/run local c=PlayerFrame.PlayerFrameContent local i=(c and c.PlayerFrameContentContextual and c.PlayerFrameContentContextual.PVPIcon) or PlayerPVPIcon print("pvp icon", i, i and i.GetAtlas and i:GetAtlas(), i and i:GetTexture())
```

Whether the Mainline atlases exist:

```
/dump C_Texture.GetAtlasInfo("UI-HUD-UnitFrame-Player-PVP-AllianceIcon") ~= nil, C_Texture.GetAtlasInfo("UI-HUD-UnitFrame-Player-PVP-HordeIcon") ~= nil
```

Both inline forms in a tooltip, screenshot please (`\124` is `|`, which the chat box escapes when typed):

```
/run local t=GameTooltip t:SetOwner(UIParent,"ANCHOR_CURSOR") t:AddLine("\124A:UI-HUD-UnitFrame-Player-PVP-AllianceIcon:16:16\124a Alliance") t:AddLine("\124TInterface\\TargetingFrame\\UI-PVP-Horde:16:16\124t Horde") t:Show()
```

```
/run GameTooltip:Hide()
```

Expect one of the two lines to show an emblem. An old Classic file may leave empty space around the emblem and need texture coordinates.

5. Who owns `GameTooltip`. Continent map, macro on a key. Press it with the cursor on one of our instance markers, then on any other pin that shows a tooltip (Blizzard's or an addon's, if the continent has any), then on an empty spot of the map:

```
/run local o=GameTooltip:GetOwner() local n=0 local p=o while p and p~=WorldMapFrame do p=p:GetParent() n=n+1 end print("tip", GameTooltip:IsShown(), o and o:GetName(), "inMap", p==WorldMapFrame, n)
```

Expect `tip true ... inMap true` on the pins; on the empty spot `tip false` (the owner may be left from the last hover).

6. Added 2026-12-02, while writing Task 3.2: `ClearLines` and the separator's layout are not probed yet. Out of the map, each line alone, in order. First a tooltip shaped like the zone Tooltip, with an empty double line as line 2:

```
/run local t=LodestarProbeTip or CreateFrame("GameTooltip","LodestarProbeTip",UIParent,"GameTooltipTemplate") t:SetOwner(UIParent,"ANCHOR_CURSOR") t:AddLine("Elwynn") t:AddDoubleLine(" "," ") t:AddDoubleLine("The Stockade","24-32 Dungeon") t:Show()
```

Then the separator, from the left text of line 2 to its right text (both on the same line, so the two anchors agree on height). Expect a thin grey line across the tooltip, centered in the gap, ending at the text padding on both sides. Screenshot, please:

```
/run local t=LodestarProbeTip local s=t.sep or t:CreateTexture(nil,"ARTWORK") t.sep=s s:SetColorTexture(1,1,1,0.3) s:SetHeight(1) s:SetPoint("LEFT",LodestarProbeTipTextLeft2) s:SetPoint("RIGHT",LodestarProbeTipTextRight2) s:Show()
```

Then `ClearLines`. Expect `lines 1 sep shown true`, and a one-line tooltip with the separator left over somewhere: `ClearLines` empties the lines but does not know about our texture, which is why the module hides it on every rebuild:

```
/run local t=LodestarProbeTip t:ClearLines() t:AddLine("after ClearLines") t:Show() print("lines", t:NumLines(), "sep shown", t.sep:IsShown())
```

Clean up:

```
/run LodestarProbeTip.sep:Hide() LodestarProbeTip:Hide()
```

7. Added 2026-12-02 after the first look at the Tooltip (passed, results in `notes/beta-probes.md`): the faction atlases' real size, icon sizes 16, 20 and 24, both icons side by side, and `SetMinimumWidth`. Led to the 2026-12-02 decisions below.

8. The Contested divider: a 1-pixel inline texture from `Media/probe-white` between the two icons, 18 high, light grey. Out of the map, each line alone, in order; screenshot, please. Expect `Deadwind Pass` with the Alliance icon, a thin grey upright line, then the Horde icon, all on the name line:

```
/run P_a="\124A:UI-HUD-UnitFrame-SmallCircle-" P_d=" \124TInterface\\AddOns\\Lodestar\\Media\\probe-white:18:1:0:0:64:64:0:64:0:64:200:200:200\124t "
```

```
/run local t=LodestarTooltip t:SetOwner(UIParent,"ANCHOR_CURSOR") t:SetMinimumWidth(160) t:AddDoubleLine("Deadwind Pass",P_a.."Alliance:27:24\124a"..P_d..P_a.."Horde:27:24\124a") t:AddLine("Contested") t:Show()
```

```
/run LodestarTooltip:Hide() P_a=nil P_d=nil
```

## P62: the step in game (after the code)

Written 2026-12-02 (plan Task 3.3). `/reload` is enough (no new texture files). Other addons off, reveal off unless a check says otherwise. Checks 1-5 are the five points of "What this step is for"; checks 6-10 cover the rest.

1. **Skull pins** (point 1): on both continents at both map sizes, a colored skull on a dark disc, no tab and no number. Same positions and colors as before the step; on the small map only the neighbors of your zone, on the maximized map every zone. The Eastern Kingdoms small map needs a character there (Phase 2's quick look had only Kalimdor). Screenshot of each continent maximized.
2. **Hover** (point 2), continent map:
   - a zone away from its skull, then its skull: the same Tooltip, which follows the cursor;
   - your own zone (it has no skull): its Tooltip like any other;
   - from one zone straight into the next: the Tooltip changes with no flicker of an empty one;
   - leave the canvas: the quest log beside the small map, the title bar, the continent drop-down, the open sea. The Tooltip hides each time and comes back when the cursor returns to a zone;
   - close the map with the cursor on a zone (`M` or Escape): the Tooltip goes with it, and does not come back on reopening until the cursor moves over a zone.
3. **Instance marker** (point 3): hover a marker on the continent; only its own tooltip shows (dungeon name and range), never both. Move off it onto the zone: the zone Tooltip comes back.
4. **Combat** (point 4, P14/P15 repeat): in a fight, open the map at each size, hover a zone, a skull and an instance marker, close the map, then use an action bar ability while still in combat. No error popup and no "Interface action failed because of an AddOn" message. Optional, for a log: the first line before `/reload`, the second afterwards; no Lodestar line in `Logs/taint.log`.

```
/console taintLog 1
```

```
/console taintLog 0
```

5. **Entrances under the old tabs** (point 5): with reveal on (check 7), the markers P60 check 6 found half covered are readable on the maximized map: Shadowfang Keep, Maraudon, the Ahn'Qiraj marker, Onyxia's Lair, and the Westfall, Searing Gorge and Desolace markers near their skulls.
6. **Cities:**
   - over Stormwind City's own area: `Stormwind City` with the Alliance icon, no `Levels` line, `Alliance` in blue, then the Stockade;
   - over Elwynn Forest: `Levels 1-14`, `Alliance`, the separator, the Stockade, and no Deadmines (it is in Westfall);
   - over Dun Morogh (a character who has been there, or reveal on): Hall of Thanes in its list. Ironforge's own area is a few pixels; finding it is a bonus.
7. **Not entered, then reveal:** with reveal off, a zone this character has never entered that holds an instance (Silithus, Burning Steppes, Eastern Plaguelands...): name, levels and faction, no separator and no instances. Then, with the cursor still on the zone:

```
/ls reveal
```

   The instances appear without moving the mouse (the Tooltip rebuilds when reveal changes). Run it again to turn reveal off; they go.
8. **Toggle,** map open, cursor on a zone. The first line hides the Tooltip for good (hovering shows nothing); the second brings it back on the next hover. Pins and markers stay throughout:

```
/ls toggle Tooltip
```

```
/ls toggle Tooltip
```

9. **Level-up,** whenever the character next levels (can wait for play): with the map open on a zone near the edge of your range, the open Tooltip's range colors change at the ding, and so do the skull colors. If the map was closed, both show the new colors on opening.
10. **A look,** with notes rather than a pass or fail:
    - the separator sits centered in the gap, ending at the text padding on both sides;
    - the faction blue and red read well on the dark tooltip, and Contested (Deadwind Pass) shows both icons with the divider;
    - the disc sizes (22 small, 30 maximized) without the tab: too big, too small, fine;
    - markers and skulls that still overlap, and which draws on top;
    - near a city's edge, whether Blizzard's area title and the Tooltip name different places (a pixel or two is expected, P61);
    - any pin on the map that draws its own tooltip frame and so shows next to ours (none expected with other addons off).

Claude records P62 in `notes/beta-probes.md`, fixes anything in its own files, and sends anything in yours back as review notes.
