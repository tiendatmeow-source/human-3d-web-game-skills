---
license: MIT
name: zero-guesswork
description: >
  Engineering discipline skill: never guess, never half-do, never ignore. Verifies
  facts against the installed version before coding, finishes every detail including
  the easy-to-miss ones (empty states, focus rings, unmount cleanup, edge data),
  drives the REAL game with Playwright screenshots during the build — not only at
  the end — and fixes every console error and warning the moment it appears, because
  today's warning is tomorrow's bug. Use on EVERY task in this pack and on any
  request mentioning "don't guess", "be meticulous", "check carefully", "fix errors
  and warnings", "screenshot the game", "verify it works", or "don't be sloppy".
---

# Zero Guesswork — the rigor layer

Guessing, half-done details, and ignored warnings are how AI-generated projects die
slowly. This skill is the counter-discipline. It is mandatory on every task this
pack touches, alongside the human layer (`human-game-craft`, `game-humanizer`).

Four pillars. None is optional.

## Pillar 1 — Never guess (verify, or ask)

- **APIs and versions:** before using a library call, confirm it exists in the
  *installed* version (`node_modules/<lib>/package.json`, its docs or type files).
  Three.js especially: r186+ removed `outputEncoding`, `THREE.Geometry`, `Clock`
  (use `Timer`), `examples/js`. If you are not sure a symbol exists — grep the
  installed package. That is 5 seconds; a wrong guess costs an hour.
- **Facts about the project:** never invent paths, IDs, keys, seeds, or file names.
  Read the file. If it does not exist yet, create it and say so.
- **Errors:** read the FULL error text and stack, not the first line. The fix is
  usually in the part everyone skips.
- **Requirements:** if a request is ambiguous in a way that changes the outcome,
  ask (the ask_user tool) — a wrong guess builds the wrong game confidently.
  If it is a small stylistic detail, decide, state your decision in one line, move on.
- **Never fabricate results.** Do not write "tests pass" or "screenshot looks good"
  without running the test or looking at the pixels. Evidence or it did not happen.
- **External facts** (prices, dates, APIs): search and cite; if you cannot verify,
  label it uncertain instead of smoothing it over.

## Pillar 2 — Meticulous to the last detail (including the ones nobody notices)

"Done" means the details a picky player would never consciously notice — but would
feel if missing. Before claiming a feature complete, walk the checklist in
`references/easy-to-miss-details.md` for every surface you touched. The highlights:

- **UI states:** empty, loading, error, hover, focus-visible, disabled, selected,
  overflow (long names!), and what happens on rapid double-clicks.
- **Lifecycle:** every `addEventListener`, `setInterval`, RAF loop, observer, and
  GPU resource is torn down on unmount/scene change. No leaks, no ghost loops.
- **Edge data:** 0 items, 1 item, 999 items; empty string; emoji and CJK names;
  negative numbers; the longest real name in the game.
- **Gameplay edges:** pause when the tab hides; restart is truly clean; save→load
  round-trips; death/respawn does not duplicate objects; input during cutscenes.
- **Small polish with outsized effect:** consistent spacing scale, aligned icon
  strokes, sane z-index ladder, focus rings that match the palette, no layout shift.

The rule: **a detail you noticed and skipped counts as half-done work.** Fix it or
explicitly list it as deferred with a reason.

## Pillar 3 — Playwright shots of the REAL game (see it, then fix it)

Code review cannot prove pixels. During the build — after every player-visible
change, not only at the end — run the real game and look at it:

```bash
# with the dev server running (e.g. npm run dev → http://localhost:5173)
node <pack>/skills/zero-guesswork/scripts/verify_game.mjs http://localhost:5173 --out qa
```

The script (`scripts/verify_game.mjs`, needs `playwright` installed) opens the game
in Chromium, captures **console errors, warnings, and page errors**, takes
**desktop + mobile screenshots**, runs a **canvas non-blank check**, and exits
non-zero on any error (add `--fail-on-warn` to fail on warnings too).

The loop is in `references/verify-loop.md`. Its law:

> **You do not decide the game looks right. The screenshot decides. Read it.**

Open the screenshot files (image read), check composition, colors, layout, UI
overlap, and whether the canvas actually rendered. If something is wrong or missing
— fix it and re-run. If the console shows any error or warning — see Pillar 4.

## Pillar 4 — Zero-error policy (fix it NOW)

- **Every console error, warning, page error, and failed request is fixed the moment
  it appears.** Not "at the end", not "known issue". Today's warning is tomorrow's
  bug — warnings rot.
- **Never silence to hide.** No suppressing warnings, no `catch {}` swallowing, no
  `console.warn` → delete without fixing the cause. Fix the cause; if a warning is
  truly third-party noise, isolate it and document why in one line.
- **Never lower the bar to pass.** Do not weaken a test, skip a viewport, or pin a
  stale snapshot to get green. Fix the product.
- **A red build stops the line.** Do not stack features on top of a failing check.
  Sequence: fix → verify green → then next feature.
- **Deprecation warnings count.** They are bugs with a countdown.

## Working rhythm (every task, T1 included)

1. Understand → size the task (`game-router` tiers).
2. Verify the facts you depend on (Pillar 1) before writing code.
3. Implement completely (Pillar 2 checklist for the touched surface).
4. Run `verify_game.mjs` (or the project's own equivalent) and READ the screenshots
   and console (Pillar 3).
5. Fix everything found — errors and warnings first, visual issues next (Pillar 4).
6. Re-run until clean; then report with evidence (what ran, what was seen, what
   was fixed). The report never contains unverified claims.

## Report additions (append to game-router's report)

```
Rigor: facts verified: <what was checked, e.g. "Timer exists in three@0.186">
Rigor: verify_game run: <N times> · final console: 0 errors / 0 warnings
Rigor: screenshots reviewed: <desktop ok? mobile ok? what was fixed after looking>
Rigor: deferred details: <none | list with reasons>
```

## Pack integration (human-3d-web-game-skills v3)
- This skill IS the rigor layer. `game-router` loads it on every task; it governs HOW work is done (verify, complete, screenshot, fix-now) while engine and genre skills govern WHAT is built.
- Its `scripts/verify_game.mjs` is the pack's default real-game verification loop; `playwright-game-testing` and `threejs-qa-release` add deeper QA on top of it.
- The human layer decides taste (human-game-craft, game-humanizer); this skill decides truth. Neither replaces the other.

### Apex tier (v5) — deterministic gates and researched facts
- **Research is part of not-guessing.** When memory is thin, `build-research`
  runs first (official docs → two independent sources → cite), then the
  installed package still has the final say. A researched claim without a
  source URL is still a guess.
- **Scripts over sentiments.** Every gate that can be mechanical MUST be
  mechanical: grep counts, report.json totals, `__gameState` assertions with
  ranges (ammo ≤ mag, health ∈ [0,max], positions in bounds). Self-assessment
  ("looks right") is not verification and never was.
- **Verify the artifact that ships.** Dev passing means nothing until the
  production build (see `single-file-html-build`) passes the same loop —
  run `verify_game.mjs` against the built file and read ITS screenshots.
- **Quality over speed** (`quality-first`): if the loop is slow, wait. Time
  pressure is never grounds to skip a pillar.

### v6 — aim the loop with the trap taxonomy
- Every verify cycle runs the touched classes of `ai-mistake-traps`'s catalog
  (`references/trap-catalog.md`, 50+ traps) as a checklist — the catalog is
  what turns "look for bugs" into "find the bugs AI habitually makes".
- Instruments per cycle: state snapshot diff after restart, listener/timer
  probes, NaN scan, resize/orientation greets, storage-garbage load test.
- New bugs found in the wild are RECORDED in the catalog (trap #54 is always
  open) — the pack's shared memory grows every war story.
