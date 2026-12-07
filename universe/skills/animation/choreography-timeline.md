---
license: MIT
name: choreography-timeline
description: >
  Choreograph game moments like film: timeline sequencers for set pieces,
  camera language (cuts, dollies, reveals), synchronized animation, VFX and
  audio beats, skippable cutscenes, and the wave-intro/victory/defeat
  sequences every game needs. Use when building cutscenes, boss intros,
  victory moments, level intros, or any scripted sequence that must
  synchronize camera, animation, effects, and sound.
---

# Choreography & timelines — the game's directed moments

A set piece is a SCORE: camera, motion, effects, and audio on one clock,
with beats that land together. This skill is the directing layer above
animation and VFX.

## The timeline primitive

```js
const tl = timeline();
tl.at(0.00, () => camera.dollyTo(vistaPoint, 1.2, easeInOutQuad));
tl.at(1.00, () => boss.play('roar'));            // beat
tl.at(1.05, () => effects.shake(0.7));            // sync within 50ms of beats
tl.at(1.10, () => audio.play('roar_stinger'));
tl.at(2.40, () => ui.banner('Something wakes'));  // human copy
tl.start({ realTime: true, cancellable: true });   // pause/state-safe
```
- **Beats within 50ms** of each other read as ONE event (anim + fx + audio
  land together — this is the whole trick).
- Real-time clock (survives hit-stop correctly — or pauses WITH the game,
  decided per sequence); **cancellable** (Esc skips); disposed on state exit
  (no orphan callbacks — trap #13/#21).

## Camera language (vocabulary → moves)

| Shot | Move | Use |
| --- | --- | --- |
| Establish | slow dolly/pan to landmark | area entry (vista reveal) |
| Reveal | hold blocked view → camera steps past occluder | bosses, vistas |
| Push-in | dolly toward subject 10–20% | tension, threat |
| Orbit | 90–180° slow orbit | showcase, victory |
| Cut | instant switch (2-frame freeze or 1-frame black) | phase changes, kills |
| Shake/punch | trauma + FOV punch | impacts only |

Reveal math: keep the subject OFF-frame until t=0.4, then move camera past
the occluder — anticipation and staging (`animation-principles-code`).

## The three mandatory sequences

1. **Boss/encounter intro (3–7s):** silhouette reveal → roar pose → health
   bar slides in → control returns. Skippable after first play.
2. **Victory moment (2–4s):** 0.3s slow-mo → camera orbit or push →
   confetti/debris → stat panel staggers in (`premium-ui-craft` #11). The
   largest event of the session (`game-feel` critical tier).
3. **Defeat (1.5–3s):** death-cam orbit 2s → death tip → retry. Never
   punitive wait.

## Wave/level intros (short version)

2–3s max: banner + countdown ticks + camera glance toward spawn direction +
  music transition (`plugins-audio-camera` #14). Players replay these —
  keep them SHORT and skippable.

## Sequencing rules

- **Staging:** one focal subject per beat; other motion amplitude ×0.3
  during the beat.
- **Skip = instant safe state:** skipping lands on the post-sequence game
  state exactly (camera at gameplay pose, UI on, no half-played SFX).
- **Text timing:** banners enter with their beat and exit on real timers
  (trap #50); copy via `game-humanizer`.
- Test with `prefers-reduced-motion`: sequences become static camera + fades.

## Pack integration

Beats fire from `vfx-effect-systems` timelines + `skeletal-animation-threejs`
clips + `plugins-audio-camera` stingers; camera moves use shelf 3 (#37–40);
UI moments from `premium-ui-craft`. Verified `zero-guesswork`: frame-by-frame
screenshots at each beat; skip-tested from every second of every sequence.
