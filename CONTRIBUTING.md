# Contributing to human-3d-web-game-skills

Thanks for helping make this pack better. It is used to ship real games, so the bar
is high on purpose.

## Adding a skill

1. Create `skills/<skill-name>/SKILL.md` following the
   [Agent Skills standard](https://github.com/agentskills/agentskills):
   - folder name must exactly match the `name:` field (hyphen-case, ≤ 40 chars)
   - `description` ≤ 1024 chars, no angle brackets, with explicit activation
     triggers ("Use when…")
   - progressive disclosure: `SKILL.md` for the playbook, `references/` for depth,
     `scripts/` for executable tooling
2. Every skill must include:
   - a `license:` field (MIT or Apache-2.0)
   - a `## Pack integration (human-3d-web-game-skills v…)` section: how it routes
     through `game-router`, its human-layer obligation (`human-game-craft` for
     player-visible output, `game-humanizer` for player-readable strings)
   - a `### Rigor layer` section referencing `zero-guesswork`
3. Run the quality gate and pass it clean:

```bash
python3 scripts/validate.py   # must end with: 0 warnings, 0 failures
```

## Editing bundled (upstream) skills

Bundled skills retain upstream licenses. Prefer upstreaming improvements to the
original repo first; note any local modifications in `THIRD_PARTY_NOTICES.md`.

## The bar for content

- **No guessing.** Verified APIs, real commands, working code in `scripts/`.
- **No half-measures.** Examples are complete; checklists are actionable; nothing
  says "you could also…" without saying how.
- **Evidence over claims.** Any claim about behavior must come with a way to
  verify it (a command, a fixture, an eval).

## Pull requests

- Keep one concern per PR; include the `validate.py` output in the description.
- New skills: include at least one example or eval fixture.
- Never commit credentials, large binaries, or `node_modules/`.
