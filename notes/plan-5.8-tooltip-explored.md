# Explored areas in the zone Tooltip: Implementation Plan

| Field | Value |
|-------|-------|
| **Spec** | `notes/spec-5.8-tooltip-explored.md` |
| **Date** | 2026-12-16 |
| **Status** | Done (4/4 tasks); P69 check 4 pending in play |

**Goal:** the zone Tooltip shows how many of a zone's areas this character has explored.

**Architecture:** `Data/Zones.lua` holds each zone's "Explore" achievement ID. `Modules/Tooltip.lua` counts that achievement's finished areas when it builds the Tooltip. `Logic.lua` turns the two numbers into the line's text.

**How it is carried out:** the user writes Tasks 2 and 3 [T2]; Claude does Tasks 1 and 4 [T4], and reviews 2 and 3. One task at a time, in order.

## Global constraints

- Lua 5.1, `local` variables, 2-space indent, no new globals, no WoW API calls in `Logic.lua`.
- Only APIs confirmed in P68: `GetAchievementNumCriteria(id)` and `GetAchievementCriteriaInfo(id, index)`, whose third value is the completed flag.
- Never use the completed flag of `GetAchievementInfo`: it is account-wide (P68).
- Exact texts: `Explored 8/14` (white) and `Explored` (green).
- `scripts/check.ps1` passes at the end of every task.

## Review focus

Cases that are easy to miss, and the task that covers each:

1. A zone finished by another character must show this character's own count (Task 4, check 2).
2. A row with no achievement (cities, Zephras Isle) must not call the API with `nil` (Task 3, and Task 4, check 3).
3. An achievement with 0 areas gives no line, never `Explored 0/0` or a green `Explored` (Task 2 test).
4. The separator must stay on the line above the instances once there is one more line above it (Task 3 `lines` count; Task 4, check 5).
5. A wrong ID would show another zone's count without any error (Task 1 compares every ID with P68; Task 4, check 1).

---

### Task 1: achievement IDs in the zone data [T4, Claude]

**Files:** `Data/Zones.lua`, `tests/zones_spec.lua`, `.luacheckrc`

**Produces:** `ns.Zones[id].achievement`, a number, or `nil` for cities and Zephras Isle (2521).

- [x] **Step 1: failing test** in the `Zones data` block: `it("gives every zone but Zephras Isle its own Explore achievement, and no city one", ...)`. Over all rows: a city has `achievement == nil`; row 2521 has `nil`; every other zone has a whole number above 0; no ID appears twice.
- [x] **Step 2:** run `.\scripts\check.ps1`. Expected: the new test fails on a missing `achievement`.
- [x] **Step 3:** add `achievement = <ID>` to the 43 zone rows, after `kind`, from the P68 list. Add the field to the header comment, with P68 as the source.
- [x] **Step 4:** compare every row's ID and zone name with the P68 list by script. Expected: 43 matches.
- [x] **Step 5:** add `GetAchievementNumCriteria` and `GetAchievementCriteriaInfo` (P68) to `read_globals`.
- [x] **Step 6:** `.\scripts\check.ps1` passes. Commit: `[T4] data(zones): Explore achievement IDs (P68)`.

### Task 2: `Logic.FormatExploredLine(done, total)` [T2, user]

**Files:** `Logic.lua` (after `FormatLevelsLine`), `tests/logic_spec.lua` (after its `describe` block)

**Produces:** two values, `text` and `isComplete`. Returns `nil` when there is no line to show.

- [x] **Step 1: failing tests**, in `describe("FormatExploredLine", ...)`:

| Test | `done, total` | `text` | `isComplete` |
| --- | --- | --- | --- |
| counts a partly explored zone | `8, 14` | `"Explored 8/14"` | `false` |
| counts a zone never visited | `0, 14` | `"Explored 0/14"` | `false` |
| drops the numbers when every area is explored | `14, 14` | `"Explored"` | `true` |
| returns nil when the achievement has no areas | `0, 0` | `nil` | not checked |
| returns nil when there is no total | `nil, nil` | `nil` | not checked |

  Hint: catch both values with `local text, isComplete = Logic.FormatExploredLine(8, 14)`.
- [x] **Step 2:** run `.\scripts\check.ps1`. Expected: the five tests fail because `FormatExploredLine` is nil.
- [x] **Step 3:** write the function. Hint: handle the `nil` cases first, because comparing `nil` with a number raises an error.
- [x] **Step 4:** `.\scripts\check.ps1` passes. Claude reviews, then commit: `[T2] feat(logic): FormatExploredLine`.

### Task 3: the line in the Tooltip [T2, user]

**Files:** `Modules/Tooltip.lua`

**Consumes:** `row.achievement` (Task 1), `Logic.FormatExploredLine` (Task 2).

- [x] **Step 1:** add a local function `CountExplored(achievementID)` above `Build`. It returns `done, total`, or nothing when `achievementID` is `nil`. Hint: loop from 1 to `GetAchievementNumCriteria(achievementID)`; `local _, _, completed = GetAchievementCriteriaInfo(achievementID, i)` picks the third value.
- [x] **Step 2:** in `Build`, between the faction (3) and the instances (4), add the line. `row` can be `nil` for a map that is not in `ns.Zones`.
  - White (`1, 1, 1`) while areas are left, green (`0.25, 0.75, 0.25`) when complete. Keep the green in a constant at the top of the file, since it may be tuned in game.
  - Add 1 to `lines` only when the line is shown: `AddSeparatorLine` uses it to find its place.
- [x] **Step 3:** renumber the instances comment to 5, and add the explored count to the file's header comment.
- [x] **Step 4:** `.\scripts\check.ps1` passes. Claude reviews.
- [x] **Step 5:** quick look in game after `/reload`: hover Badlands on Eastern Kingdoms. Expected: an `Explored` line and no Lua error. Commit: `[T2] feat(tooltip): explored areas of the hovered zone`.

### Task 4: P69 in game, then the docs [T4, Claude; the user runs the checks]

**Files:** `notes/beta-probes.md`, the design doc, `CLAUDE.md`, the spec and this plan

- [x] **Step 1:** the user runs the five P69 checks in the spec. Check 4 (the count goes up after a "Discovered..." message) can wait for normal play; if it does, it goes in a `notes/todo-p69-pending-checks.md`.
- [x] **Step 2:** record P69 in `notes/beta-probes.md`.
- [x] **Step 3:** update the design doc: the zone tooltip row in "Feature set", the zone fields in the data model, and the Tooltip module spec.
- [x] **Step 4:** update the status in `CLAUDE.md`, the spec and this plan. Commit: `[T4] docs: step 5.8 done, explored areas in the Tooltip`.

**Rollback:** revert the Task 3 commit; the data and the `Logic` function have no effect without it.
