# Step 5.8: explored areas in the zone Tooltip

Status: built 2026-12-16 and checked in game (P69); check 4 pending in play (`notes/todo-p69-pending-checks.md`). Plan: `notes/plan-5.8-tooltip-explored.md`.
Evidence: P68 (achievement APIs), P59 (cities have no fog of war), P61-P62 (Tooltip).

## Why

While playing, the user wants to know whether a zone still has areas this character has not visited. The game's map shows it too subtly. (User, 2026-12-16.)

## What the player sees

One line in the zone Tooltip, after the faction and before the instances:

| Case | Line |
| --- | --- |
| Some areas left | `Explored 8/14`, white |
| Never visited | `Explored 0/14`, white |
| All areas done | `Explored`, green, no numbers |
| City, or a zone with no achievement (Zephras Isle) | no line |

- A count only, no names of missing areas (user's decision).
- The green finished state, the line for unvisited zones and leaving out cities are Claude's proposals.
- The count is this character's. A zone finished by another character on the account still shows this character's own count.

## Not included

- Names or positions of missing areas, and anything drawn on the map. "Unexplored areas" stays a separate v2 idea in the design doc.
- A total for Zephras Isle, or a count of our own.

## Approaches

- **A, chosen: count the areas of the zone's "Explore" achievement.** The game gives the total and this character's progress, and it matches the game's own popup.
- **B: the achievement's area list checked against the fog of war.** Only needed if progress were shared across the account. It is not (P68), and it needs a position for every area.
- **C: uncovered map pieces against a total of our own.** Needs a fully explored character per zone, and may not match the popup.

## How it works

- **Data:** each zone row in `Data/Zones.lua` gets `achievement = <ID>`, from the list in P68. IDs, not a search by name, so nothing depends on how names are spelled. Zephras Isle and cities have none.
- **Count:** a local function in `Modules/Tooltip.lua` goes through `GetAchievementNumCriteria(id)` and counts the areas whose third value from `GetAchievementCriteriaInfo(id, i)` is true. Never use the completed flag of `GetAchievementInfo`: it is account-wide (P68).
- **Text:** `Logic.FormatExploredLine(done, total)` returns the text and whether the zone is finished. It returns nil when `total` is nil or 0, and the line is left out.
- **When:** in `Build`, which runs only when the hovered zone changes, so no cache and no new event.
- **`.luacheckrc`:** add `GetAchievementNumCriteria` and `GetAchievementCriteriaInfo` to `read_globals`.

Who does what: Claude adds the data column, its test and the `.luacheckrc` entries; the user writes the `Logic` function with its unit tests, and the Tooltip code.

## Tests

- `FormatExploredLine`: 8 of 14, 0 of 14, 14 of 14, total 0, total nil.
- Zones data: every zone except Zephras Isle (2521) has an `achievement`, no city has one, and no ID is used twice.

## In-game checks (P69)

1. Badlands on the level 38 character shows the same count as the P68 line run at that moment.
2. Elwynn Forest is a green `Explored` on the level 38 character and `Explored 0/12` on the level 6 character.
3. Stormwind City and Zephras Isle have no line, and the rest of their Tooltip is unchanged.
4. After a "Discovered..." message for a counted area, the count has gone up the next time the zone is hovered.
5. The line looks right with and without instances below it.
