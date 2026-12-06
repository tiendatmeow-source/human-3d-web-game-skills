# Changelog — human-3d-web-game-skills

## 3.0.0 — 2026-12-06 ("Global Edition — verify, don't guess")

Fully English, global-ready release. Adds the rigor layer and upgrades everything.

### NEW — `zero-guesswork` (the rigor layer, 71st skill)
- **Pillar 1 — Never guess:** verify APIs against the *installed* version (grep/
  typecheck the package), read project facts from code, read full error text, ask
  when the answer changes the outcome, never fabricate results ("evidence or it did
  not happen"), cite external facts. `references/no-guessing.md` with habits + the
  30-second rule.
- **Pillar 2 — Meticulous to the last detail:** `references/easy-to-miss-details.md`
  — 8-section checklist (UI states, responsive, a11y, lifecycle/resource cleanup,
  edge data, gameplay edges, audio, perf, copy) for details players feel but never
  name. A noticed-and-skipped detail counts as half-done work.
- **Pillar 3 — Playwright shots of the REAL game:** `scripts/verify_game.mjs` — a
  real Playwright driver (desktop 1280×800 + mobile 390×844, console error/warning
  capture, page errors, failed requests, canvas non-blank heuristic, `report.json`,
  `--fail-on-warn`, `--json`). `references/verify-loop.md` defines the loop: run it
  *during* the build, READ the screenshots, fix on sight, re-run until clean.
- **Pillar 4 — Zero-error policy:** every console error/warning fixed the moment it
  appears — never silenced, never deferred, never stacked under new features;
  deprecation warnings count; a red build stops the line.

### All 71 skills
- **Rigor layer section** appended to every skill (v3 blanket note), referencing
  `zero-guesswork` as mandatory on every task.
- Quality gate extended: every skill must reference the rigor layer.

### game-router v3
- Three laws (human layer, rigor layer, few-skills-in-order); **five-step**
  definition of done (Plays → Craft → Words → **Rigor** → Proof) with the
  zero-guesswork report requirements; T2/T3 verification now requires
  `verify_game.mjs` screenshots reviewed.

### Repo
- **Full English** README (global release) with badges, layer architecture, rigor
  showcase, and quality-gate section.
- `CONTRIBUTING.md` (skill standards, the content bar: no guessing, no
  half-measures, evidence over claims).
- `marketplace.json` regenerated for 71 skills with a layers-only plugin
  (`gamecraft-human`).

## 2.0.0 — 2026-12-06 ("the human layer is not optional")

Comprehensive upgrade of **all 70 skills** to a common v2 quality standard.

### All 70 skills (systematic pass)
- **Normalized metadata**: `license` field on every skill (MIT / Apache-2.0 per
  upstream), `metadata.pack` + `metadata.version` where absent.
- **Pack integration section** appended to all 67 bundled skills — each skill now
  states how it routes through `game-router`, its human-layer obligation (creative
  outputs judged by `human-game-craft`; player-readable strings must pass
  `game-humanizer`), and the pack's four-step definition of done.
- **Category-tailored integration**: engine/knowledge skills carry version
  discipline; creative disciplines carry anti-tell rules; genres carry
  "templates are defaults, not destiny"; workflows carry the ship gate;
  humanizers carry the scope split and verify-with-score rule.

### game-router v2
- Task tiers (T1 quick fix / T2 feature / T3 whole game) with load limits per tier.
- New `references/routing-table.md` — full request/genre/cluster matrices.
- New `references/project-memory.md` — `GAME-NOTE.md` carry-state format
  (constraints, done-with-evidence, text registry, ordered next actions).
- Explicit report requirements at the end of every task.

### human-game-craft v2
- New `references/ai-game-tells.md` — **40 tells in 5 families** (visual, design,
  motion/feel, audio, flow/release) with detect + fix.
- New `references/art-direction-canvas.md` — template + 3 filled examples
  (low-poly cozy, neon arcade, grounded survival).
- New `references/human-review-rubric.md` — **scored rubric** (10×0–5, 50 max)
  with ship thresholds and non-negotiables.
- Part 1 distilled to the five tells that appear in almost every AI build.

### game-humanizer v2
- New `references/tell-patterns.md` — **30 patterns** with detect, thought-level
  fix, and restraint notes (weak-alone markers).
- New `references/voice-sheets.md` — 6 surface sheets (UI/HUD, tutorial, dialogue,
  items/lore, store, patch notes).
- New `references/cookbook.md` — 12 before/after pairs by surface.
- New `scripts/tell_scan.py` — deterministic scanner (flags + rough 0–100 score,
  `--json`, exit code for CI).
- New `evals/` — fixtures (store copy before/after) + eval spec.

### Repo tooling
- New `scripts/validate.py` — repo-wide quality gate (frontmatter, name match,
  triggers, license, pack section, thin-skill warnings).
- This changelog.

## 1.0.0 — 2026-12-06
- Initial assembly: 70 skills (67 curated upstream + 3 original), router,
  human layer, install.sh, Claude Code plugin marketplace, third-party notices.
