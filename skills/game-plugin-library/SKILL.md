---
license: MIT
name: game-plugin-library
description: >
  The pack's plug-and-play library: 200+ battle-tested micro-recipes — UI/HUD
  components, VFX and shader patterns, audio and camera effects, game systems
  and math utilities, mechanics and game-feel snippets — each entry a named
  plugin with exact parameters, ready to paste into any game build. Use when
  building any game feature that likely has a standard solution, when the
  user says "add plugins", "use ready components", "don't reinvent the
  wheel", or when speed-with-quality matters and a proven recipe exists.
---

# Game plugin library — 200+ recipes, named and parameterized

Reinventing a tween or a drop shadow is where quality goes to die. This
library is the pack's toolbox of small, proven, paste-ready plugins: every
entry is a complete idea with its parameters, tuned in the ranges that
survive contact with real games. AIs building games should PLUG these in
instead of improvising.

## The five shelves (references/)

| File | Shelf | Count | Examples |
| --- | --- | --- | --- |
| `plugins-ui-hud.md` | UI & HUD components | 45 | animated bars, toasts, damage vignette, radial menus |
| `plugins-vfx-shaders.md` | VFX & shader patterns | 45 | trails, ripples, dissolve, toon ramp, wet ground |
| `plugins-audio-camera.md` | Audio & camera | 45 | layered footsteps, stingers, trauma shake, camera modes |
| `plugins-systems-math.md` | Systems & math | 45 | RNG, pools, curves, spatial grids, save schema, state machines |
| `plugins-mechanics-feel.md` | Mechanics & game feel | 45 | coyote time, dash, recoil, hit-stop, wave spawners, lock-on |

## How to plug in (rules)

1. **Select, then adapt.** Pick the entry whose parameters already fit the
   art direction and scale; change numbers, not structure.
2. **Every plugin keeps its naming** (`trauma`, `coyoteMs`, `ttl`) so the
   next reader recognizes the pattern — recognizable code is debuggable code.
3. **Combine deliberately:** one mechanic = 2–4 plugins (e.g. jump =
   coyote-time + squash-stretch + dust burst + landing thud). More than 6
   active plugins on one verb = noise (see `game-feel` medium > extreme).
4. **Verify like everything else** — plugins carry known foot-guns marked
   ⚠ in their entry; the verify loop still runs (`zero-guesswork`).
5. **New plugins:** when a custom solution proves itself in a build, promote
   it here with its parameters. The library grows from use.

## Entry format

```
### N. plugin-name
What/why (one line). Params: key = default (range). Snippet or exact formula.
⚠ foot-gun if any.
```

## Pack integration

The library serves every build skill (fps, rpg, platformer…): it is the
"how", the genre skills are the "what". Entries respect `game-feel` tiers,
`premium-ui-craft` motion language, `game-humanizer` copy rules, and
`quality-first` (a plugged-in recipe beats an improvised one at equal effort).
Verified by `zero-guesswork` like all code — a plugin is not a promise.
