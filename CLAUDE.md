# Lodestar

World of Warcraft: Forever addon that shows zone level ranges, instance entrances, coordinates and a zone tooltip on the world map. Hobby project released for fun (GitHub Releases for friends now, CurseForge after the MVP), MIT licensed, English client only, original art only.

The design doc is the source of truth: `docs/Lodestar – WoW Forever Map Addon Design Doc.md`. Read the relevant section before changing code, and update the doc when a decision changes.

## How work happens here

- Claude Code cannot run the game; the user is the test harness. They `/reload` in game and report back.
- In-game output (`/ls probe`, `/ls dump`, caught errors) is read from `WTF/Account/<ACCOUNT>/SavedVariables/Lodestar.lua` in the game folder (exact path in `notes/environment.md`). Never edit that file: the game overwrites it at logout.
- Probe results live in `notes/beta-probes.md`: P1-P17 as in the doc's "Beta verification checklist", then P18 onwards for the in-game checks of each step (the step spec reserves the numbers).
- The user is learning Lua and writes the addon's Lua code; Claude gives a small spec with hints, then reviews, runs the checks and points out issues instead of rewriting their code. Claude writes tooling and config (scripts, `.luacheckrc`, settings) and edits code only when asked.

## Rules

- Lua 5.1 only. Always declare variables `local`. Indent with 2 spaces.
- One shared namespace: every file starts with `local addonName, ns = ...`.
- No new globals except those allowed by the doc's "One namespace" rule (`LodestarDB`, slash command globals, `LodestarTooltip`, `LodestarCopyFrame`, `Lodestar...PinMixin`). Every allowed global is listed in `.luacheckrc`.
- Game-independent logic goes in `Logic.lua` with no WoW API calls, and gets unit tests.
- Evidence rule: use only WoW APIs confirmed in `notes/beta-probes.md`. If an API is not confirmed there, ask the user to probe it; do not guess. The WoW API annotations in `tools/wow-api` (Zed autocomplete) describe Retail/Classic, not Forever, and are not evidence.
- Reading reference: the `forever` branch of [Gethe/wow-ui-source](https://github.com/Gethe/wow-ui-source) mirrors Forever's own Blizzard UI Lua/XML (and `Blizzard_APIDocumentation`). Read it to find candidates and plan probes; it is still not evidence, and nothing from it is copied into the repo.
- When an API is confirmed or used, add it to `read_globals` in `.luacheckrc`.
- Map overlays are data providers with pins from `Pins.xml`; never create frames or FontStrings inside `OnUpdate` or per map refresh.
- No taint: never replace or reassign Blizzard functions or fields; use `hooksecurefunc` or `HookScript`; `SetScript` only on our own frames.
- No libraries (Ace3 etc.) without asking. Allowed: QuestieDB as an optional runtime quest source (2026-11-18); its data is read through its API, never copied into the repo.
- Never copy Blizzard UI source or Warcraft Wiki text into the repo; facts (IDs, level ranges, coordinates) are fine.
- After every change run `scripts/check.ps1` (luacheck + tests) and fix failures before reporting done.

## Forever platform facts

Confirmed in game; details and probe results in `notes/beta-probes.md`.

- Forever's UI is Mainline and has no `MapCanvasPinTemplate`: pin templates in `Pins.xml` are plain virtual frames (P36).
- Pins get an empty `CheckMouseButtonPassthrough`, and map size is followed through `EventRegistry`, not by hooking `Maximize`/`Minimize`; both keep combat free of taint (P42).
- Pin templates have no `OnEnter`/`OnLeave`: `AcquirePin` asserts (P59-P60).
- The map sets a pin's frame level from its level type at each acquire; the default (2000) sits under the explored-area art (2002), which hides pins on zone maps, so pins that must show there take a type through `UseFrameLevelType` in `OnLoad` (instance markers: `PIN_FRAME_LEVEL_DUNGEON_ENTRANCE`, 2015; P72-P73).
- Quest-color yellow reaches 4 levels below the player (P35).
- The fog of war reports a piece as uncovered in some zones the character never visited (P70), so "entered a zone" counts the areas of its "Explore" achievement (`ns.IsZoneEntered`); an entrance's spot still reads the fog of war (P44); addon textures load with alpha (P46).
- No zone shape fits the painted borders (Blizzard's highlight art cannot be tinted; grid and traced masks spill), so zones are marked with pins, not fills (P48-P51).

## Status

- Design: draft, all review fixes applied.
- M0-M2 done. Step specs live in `notes/spec-<step>-<topic>.md`. `Data/Zones.lua` and `Data/Instances.lua` (43 instances) are checked by `tests/zones_spec.lua` and `tests/instances_spec.lua`; where each range comes from is in the doc's Zones and Instances "Level source". Every `Logic.lua` function has unit tests; local paths are in `notes/environment.md`.
- M3 (data): ongoing alongside M5.
- M4-M5 (overlays): steps 4.1-5.8 done: zone labels and threat pins (one skull-only pin for both map sizes, hand-set `labelX, labelY` for all 43 continent zones, `/ls place`), instance markers (one per door, revealed through the fog of war, `/ls reveal`; Ruins and Temple of Ahn'Qiraj share one) and the zone Tooltip on continent maps (name, faction icon, range, faction, explored areas, instances once the zone was entered; done 2026-12-02, P62; explored areas 2026-12-16, P69: counts the areas of the zone's "Explore" achievement, since its completed flag is account-wide, P68). Shen'dralas stays unlabeled until an in-game source gives its range.
- Release pipeline: done 2026-11-28 (`notes/spec-release-pipeline.md`). A `v*` tag publishes a GitHub Release through the BigWigs packager; release builds show only player commands (`/ls dev` for the rest); steps under "Releasing" in the design doc. Latest: `v0.2.0-beta1` (pre-release).
- Art pass 1 (threat pin, `notes/spec-art-threat-pin.md`): done 2026-12-08. A painted skull of stained bone, two layers per size (pre-colored bone + white tint layer), P66 passed (level-up recolor pending in play). New art follows the `lodestar-art` skill (`.claude/skills/lodestar-art/`, with its style bible).
- Other candidates: a pin placement pass (skulls still touching markers and Questie icons), the instance markers' own art (next art pass, through the skill), the Forever zones' `faction` values (Mount Hyjal, Shen'dralas, Zephras Isle wait for a reliable source, since Wowhead may still be speculative for the new zones (2026-12-02); Riverglades set to Contested; the game gives no faction, P64), the M5 wrap-up.
- Pending in game: `notes/todo-p54-pending-checks.md`, `notes/todo-p60-pending-checks.md`, `notes/todo-p62-pending-checks.md`, P66 check 9 (threat pin recolor at a level-up).
- M7 (quest tracking): on hold since 2026-12-03. Dungeon quests dropped (the user relies on DungeonJournal); the rest is reassessed after the user plays with Questie for a while; see the doc's "Quest tracking".
