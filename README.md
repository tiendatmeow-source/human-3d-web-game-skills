# 🎮 human-3d-web-game-skills

**76 Agent Skills for building 3D web games that are beautiful, human-crafted, zero-defect — and iterated to their peak.**

[![Skills](https://img.shields.io/badge/skills-76%20%C2%B7%20v4.0.0-blue)](#-whats-inside)
[![Validate](https://img.shields.io/badge/validate-76%2F76%20pass%200%20warn-brightgreen)](#-quality-gate)
[![License](https://img.shields.io/badge/license-MIT%20%2B%20Apache--2.0-green)](LICENSE)
[![Agents](https://img.shields.io/badge/works%20with-Claude%20Code%20%C2%B7%20Cursor%20%C2%B7%20Codex%20%C2%B7%20Gemini%20%C2%B7%20Copilot-lightgrey)](#-install)

> The best game-dev skill packs get code running. This pack goes further: every game
> it ships must **play well**, **look like a person with taste made it**, and **hold
> up under real-browser verification with zero console errors or warnings**.

```
npx skills add tiendatmeow-source/human-3d-web-game-skills
```

---

## Why this pack is different

Most skill packs stop at "the code runs". This pack enforces **three layers** before
anything is called done — the router loads them automatically on every task:

| Layer | Skills | Guarantee |
| --- | --- | --- |
| 🧭 **Routing** | `game-router` | Detects your stack (Three.js / R3F / Phaser / PixiJS), sizes the task (T1 fix / T2 feature / T3 whole game), loads 2–5 skills in the right order |
| 🎨 **Human layer** | `human-game-craft` + `game-humanizer` + humanizer suite | The game survives a scored **Human Review** (no AI-looking tells: uniform placement, default materials, flat lighting, generic naming); every string a player reads is rewritten to sound human and scored |
| 🔬 **Rigor layer** | `zero-guesswork` | **No guessing** — APIs verified against the installed version, facts read from the code, ambiguity asked not assumed. **No half-done work** — an easy-to-miss-details checklist (empty states, focus rings, unmount cleanup, edge data…). **Real-game verification** — Playwright screenshots of the actual game *during* the build, read by the agent, fixed on sight. **Zero-error policy** — every console error/warning fixed the moment it appears; today's warning is tomorrow's bug |
| 🏔️ **Peak mode** *(v4)* | `iterate-to-peak` | On "until it's the best": scores 8 quality dimensions (gameplay, visuals, feel, audio, text, UX, perf, code), improves the weakest one notch at a time, and stops only at ceiling, proven plateau, or budget — with the score ladder as evidence |
| 📦 **Sourcing** *(v4)* | `open-source-sourcing` | License-gated assets from vetted sources (Kenney, Poly Haven, Quaternius, freesound, game-icons…): NC/ND/unknown refused, provenance recorded at fetch time (`fetch_asset.py` → ASSETS.md), attribution enforced (CREDITS.md) |

**Definition of done** (enforced by `game-router`, five steps):
1. **Plays** — core loop works on real input, no regressions
2. **Craft** — Human Review passed (`human-game-craft`, ship threshold 40/50)
3. **Words** — every player-facing string passed `game-humanizer`
4. **Rigor** — `verify_game.mjs` screenshots reviewed, 0 console errors / 0 warnings, detail checklist walked
5. **Proof** — QA evidence archived (desktop + mobile screenshots, canvas non-blank check)

---

## 🚀 Install

```bash
# Option 1 — skills CLI (recommended; supports every agent, Node 22.20+)
npx skills add tiendatmeow-source/human-3d-web-game-skills

# layers + router only (if you already have engine skills)
npx skills add tiendatmeow-source/human-3d-web-game-skills --only game-router,human-game-craft,game-humanizer,zero-guesswork

# Option 2 — bundled installer
./install.sh --global --agent claude-code      # or cursor, codex, gemini, copilot, cline, windsurf

# Option 3 — Claude Code plugin
claude plugin marketplace add tiendatmeow-source/human-3d-web-game-skills
claude plugin install gamecraft@human-3d-web-game-skills
```

Then just say: *"Build a 3D endless runner web game — beautiful, human-made, and verified."* `game-router` handles the rest.

**Rigor tooling prerequisites** (for `zero-guesswork`'s verify loop):
```bash
npm i -D playwright && npx playwright install chromium
```

---

## 📚 What's inside (76 skills · 267 files — see [SKILLS-INDEX.md](SKILLS-INDEX.md))

### 🧭 Orchestration & layers (original — the soul of the pack)
| Skill | Role |
| --- | --- |
| `game-router` | Router + quality gate: stack detection, task tiers, ordered loading, 5-step done |
| `human-game-craft` | Art-direction canvas, **40 AI-game tells** in 5 families (detect + fix), composition, variation, set-piece, scored Human Review rubric |
| `game-humanizer` | Game text humanizer: 30 tell patterns, 6 voice sheets, 12-pair cookbook, `tell_scan.py` scorer, evals |
| `zero-guesswork` | **Rigor layer**: never guess, finish every detail (incl. easy-to-miss ones), Playwright screenshots of the real game (`verify_game.mjs`), zero-error policy |
| `humanizer` *(blader)* | General-purpose prose humanizer (Wikipedia's Signs of AI Writing) |
| `humanizer-voices` *(Aboudjem)* | 55 patterns + 5 named voices + 0–100 score |
| `humanizer-score` *(HarshithNayakaL)* | Deterministic scoring/fixing CLI (`--check`, `--fix`, `--narrative`), CI-ready |

### 🌐 Engine foundations (verified on three.js r186–r187)
`threejs-fundamentals` · `threejs-geometry` · `threejs-materials` · `threejs-lighting` · `threejs-textures` · `threejs-animation` · `threejs-loaders` · `threejs-shaders` *(incl. TSL/WebGPU)* · `threejs-postprocessing` · `threejs-interaction` · `threejs-performance` · `threejs-react-three-fiber` · `threejs-asset-pipeline` *(Draco/meshopt/KTX2)* — *CloudAI-X*

`threejs-scene-setup` · `threejs-materials-lighting` · `threejs-gltf-loading` · `phaser-core` · `phaser-arcade-physics` · `pixijs-rendering` — *awesome-gamedev-agent-skills*

### 🕹️ AAA Three.js game pipeline (gameplay → ship)
`threejs-game-director` *(routes its 9 siblings)* · `threejs-gameplay-systems` · `threejs-aaa-graphics-builder` · `threejs-aaa-vfx-builder` · `threejs-game-ui-designer` · `threejs-3d-generator` *(Tripo API)* · `threejs-image-generator` · `threejs-audio-generator` · `threejs-debug-profiler` · `threejs-qa-release` *(Playwright + visual regression)* — *majidmanzarpour/threejs-game-skills*

### 🎓 Disciplines (engine-neutral)
`game-feel` ⭐ *(juice: hit-stop, screen shake, squash & stretch — 25k installs)* · `game-ui-ux` · `level-design` · `camera-systems` · `input-systems` · `audio-design` · `game-ai` · `ai-behavior-trees-utility-ai` · `shader-programming` · `performance-optimization` · `physics-tuning` · `procedural-gen` · `dialogue-systems` · `save-systems` · `create-game-assets`

### 🗺️ Genres
`fps-shooter` · `fps-arena` · `platformer` · `roguelike` · `tower-defense` · `tower-defense-3d` · `isometric-3d` · `puzzle` · `rpg` · `survival-crafting` · `visual-novel` · `card-game`

### 🏔️ Peak & engineering (v4 — new in this release)
| Skill | Role |
| --- | --- |
| `iterate-to-peak` | The loop that stops at the ceiling, not at "done": 8-dimension scorecard (0–10 rubrics), weakest-dimension-first improvement, plateau/ceiling/budget stop rules, score-ladder evidence |
| `open-source-sourcing` | Find + vet + fetch open-source assets: trusted source catalog (models/textures/HDRIs/audio/fonts/icons/code), license decision tree (NC/ND refused), `fetch_asset.py` provenance tool |
| `webaudio-sfx` | Procedural Web Audio SFX (12 envelope recipes: jump, coin, hit, explosion…) — zero files, zero license risk |
| `game-math-recipes` | The 25 formulas games get wrong (frame-rate independent damping, angle wrap, trauma shake, seeded RNG, pooling, spawn curves) with traps named |
| `systematic-debugging` | Reproduce → localize → prove → fix the cause → guard; decision trees for render/physics/timing/memory bugs |

### 🔧 Workflows & QA
`vibe-game-workflow` *(idea → TinyPRD → feature-by-feature → test → ship)* · `game-asset-pipeline` *(assets.json manifest)* · `playwright-game-testing` · `partykit-multiplayer` · `prototype-fast` · `game-jam` · `itch-publish` · `game-docs`

---

## 🔬 The rigor layer in practice

Every task runs this loop ([full guide](skills/zero-guesswork/references/verify-loop.md)):

```bash
# dev server running → drive the REAL game
node skills/zero-guesswork/scripts/verify_game.mjs http://localhost:5173 --out qa
# → qa/desktop.png, qa/mobile.png, qa/report.json
# → exits non-zero on console errors (use --fail-on-warn before release)
```

The agent then **reads the screenshots**, fixes what it sees (overlap, clipping,
wrong colors, blank canvas), fixes **every** console error/warning immediately —
never silenced, never deferred — and re-runs until clean. Claims without evidence
("looks good", "tests pass") are forbidden; evidence or it did not happen.

---

## 🧪 Example sessions

```
Build a 3D tower defense web game, beautiful, text like a human wrote it.
```
→ `game-router`: `vibe-game-workflow` + `tower-defense-3d` + `threejs-gameplay-systems` →
`human-game-craft` (art direction first) + `game-humanizer` (names, tutorial, store page) +
`zero-guesswork` (verify loop each step) → `playwright-game-testing` evidence.

```
Don't guess anything. Check every detail and screenshot the game before you say it's done.
```
→ `zero-guesswork` leads: facts verified against installed versions, easy-to-miss
checklist walked, `verify_game.mjs` screenshots reviewed, console at 0/0.

```
/humanizer-score fix all UI strings and the store page, then score them.
```
→ `game-humanizer` rewrite → `humanizer-score --check` report.

```
Keep improving this game until it's genuinely the best it can be.
```
→ `iterate-to-peak`: baseline scorecard → weakest dimension first (e.g. feel 4→7 via
`game-feel` + `game-math-recipes`) → verify loop each iteration → stop at plateau
(3 iterations < 1.0 point) with the full ladder in the report.

---

## 🏗️ Repository layout

```
human-3d-web-game-skills/
├── README.md · CHANGELOG.md · CONTRIBUTING.md · LICENSE · THIRD_PARTY_NOTICES.md
├── SKILLS-INDEX.md               # generated index of all 76 skills (267 files)
├── install.sh                    # install into any agent (project or global)
├── scripts/
│   ├── validate.py               # quality gate: all 76 skills must pass
│   └── build_index.py            # regenerates SKILLS-INDEX.md from skills/
├── .claude-plugin/               # Claude Code plugin marketplace
└── skills/                       # 76 skill folders, Agent Skills standard
    ├── game-router/              # v4 tiers · routing-table · project-memory · report-template
    ├── human-game-craft/         # 40 tells · art-direction canvas · review rubric · set-piece cookbook
    ├── game-humanizer/           # 30 patterns · voice sheets · cookbook · tell_scan.py · strings_extract.py
    ├── zero-guesswork/           # no-guessing · verify-loop · easy-to-miss-details · verify_game.mjs · release-readiness
    ├── iterate-to-peak/          # quality scorecard · improvement playbook
    ├── open-source-sourcing/     # source catalog · license rules · fetch_asset.py
    ├── webaudio-sfx/ game-math-recipes/ systematic-debugging/
    ├── humanizer/ humanizer-voices/ humanizer-score/
    ├── threejs-*/ phaser-*/ pixijs-*/        # engine + AAA pipeline
    ├── game-feel/ level-design/ …            # disciplines
    ├── fps-shooter/ roguelike/ …             # genres
    └── vibe-game-workflow/ …                 # workflows
```

Every skill folder follows the [Agent Skills](https://github.com/agentskills/agentskills)
standard (`SKILL.md` + `references/` + `scripts/`), so the same files load natively
across the ecosystem.

---

## ✅ Quality gate

```bash
python3 scripts/validate.py
# validate: 76 skills passed all checks
# summary: 76 ok, 0 warnings, 0 failures
```

The gate enforces: valid frontmatter, folder/`name` match, description ≤ 1024 chars
with explicit activation triggers, license field, Pack-integration section, rigor-layer
reference, and a minimum substance floor. `scripts/build_index.py` regenerates
SKILLS-INDEX.md straight from the files (267 files across 76 skills).

---

## 🙏 Credits & license

Original content (router, human layer, rigor layer, tooling): **MIT** — see [LICENSE](LICENSE).
Bundled skills keep their upstream licenses (MIT / Apache-2.0) — see
[THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md):

- [cloudai-x/threejs-skills](https://github.com/cloudai-x/threejs-skills) · [majidmanzarpour/threejs-game-skills](https://github.com/majidmanzarpour/threejs-game-skills) · [shipshitgames/skills](https://github.com/shipshitgames/skills) (MIT)
- [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) (Apache-2.0)
- [blader/humanizer](https://github.com/blader/humanizer) · [Aboudjem/humanizer-skill](https://github.com/Aboudjem/humanizer-skill) · [HarshithNayakaL/humanizer-claude-skill](https://github.com/HarshithNayakaL/humanizer-claude-skill) (MIT)

Star the upstream repos if you find them useful. Built with obsession by
[@tiendatmeow-source](https://github.com/tiendatmeow-source) — contributions welcome
(see [CONTRIBUTING.md](CONTRIBUTING.md)).
