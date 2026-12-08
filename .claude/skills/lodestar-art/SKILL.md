---
name: lodestar-art
description: Use when drawing, redrawing or reviewing any Lodestar visual (map pins, instance markers, icons, crests, tooltip or panel art), or when the user says Lodestar's art looks foreign, flat, too loud or detached from the game's map.
---

# Lodestar art

## Overview

The user is not an artist and cannot direct art in words. Claude brings the judgment: measure what the game does, draw concrete options in code, show them on real screenshots at true size, and let the user choose by looking. Art is a build: measured values in, a script draws, a page shows, the user picks, an export ships, a probe checks in game.

Reference files beside this one:
- `style-bible.md`: measured values, the house style of map pins, the approved threat pin. Read it before drawing.
- The tools are in `scripts/` (see "Tools"); working files go in the git-ignored `art/`.

## The method (one art job)

1. **Spec first** (`notes/spec-art-<topic>.md`, the spec-new skill): why it looks foreign today (Claude's read, confirmed on screenshots), goals judged by the user's eye, what stays (meaning, behavior), what may change, anti-goals (louder or busier than today, copying Blizzard pixels). Reserve probe numbers (the next free ones after the last `### P<n>` in `notes/beta-probes.md`): one for measurements and screenshots, one for the in-game check.
2. **Measure before drawing.** Take sizes and scale from `style-bible.md` when they cover the case. If not, a probe (`notes/beta-probes.md` rules: every API checked first). For a new kind of object, find the game's closest native art and look at it large in game (as P67 did with the skull raid marker: a `/run` texture at 256 units on a grey square): the reference is measured, never traced or copied.
   Screenshots for compositing come in pairs: as-is, and "clean" with the module being redrawn turned off (`/ls toggle <Module>`, e.g. `ThreatOverlay`, `Instances`), same view, minimum zoom. Cover every map the art shows on (continent and zone maps, small and maximized).
3. **Answer the size question explicitly:** Blizzard's map icons keep one size on both map sizes; Lodestar's pins grow with the maximized map (P65). Each new pin states which it does, and why.
4. **Three directions** that differ on real axes (shape, plate or no plate, how color is carried, loud or quiet), not three tints of one idea. Drawn by a new script in `scripts/` (`<topic>_directions.py`) that imports the helpers of `scripts/art_directions.py`; its `main`, crops and `find_pins.py` are the threat pin's (see "Tools").
5. **One artifact page** (claude-artifacts server, read its guide first): for each direction, crops of real screenshots with the art composited at true size, both map sizes, every color state, every background (parchment, green, orange/red zones, coast, sea), **today's crop beside it**, plus large close-ups (drawn with the zoom parameter so blur radii scale, not upscaled). Name each direction's weakest point. The user answers by letter or asks for a mix; refine on the same page, one round per answer, until approved.
6. **Write the approved design into the spec** ("The approved ..." section): shape, size in UI units and px, color rule, depth, edge, shadow, the exact drawing function and arguments.
7. **Ship** (see "Shipping") with an export that re-checks itself, then `scripts/check.ps1` and the package dry run with `scripts/check-package.ps1`.
8. **Probe in game** (checklist in the spec): client restart, both map sizes, all color states, backgrounds, fully zoomed (pins grow up to 1.2), `/reload`, the user's verdict. Record it in `notes/beta-probes.md`.
9. **Grow the style bible** with what this job measured and decided.

## Rules

- **Originals only.** Measure Blizzard's sizes, palette and shading; never trace, copy or ship extracted game art (CurseForge rule).
- **Native icons are painted objects with thin outlines and no plates:** light from the top left, a 1 px dark but not black outline, a soft drop shadow. No flat fills, no perfect machined rings.
- **Color states come from the client** (`GetQuestDifficultyColor` for fit levels; design doc "Client first"). A pure tint (texture times color) ships as one white or grey texture with `SetVertexColor`. A mix (bone plus a share of the color) cannot be drawn by one multiply: split it into a pre-colored layer and a white tint layer (`scripts/make_marker_art.py`, docstring). Art with no color state ships pre-colored.
- **Taken meanings:** the skull means threat and the five fit colors mean fit level. Other art uses neither; two kinds of one object (dungeon, raid) differ by shape before color.
- **Art size is not hover size.** The texture's size is set in `Pins.xml` (centered); a pin that takes the mouse keeps its frame size (`SetSize` in Lua) as the hover area. An addon file goes on a texture with `SetTexture("Interface\\AddOns\\Lodestar\\Media\\<name>")` (P46, P67).
- **Draw at true screen pixels:** 1 UI unit = 1.8 px at minimum zoom on the user's setup (P65). Textures 64x64, one texture pixel per screen pixel; `Pins.xml` size = 64 / 1.8 = 35.556 UI units. Supersample (`SS = 6`) and box-filter down.
- **Nothing that lives in one pixel.** Details under about 2 px are noise; the art must survive the 1.2 zoom and other UI scales.
- **Code split:** Claude writes scripts, `Media/` files, `Pins.xml`, notes [T4]; the user writes any `Pins.lua` / module Lua from a short spec with hints [T2]. Separate commits. `Media/` holds only files the game loads.

## Lessons that cut rounds

| Seen | Do instead |
|---|---|
| A face or shape that tapers to the bottom reads as a drop or a bulb | Keep a broad dome and a jaw that does not narrow; check the silhouette alone, dark on parchment |
| The user's shape request is ambiguous ("wider jaw") | Ask for a screenshot with the spot marked before drawing |
| Working from memory of a game icon | Put the real one on screen large (P67) and measure it |
| A thin colored rim or small colored glyph gets lost | Color needs area; a white or bone object keeps the idea, its fill carries the color |
| Full saturated client colors on the parchment look loud | Stain a neutral material toward the color (the pin: bone 60% toward the fit color) |
| The mouth or the eyes decide the character | Spend the detail there; drop details under 2 px elsewhere |
| A close-up upscaled from true size looks blurry, one drawn large looks too crisp | Draw close-ups with the zoom parameter (radii in true px times zoom) |

## Tools

```
python scripts/art_directions.py screenshots/p65 art/pass1/round12 --round=12   # directions on real crops
python scripts/make_marker_art.py Media --preview=art/pass1/export/preview.png   # export + self-check
```

- `scripts/art_directions.py` (the threat pin's script): shapes as signed distances (`ellipse`, `smin`, `r_flare`), `mask` (supersampled), `down`, `planes` (painted light), `tone`, `shadow`, `Pin.layer`, `composite` onto screenshots via `scripts/find_pins.py`, `strips` (every color on every background), `closeups`. Each round keeps its directions in `ROUNDS`, so a past round can be redrawn. Its `main`, `CROPS`, `FIND`, `PATCHES` and `today` are tied to the P65 screenshots and the threat pin; a new job imports the helpers and writes its own.
- `scripts/find_pins.py`: finds threat pins on a screenshot by their fit color (diff against the clean shot); other art needs its own positions (a hand list or a diff against its clean shot).
- `scripts/make_marker_art.py`: exports the approved threat pin as TGA layers, recombines the 8-bit files as the game blends them in all five client colors and prints the max error against the drawing (accept under about 2 of 255). A new kind of art gets its own exporter on the same pattern: draw, quantize, write TGA, recombine, report the max error.
- Pillow is local tooling only (`pip install --user pillow`), never used by the addon.

## Shipping

- 32-bit uncompressed TGA, top-left origin, straight alpha, 64x64. New files need a client restart; changed ones reload on `/reload`.
- The package dry run copies only files git knows: `git add` new textures before `tools/packager/release.sh -d -z`, then `scripts/check-package.ps1 .release/Lodestar`.
- Commit order: Claude's textures and XML [T4], then the user's Lua [T2], together, so the tree never loads half a change.

## Common mistakes

- Sizing new art "between ring and `?`" by habit: size it against the native icons it will stand next to, and say whether it grows on the maximized map.
- Checking art on a flat color instead of real crops, or at a size that is not the true on-screen size.
- Showing options without today's look beside them.
- Writing `\t` in paths through a bash heredoc into Python: it becomes a tab (`Media\threat` broke this way). Use `chr(92)` or the Edit tool.
- Forgetting that a pin's alpha rule must allow the soft shadow: soft alpha is fine; a blanket "binary alpha" rule is wrong.
