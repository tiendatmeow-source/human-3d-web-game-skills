---
license: MIT
name: systematic-debugging
description: >
  Root-cause debugging protocol for game code: reproduce first, read the full error,
  form ranked hypotheses, bisect instead of rewriting, fix the cause not the symptom,
  and add a regression check so it cannot come back. Includes a decision tree for
  render/physics/timing/memory bugs and a "no guessing" rule that forbids
  speculative multi-fix changes. Use whenever a bug, crash, wrong behavior, visual
  glitch, or "it doesn't work" appears — especially when the cause is unclear or
  previous fix attempts failed.
---

# Systematic Debugging — find the cause before touching code

Debugging without a protocol is guessing with extra steps (zero-guesswork Pillar 1
applies double here). This protocol is: **reproduce → localize → hypothesize →
prove → fix → guard**. Skip a step and you are rolling dice.

## The protocol

### 1. Reproduce (mandatory — no repro, no bug)
- Get an exact, minimal reproduction: steps, input, state, viewport. Write it down.
- If it only reproduces sometimes → capture what varies (timing, seed, device, fps).
  Flaky bugs are usually timing/frame-rate math (see `game-math-recipes`).
- If it cannot be reproduced → instrument, do not theorize: add logging/state dumps
  and run until it happens.

### 2. Read the evidence fully
- The ENTIRE error + stack trace (zero-guesswork: the cause is often frame 2–3).
- Console warnings that appear BEFORE the error are often the real story.
- Screenshots/pixels for visual bugs (`verify_game.mjs`); state dumps for logic bugs
  (`window.__gameState()` hook — score, positions, flags as text).

### 3. Localize (find the boundary)
- **Bisect the code:** comment/disable half the suspects. `git bisect` for regressions
  across commits — it is mechanical and fast.
- **Bisect the state:** dump game state at N points around the failure; find where
  reality diverges from expectation.
- For visual bugs: black-out layers (materials, post-processing, lights) one at a time.

### 4. Rank hypotheses, prove one
- Write 2–3 hypotheses with the smallest test that would confirm/kill each.
- Test the cheapest-to-check first. ONE variable per test.
- The bug lives where the test fails — not where it "feels" like it should.

### 5. Fix the cause, not the symptom
- A `if (x !== undefined)` sprinkle that hides a null is not a fix; find who made it null.
- The smallest correct change. No drive-by refactors in a bugfix (separate PR/step).
- Re-run the EXACT repro steps to confirm (never "should work now").

### 6. Guard it
- Add the repro as a regression check (Playwright test, unit test, or a verify_game
  scenario with the state hook). Bugs that return are bugs that were never fixed.
- If the bug class is common (e.g., dispose leaks), extend a checklist
  (zero-guesswork easy-to-miss-details) so its siblings get caught too.

## Decision tree for game bugs

```
Wrong pixels? → localize layers (scene/post/UI) → if geometry: transforms/units;
  if color: color space (sRGB vs linear!); if flicker: z-fighting (adjust near/far,
  polygonOffset) or overlapping coplanar faces
Physics weird? → dt clamped? fixed timestep? collision groups? scale (1 unit = 1m)?
Timing/feel wrong? → frame-rate dependent math? (game-math-recipes #1) — measure at
  60 vs 144Hz (verify_game at both caps)
Memory/GC? → dispose audit + pool audit; watch node counts via state hook
Mobile-only? → DPR, touch events (double-fire: preventDefault/pointer events),
  autoplay, thermal throttling (fps), safe areas
Works in dev, broken in build? → minifier/strict mode issues, env vars, asset paths
  (absolute vs relative), lazy chunks
```

## Hard rules

- **No speculative multi-fix:** never change three things at once — you learn nothing
  and may hide the bug.
- **No "I can't reproduce" hand-waving:** instrument harder (state dumps, logging,
  slower frames via CPU throttle).
- **Symptom suppression is forbidden:** swallowing errors, try/catch-empty, disabling
  warnings to "make it pass".
- **Document in the fix message:** repro + root cause + guard added. The next agent
  (human or AI) inherits the knowledge.

## Pack integration (human-3d-web-game-skills v4)
- `game-router` loads this skill the moment something is broken or unexplained. It is the process layer for bugs: reproduce → localize → prove → fix the cause → guard. `zero-guesswork` forbids guessing; this skill is the method that replaces guessing when hunting a defect.
- Fixes produced here must still clear the rigor loop (verify_game screenshots, 0 console errors/warnings) and the human layer when the fix touches player-visible behavior.
- Regression guards it adds (tests, state-hook assertions) become part of the release checklist's evidence.
