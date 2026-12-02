# Skull-only threat pins and the zone Tooltip — Implementation Plan

| Field | Value |
|-------|-------|
| **Spec** | `notes/spec-5.7-skull-pins-tooltip.md` |
| **Date** | 2026-11-29 |
| **Status** | Done (4/4 phases done) |
| **Effort** | 3 sessions: Phases 1-2 (your Logic functions, the pin change); Phase 3 (the Tooltip module); Phase 4 (P62 in game, with the docs wrap-up right after) |

---

## 1. Overview

### Goal

On both continent maps and both map sizes, threat pins become a colored skull on a dark disc with no range tab. Hovering any zone shows `LodestarTooltip` at the cursor with the zone's name, faction icon, level range, faction and, once the zone was entered, its instances (its city's included). Any map pin's own tooltip hides it, and nothing breaks in combat (spec "What this step is for", points 1-5).

### Approach

- **The pin loses parts, not behavior.**
  - `Pins.xml` drops `Tab`, `TabEdge`, `ShadowTab` and `Range` from both threat templates.
  - `LodestarThreatPinMixin:OnAcquired` drops the slicing and the text, and the `style` argument with it: `ns.ThreatPinStyle` only held tab and shadow slice sizes, so it goes too.
  - `ThreatOverlay` and `ZoneLabels` keep their rules and call `AcquirePin` without the style.
- **Retired art leaves everywhere at once:**
  - the four tab textures in `Media/`;
  - their drawing code in `scripts/make_marker_art.py`;
  - their references in `Pins.xml`.

  `scripts/check-package.ps1` then confirms that no file references a missing texture.
- **The Tooltip is one module,** `Modules/Tooltip.lua`, registered like the others, so `/ls toggle Tooltip` works with no new code.
  - **Created once at load:** the `LodestarTooltip` frame and its separator texture. Nothing is created per tick (CLAUDE.md rule).
  - **Each map tick** (Core's 0.1 s tick, which only runs while the map is shown) decides between show and hide:
    - continent map;
    - cursor over the canvas;
    - no map pin's `GameTooltip` showing;
    - a map under the cursor.
  - **Rebuild** only when the hovered map ID changes, or on `PLAYER_LEVEL_UP`.
  - **Closing the map** hides the Tooltip through a `WorldMapFrame:HookScript("OnHide")` (P16), because the tick stops with the map.
- **One "entered a zone" test.** `IsDiscovered`'s fog-of-war check for zones moves from `Modules/Instances.lua` to a `ns.IsZoneEntered(zoneID)` helper in `Core.lua`, beside `ns.GetZoneInfo`. The Instances module and the Tooltip both call it.
- **Reused as they are:**
  - `ns.GetZoneInfo` for ranges and faction;
  - `Logic.FormatLevelRange`, `Logic.FormatInstanceDetail` and `ns.LevelColorCode`, giving the same look as the instance tooltip;
  - `ns.reveal`;
  - `ns.RegisterMapTick` and `ns.RegisterEvent`;
  - the `zone` field of city rows in `Data/Zones.lua`.
- **Split as in step 5.6:**
  - your work: the `Logic.lua` functions with their tests, and the `Pins.lua` change ([T2] commits);
  - mine: everything else ([T4] commits).

### Scope

**In Scope:**
- three `Logic.lua` functions with tests (`InstancesOfZone`, `FactionColor`, `FactionIcon`), and optionally `FormatLevelsLine`;
- skull-only threat pins on both templates, with retired art and script parts;
- the shared "entered" helper;
- `Modules/Tooltip.lua` with its separator and the any-map-tooltip rule, plus its `.toc` line;
- the P62 checklist in the spec, the run in game, and the doc and status updates.

**Out of Scope:** from the spec's Non-goals:
- a Tooltip on zone maps or the world map;
- quest information (M7);
- new art;
- draw order changes (only re-checked in P62);
- pin size changes;
- fitted zone shapes.

Also deferred: any fix for pins that draw their own tooltip frame (P62 only looks for one), and the `Pins.lua:54` comment that still says "28 maximized" (your file; fold it into Task 2.1 if you like).

---

## 2. Phased Task Breakdown

### Phase 1: Logic functions — Done (`cfaf51f`, `4405016`; `FormatLevelsLine` written, so Task 3.2 uses it)

**Objective:** The three game-independent pieces the Tooltip needs exist and are tested.

#### Task 1.1: `Logic.InstancesOfZone(instances, zones, mapID)`

**File:** `Logic.lua`, `tests/logic_spec.lua`
**Tag:** T2 — you write the function and its tests from the spec's hint; I review and run the checks.

**Changes:**
- Returns a new list of the rows whose `map` is `mapID`, or whose `map` is a city (`zones[map].kind == "city"`) with `zones[map].zone == mapID`, in data order.
- A new `describe` block after `FormatInstanceDetail`'s, built on a small made-up `zones` table: one zone, its city, one other zone.

**Acceptance Criteria:**
- For the zone's ID: its own rows and the city's rows, in the input order.
- For the city's ID: only the city's rows.
- For an ID with no rows: an empty table, not `nil`.
- The input list is not modified.
- `scripts/check.ps1` passes.

#### Task 1.2: `Logic.FactionColor(faction)` and `Logic.FactionIcon(faction)`

**File:** `Logic.lua`, `tests/logic_spec.lua`
**Tag:** T2 — your code. The values are fixed by the spec; the table layout is yours.

**Changes:**
- `FactionColor`:
  - `"Alliance"` gives `0.25, 0.55, 1.0`;
  - `"Horde"` gives `1.0, 0.25, 0.2`;
  - `"Contested"` gives `1, 1, 1`;
  - anything else gives `nil`.
- `FactionIcon`:
  - `"Alliance"` gives `UI-HUD-UnitFrame-SmallCircle-Alliance`;
  - `"Horde"` gives `UI-HUD-UnitFrame-SmallCircle-Horde`;
  - anything else gives `nil`.
- Optional, as in the spec: `Logic.FormatLevelsLine(min, max, codeFor)` returning `Levels ` followed by `FormatLevelRange(min, max, codeFor)`, or `No level data` when `min` is `nil`. The module colors the `No level data` line grey. If you skip the function, the module builds the line itself.

**Acceptance Criteria:**
- Each faction value, plus `""` and an unknown string, has a test.
- If `FormatLevelsLine` is written: tests for a range, a single level (`min == max`) and `nil` min.
- `FactionColor("")` and `FactionIcon("Contested")` return `nil`.
- `scripts/check.ps1` passes.

**Rollback:** git revert the Phase 1 commit(s).

---

### Phase 2: Skull-only threat pins — Done (`2dd9f2c`, `db13ccd`, `e124560`; 2026-12-01 quick look: skull pins on Kalimdor small and maximized, Eastern Kingdoms maximized, no error)

**Objective:** Both maps show the skull disc with no tab, at the same positions and in the same colors as today.

The tasks in this phase land together: the mixin, the templates and the module calls change shape at the same time, so a game build with only some of them raises errors.

#### Task 2.1: Drop the tab from the pin mixin

**File:** `Pins.lua`
**Tag:** T2 — your file. It's a removal, but you decide what stays.

**Changes:**
- Remove `ns.ThreatPinStyle`.
- `OnAcquired(min, max, x, y)`:
  - no `style` argument;
  - no `SetTextureSliceMargins`;
  - no `Tab`, `TabEdge` or `ShadowTab` coloring;
  - no `Range:SetText`.
- The fit color, the disc parts, `SetPosition` and `SetScalingLimits` stay.

**Acceptance Criteria:**
- `Pins.lua` no longer mentions `Tab`, `TabEdge`, `ShadowTab`, `Range` or `ThreatPinStyle`.
- `scripts/check.ps1` passes.

#### Task 2.2: Templates and module calls

**File:** `Pins.xml`, `Modules/ThreatOverlay.lua`, `Modules/ZoneLabels.lua`
**Tag:** T4 — mechanical follow-up to 2.1, in my files.
**Actual:** the user changed the two `AcquirePin` calls with Task 2.1, so they are in the [T2] commit `2dd9f2c`; `Pins.xml` is the [T4] commit `db13ccd`. The Eastern Kingdoms small map needs a character there (ThreatOverlay draws only around the player's zone), so it waits for P62 check 1.

**Changes:**
- Remove the `Range`, `TabEdge`, `Tab` and `ShadowTab` regions from both threat templates, and update the header comment.
- Both `AcquirePin(TEMPLATE, ...)` calls drop `ns.ThreatPinStyle.*`.

**Acceptance Criteria:**
- Neither template references `threat-tab-*` or `threat-shadow-tab-*`.
- `scripts/check.ps1` passes.
- In game (quick look before Phase 3): the skull pins only, on the small and the maximized map, at the same points, with no Lua error after `/reload`.

#### Task 2.3: Retire the tab art

**File:** `Media/threat-tab-small.tga`, `Media/threat-tab-large.tga`, `Media/threat-shadow-tab-small.tga`, `Media/threat-shadow-tab-large.tga` (deleted), `scripts/make_marker_art.py`
**Tag:** T4 — tooling and art files.

**Changes:**
- Delete the four files.
- Remove `tab_art`, `shadow_tab_art`, the tab sizes and slices, and the tab drawing in the preview from the script. Update its header.

**Acceptance Criteria:**
- The script runs and writes only the disc, skull and disc-shadow textures. Those are byte-identical to the ones in `Media/`. The preview image is expected to differ, since it no longer draws a tab.
- `git grep threat-tab` and `git grep shadow-tab` find nothing outside `notes/` and `docs/`.
- A local package build passes the Media check:
  - run the packager dry run from Git Bash (`tools/packager/release.sh -d -z`, design doc "Releasing");
  - run `scripts/check-package.ps1` on the built `Lodestar` folder it writes under `.release/`;
  - the check finds no missing and no unreferenced Media file.

**Actual (`e124560`):** the four kept textures are byte-identical; the preview shows both skull pins in three fit colors; `git grep` finds no tab texture outside `notes/` and `docs/`; `check-package.ps1` on the dry-run folder passed (22 files, 5 Media files referenced). The dry run writes `.release/` into the repo, which git does not ignore and luacheck then scans (29 files instead of 17), so the folder is deleted after the check.

**Rollback:** git revert the Phase 2 commit(s).

---

### Phase 3: Zone Tooltip — Done (2026-12-02: the Stockade marker shows with reveal off; the Tooltip works over Elwynn, Tirisfal (with Ruins of Lordaeron), Redridge, Deadwind Pass and Riverglades)

**Objective:** `LodestarTooltip` follows the cursor over continent zones with the spec's lines, and hides by the spec's rules.

#### Task 3.1: Shared "entered a zone" helper

**File:** `Core.lua`, `Modules/Instances.lua`
**Tag:** T4 — a move of my code, with no behavior change.

**Changes:**
- `ns.IsZoneEntered(zoneID)` in `Core.lua`: true when `C_MapExplorationInfo.GetExploredMapTextures(zoneID)` has entries (the `HasAny` rule, P44/P59).
- `Instances.lua`'s city branch calls it; `HasAny` stays for the position branch.

**Acceptance Criteria:**
- `scripts/check.ps1` passes.
- In game, with reveal off: the Stockade marker still shows for a character who has been in Elwynn Forest (P60 check 5 repeated).

#### Task 3.2: `Modules/Tooltip.lua`

**New File:** `Modules/Tooltip.lua`; also `Lodestar.toc`, and `.luacheckrc` only if luacheck asks
**Tag:** T4 — the module is mine by the spec's split.

**Changes:**
- **At load:**
  - create `LodestarTooltip` (`GameTooltipTemplate`, P17) and one separator texture on it (`SetColorTexture(1, 1, 1, 0.3)`, 1 px, hidden);
  - register the module as `"Tooltip"`.
- **`OnEnable`:**
  - a map tick handler and a `PLAYER_LEVEL_UP` handler;
  - a one-time `WorldMapFrame:HookScript("OnHide")` that hides the tooltip while the module is on.
- **`OnDisable`:** unregister both handlers, hide the tooltip, forget the hovered ID.
- **Tick:** hide and forget the hovered ID when any of these is true:
  - the map is not a continent;
  - `ScrollContainer:IsMouseOver()` is false;
  - `GameTooltip` is shown with an owner inside `WorldMapFrame` (walk `GetParent`, P61 check 5);
  - `GetMapInfoAtPosition` finds nothing.

  Otherwise rebuild when the hovered map ID changes, then show.
- **Rebuild:**
  - `ClearLines`;
  - hide the separator;
  - `SetOwner(UIParent, "ANCHOR_CURSOR")`;
  - the lines in the spec's order:
    1. the name, as a double line with `|A:<FactionIcon>:16:16|a` on the right when `FactionIcon` returns an atlas; a plain line otherwise;
    2. not for cities: `Levels` in white followed by `FormatLevelRange(min, max, ns.LevelColorCode)`, or `No level data` in grey when `min` is `nil` (through `FormatLevelsLine` if you wrote it);
    3. the faction in `FactionColor`, left out when `FactionColor` returns `nil` (`""`, `nil` for a map with no row in `ns.Zones` or the overrides, or an unknown value). The icon on line 1 follows the same rule;
    4. if the zone (for a city, its `zone`) is entered, or reveal is on, and `InstancesOfZone` returns rows: an empty line with the separator across it, then one double line per row with `FormatInstanceDetail`. The separator's left and right sides are anchored to the tooltip's edges, inset to the text padding, so it spans any tooltip width; it is centered vertically on that line's `LodestarTooltipTextLeftN`.
- **`PLAYER_LEVEL_UP`:** rebuild the current zone if one is shown.
- **`.toc`:** `Modules\Tooltip.lua` after `Modules\Instances.lua`.

**Acceptance Criteria:**
- `scripts/check.ps1` passes.
- No `CreateFrame` or `CreateTexture` call outside load time.
- `/ls toggle` lists `Tooltip`.
- In game, on the small Eastern Kingdoms map over Elwynn Forest:
  - name with the Alliance icon;
  - `Levels 1-14`;
  - `Alliance` in blue;
  - separator;
  - the Stockade, with the Deadmines absent (the Deadmines is in Westfall).

**Actual:**
- Task 3.1 `88b4193`; module `65d55f0` (also rebuilds when `/ls reveal` changes, and re-shows if something else hid it).
- Before the module: P61 check 6 (`ClearLines`, separator anchored from the empty double line's left text to its right text).
- After the first look, the user's follow-ups (P61 checks 7-8, spec decisions 2026-12-02): icon 20 high at the atlas ratio (18 wide), drawn 5 px right of its box; `MIN_WIDTH` 160; Contested shows both icons with a thin grey divider (`c730c60`, `ecd3eed`), built by the user's `Logic.FactionIconMarkup` ([T2] `6e3e751`).
- Data gap seen in game: Riverglades (and the other Forever zones) have `faction = ""`, so no faction line or icon; the user collects the in-game PvP status on entering.

#### Task 3.3: P62 checklist in the spec

**File:** `notes/spec-5.7-skull-pins-tooltip.md`
**Tag:** T4 — notes.

**Changes:** Replace the P62 placeholder with numbered checks:
1. Skull pins on both maps and both sizes, same positions and colors (spec point 1).
2. Hover a zone, a skull, the player's zone, and from zone to zone; then leave the canvas (quest log, title bar, continent selection, sea); then close the map (point 2).
3. An instance marker shows only its own tooltip (point 3).
4. A combat run (point 4).
5. The entrances the tabs used to cover are readable (point 5).
6. City branch: a city's own area, and its zone listing the city's entrance (Dun Morogh: Hall of Thanes).
7. Unvisited zone with reveal off, then `/ls reveal` on.
8. `/ls toggle Tooltip` with the map open.
9. Level-up recolor: tooltip and pins.
10. A look at the separator's centering, the faction colors, pin size and draw order, and whether Blizzard's title and the Tooltip disagree near city edges.

**Acceptance Criteria:**
- Each spec point 1-5 maps to at least one P62 check.
- Each command is in its own code block and under 255 characters.

**Actual:** written 2026-12-02 as planned; check 2 also covers closing the map with the cursor on a zone, check 4 carries the optional `taintLog` lines from P15, check 6 holds the Task 3.2 Elwynn acceptance, and check 10 adds the Contested icons and a look for pins with their own tooltip frame.

**Rollback:** git revert the Phase 3 commit(s) together with Phase 2's. Phase 2 alone leaves pins with no range shown anywhere, and the spec ships the two together, so it is never released without Phase 3.

---

### Phase 4: P62 in game and wrap-up — Done (2026-12-02; one check left in play)

**Objective:** The step is verified in game and the records match the code.

#### Task 4.1: Run P62

**File:** `notes/beta-probes.md`
**Tag:** T4 — you run the checks in game; I log the results and fix anything in my files. Fixes in your files go back to you as review notes.

**Changes:**
- A P62 row in the index.
- A result section, check by check, with screenshot names.
- Any API newly used goes into the confirmed APIs table and `.luacheckrc`.

**Acceptance Criteria:**
- Checks 1-9 pass. Check 10 has its observations written down, with follow-ups named if any.
- Combat produces no error and no blocked-action message.

**Actual (2026-12-02):** checks 1-8 and 10 pass. Check 9 passes in part: the skulls' recolor was seen before this step, the Tooltip's rebuild at a level-up waits for a ding in play (`notes/todo-p62-pending-checks.md`). Check 4 was rerun once to cast after closing the map with the taint log still on. Check 10 added one change in my module: the background was translucent in the template's own image, so `BG_ALPHA` 0.95 replaces it after every `Show` (`14682a0`). No new global, so `.luacheckrc` is unchanged. Follow-up outside the plan: a placement pass for skulls that still touch markers.

#### Task 4.2: Docs and status

**File:** `docs/Lodestar – WoW Forever Map Addon Design Doc.md`, `CLAUDE.md`, `notes/spec-5.7-skull-pins-tooltip.md`
**Tag:** T4 — records.

**Changes:**
- Design doc:
  - ThreatOverlay: the pin has no tab;
  - Tooltip: as built, with the any-map-tooltip rule, the separator, cities and the faction icon;
  - success criterion 4 marked met.
- CLAUDE.md status: M5 through 5.7 done, and the next step.
- Spec status: Done.

**Acceptance Criteria:**
- Nothing in the doc or CLAUDE.md still describes a range tab on the pins, or the Tooltip as future work.
- `scripts/check.ps1` passes.

**Actual (2026-12-02):** design doc: success criteria 2, 4 (met) and 6, the feature table, ZoneLabels and Instances notes, the Tooltip "Built" note (hide rules, lines, entered rule, separator, width and background) and ThreatOverlay's Look, sizes and art without the tab; `CLAUDE.md` status through 5.7, next step left for a new session; spec status Done.

**Rollback:** git revert the Phase 4 commit(s).

---

## 3. Files to Modify

| Path | Purpose | Est. LOC | Risk |
|------|---------|----------|------|
| `Logic.lua` | `InstancesOfZone`, `FactionColor`, `FactionIcon` (and `FormatLevelsLine`, optional) | +30 | Low |
| `tests/logic_spec.lua` | Tests for the above | +70 | Low |
| `Pins.lua` | Tab removal in `OnAcquired`, no `ThreatPinStyle` | −20 | Low |
| `Pins.xml` | Tab regions removed from both threat templates | −60 | Low |
| `Modules/ThreatOverlay.lua`, `Modules/ZoneLabels.lua` | `AcquirePin` without the style | ~2 each | Low |
| `Media/threat-tab-*.tga`, `Media/threat-shadow-tab-*.tga` | **Deleted** (4 files) | — | Low |
| `scripts/make_marker_art.py` | Tab and tab-shadow drawing removed | −60 | Low |
| `Core.lua` | `ns.IsZoneEntered` | +8 | Low |
| `Modules/Instances.lua` | City branch uses the helper | −3 | Low |
| `Modules/Tooltip.lua` | **New:** the zone Tooltip module | ~170 | Medium |
| `Lodestar.toc` | Tooltip module line | +1 | Low |
| `.luacheckrc` | Conditional: only for an API newly used (Tasks 3.2, 4.1) | ~+2 | Low |
| `notes/spec-5.7-skull-pins-tooltip.md`, `notes/beta-probes.md`, design doc, `CLAUDE.md` | P62 checklist and results, status | — | Low |

---

## 4. Validation Checklist

### Functional
- [ ] Skull-only pins on both continents at both map sizes, same positions and colors as before (P62 1).
- [ ] The Tooltip follows the cursor over zones and skulls, and changes zone to zone (P62 2).
- [ ] It hides over the quest log, title bar, continent selection and sea, and when the map closes (P62 2).
- [ ] An instance marker hover shows only `GameTooltip` (P62 3).
- [ ] A zone lists its city's entrance; a city's own area shows the city (P62 6).
- [ ] An unvisited zone shows no instances unless `/ls reveal` is on (P62 7).
- [ ] A level-up recolors the open tooltip and the pins (P62 9).

### Integration
- [ ] `/ls toggle Tooltip` removes and restores it with the map open (P62 8).
- [ ] No error and no blocked action in combat (P62 4).
- [ ] `scripts/check-package.ps1` on the packager dry-run build: no missing or unreferenced Media file (Task 2.3).

### Regression
- [ ] Instance markers still appear only on discovered entrances; the Stockade rule is unchanged (Task 3.1).
- [ ] Clicks on the map still reach it through skulls and markers (P59/P60 behavior).
- [ ] `/ls place`, `/ls probe hover` and `/ls reveal` still work.

---

## 5. Risk Summary

| Risk | Likelihood | Impact | Mitigation |
|------|-----------|--------|------------|
| A half-landed Phase 2 (the mixin without the templates, or the reverse) errors on `/reload` | Medium | Low | Land 2.1 and 2.2 in the same session and `/reload` once both are in; the commits stay split by author. |
| The separator isn't centered in the empty line, or `ClearLines` leaves it visible | Medium | Low | Hidden at the start of every rebuild; P62 check 10 looks at it; the anchor offset is one constant. |
| A tooltip with an owner outside `WorldMapFrame`, or a pin's own tooltip frame, overlaps ours | Low | Low | Accepted by the spec; P62 check 10 notes any case and names a follow-up. |
| `GetMapInfoAtPosition` and Blizzard's area title disagree at city edges | High (seen in P61) | Low | Accepted: a pixel or two; the zone also lists its city's entrance. |

---

## Status Legend

| Marker | Meaning |
|--------|---------|
| Not Started | Work hasn't begun |
| In Progress | Currently being implemented |
| Done | Phase implemented and verified |

Update the header `Status` field as phases complete (e.g. `In Progress (2/4 phases done)`). `/spec-plan-workflow:plan-update` does this automatically.
