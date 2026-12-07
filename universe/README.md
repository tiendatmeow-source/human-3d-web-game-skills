# universe/ — the model & animation frontier

The separate home for **3D modeling skills, animation skills, the expanded
plugin library, and the 1000+ micro-skill universe** — v7 of
human-3d-web-game-skills. `skills/` stays the curated core; `universe/` is
the scale layer.

```
universe/
  skills/3d-modeling/   8 deep skills — model anything in code, detail-passed
  skills/animation/     5 deep skills — principles, skeletal, procedural, VFX, choreography
  plugins/              7 shelves × 45 = 315 named recipes (modeling + animation shelves NEW)
  generated/            1057 micro-skill cards (from seed/ via build_universe.py)
  seed/                 the knowledge source — one line per skill, reviewable by humans
  build_universe.py     generator (seed → SKILL.md cards)
  validate_universe.py  quality gate (count ≥1000, uniqueness, triggers, shelves)
```

## How AI uses this

1. **Deep skills first** for modeling/animation tasks — they carry the
   pipelines, proportions, and verification rituals.
2. **Plugin shelves** for any standard feature — plug in a recipe instead of
   improvising.
3. **Generated micro-skills** as retrieval cards: search `generated/` by
   keyword (e.g. "footstep", "lathe", "curve") and load matching cards.
   Cards are terse on purpose: one knowledge line + params + trigger.

## Regeneration & validation

```bash
python3 build_universe.py      # seed/ → generated/
python3 validate_universe.py   # gate: ≥1000 cards, unique names, 7 shelves, triggers
```

Seed lines are the reviewable source of truth; generated cards are assembled
frontmatter. New knowledge = new seed lines (trap #54 discipline: every war
story gets recorded).

## Quality rules (inherited)

Everything here obeys `quality-first` (evidence or silence),
`zero-guesswork` (verify against the installed three.js), and
`art-style-mastery` (realistic/stylized bars). A recipe that has not been
verified in a build is a lead, not a law.
