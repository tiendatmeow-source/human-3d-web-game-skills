---
license: MIT
name: model-detail-pass
description: >
  The polish discipline for code-built models: trau chuot tung chi tiet —
  the five-step detail ladder (silhouette, panels, fasteners, function, wear),
  camera-path budgeting per prop tier, zoom-crop verification, and the
  restraint rules that separate detailed from noisy. Use when a model "looks
  cheap", when polishing hero props, when the user says "cham chuot/trau
  chuot chi tiet", or before any model is called finished.
---

# Model detail pass — polish every detail, in the order it pays

"Trau chuot tung chi tiet" is a sequence, not a pile. Detail added in the
wrong order is noise; in the right order it reads as craft. This skill is
the per-model polish loop.

## The five-step ladder (per model, in order)

1. **Silhouette** — proportions correct from black-fill render; bevels on
   silhouette edges; stance/pivot right. If silhouette fails, nothing below
   matters.
2. **Surface** — every large flat area gets breakup: inset panels, material
   zoning (2–3 slots), vertex-color variation, or noise texture. Untextured
   big planes are forbidden (`ai-game-tells`).
3. **Fasteners & seams** — bolts/rivets at joints, panel lines at part
   boundaries, greebles clustered at function points.
4. **Function story** — the prop explains its use: handles where hands go,
   hinges where doors open, cables from where power comes, wear where
   interaction happens (grip edges, buttons, corners).
5. **Wear & marks** — edge brightening, decals/stencils, scratches along
   motion directions, dust in crevices (darker vertex color in concavities).

## Prop tiers decide budget (camera-path 80/20)

| Tier | Examples | Ladder depth | Triangle budget |
| --- | --- | --- | --- |
| Hero (player holds/views close) | weapons, hands, key items | all 5 steps + zoom crops | 3–15k |
| Sub (mid-distance, frequent) | crates, enemies, furniture | steps 1–4 | 0.5–3k |
| Set (background) | buildings, rocks, vegetation | steps 1–2 + silhouette | 0.1–1k |

## The verification ritual (this is the pass)

For each hero prop: 3 game-angle screenshots + **one 2× zoom crop** of the
most interesting corner. Score the crop against the ladder:
flat = add layer 2–3; noisy = remove greebles; wrong read (looks like a
different object) = fix silhouette first. Repeat until the crop reads as
"made by a person who cares" — the human-layer standard
(`human-game-craft`) applied per-asset.

## Restraint rules (detailed ≠ noisy)

- One story per surface region: a door with hinges AND a dent AND a sticker
  AND rust is a diary, not a prop.
- Detail density fades with distance from the focal point (screenshot at
  play camera proves it).
- Palette discipline (`human-game-craft` canvas): detail serves the anchor
  palette; a prop may not introduce a 4th hue.
- Count the cost: after each layer, `renderer.info` — if a SUB prop exceeds
  its budget, simplify (#43/#45 modeling plugins).

## Pack integration

Executes `game-detail-density` at the model scale; builds on
`threejs-modeling-core` + `hard-surface-modeling`/`organic-modeling-code`;
verified through `webgl-screenshot-debugging` zoom crops under
`zero-guesswork`. The anti-tell list from `human-game-craft` is enforced at
every rung.
