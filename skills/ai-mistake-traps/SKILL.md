---
license: MIT
name: ai-mistake-traps
description: >
  The failure taxonomy of AI-built games: fifty-plus catalogued traps across
  state, input, timers, memory, audio, mobile, saves, balance, and WebGL —
  each with detection method and fix — so verification hunts the mistakes AI
  makes habitually instead of hunting randomly. Use during every verify cycle,
  when reviewing any AI-written game code, before shipping, or when the user
  says "catch more bugs", "check for AI mistakes", or "is it really solid".
  Use when running any verify cycle on any game build.
---

# AI mistake traps — verify against the taxonomy, not against hope

AI game code fails in patterned ways. The same traps appear in project after
project: restart does not reset, pause leaks timers, mobile taps double-fire,
`setInterval` outlives the scene. Hunting randomly finds some; hunting the
taxonomy finds most. This skill is the pack's bug-catching multiplier.

## How to use the taxonomy

1. **Every verify cycle:** pick the categories touched by the code just
   written and run their trap list (references/trap-catalog.md) line by line
   against the code — each line answered "present? no. evidence? <test>".
2. **Every review:** read the catalog's DETECTION column first, run those
   checks mechanically (state dumps, listener counts, timer probes).
3. **Every fix:** check the catalog for the class — traps travel in packs
   (a restart bug usually means a pause bug and a dispose bug nearby).

## The ten classes (summary — full catalog in references/)

| Class | Signature traps |
| --- | --- |
| State & lifecycle | restart doesn't reset X; game over reachable while paused; boot race |
| Input | double-firing (mouse+touch both bound); stuck keys after alt-tab; lost pointer capture |
| Timers & time | `setInterval` leaks; dt spikes after tab-sleep; hit-stop using scaled time |
| Memory & disposal | listeners never removed; geometries/materials not disposed; pool grows forever |
| Audio | autoplay blocked and unhandled; one-shot per frame explosion; no mute persistence |
| Mobile & resize | resize without re-render sizing; orientation change mid-game breaks layout; safe-area ignored |
| Saves & storage | corrupt JSON crashes load; unversioned schema; quota errors unhandled |
| Balance & rules | off-by-one waves; division by zero (reload 0); NaN propagation; infinite economy loops |
| WebGL & rendering | context loss unhandled; draw calls explode; transparency sort artifacts |
| Text & UX | stale HUD; missing loading state; dead-end screens; time-based text only |

## Detection instruments (build once, use always)

- `__gameState()` deep dump after each grief scenario (compare against the
  pristine snapshot — any field that should reset and did not = trap sprung).
- Listener/timer probes in debug builds (`getEventListeners`-style counters,
  a `__leakProbe()` counting active timers/handlers).
- The grief script from `adversarial-review` run WITH the trap list as its
  checklist.

## Rules

- **A found trap is a P0/P1 by default** (`adversarial-review` triage) —
  state/lifecycle and save traps are always P0.
- **New traps get added to the catalog** whenever a bug slips into a build:
  the catalog grows with every war story (that is how it reached 50+).
- Knowing the taxonomy does not replace `zero-guesswork` — it aims it.

## Pack integration

Runs inside `zero-guesswork`'s verify loop (aims the camera at the right
bugs), feeds `adversarial-review` (its grief script), specializes
`webgl-screenshot-debugging` (class 9) and `complete-screen-set` (class 1).
Every skill in the pack may append new traps here — the catalog is the pack's
shared memory of what AI gets wrong.
