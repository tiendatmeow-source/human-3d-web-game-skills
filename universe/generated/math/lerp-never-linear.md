---
license: MIT
name: lerp-never-linear
description: >-
  Lerp caveats. Per-frame lerp is framerate dependent; use 1-exp(-k*dt) smoothing instead. Params: k=rate. Use when smoothing
---

# Lerp caveats

Per-frame lerp is framerate dependent; use 1-exp(-k*dt) smoothing instead.

**Params:** `k=rate`

**Use when:** smoothing

## Pack integration

Micro-skill in the `universe/` library (category: math). Read alongside its category deep skills and `game-plugin-library` shelves; verify every application the `zero-guesswork` way. Seed provenance: curated for human-3d-web-game-skills v7.
