---
license: MIT
name: exp-smoothing
description: >-
  Exponential smoothing. x += (target-x)*(1-exp(-k*dt)) is THE dt-stable smoothing primitive. Params: k=6. Use when camera HUD
---

# Exponential smoothing

x += (target-x)*(1-exp(-k*dt)) is THE dt-stable smoothing primitive.

**Params:** `k=6`

**Use when:** camera HUD

## Pack integration

Micro-skill in the `universe/` library (category: math). Read alongside its category deep skills and `game-plugin-library` shelves; verify every application the `zero-guesswork` way. Seed provenance: curated for human-3d-web-game-skills v7.
