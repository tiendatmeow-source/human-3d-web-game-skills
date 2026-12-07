---
license: MIT
name: skeletal-animation-threejs
description: >
  Skeletal animation in three.js from code: Bones and SkinnedMesh built
  programmatically, AnimationMixer clips from keyframe arrays, blending,
  crossfades, additive layers, root motion, and dispose discipline. Use when
  characters need bone-driven animation, when loading/authoring animation
  clips in three.js, when AnimationMixer behavior must be right, or when
  skinning breaks.
---

# Skeletal animation in three.js — bones, clips, mixer

Everything here is done in code (no glTF required): build the skeleton,
skin the mesh, author clips as keyframe arrays, drive them with AnimationMixer.

## Skeleton from code

```js
const bones = [];
const hips = new THREE.Bone(); hips.position.y = 1.0;      // root
const spine = new THREE.Bone(); spine.position.y = 0.2;
hips.add(spine); bones.push(hips, spine);
const skeleton = new THREE.Skeleton(bones);
mesh.bind(skeleton, mesh.matrixWorld);   // SkinnedMesh + skinIndex/skinWeight attributes
```
- Every vertex carries `skinIndex` (4 bones) + `skinWeight` (normalized).
  Weight assignment: smooth falloff near joints (blend 2 bones over the
  joint's ±0.1m), hard at segment boundaries.
- Bind pose = the rest pose (`character-modeling-code` audit applies).

## Clips as data (no editor needed)

```js
const times = [0, 0.4, 0.8];
const values = [ ...quaternions or positions flattened... ];
const track = new THREE.QuaternionKeyframeTrack('boneName.quaternion', times, values);
const clip = new THREE.AnimationClip('wave', 0.8, [track]);
```
- `VectorKeyframeTrack` for positions, `QuaternionKeyframeTrack` for
  rotations — quaternions interpolate shortest-path (good), never Euler
  tracks for limbs (gimbal artifacts).
- **Loop seam rule:** first and last keyframe identical for loops (pelvis,
  feet, spine) — a mismatch is the visible "step" bug.

## Mixer discipline

- One `AnimationMixer` per model; `mixer.update(dt)` in the frame loop.
- Transitions: `next.play(); next.crossFadeFrom(prev, 0.25, false)` — never
  hard swaps on visible characters.
- **Blend weights** driven by state (speed, grounded): `action.setEffectiveWeight(w)`.
- **Additive layers** for lean/aim: `THREE.AnimationUtils.makeClipAdditive(clip)`
  — additive clips layer over the base without overriding it.
- Clip events: `mixer.addEventListener('finished', ...)` for one-shot ends;
  time markers via custom events for footsteps/impacts (`anim-event-hooks`).
- **Dispose:** `mixer.stopAllAction(); mixer.uncacheRoot(root)` + geometry/
  material dispose on teardown (memory trap #19).

## Root motion (decide per game)

- **Root motion:** clip animates root bone translation; code applies the
  delta to the controller — best for stops/turns/dodges (accuracy).
- **In-place:** controller owns movement; `speed-warp` (playbackRate ∝
  velocity) hides foot sliding — best for continuous locomotion.
- Hybrid (production default): RM for transitions, in-place for loops.

## Skinning bug triage

| Symptom | Cause | Fix |
| --- | --- | --- |
| Mesh explodes at joints | unnormalized skinWeights | normalize each vertex's 4 weights |
| Candy-wrapper twist | 2-bone weight at full bend | add 3rd blend bone or accept stylized |
| Offset mesh vs bones | bindMatrix wrong | `mesh.bind(skeleton, mesh.matrixWorld)` after world update |
| Animation plays, pose frozen | mixer.update missing / action not `.play()` | check loop wiring |

## Pack integration

Rigs come from `character-modeling-code`; procedural layers (IK, springs)
apply AFTER mixer.update from `procedural-animation`; clips can be generated
via `game-math-recipes` curves. Verified `zero-guesswork`: play through every
clip, screenshot at 4 phases, loop-seam frame compare.
