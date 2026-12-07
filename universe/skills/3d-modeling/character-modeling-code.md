---
license: MIT
name: character-modeling-code
description: >
  Stylized characters and creatures built entirely from three.js primitives:
  proportion systems, joint-pivot hierarchies ready for animation, face and
  eye recipes, morph targets for expressions, and costume-as-geometry rules.
  Use when building characters, enemies, NPCs, creatures, avatars, or any
  humanoid/animal form in code without external rigs or files.
---

# Character modeling in code — proportion, pivots, personality

Code-built characters win on silhouette and motion, not photoreal detail.
This skill covers the full path: proportions → primitive assembly → pivots →
face → expression → costume.

## Proportion systems (head-height H)

| Style | Heads | Torso | Legs | Notes |
| --- | --- | --- | --- | --- |
| Chibi | 2.5–3.5 | 1.1H | 0.9H | oversized head, tiny limbs |
| Stylized | 5–6.5 | 1.8H | 2.2H | hero default (games standard) |
| Realistic | 7.5–8 | 2.3H | 3.2H | only if art bar demands |

Widths: shoulders 1.6–2.0H wide (stylized males broader), hips 1.2H, eyes at
head midline (or lower for cute). **Measure with helper boxes at blockout and
keep them as named reference Group until final.**

## Assembly recipe (every character)

1. **Torso:** capsule (radius 0.22H, length 0.9H) — or lathe profile for
   shaped torsos (chest wider than waist).
2. **Limbs:** 2-segment capsules (upper + lower) with **joint Groups at the
   anatomical pivots** — shoulder/elbow/hip/knee/neck/wrist/ankle. This is
   non-negotiable: animation rotates these Groups; a mesh centered on its
   middle cannot rotate like a limb.
3. **Hands/feet:** beveled boxes, 0.4H; feet slightly oversized (styling).
4. **Head:** sphere scaled (1, 1.15, 0.95) + jaw group (for talk/blink).

## Face & eyes (where life lives)

- Eyes: white sphere + darker iris sphere offset 1–2mm + tiny emissive
  highlight sphere at the upper-outer quadrant (`plugins-modeling` #42).
  Slight downward pitch (5–10°) reads "alive"; dead-straight reads "doll".
- Brow ridge: thin curved box above eyes — brow position is 50% of emotion.
- Mouth: dark inset slot or shape-geometry; smiles = mouth group scale +
  corner Groups (cheek push) rather than texture swaps.
- **Morph targets** (three.js `morphAttributes.position`): 4–6 deltas —
  smile, frown, browUp, blink (eye scale), jawOpen. Blended via
  `mesh.morphTargetInfluences`, driven by state (idle blink, talk, hurt).

## Costume as geometry

Clothes = slightly offset shells over the body (scale 1.04–1.12 along
normals) with their own silhouette (skirts flare via lathe, collars via
extrude). Never paint clothes on the body mesh. Accessories (belts, straps,
pouches) are separate small meshes parented to the right limb Groups — they
also become `procedural-animation` spring chains.

## Personality in the model (before a single animation)

- **Stance asymmetry:** one shoulder 3° higher, hips tilted 2°, head 5° to
  one side in the rest pose.
- **Shape language:** round = friendly, angular = aggressive, vertical =
  noble. Every prop of the character obeys its language.
- Silhouette test: black-fill render must distinguish characters from each
  other and from generic humans.

## Rig-readiness audit

- [ ] All joint Groups named (`shoulder_L`, `knee_R`, …) and pivots placed
- [ ] Parent chain: hips → spine → chest → neck → head; arms under chest;
      legs under hips
- [ ] Rest pose is T/A-pose with symmetric limb angles (asymmetry applied as
      offsets ON TOP of symmetric rest — animation needs the symmetry)
- [ ] `bindMatrix`/skinning tested: rotate every joint to its limit and
      screenshot (no candy-wrapper collapse beyond acceptable)

## Pack integration

Uses `organic-modeling-code` (curves, asymmetry), `threejs-modeling-core`
(pivots/hierarchy), then hands off to `procedural-animation` (IK, springs,
hit-reacts) and `skeletal-animation-threejs` (clips). Detail passes follow
`model-detail-pass`. Verified `zero-guesswork`: silhouette + zoom-crop face
shot + joint-limit renders.
