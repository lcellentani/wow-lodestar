# Fix: zones that read as entered without a visit

Status: approved by the user, 2026-12-16; built by Claude [T4] at the user's request. Done 2026-12-16, all checks passed (P71).
Evidence: P70 (the bug), P68-P69 (explored areas are per character and follow discoveries).

## Problem

On a character who never went there, the game reports one uncovered map piece in Elwynn Forest, Alterac Mountains and Moonglade. "Entered a zone" was "any uncovered piece", so The Stockade showed on the map and in the Tooltip, and City of Dalaran on the map.

## New rules

1. **A zone is entered** once the character has explored at least one area of its "Explore" achievement. A zone without one (Zephras Isle) keeps the old rule: at least one uncovered piece.
2. **An entrance outside a city** shows when its position is explored and its zone is entered.
3. **A city's entrance** shows when the zone around the city is entered, as before, with the new rule 1.

Accepted trade-offs: a zone's instances appear at the first discovery in it, not at the border; City of Dalaran appears after the first discovery anywhere in Alterac Mountains.

Rejected: a hand-kept list of the zones that read wrong. It could differ per character and would need upkeep.

## Changes

- `Logic.lua`: `Logic.IsZoneEntered(done, total, pieces)`, rule 1, with unit tests.
- `Core.lua`: `ns.CountExplored(zoneID)`, moved from `Modules/Tooltip.lua` and taking the zone's ID; `ns.IsZoneEntered` uses it.
- `Modules/Tooltip.lua`: uses `ns.CountExplored`; no visible change of its own.
- `Modules/Instances.lua`: rule 2. The position check runs first, so the areas are counted only for entrances that pass it.

## In-game checks (P71)

1. Level 6 Horde character, Eastern Kingdoms, reveal off: no marker for The Stockade or City of Dalaran; Ruins of Lordaeron still shows.
2. Same character: the Elwynn Forest and Stormwind City Tooltips list no instances; Tirisfal Glades still lists its five.
3. Level 38 character: the same markers as before the fix (`screenshots/p69/p69-001.png`), The Stockade and City of Dalaran included; the Badlands Tooltip still reads its count and Uldaman.
4. `/ls reveal` still shows every entrance.
5. No Lua error on the small and the maximized map.
