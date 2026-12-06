---
license: MIT
name: world-building-craft
description: >
  Environment storytelling that makes a game world feel inhabited: props that
  imply events, layered history in materials, landmark composition, world text
  in human voice, and the three questions every scene must answer. Use when
  building levels, scenes, environments, lore-heavy spaces, "the world feels
  empty" problems, or when a game setting must feel like a place where things
  happened.
---

# World-building craft — every scene answers three questions

A believable world is not lore volume; it is evidence. A single knocked-over
chair tells more story than a paragraph of exposition. Every scene must answer,
visually, without words:

1. **Who was here?** — tools of a trade, seating, wear patterns, sizes.
2. **What happened?** — the chair is knocked over; the door is forced; the
   lights are off but the kettle is warm.
3. **Where next?** — light spills from a doorway; a path is worn into the
   floor; one landmark dominates the view.

## The evidence layers (thinnest to thickest)

1. **Placement tells** — objects grouped by use (a workbench cluster, a
   sleeping corner), not scattered decor. Symmetry = machine-made/ritual;
   asymmetry = lived-in.
2. **Event residue** — bullet-hole clusters with direction, spill stains,
   drag marks, abandoned mid-action states (open drawer, dropped lantern).
   One readable event per corner; a pile of events is noise.
3. **History layers** — old vs new materials side by side (repaired wall
   against original brick, posters under posters), repairs always visible:
   people fix what they still use.
4. **World text** — signs, graffiti, notes, stencils in `game-humanizer`
   voice: short, specific, diegetic ("PUMP 3 OUT OF ORDER — SORRY. — M.").
   Text is the loudest layer: use it last, keep it rare.
5. **Ambient continuity** — the world continues beyond the player: distant
   sounds matching visible activity, weather consistent with interiors,
   schedules (a market stalls at dusk).

## Composition rules for places

- **Landmark per area:** one dominant structure visible from the entry point
  — orientation for free, memory anchor for later.
- **Vista reveals:** hold the big view for approach moments (stairs, ridges,
  doorways); do not squander the reveal in the first frame after spawn.
- **Light is a tour guide:** warm/cool contrast leads the eye along the
  intended path (`threejs-lighting`); pools of light = rest, thin lines of
  light = routes.
- **Rest areas between set pieces:** quiet rooms with 1–2 tells, so the loud
  rooms read as loud.

## Restraint checklist (the anti-lore-dump rules)

- [ ] Every room answers the three questions **without** text
- [ ] No more than ONE story event per sightline
- [ ] Every sign/note passes `game-humanizer` and would exist in-world
- [ ] Backgrounds stay in the palette (`human-game-craft` art direction)
- [ ] A stranger can describe the place in one sentence ("a checkpoint
      someone lives in") — if not, the theme is mush

## Pack integration

Tells and text obey `game-humanizer`; palette, mood, and anti-tell rules come
from `human-game-craft`; scene depth and detail layers from
`game-detail-density`; lighting guides from `threejs-lighting`/
`threejs-materials-lighting`; procedural placement (seeded, clustered) from
`procedural-gen`/`game-math-recipes`. Every scene claim is verified the
`zero-guesswork` way — by screenshot composition review
(`webgl-screenshot-debugging`) at the entry view of every area.
