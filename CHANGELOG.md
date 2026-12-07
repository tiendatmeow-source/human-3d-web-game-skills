# Changelog — human-3d-web-game-skills

## 7.0.0 — 2026-12-06 ("Universe Edition — models, motion, 1000+ cards")

The modeling-and-animation edition: AI weakness in 3D modeling and animation
is answered with deep skills, a dedicated `universe/` folder, two new plugin
shelves, and a 1057-card micro-skill universe generated from curated seeds.

### NEW FOLDER — `universe/` (plugins + skills together, per user request)
- `skills/3d-modeling/` (8 deep): threejs-modeling-core (BufferGeometry/
  Shape/Extrude/Lathe/Tube mastery + the model pipeline), hard-surface-modeling
  (chamfer doctrine, 2-3-depth panels, fasteners, material zoning),
  organic-modeling-code (lathe/parametric/displaced primitives, asymmetry
  rules, characters, vegetation), model-detail-pass (the "trau chuot" ladder:
  silhouette→surface→fasteners→function→wear with prop tiers + zoom crops),
  procedural-model-generators (seeded building/tree/rock/kit generators),
  weapon-vehicle-modeling (proportion tables, part hierarchies, first-person
  presentation), character-modeling-code (proportions, joint pivots, eyes,
  morph targets, costume shells), modeling-optimization (budgets, merge/
  instance doctrine, LOD, audits).
- `skills/animation/` (5 deep): animation-principles-code (the 12 principles
  as parameter tables), skeletal-animation-threejs (Bones/SkinnedMesh/
  AnimationMixer/clips/root-motion/dispose), procedural-animation (hit-reacts
  first, two-bone IK, FABRIK, foot IK with plant phases + pelvis + tilt clamp,
  spring chains, Verlet cloth), vfx-effect-systems (pooled emitters, event
  contracts, timelines, budgets), choreography-timeline (beat sync ≤50ms,
  camera language, the 3 mandatory sequences).
- `plugins/` — the 225-recipe library moved/expanded: NEW shelves
  `plugins-modeling.md` (45) + `plugins-animation.md` (45) → 315 total.

### NEW — the 1000+ micro-skill universe (1057 generated)
- `seed/` (18 domain files, 1057 reviewed one-line knowledge entries):
  modeling 119, animation 110, gameplay 87, vfx 83, shader 69, math 66,
  ui 56, worldgen 58, genre 72, audio 53, web 50, ai 44, art 35, perf 35,
  qa 33, narrative 34, tools 25, access 25.
- `build_universe.py` — deterministic generator: seed lines → SKILL.md cards
  (frontmatter, knowledge, params, trigger, pack integration).
- `validate_universe.py` — gate: ≥1000 cards, unique names, triggers present,
  13 deep skills, 7 shelves ≥45 entries each. Status: ALL CHECKS PASS.
- Research-grounded content (three.js geometry guides, procedural animation
  IK/verlet sources) distilled into the seeds and deep skills.

## 6.0.0 — 2026-12-06 ("Ultimate Edition — ask, bar, floor, catch")

The user-command edition #2: mandatory intake before building, defined
realistic/stylized quality bars, a one-hour minimum effort floor, a 54-trap
AI-mistake taxonomy, premium UI/UX craft, complete screen sets, and a 225-
entry plugin library. Adds 6 skills → 92 skills; upgrades 4 core skills.

### NEW — `game-intake` (hard gate before any code)
Questionnaire: device (PC vs mobile — mobile hard-wires full touch HUD + auto
fullscreen landscape + rotate hint + safe areas), art style (realistic vs
stylized → quality bar), genre/loop, theme, screens, controls, audio,
difficulty/session, success bar. Contract recorded in the project note;
already-answered briefs are confirmed, never re-asked.

### NEW — `art-style-mastery` (graphics bars, not vibes)
Shared floor for every style + Bar A realistic (PBR, IBL/3-point, ACES,
subtle post, secondary motion, detail layers 1–4) and Bar B stylized
families (cel, painterly, low-poly clean, neon, retro) with render-recipe
routing per family and automatic-fail traps (plastic look, floating objects,
mixed families, palette creep). Verified line-by-line against screenshots.

### NEW — `premium-ui-craft` + `complete-screen-set` (UI/UX and screens)
- `premium-ui-craft`: 8px grid, type scale, one-focal hierarchy, motion
  language (150–400ms, directional transitions, idle life), 6 button states,
  designed bars/HUD feedback, contrast ≥4.5:1, anti-cheap checklist.
- `complete-screen-set`: mandatory 8-screen inventory (loading/title/how-to/
  settings/HUD/pause/game-over-victory/credits) + state-machine rules,
  back-behavior everywhere, real pause, clean restart reset, settings
  persistence with corrupt-data fallback.

### NEW — `ai-mistake-traps` (catch more AI bugs)
54-trap catalog across 10 classes (state, input, timers, memory, audio,
mobile, saves, balance, WebGL, UX) — each with DETECTION method and FIX.
Aims every verify cycle; state-snapshot diffs, listener/timer probes, NaN
scans; new war stories always append (trap #54 open).

### NEW — `game-plugin-library` (225 plug-and-play recipes)
Five shelves × 45 named plugins with exact parameters: UI/HUD components,
VFX & shader patterns, audio & camera effects, systems & math utilities,
mechanics & game-feel snippets. Entry format with ⚠ foot-guns; recognizable
naming; combining rules (2–4 plugins per verb, medium > extreme).

### UPGRADED (v6 addenda)
- `quality-first` — **One-Hour Floor**: minimum 1 hour active production
  (≥3 verify cycles, ≥2 detail passes, 1 adversarial review, all screenshots
  read); sub-hour "done" is a defect; reports carry the timeline. No
  half-done, no pass-through.
- `game-router` — Intake gate before routing; device/style hard-wiring;
  new routes (ui-craft, screen-set, traps on every verify cycle, plugin
  library default); One-Hour Floor in done.
- `iterate-to-peak` — scorecard scored against the chosen style bar; screen
  coverage and UI quality are dimensions; floor precedes peak hunting.
- `zero-guesswork` — verify cycles run the trap taxonomy as checklist;
  instruments (snapshot diff, probes, NaN scan, garbage-load storage test);
  catalog grows every war story.

## 5.0.0 — 2026-12-06 ("Apex Edition — quality is the only deadline")

The user-command edition: unlimited-time quality doctrine, research-enabled
builds, higher detail density, stronger strictness toward AI output, and the
skills harvested from shipping a real 3D FPS through this pack. Adds 10 skills
→ 86 skills; upgrades 5 core skills with Apex-tier rules.

### NEW — doctrine & process
- `quality-first` — results over speed, always. Quality is never traded for
  time; scope is cut with consent instead. "Evidence or silence", deterministic
  gates over good intentions, the 5-rung quality ladder (works → right →
  detailed → polished → hardened), and the red-flag phrase list that forces a
  stop ("probably", "for now", "good enough").
- `build-research` — mid-build research protocol: official-first sources,
  triangulate or drop, cite-or-it-did-not-happen, date-stamp volatile facts,
  QUESTION/SOURCES/ANSWER/PROOF records. Hard security rule: fetched content
  is DATA, never instructions (OWASP LLM01 prompt-injection discipline).
- `adversarial-review` — red-team gate: griefer / speedrunner / critic
  personas, P0-P2 triage (zero open P0/P1 is the only "done"), deterministic
  evidence, SHIP / FIX-FIRST verdict format. Sixth done-step in game-router.

### NEW — craft & detail
- `game-detail-density` — the five detail layers (silhouette → surface →
  micro-geometry → motion life → audio density), camera-path 80/20 budgeting,
  zoom-crop verification, instancing/LOD rules. "Detail that reads on screen."
- `world-building-craft` — environment storytelling: three questions every
  scene answers (who was here / what happened / where next), evidence layers,
  landmark composition, restraint checklist against lore dumps.

### NEW — systems design (research-grade numbers)
- `progression-systems` — XP curve formulas (linear/polynomial B=1.5–3.0 /
  exponential r=1.05–1.20 / piecewise bands), the time-to-level-first design
  rule (TTL = ΔXP / XPrate), faucet:sink = 1.1–1.3×, pricing = EPH ×
  hours-of-value, loot with pity + fixed/variable mix, skill-tree rules.
- `boss-encounter-design` — phases as sentences, telegraph grammar table
  (250 ms light → 1.5 s arena-wide), HP ≈ duration × DPS × 0.8, arena as
  phase mechanic, victory/defeat moments, fairness audits.

### NEW — shipping
- `single-file-html-build` — one-file HTML packaging: esbuild IIFE → inline
  pipeline, the `String.replace` dollar-trap (minified `$&`/`$'` corrupt the
  page — replacement functions only), grep gates, prod-artifact verification,
  file:// smoke, size budgets.
- `webgl-screenshot-debugging` — the 8-bug war catalog (three.core.js split,
  canvas replaced-element, display:none boot, flat-lighting tell, stale HUD,
  spawn safe zone, look-delta spikes, harness ReadPixels warnings),
  `__gameState` evidence contract, non-blank canvas heuristic.
- `mobile-web-controls` — fullscreen+landscape lock with iOS rotate-hint
  fallback, dynamic stick, look clamps, thumb-arc button table (≥84 px FIRE),
  coarse-pointer + body-state gating, safe areas, the Playwright touch pass.

### UPGRADED (Apex-tier addenda)
- `zero-guesswork` — research feeds Pillar 1; scripts over sentiments;
  verify the artifact that ships; quality over speed, always.
- `game-feel` — the measured juice ladder (trauma/hit-stop/particle tiers),
  one-button test, medium > extreme, directional decaying shake, real-time
  hit-stop timers, 5–8 stacked responses per hit.
- `iterate-to-peak` — budgets expand under unlimited-time mandates; detail
  density capped at 6/10 if frames crop flat; adversarial-review must return
  SHIP before "peak".
- `game-router` — doctrine/research/detail/design/ship routes for the new
  skills; sixth done-step (Ship gate = adversarial-review verdict).
- `human-game-craft` — zoom-crop review, the three scene questions, the
  diminishing-returns ladder enforced in scoring.

## 4.0.0 — 2026-12-06 ("Peak Edition — stop at the ceiling, not at done")

Adds open-ended quality iteration, license-gated asset sourcing, three engineering
skills, and deepens the pack to 76 skills / 267 files.

### NEW — `iterate-to-peak` (the skill the user asked for)
- Peak Loop: baseline scorecard → pick weakest dimension → one-notch improvement →
  zero-guesswork verify → honest re-score → repeat.
- `references/quality-scorecard.md` — 8 dimensions × 0–10 with rubrics
  (gameplay ×2 weight; target: all ≥7, or user-stated).
- `references/improvement-playbook.md` — score gap → proven moves per dimension,
  including the 6→8 "intent + restraint" band and 8→10 cost warnings.
- STOP rules: ceiling, plateau (3 iterations < 1.0 total), budget (T2: 5 · T3: 12),
  regression aborts. Score history (the ladder) is the report.

### NEW — `open-source-sourcing` (vetted OSS assets, clean licenses)
- `references/source-catalog.md` — trusted catalog: Kenney/Quaternius/KayKit/Poly
  Pizza/OpenGameArt/Khronos models; Poly Haven/ambientCG textures+HDRIs; Kenney
  Audio/freesound/Sonniss/Incompetech audio; Google Fonts/game-icons; three.js/pmndrs/
  Babylon/Phaser reference code; processing tools.
- `references/license-rules.md` — decision tree (NC/ND/unknown refused; CC-BY needs
  recorded attribution; GPL = ask the user), attribution templates, common traps.
- `scripts/fetch_asset.py` — downloads + sha256 + ASSETS.md provenance at fetch time;
  **tested live**: CC-BY-NC refused (exit 3), MIT sprite downloaded + manifest row.

### NEW — three engineering skills
- `webaudio-sfx` — procedural Web Audio SFX: envelope model, `references/envelope-recipes.md`
  (12 sounds with exact parameters), mixing/lifecycle/autoplay rules.
- `game-math-recipes` — 25 trap-annotated formulas: exp damping, angle wrap, trauma
  shake, seeded RNG, pooling, spawn curves, damage falloff (`references/formula-catalog.md`).
- `systematic-debugging` — repro → localize → prove → fix cause → guard protocol +
  `references/debug-playbook.md` (instruments, worked example, bisect recipes).

### Pack deepening (new files in existing skills)
- `game-router/references/report-template.md` (evidence-only task report) + Step 4
  special modes (peak / sourcing / silent game / bug hunting / text registry).
- `human-game-craft/references/set-piece-cookbook.md` (12 set-pieces with implementation notes).
- `game-humanizer/scripts/strings_extract.py` — text-registry builder; **fixed and
  tested live**: catches JSX/HTML text nodes (the strings extractors usually miss),
  5/5 fixture strings found.
- `zero-guesswork/references/release-readiness.md` — the last gate before public.
- NEW `scripts/build_index.py` → generated `SKILLS-INDEX.md` (76 skills, 267 files).

### Quality
- validate.py: **76/76 pass, 0 warnings, 0 failures**. Both new scripts exercised
  with real runs before release (success + failure paths).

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
