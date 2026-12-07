---
license: MIT
name: art-style-mastery
description: >
  Quality bars for game graphics: what "realistic" and "stylized" must
  actually look like to ship, with measurable checklists per style (PBR
  realistic, cel, painterly, low-poly clean, neon, retro) and the render
  recipes each bar demands. No game ships below its chosen bar. Use when the
  intake picks a graphics style, when a game "looks cheap", "looks like
  default three.js", or when visuals must reach a defined realistic or
  stylized standard.
---

# Art style mastery — a style is a bar, not a mood board

"Realistic" and "stylized" are not vibes; they are checklists. This skill
defines what each bar MEANS in a browser game and what renders are required
to clear it. The intake chooses the bar; this skill enforces it.

## The shared floor (every style, no exceptions)

- No default-material look: every material is authored (color, roughness/
  metalness or stylized equivalent, variation).
- Lighting is designed: key + fill + rim or ambient scheme; NO flat uniform
  light; fog color = part of the palette.
- Composition: landmark anchor, depth layers (fore/mid/back), the
  `world-building-craft` three questions.
- Anti-tell rules from `human-game-craft`: no uniform placement, no
  untextured big planes, no default purple-gradient menu.

## Bar A — REALISTIC (browser-realistic, honestly scoped)

Target: "screenshot could pass as a modern indie 3D game still."

| Dimension | Requirement |
| --- | --- |
| Materials | PBR workflow: basecolor + roughness/metalness (ORM), normal maps on hero surfaces; texel density consistent |
| Lighting | image-based or well-built 3-point; physically plausible falloff; contact shadows/AO at object bases |
| Post | ACES/AgX tone mapping, subtle bloom ONLY on emissives, slight vignette + film grain ≤3%, color LUT or grade |
| Motion | eased, weighty; secondary motion on cloth/hair/props; no linear tweens on characters |
| Detail | `game-detail-density` layers 1–4 on hero areas; micro-geometry reads at 2× zoom |
| Environment | sky/atmosphere (gradient + scattering or HDRI), distance fog, weather/mood layer |

Realistic traps: plastic look (uniform roughness), floating objects (no
contact shadow), wrong scale (no reference object), dead eyes/hands on
characters — each is an automatic fail at review.

## Bar B — STYLIZED (pick a family; consistency is the bar)

**Cel / toon:** quantized lighting (2–4 bands), strong silhouette shapes,
ink/outlines or rim separation, saturated-but-governed palette (≤3 hues +
neutrals), stepped shadows matching the band count.

**Painterly:** hand-painted texture feel (brush variation baked in), soft
lighting, desaturated-warm or desaturated-cool bias, gentle atmosphere, no
hard PBR speculars.

**Low-poly clean:** silhouette-perfect geometry, vertex-color or flat
palette, AO baked or stylized, motion carries the life (exaggerated squash),
tiny number of materials used brilliantly.

**Neon / synth:** dark base + disciplined emissive accents (interactive
things only — the NEON SWEEP rule), volumetric/glow on emissives, grid/rain/
wet-reflection vocabulary, strict palette (anchor + accent + neutral).

**Retro:** intentional resolution/palette limits (e.g. 320×240 upscaled,
≤32 colors), dithering, chunky pixels consistent everywhere (UI included),
period-correct effects (no modern bloom unless it is the joke).

Stylized traps: mixing families (cel + photoreal textures = fail), gray-box
geometry with a fancy shader (silhouette first!), inconsistent line weight/
outline presence, palette creep beyond the anchor.

## The render recipes each bar demands

- Realistic: `threejs-materials-lighting` + `threejs-postprocessing` +
  `threejs-textures` (PBR set) + `threejs-aaa-graphics-builder`.
- Cel: `shader-programming` (toon ramp), `threejs-shaders`, outline pass.
- Painterly/low-poly: `threejs-materials`, `threejs-geometry`,
  `create-game-assets`.
- Neon: `threejs-lighting` (emissive discipline), `threejs-aaa-vfx-builder`
  (glow), `threejs-postprocessing` (bloom thresholds).
- Retro: `shader-programming` (pixelate/palette), `pixijs-rendering` for 2D.

## Verification (the bar is checked, not hoped)

1. Screenshot every screen + 3 gameplay frames per area.
2. Style checklist above ticked line by line against the screenshots.
3. Zoom-crop audit (`game-detail-density`): flat crop = below bar.
4. Style consistency frame: two areas side by side must read as one world.
   Any unclosed line = the game is NOT done (`quality-first` gates).

## Pack integration

Bar selection comes from `game-intake` (the user's answer is the contract);
enforcement runs through `quality-first` + `human-game-craft` review and is
proven the `zero-guesswork` way (screenshots read line by line). Detail
investment follows `game-detail-density`; palette discipline lives in
`human-game-craft`'s art-direction canvas.
