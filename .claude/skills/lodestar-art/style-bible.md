# Lodestar style bible

Measured values and decided looks for Lodestar's art. **Measured** = from a probe in `notes/beta-probes.md`; **estimated** = read off screenshots (about +-2 px); **decided** = chosen by the user. Grows with every art job (`SKILL.md`, step 9). Covers map pins so far.

## Setup and scale

| Value | | Source |
|---|---|---|
| Screen 3840x2160, `UIParent` effective scale 0.64 | measured | P65 |
| 1 UI unit = 1.8 screen px for every map pin at minimum zoom | measured | P65 |
| Pins grow up to 1.2 when the map is zoomed (`SetScalingLimits(1, 1.0, 1.2)`) | code | `Pins.lua` |
| Players run other UI scales: art must survive resampling | decided | spec art pass 1 |

## Native map icons (small map, minimum zoom)

| Icon | Frame | Visible art | Source |
|---|---|---|---|
| Instance ring (`Dungeon` / `Raid` atlas, 32 nominal, 50 raw) | 24 units (Lodestar's `SIZE_SMALL`) | ~22 px | P65 measured / estimated |
| City house (`AreaPOIPinTemplate`, file 136441) | 16 units | ~26 px | P65 |
| Quest `?` (`QuestPinTemplate`, `UI-QuestPoi-QuestNumber-SuperTracked`) | 32 units | ~34 px | P65 |

Blizzard's icons keep the same size on the maximized map. Lodestar's threat pins and instance markers grow (instance marker 32 units maximized).

The `?` is the nearest native look: a shaded disc with a dark, slightly irregular outline. The skull raid marker (`Interface\TargetingFrame\UI-RaidTargetingIcon_8`, P67) is the reference for painted objects: bone white (234, 233, 226), cream shadows (202, 192, 163), warm brown in the deepest gaps (35, 30, 18), a cool violet edge. It is a reference only.

## House style of a map pin (decided, art pass 1)

- A painted object alone: no plate, no disc, no rim.
- Light from the top left: painted planes (a soft height field lit from the top left, darker near every edge and hole, a little darker toward the bottom), plus hand-placed depth bands (shadow under ridges and around cavities, light on ridges and the top).
- Edge: 1 px warm ink outline (0.16, 0.11, 0.06), dark but not black.
- Holes: near black (0.05, 0.04, 0.03).
- Drop shadow: black, 2 px blur, 60%, 1.5 px down.
- Color states: a neutral material stained toward the client color, not the client color itself.
- Size: measured against the native icons it stands next to (the threat pin sits between the ring, ~22 px, and the `?`, ~34 px).

## Colors

`GetQuestDifficultyColor` as seen on screen (P8, P65): red (1.0, 0.1, 0.1), orange (1.0, 0.49, 0.23), yellow (1.0, 0.82, 0.0), green (0.25, 0.75, 0.25), grey (0.49, 0.49, 0.49). Lodestar keeps the client's colors (design doc "Difficulty colors"). Yellow reaches 4 levels below the player on Forever (P35).

Bone: light (0.92, 0.91, 0.87), shadow (0.66, 0.6, 0.47), deep tan (0.5, 0.42, 0.29).

## The threat pin (approved 2026-12-08, P66 passed)

- Shape: the skull raid marker's idea redrawn: a round dome with small temple wings, angry eyes under a sloped brow, a triangular nose, three tooth gaps, a jaw that flares a little (`r_flare(0.53, 0.64)`).
- 15 UI units small map (27 px), 17 maximized (31 px), about 37 px fully zoomed.
- Bone stained 60% toward the fit color; depth bands at 80% (`depth_style(0.8)` in `scripts/art_directions.py`).
- Ships as two 64x64 layers per size: `threat-bone-<size>.tga` (pre-colored) under `threat-tint-<size>.tga` (white, tinted with the fit color). Recombined error under 2 of 255.
- Known weak point (accepted): yellow leans mustard in the shadows; orange is the lightest (peach) and relies on its outline on orange zones.

## Backgrounds to check on

Parchment, green zone, yellow zone, orange/red zone, coast, sea, the continent lettering, and zone maps when the art shows there. Continent patches in `scripts/art_directions.py` (`PATCHES`), from `screenshots/p65/p65-08-small-clean.png`.
