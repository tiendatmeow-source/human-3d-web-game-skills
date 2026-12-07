---
license: MIT
name: weapon-vehicle-modeling
description: >
  Hero-grade weapon and vehicle models in three.js code: proportion systems,
  part hierarchies for animation, silhouette rules, and the detail recipes
  that make guns, melee weapons, cars, and machines read instantly. Use when
  modeling any weapon, tool, vehicle, turret, or machine the player holds,
  drives, or fights — especially first-person heroes that fill the screen.
---

# Weapon & vehicle modeling — proportions first, details last

Weapons and vehicles are the closest the camera ever gets. They follow strict
proportion systems; ignoring them is why AI models "look off" without anyone
saying why.

## Weapon proportions (measured, not felt)

**Firearm (rifle, total length L ≈ 0.9m):**
- Receiver: 0.40–0.45L (the mass anchor, beveled box + inset panels).
- Barrel: 0.30–0.35L (cylinder, radius 0.02–0.025m; muzzle device separate).
- Stock: 0.20–0.25L behind receiver, angled −4°.
- Grip: angled box (15–20° from vertical), positioned so the trigger hand
  sits at 0.36L from muzzle.
- Magazine: 0.12L, curved (extrude arc shape) — forward of the grip.
- Sights: rail along receiver top (0.02m raised strip + tiny sight blocks).
- **Group hierarchy:** `weapon > receiver / barrel / grip / stock / magazine
  / sights` — `magazine` and `bolt` groups animate independently (reload!).

**Melee:** blade = extrude profile with full bevel (edge bevelSize 1.5% of
blade width); guard = lathe; grip = cylinder + tube wrap spiral; pommel =
lathe cap. Balance point (visual weight) at 1/3 from guard.

**Pistol:** same rules at 0.55 scale; slide = separate group (recoil anims!).

## First-person presentation

Arms + weapon in view space (camera child, render on top layer or separate
scene + `renderer.autoClear=false` trick) with smaller FOV (55–60) to avoid
stretching. Position: weapon low-right, muzzle crosshair-aligned; sway/bob
from `plugins-audio-camera` #33.

## Vehicle proportions (car, L = 4.2m reference)

- Wheelbase 0.58L, wheel radius 0.16L, track width 0.42L.
- Silhouette: extrude the SIDE PROFILE shape (Shape → ExtrudeGeometry with
  width) — the single most effective vehicle recipe; wheel wells = shape
  holes.
- Cabin: glass inset zone (dark transmissive quad, 0.72 of body top length).
- Layer 2: door seams (panel lines at real door positions), handles, mirrors
  on stems, lights (emissive quads + point lights).
- Chassis detail: exhaust (tube), grille (vent slats), bumper (beveled box).

**Machines/turrets:** base + rotating group (yaw pivot) + barrel group (pitch
pivot) — pivots at real joints so animation is a rotation, never a
translation hack.

## The hero-prop checklist (weapons & vehicles)

- [ ] Silhouette instantly reads type (rifle vs shotgun at black-fill)
- [ ] Proportions within the tables above (measure, don't eyeball)
- [ ] Part hierarchy named for animation (magazine/bolt/wheels/turret)
- [ ] Bevels on all silhouette edges (`hard-surface-modeling` doctrine)
- [ ] Grip/wear zones worn (`model-detail-pass` step 5)
- [ ] View-model angles verified at gameplay FOV + zoom crop
- [ ] Triangle budget: hero weapon ≤ 15k, vehicle ≤ 40k (LOD beyond)

## Pack integration

`hard-surface-modeling` + `model-detail-pass` execute the craft;
`threejs-modeling-core` supplies constructors; animation pivots serve
`procedural-animation`/`skeletal-animation-threejs`; plugins shelf 6
(#37–40) are the compact recipes. Verified `zero-guesswork`: in-game
screenshots at gameplay camera, not just asset views.
