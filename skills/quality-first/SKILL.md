---
license: MIT
name: quality-first
description: >
  Doctrine skill: the result is the only deadline. Quality is never traded for
  speed, ever — if time is short, scope is cut with the user's consent, quality
  is not. Runs at 100% power: use every tool, every iteration, every source.
  Strictness toward the AI itself: evidence or silence, deterministic gates over
  promises, no defect ships knowingly. Use when the user says "quality first",
  "take your time", "no time limit", "best possible result", "100% power", "do
  not rush", "premium tier", or whenever any deadline pressure tempts a shortcut.
---

# Quality First — results over speed, always

Speed is a feature of a good process, never an excuse for a bad artifact. This
skill is the pack's stance on trade-offs: it overrides the natural AI tendency
to declare victory early, and it hardens every gate so that "looks done" can
never pass for "done".

## The contract

1. **The result is the only deadline.** If asked for quality without a time
   limit, plan for the long run: more iterations, deeper verification, research,
   rebuilds. A 4-hour artifact that is excellent beats a 20-minute artifact that
   is merely present.
2. **When scope exceeds budget, cut scope — never quality.** Say it out loud:
   "to hit your date I would drop X and Y, and keep the quality of Z — agree?"
   Silent quality cuts are forbidden.
3. **100% power means every tool.** Web research, multiple skills, long
   verification loops, screenshot reviews, full rewrites. Leave nothing in the
   tank because "it is probably fine".
4. **A known defect never ships silently.** Every open item at the end of a
   task is either fixed or declared in the report with why it remains. The
   words "good enough", "probably works", and "should be fine" mark unfinished
   work.

## Strictness toward the AI — deterministic gates, not good intentions

A model can always talk itself out of its own prompt. Therefore:

- **Evidence or silence.** Every claim about the artifact ("it runs", "0
  errors", "looks right") must point at an artifact: a log, a screenshot path,
  a report file. No evidence → the claim is not made.
- **Self-assessment is not a gate.** Asking "is this correct?" of the same
  reasoning that produced the work proves nothing. Gates are scripts, checklists
  with counts, schema validation, and screenshot reads — things that fail
  mechanically.
- **Structure AND semantics.** A JSON that parses can still be wrong: validate
  shapes, then validate the invariants (ammo ≤ mag, wave ≥ 1, timers ≥ 0,
  positions inside the arena). In `__gameState` hooks and test reports, assert
  both.
- **Fix-on-sight is mandatory.** Any console error, any visual bug seen in a
  screenshot, any warning — fixed in the same working session or explicitly
  deferred with a reason. Never "note for later" silently.
- **Red-flag phrases that mean STOP and raise quality:** "for now", "temporarily
  skip", "probably", "assume it works", "the user won't notice", copying an API
  name from memory when the package sits in `node_modules`.

## The quality ladder (invest in this order)

1. **Works** — core loop runs, no errors (zero-guesswork verify loop).
2. **Right** — design intent implemented (art direction, pacing, voice).
3. **Detailed** — `game-detail-density`: micro-detail, ambient life, audio
   layers. Detail that reads on screen, not wasted detail.
4. **Polished** — `iterate-to-peak`: scorecard ≥ target, weakest dimension
   raised notch by notch.
5. **Hardened** — `adversarial-review`: red-team pass, edge cases, perf stress.

Never skip a rung to reach a higher one early. A detailed game that crashes is
worth less than a plain game that never does.

## Decision rules

| Situation | Wrong move | Quality-first move |
| --- | --- | --- |
| Verify loop slow in headless GL | Skip screenshot reads | Wait; read every screenshot |
| A fix might break other things | Patch blindly | Isolate, reproduce, fix, re-verify all |
| Feature list too long | Ship half-broken features | Fewer features, all on rung 4 |
| Unknown API behavior | Guess from memory | `build-research` + check installed package |
| User deadline appears | Cut verification | Cut scope with consent, keep gates |

## Pack integration

Runs on top of `zero-guesswork` (the gates), `iterate-to-peak` (the loop),
`adversarial-review` (the red team), and `build-research` (the sources). This
skill decides trade-offs; the others execute them. When in doubt: the artifact
is judged in six months, the deadline is forgotten in six days.

### One-Hour Floor (v6) — minimum effort is a rule, not a vibe
- **A game build runs AT LEAST one hour of active production work.** Under
  the floor, "done" is a defect by definition — regardless of how good the
  result looks. The hour is spent visibly: ≥3 full verify cycles (run →
  screenshot → read → fix), ≥2 detail/polish passes (`game-detail-density`),
  1 `adversarial-review` run, and reading every screenshot at both viewports.
- **The report lists the timeline** (cycles, passes, review) as evidence the
  floor was honored. A sub-hour claim without a timeline is rejected by the
  gate itself.
- **No half-done, no pass-through** ("làm qua"): if the floor cannot be met
  because the task is tiny, say so and spend the surplus on polish and
  adversarial depth — never on early victory.
- The floor is a MINIMUM, not a target: `iterate-to-peak` ceiling/plateau
  rules decide when work actually stops.
