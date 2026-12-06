# Human Review rubric — 10 questions, scored (0–5 each, 50 max)

Run by **playing or watching a recording** of the current build — never from code
alone. Score honestly: 3 means "a picky player wouldn't notice", 5 means "a person
with taste did this on purpose and it shows".

| # | Question | 0–1 | 3 | 5 |
|---|----------|-----|---|---|
| 1 | **The moment.** What will a player describe to a friend? | none exists | exists but generic | specific, planned, memorable |
| 2 | **First fixation.** Where does the eye go first per screen? Is that the action? | nowhere / wrong place | roughly right | composed like a shot |
| 3 | **Human signature.** Name one thing only a person with taste would have done. | cannot name one | minor detail | signature move in the core loop |
| 4 | **Generated tells.** Name one thing that screams "generated". | 3+ tells live | 1–2 visible | none; fixes are in |
| 5 | **Coherence.** Do all surfaces/ colors belong to the canvas? | palette soup | mostly | every asset fits the language |
| 6 | **Variation.** Are repeated things varied (place/scale/rot/tint)? | grid-perfect | some jitter | natural clusters + variants |
| 7 | **Lighting intent.** Mood, direction, time — or evenly lit? | flat | has direction | has mood + time + depth |
| 8 | **Feel.** Motion eased? Impacts felt? Camera alive? | linear/snappy | good basics | anticipation + tiers + camera breath |
| 9 | **Words.** Any generic, robotic, or placeholder string on screen? | placeholders | 2–3 weak strings | all passed `game-humanizer` |
| 10 | **Ship confidence.** Would a person who ships games ship this? | embarrassing | shippable with notes | proud |

## Thresholds

- **≥ 40/50** → eligible to ship (complete the other done-steps first).
- **32–39** → fix the two lowest rows, re-run only those questions.
- **< 32** → return to Part 1 of `human-game-craft`; the build is not close.

## Non-negotiables (override the total)

- Q3 must have an answer at any score. No human signature → design one before ship.
- Q4's answer must be *past tense fixed*. Ship nothing with a live generated tell.
- Q9 failures route to `game-humanizer`, then the review re-runs Q9 only.

## Record

```markdown
## Human Review — <build> (<date>)
Scores: Q1=,Q2=,Q3=,Q4=,Q5=,Q6=,Q7=,Q8=,Q9=,Q10=  Total=/50
Worst rows: …
Fixes made: …
Verdict: ship / fix / rebuild
```
