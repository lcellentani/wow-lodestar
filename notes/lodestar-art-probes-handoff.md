# Lodestar art: probe design handoff

Audience: Claude Code CLI, working inside the `wow-lodestar` repo.
Author: Ludo, with Claude (desktop chat). Date: 2026-12-03.

## 1. Why this exists

Lodestar's visuals feel detached from the game's own look. We want the addon art to match WoW's UI, probably as pixel art for pins, icons and crests. Before drawing anything we need hard data about how the game's own UI is built: exact sizes, atlas names, colours, fonts, states. Screenshots alone are scaled and cannot give exact pixel sizes.

Your job in this session: **design and build probes** that collect this data from the live client, run them with me, and turn the results into a style bible. After that, we design the `lodestar-art` skills as a Claude Code plugin in this session.

This is the same approach that worked well while building the addon: small probes, run in the real client, results written to disk, decisions made from evidence.

## 2. Environment facts (verify, do not trust)

- Client: WoW Forever (classic-era content on a modern client). Interface version seen in Lodestar's load message: 16001.
- The map is the modern Blizzard map: `WorldMapFrame`, `WorldMapFrame.ScrollContainer`, `WorldMapFrame.BorderFrame`, `MapCanvasPinMixin`, `AcquirePin`. The Map & Quest Log is a combined panel.
- Lodestar already uses a Blizzard atlas for tooltips (`Tooltip-NineSlice-Center`).
- `/framestack` works in my client and was used for earlier inspection.
- **Verify every API before relying on it** with `/dump type(<api>)` in game. Do not assume retail APIs exist.

## 3. What we already know (hypotheses to confirm or correct)

Measured from about 21 of ~290 screenshots in `D:\DEV\wow-lodestar\screenshots`. Downscaled, so sizes are approximate.

| Role | Value |
|---|---|
| UI gold (titles, numbers) | `#FFD100` |
| Tooltip border, light / dark edge | `#90714A` / `#28221A` |
| Tooltip fill | `#060813`, near-black navy, high alpha |
| Map header bar | `#040404`, breadcrumb tab red `#7B1D0F` |
| Danger-level red | about `#A32921` |
| Dungeon pin | yellow `#F8D000`, near-black ring `#100800`, skull glyph |
| Dimmed pin | grey `#787878`, ring `#181008` |
| Teal ring marker | body `#488880`, rim `#907020` (owner unknown: Lodestar, Blizzard or other addon?) |
| Parchment mid-tones | `#807050`, `#706040`, `#808060`, `#707060` |

## 4. Probe goals

Design probes that answer each of these. You choose the mechanism (a dev-only probe addon writing to SavedVariables, slash commands, hooks), but follow the rules in section 5.

**P1. Map pin inventory (highest priority).**
For every pin currently on the world map and zone map, record: pin template, owner (Blizzard or addon name if detectable), texture atlas or file ID, texture size, frame size, scale, effective scale, strata and level, alpha, vertex colour, desaturation, tex coords. Cover quest markers in every state (available, in progress, ready to turn in, repeatable, low level/grey), flight points, dungeon and raid entrances, player arrow, party members, corpse, and Lodestar's own pins.

**P2. Atlas info.**
For every atlas name found, call the atlas info API and record width, height, file, and tex coords. This gives exact sizes without guessing.

**P3. State changes.**
Hover, selection, highlight, and dimmed/completed states. Hook enter/leave and record what changes (alpha, scale, desaturation, glow textures, tooltips). This decides how Lodestar's "completed = dimmed" pins should behave.

**P4. Panel and widget anatomy.**
For the Map & Quest Log panel: NineSlice layout and piece atlases, breadcrumb tab, close and maximize buttons, plus/minus buttons, scrollbar, search box, tabs. Record atlas names, sizes, colours.

**P5. Fonts and text.**
Font objects used for zone names, level ranges, tooltip title and body: font path, size, flags (outline), text colour, shadow colour and offset.

**P6. Scale and environment.**
Screen size, `UIParent` effective scale, `WorldMapFrame` scale, canvas scale and pin scale at different zoom levels, so we can size textures for real on-screen pixels.

**P7. Background legibility set.**
A repeatable way to capture the same pin over different map backgrounds (green zone, red/orange zone, snow, sea, undiscovered dark area, city map, dungeon map). A slash command that cycles maps and calls the screenshot API, or a checklist for me to follow by hand. Pick whichever is more reliable.

**P8. Faction crests and badges.**
Atlas names, sizes and positions of the Horde and Alliance crests in tooltips and on the map.

## 5. Rules for the probes

- Read-only. They must not change gameplay, alter protected frames, or risk taint.
- Dev-only. Keep the probe addon in a separate folder (for example `tools/probe/LodestarProbe/`), excluded from release packaging.
- Output goes to SavedVariables as structured Lua tables, plus a small Python or Node script that converts them to JSON or Markdown under `art/reference/probes/`. Remember SavedVariables are written on `/reload` or logout, so say so in the run instructions.
- Record **names, sizes and numbers only**. Do not extract, copy or commit Blizzard texture files. We draw originals.
- Each probe has a slash command, a one-line purpose, and a documented output table.
- Tell me exactly what I must do in game for each probe (which zone, which window, what to hover) as a short numbered checklist. Keep my steps minimal.
- If an API is missing, say so and propose a fallback instead of guessing.

## 6. Working plan

1. Read this file, the repo structure, and the screenshots folder (sample it, do not read all ~290).
2. Propose the probe design in one short message: which probes, what each records, my in-game steps. Wait for my approval.
3. Build the probe addon and the converter script. Add tests for the converter where practical.
4. Give me the run checklist. I run it in game, then `/reload`.
5. Read the results and write `art/reference/style-bible.md`: replace the screenshot-based guesses in section 3 with measured values, mark what stayed uncertain.
6. Report gaps. If something is still unknown, design a second round of probes.
7. Then, together with me, design the `lodestar-art` plugin (skills, optional validator scripts, brief template, export step) inside this repo or my existing plugin marketplace repo. Decide the location with me.

## 7. Planned shape of the `lodestar-art` skills (starting point)

- A brief step that asks for element, states, size, and where it appears.
- A style bible loaded from `art/reference/style-bible.md`, which comes from probe data.
- Pixel art drawn in code (Python + Pillow) on a grid with a locked palette. One approved master first, then the set derived from it.
- An in-context check: composite the 1x asset onto real screenshot crops of the actual backgrounds, then judge it.
- Validators: power-of-two size, binary alpha, palette lock, readability on light and dark backgrounds.
- Export as 32-bit uncompressed TGA to the addon's media folder, with the Lua texture path noted.

Open questions for me to answer when asked:
- Which pins on the map are Lodestar's own?
- My UI scale and resolution when taking captures.
- Preferred media folder and texture format in the repo.

## 8. Definition of done for this phase

- Probes ran in the live client and their output is committed under `art/reference/probes/`.
- `art/reference/style-bible.md` exists with measured values and a list of remaining unknowns.
- I have approved moving on to designing the plugin.
