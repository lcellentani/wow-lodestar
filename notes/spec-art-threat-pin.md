# Art pass 1: the threat pin, and the art skill it teaches

Status: **Done 2026-12-08** (steps 4-7: built `a277ac7`/`60ef815`, P66 passed, skill `6b7b9d4`, docs). Approved 2026-12-07 (drafted 2026-12-03 from a brainstorm the same day). Approach B chosen by the user (below); reviewed by a builder check, three answers folded in; the last open question answered 2026-12-07. Pin design approved 2026-12-08 (steps 2-3 done, see "The approved pin"). Probe numbers reserved: **P65** (measurements, before any art) and **P66** (the chosen pin in game).
Design doc reference: "Difficulty colors" (the fit color), "ThreatOverlay" (Module specs), "Two map sizes, two questions" (Feature set). Inputs from the user: `notes/lodestar-art-probes-handoff.md` and `notes/lodestar-art.skill` (the first draft of the `lodestar-art` skill, written in a desktop chat from about 21 screenshots); both retired in step 6, still in git history before it.

## Why

Lodestar's own art feels detached from the game. The user is not an artist and cannot direct art in words, so Claude has to bring the art judgment: measure what the game does, propose concrete options, and let the user choose by looking. The lasting result is a `lodestar-art` skill that makes this repeatable for every later visual (tooltip, settings panel, future pins). The first use, and the source of what the skill says, is the visual the user finds most foreign: the threat pin.

What is foreign about it today (Claude's read, confirmed by the user on 2026-12-03 from screenshots 2026-12-02 230335 and 212335, Eastern Kingdoms with only Lodestar loaded):

1. **Flat, not painted.** The game's icons next to it (the instance rings from the `Dungeon` and `Raid` atlases, the city houses, the quest `?`) are shaded: lighter on top, darker below, a slight bevel. The threat pin is one flat color with a flat skull cut out.
2. **Too loud.** The fit colors come straight from `GetQuestDifficultyColor`: pure, saturated red and yellow. The game's own gold is warmer and duller, so it belongs to the parchment; the pins sit on it.
3. **Too big and too clean.** The pin is larger than every native icon near it, and its outline is a perfect ring; the game's edges look worn and a little soft. A safe yellow pin is as loud as a red one, so the eye goes to the pins first.

On those maps the threat pins are the only art Lodestar draws itself (instance markers use Blizzard atlases, `Pins.lua:25`; the houses are the game's), which is why they stand out.

## Approaches (decided 2026-12-03)

- **A. Measure everything, then write the skill, then redraw.** The handoff's plan: a probe addon for its eight areas (pin inventory, atlas sizes, hover/dimmed states, map panel anatomy, fonts, scale, background captures, faction crests), a full style bible, the skill rebuilt on it, then the pin. Rejected: weeks before a better pin is visible, and most of the data serves things not being changed now (panels, fonts, quest states that only M7 needed; M7 is on hold).
- **B. Small probe round, redraw the pin, write the skill from what worked.** **Chosen.** Probe only what the pin needs, draw three directions shown on real map crops, the user picks, the winner is checked in game, then the skill is written from the pass: the measurements, the rules that made the difference, the checks that caught problems. The style bible starts with map pins only and grows with each later art job.
- **C. Write the skill now from general art knowledge and screenshots.** Dropped: that is how the current draft was made, and it already holds four errors (it took Lodestar's own skulls for Blizzard's dungeon pins, its alpha rule forbids the soft shadow approved in step 5.5, its level colors leave out green and orange, its probe numbers clash with ours).

## Goals

1. Next to the instance rings, the city houses and the quest `?`, on both map sizes, the threat pin looks like it belongs to the same map. Judged by the user in game (P66), after choosing among three directions shown on crops of real screenshots.
2. The five fit colors (grey, green, yellow, orange, red) are still told apart at a glance at both sizes, on every background they land on (parchment, green, orange and red zones, coast and sea).
3. A `lodestar-art` skill exists afterwards, written from this pass, replacing the draft; its rules and checks are ones this pass actually used.

## Non-goals

- **Other art.** Instance markers, the Tooltip, the settings panel, crests: later passes, each growing the style bible.
- **The handoff's full probe inventory.** Panel anatomy, fonts, hover and dimmed states, faction crests and background capture tooling wait until a pass needs them.
- **Pin behavior.** Which zones get a pin, positions (`labelX, labelY`), the fit-level rule, recolor on level-up, mouse-free: unchanged.
- **The placement pass** (skulls touching markers, a known candidate). If the pin gets smaller, some overlaps go away; the placement pass runs after this one, on the new size.

## Anti-goals

- A pin that is louder or busier than today, or that hides the painted map under it.
- Copying Blizzard art pixel for pixel or shipping extracted game files. Originals only (CurseForge rule, design doc "Open questions"); measuring Blizzard's sizes, palette and shading is fine.
- Losing the warning: a red pin must still stop the eye on the small map.

## Constraints

- **What stays** (confirmed 2026-12-03): the color means the fit level; the skull is the symbol unless a direction shows a better one; two sizes (small map, maximized map); no tab; mouse-free.
- **What may change:** shading, saturation and palette, outline, size, the disc itself, and how loud a safe zone is compared with a dangerous one.
- **The disc, its dark plate and its soft shadow are all open** (they are part of "the disc itself"). A direction may drop them, for example a shaded skull straight on the parchment. What the draft skill got wrong is a blanket rule against soft alpha, not the shadow as such.
- **Scale target** *(Claude's call)*. Lodestar is released, so players run other UI scales and resolutions, and the pin grows up to 20% when the map is zoomed in (`SetScalingLimits(1, 1.0, 1.2)` in `Pins.lua`). The art is drawn and judged at the user's setup at minimum zoom (the P65 numbers), but must survive resampling: supersampled sources as today, no detail that exists only as a single pixel. P66 also looks at the pins fully zoomed in.
- **Quiet safe zones: one direction of three** (decided 2026-12-03). Two directions keep one shape and size for all five fit colors, changing only color and strength. The third may make grey and green pins quieter in form too (smaller or fainter), so only orange and red stop the eye; the user judges it by eye next to the uniform ones. If it is picked, size or alpha per fit level goes into `Pins.lua` as a small user task [T2], and goal 2 is read as "still found when looked for" for grey and green.
- **Tinting.** Today every pin texture is white with the shape in alpha and tinted with `SetVertexColor` (`Pins.lua:11-14`; P46). Vertex color multiplies, so shading can be baked into a grey texture and still serve all five colors from one file. Preferred over pre-colored files per color and size; the builder may break this if a direction needs it, and says why.
- **Colors.** The pin's color comes from the client's `GetQuestDifficultyColor` ("Client first" in the design doc). Muting it means either a darker or shaded texture under the same tint, or Lodestar's own five-color palette. The second changes the design doc's "Difficulty colors"; it is allowed only if the user picks a direction that needs it, and then the doc is updated.
- **Evidence rule.** Every API in P65 is checked before its result is used (`notes/beta-probes.md`). Confirmed already: `C_Texture.GetAtlasInfo` (width, height, file, tex coords; P41, P61), `SetAtlas` (P41), addon textures with alpha (P46).
- **Code split, as in earlier steps.** Claude: the art script, the textures in `Media/`, `Pins.xml`, the preview and compositing tooling, notes [T4]. The user: any change in `Pins.lua` (tint values, sizes in `OnAcquired`), from a short spec with hints [T2]. Separate commits.
- **Tooling.** The art script `scripts/make_marker_art.py` uses only the standard library and writes TGA. Compositing onto PNG screenshots needs Pillow (Claude's call: installed with `pip install --user pillow`, used only by local tooling, never by the addon). Working files stay in the git-ignored `art/`; `Media/` holds only files the game loads.

## How the pass runs

1. **P65, measurements** (in game, the user, a few minutes; checklist below). Gives the native icons' real sizes and the on-screen scale, so directions are drawn for true screen pixels.
2. **Three directions.** Claude extends the art script (or adds a sibling) and draws three directions that differ on the axes above, not three tints of one idea. Each is composited at true on-screen size onto crops of the user's screenshots, next to the rings, houses and `?` already in them, at both map sizes and in all five colors. Shown as one page (an artifact, as the 2026-11-07 and 2026-11-09 mockups were). The user picks one or asks for a mix; Claude names each direction's weakest point.
3. **Refine** the chosen direction on the same page until the user approves it.
4. **Build.** Textures into `Media/`, `Pins.xml` if the layers change, the user's `Pins.lua` changes if any; `scripts/check.ps1` and `scripts/check-package.ps1` pass.
5. **P66, in game** (checklist written once the direction is chosen): both map sizes, all five colors reachable on one character (or with `/ls reveal` and levels shown by neighbors), the backgrounds in goal 2, next to rings and houses, `/reload` and level-up recolor, no errors.
6. **The skill.** *Done 2026-12-08: `.claude/skills/lodestar-art/` (`SKILL.md`, `style-bible.md`), tested with a planning-only sample job (instance markers) without and with the skill; the with-skill plan answered the size question, planned an in-game native reference and today's look beside the options, and its gaps were folded in.* Claude rewrites `lodestar-art` from this pass: the measured values (marked measured or estimated), the rules that decided the pick, the checks that ran (alpha rules matching what was approved, palette, readability on light and dark crops), and the in-context page as the standard way to show options. It lives in this repo, `.claude/skills/lodestar-art/` (decided 2026-12-07), together with what it grows into: the style bible (map pins first) and the measured values as reference files beside `SKILL.md`. The tooling it points to stays where it is (`scripts/`, the git-ignored `art/`). `.claude` goes into the `.pkgmeta` ignore list in the same commit, so it never reaches the release zip (`scripts/check-package.ps1` would fail on it anyway). The draft files in `notes/` are retired.
7. **Docs.** *Done 2026-12-08: design doc ThreatOverlay Look, sizes and Art (the palette did not change: "Difficulty colors" stays), the instance marker size (24 small), the repo layout; CLAUDE.md status.* Design doc ("Difficulty colors" if the palette changed, ThreatOverlay look), CLAUDE.md status, this spec Done.

## P65: measurements (before any art)

**Done 2026-12-07**; results in `notes/beta-probes.md`, P65. What it means for the directions:
- At minimum zoom every map pin is drawn at 1.8 screen pixels per UI unit on the user's setup.
- The visible native icons on the small map: house ~26 px, ring ~22 px, `?` ~34 px. Our disc is ~40 px, the largest.
- Blizzard's icons keep one size on the maximized map; ours grow (disc 54 px). So each direction also answers: grow with the map or not.
- The `?` is the nearest native reference: a shaded yellow disc with a dark, slightly irregular outline.

What is needed, each API checked first (`/dump <api> ~= nil`) where not already in `notes/beta-probes.md`:

1. **Native icon sizes:** `C_Texture.GetAtlasInfo` for `Dungeon` and `Raid` (width, height). The atlas names of the city house and the quest `?` are not known yet: found by hovering them with `/fstack` (the user did the same for the faction atlases in P61), then measured the same way.
2. **On-screen size:** the effective scale of a Lodestar threat pin and of a native pin next to it, on the small and the maximized map (`GetEffectiveScale` and `GetSize` on the pin frames), so the art is drawn one texture pixel per screen pixel.
3. **Screen and UI scale:** `GetPhysicalScreenSize`, `UIParent:GetEffectiveScale()`, and the `uiScale` / `useUiScale` CVars, so the screenshots can be cropped at true size.
4. **Fresh screenshots** for the crops, Lodestar alone, both map sizes: one continent with parchment, green and red/orange zones and a coast (Eastern Kingdoms as in 230335), with at least one ring, one house and one `?` near a pin.

Whether a native pin frame can be reached from a `/run` line (for item 2) is itself part of the probe; the fallback is measuring both pins on a screenshot taken at a known UI scale.

### The run (prepared 2026-12-07)

**Setup.** Lodestar alone (other addons off, as for every probe). The character stands in an Eastern Kingdoms zone that has neighbors, so the small map shows threat pins. Never zoom the map during the run: the pins grow up to 20% when zoomed, and we want the minimum. Take a screenshot of the chat after each step (or of any error).

How the measuring works: the map keeps its pins in `WorldMapFrame.pinPools`, one pool per template name (Blizzard's `MapCanvasMixin`; reading it from `/run` taints nothing). `WorldMapFrame:EnumeratePinsByTemplate(T)` walks the pins of one template. For each texture of a pin, Claude works out its size in screen pixels afterwards: `width * effective scale * physical screen height / 768` (UI units are based on a 768-pixel-high screen). This keeps the lines in game short.

**1. Do the APIs exist?** Out of the map. Expected: five `true`.

```
/dump WorldMapFrame.pinPools ~= nil, WorldMapFrame.EnumeratePinsByTemplate ~= nil, GetPhysicalScreenSize ~= nil, GetCVar ~= nil, UIParent.GetEffectiveScale ~= nil
```

If either of the first two is `false`, skip steps 4, 6 and 7 below. The fallback is measuring on the screenshots of step 8, using the scale from step 2.

**2. Screen and UI scale** (item 3). Expected: two numbers (for example `2560 1440`), then the effective scale, the scale, and the two CVars as strings.

```
/dump GetPhysicalScreenSize()
```

```
/dump UIParent:GetEffectiveScale(), UIParent:GetScale(), GetCVar("uiScale"), GetCVar("useUiScale")
```

**3. The Dungeon and Raid atlases** (item 1). Expected: a table each, with `width`, `height`, `file` and the tex coords, as in P61.

```
/dump C_Texture.GetAtlasInfo("Dungeon")
```

```
/dump C_Texture.GetAtlasInfo("Raid")
```

**4. Which pins are on the map.** Open the small map on Eastern Kingdoms, press Enter to type with the map open, and run the line below. Expected: one line per template, with how many pins of that template are shown. Ours are `LodestarThreatPinTemplate` and `LodestarInstancePinTemplate`. The city houses and the quest `?` are among the others.

```
/run for t,pool in pairs(WorldMapFrame.pinPools) do local n=0 for _ in pool:EnumerateActive() do n=n+1 end print(t,n) end
```

**5. Which template is the house, which the `?`.** Run `/fstack`, hover a city house (Stormwind is fine), then a quest `?`, and take a screenshot of each. The frame names show which template each one uses. Pressing Ctrl while `/fstack` is on may also show the texture or atlas name; include it in the screenshot if it does. Run `/fstack` again to turn it off.

**6. Measure each template, small map.** Two lines per template. In each, replace `X` with a template name from step 4, keeping the quotes. Run both for `LodestarThreatPinTemplate`, `LodestarInstancePinTemplate`, the house's template and the `?`'s template. Each line reads only the first pin of that template. Claude turns the sizes into screen pixels using the screen height from step 2.

Sizes: one line per texture of the pin, with its name, width, height (UI units) and effective scale.

```
/run for p in WorldMapFrame:EnumeratePinsByTemplate("X") do for _,r in ipairs({p:GetRegions()}) do print(r:GetDebugName(),r:GetWidth(),r:GetHeight(),r:GetEffectiveScale()) end break end
```

Names: the pin's map position (0-1, to tell which house or `?` it is), then each texture's name and atlas. `nil` means a file texture (ours) or a text.

```
/run for p in WorldMapFrame:EnumeratePinsByTemplate("X") do print(p.normalizedX,p.normalizedY) for _,r in ipairs({p:GetRegions()}) do print(r:GetDebugName(),r.GetAtlas and r:GetAtlas()) end break end
```

- If a line errors on `GetDebugName`, `GetEffectiveScale` or `GetRegions`, send a screenshot of the error. Claude then gives a shorter line without that call.
- If the textures sit on a child frame rather than on the pin itself (the house or the `?` print no texture), say so. Claude then gives a variant that looks one level down.

**7. The same on the maximized map.** Maximize the map. Run both lines of step 6 again with `LodestarThreatPinLargeTemplate` (the large pins), `LodestarInstancePinTemplate`, the house's template and the `?`'s template. If step 4 shows new templates on the maximized map, run step 4 again first.

**8. Screenshots for the crops** (item 4). Close the chat and take one screenshot of Eastern Kingdoms on the small map and one on the maximized map, not zoomed. Each should show parchment, green, orange and red zones, a coast, and at least one ring, one house and one `?` near a threat pin, as in 230335. The screenshots go into `screenshots/` as usual. The results are written into `notes/beta-probes.md` as P65.

## The approved pin (2026-12-08)

Approved by the user after 12 rounds on the artifact page "Threat Pin Directions" (round 12, direction H2). Drawn by `depth_style(0.8)` in `scripts/art_directions.py` (`--round=12`).

- **No plate, no rim:** a painted skull alone, like the native icons (house, ring, Dungeon). The plate and disc of 5.5-5.7 go.
- **Shape:** the game's skull raid marker as the reference (P67), redrawn, not traced. A round dome with small temple wings, angry eyes under a sloped brow, a triangular nose, three teeth gaps, and a jaw that flares a little (bottom about 1.2 times the top; `r_flare(0.53, 0.64)`).
- **Size:** 15 UI units on the small map, 17 on the maximized map (27 and 31 screen px at P65's scale), between the ring (about 22 px) and the `?` (about 34 px).
- **Color:** bone stained 60% toward the fit color from `GetQuestDifficultyColor`. Grey reads as mid grey; yellow leans mustard in the shadows (the accepted weakest point).
- **Depth:** painted planes (light from the top left) plus the marker's bands at 80%: shadow under the brow and around the orbits, under the cheekbones and beside the nose; light on the cheekbone ridges, the brow and the dome.
- **Edge:** a 1 px warm ink outline (0.16, 0.11, 0.06), dark but not black, and a soft drop shadow (2 px blur, 60%, 1.5 px down). The eye, nose and teeth holes are near black (0.05, 0.04, 0.03).

**Built 2026-12-08 (step 4).** `scripts/make_marker_art.py` exports `Media/threat-bone-<size>.tga` (pre-colored, never tinted) and `Media/threat-tint-<size>.tga` (white, alpha = the fit color's share), 64x64, one texture pixel per screen pixel at P65's scale; recombined in the five client colors they match the approved drawing within 1.9/255. `Pins.xml`: two layers, `Bone` (ARTWORK) and `Tint` (OVERLAY), 35.556 UI units (64 / 1.8). `Pins.lua` (the user): one `self.Tint:SetVertexColor` from `GetQuestDifficultyColor`.

Lessons for step 6: a face that tapers reads as a drop or a bulb; details under about 2 px are noise; the mouth carries the character; a white or bone skull keeps the "skull idea", while color needs area; native icons are painted objects with thin outlines and no plates; measure references in game (P67) rather than from memory; ask for a marked screenshot when a shape request is ambiguous.

## P66: the new pin in game

**Done 2026-12-08**: checks 1-8 pass (record in `notes/beta-probes.md`, P66); 9, the level-up recolor, waits for a ding in play.

**Setup.** Lodestar alone. **Restart the client** (new texture files are not seen by `/reload`). A character in an Eastern Kingdoms zone with neighbors. Screenshot of each step; of any error at once.

1. **Loads.** Log in. Expected: no Lua error, no green squares (a green square = a texture path the game cannot find).
2. **Small map, minimum zoom.** Open it on Eastern Kingdoms. Expected: painted skulls, no disc; about the size between an instance ring and a quest `?`; centered on the same points as before. Screenshot like P65 step 8 (the same view if you can), for a side-by-side with the mockup.
3. **Colors.** Expected: every fit color you can see reads as its color (grey mid grey, green, yellow, orange, red), the same as on the mockup page. For colors your character cannot see on the small map, use `/ls reveal` and the maximized map (step 4); note which of the five you saw.
4. **Maximized map.** Maximize, not zoomed. Expected: slightly bigger skulls (17 vs 15 units), same look. Screenshot showing parchment, green, orange/red zones and a coast.
5. **Backgrounds** (goal 2). On the screenshots of 2 and 4: each skull is found at a glance on parchment, colored zones, coast and sea; a red one stops the eye on the small map.
6. **Zoomed in.** Zoom the map fully in (both sizes). Expected: the skulls grow up to 20% and stay clean: no hard pixel steps, no dark or light fringe around the outline.
7. **Next to native icons.** Expected: a skull near a ring, a house and a `?` looks like it belongs to the same map (goal 1, your judgment).
8. **`/reload`.** Expected: the same pins, same colors, no error.
9. **Level-up recolor** (when it happens in play): with the small map open at the ding, a pin whose fit changes takes its new color. May stay pending, as for P54/P58/P62 check 9.

## Open questions

- [x] **How the stained bone ships (step 4).** Answered 2026-12-08: the two-layer alpha split (the user). The color is bone plus a share of the fit color, not bone times it, so one texture tinted with `SetVertexColor` cannot draw it. The math gives an exact split into two layers with plain alpha blending: a pre-colored bone layer (outline, shadow, holes and the untinted part of the bone) and above it a white layer whose alpha is the fit color's share, tinted with the fit color. Only APIs already in use, and the colors stay the client's. The other routes: an additive tint layer (`SetBlendMode("ADD")`, not probed), or five pre-colored files per map size (the colors baked in, a lookup by fit level in `Pins.lua`). Claude recommends the alpha split.

- [x] Where the finished skill lives (step 6): in this repo, `.claude/skills/lodestar-art/`, with the style bible and later art references beside it (the user, 2026-12-07).
