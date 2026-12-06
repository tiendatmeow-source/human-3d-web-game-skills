# How the score works

`scripts/humanize.py --check` returns 0–100. Higher is more human. Below 70 is worth rewriting; the CLI exits non-zero there so it drops into a hook or CI.

The number is a triage tool for deciding what needs attention, not a truth claim about authorship. Treat it the way you'd treat a linter warning.

## Build order

**1. Start at 100 and subtract.**

| Check | Penalty | Fires when |
|---|---:|---|
| `no_concrete_detail` | 25 | under 3 numerals+proper nouns per 100 words |
| `thin_concrete_detail` | 10 | under 6 per 100 words |
| `abstraction_heavy` | 20 | over 8% nominalisations (`-tion`, `-ment`, `-ity`, `-ance`, `-ness`) |
| `filler_nouns` | 20 | over 4% from a 21-word list (`solution`, `journey`, `ecosystem`, `impact`, `synergy`) |
| `hedged_assertion` | 15 | over 8% hedges (`can`, `may`, `helps`, `aims`, `enables`) |
| `uniform_rhythm` | 15 | sentence-length stdev under 4, 3+ sentences |
| `staccato_drama` | 15 | 3+ consecutive sub-8-word sentences |
| `no_contractions` | 20 | 2+ opportunities, zero taken (skipped for formal register) |
| `ai_lexicon` | 20 / 10 | over 3% watchlist words / 2+ occurrences |
| `vague_attribution` | 20 | unnamed authorities |
| `aphorism_formula` | 15 | `X is the Y of Z` |
| `ing_tackon` | 15 | `, highlighting…` style participle clauses |
| `inline_header_list` | 15 | `**Header:** Restatement` |
| `em_dash`, `bold_overuse` | 10 | present |
| everything else in `DETECT` | 8 | present |
| `hook_too_long` | 20 | opening line over 14 words (`--hook`) |
| `subordinate_clause_opener` | 15 | opens `In…`, `As…`, `With…` (`--hook`) |

**2. Apply the cluster rule.**

```
1 flag   → penalty × 0.5
2 flags  → penalty × 0.8
4+ flags → penalty × 1.15
```

A single em dash means nothing; four co-occurring tells is a confession. Without this, one soft flag pushed clean prose under threshold and triggered pointless rewrites. Isolated hits get damped, clusters get compounded.

**3. Add human-signal credit.**

| Signal | Credit | Detected by |
|---|---:|---|
| `aside` | 6 | parenthetical of 12–120 chars |
| `first_person_editorial` | 6 | `I`/`we` near `think`, `found`, `tried`, `noticed` |
| `unresolved_tension` | 8 | `but`/`though` near `still`, `anyway`, `not sure` |
| `time_anchored_detail` | 8 | clock times, weekdays, `last quarter`, `Q3` |
| `dense_specifics` | 6 | 4+ concrete tokens |

Without credit the scorer only ever subtracts, so genuinely good writing can't clear a soft flag. Clamped to 100.

## What is excluded before scoring

Fenced code blocks, indented code, quoted text, hashtags, handles and URLs are stripped before any measurement. Counting `leverage` inside a code sample or inside someone's quoted remark produces a confident wrong answer, which is worse than no answer.

Formal register (legal, contractual, academic) is auto-detected. The contraction check is skipped there and a `formal_register` warning is emitted, because penalising a contract for saying `shall not` would push an editor to damage the document.

## Confidence warnings

Two conditions make the number unreliable, and both are reported rather than hidden:

- `probably_not_english` — every pattern here is English-specific. Detected by English function-word density, not character set, since French and Spanish are mostly ASCII too.
- `short_sample` — under 40 words. Detectors themselves are unreliable below roughly 100 words; this scorer is no better.

Don't present a confident number when either fires.

## Calibration

Run against known samples before trusting a threshold on new material. The bundled fixtures in `evals/fixtures/` produce this spread:

| Score | Sample |
|---:|---|
| 100 | Lisbon travel piece: asides, mixed feelings, uneven rhythm |
| 78 | Contract clause, formal register correctly exempted |
| 61 | README with an inline-header list and flat cadence |
| 51 | History essay: vague attribution, `-ing` tack-on, AI vocabulary |
| 37 | Blog draft: em dash, unnamed experts, five watchlist words |
| 0 | Marketing paragraph with nine watchlist words and six filler nouns |

The 40–55 band matters most. That's competent, plausible, entirely forgettable prose — the default output of a small model given a thin brief. It reads fine and says nothing.

## Tuning

**Raise the threshold above 70** for published long-form under someone's own name.

**Lower it to 60** when the source material is genuinely thin. `no_concrete_detail` will fire and stay fired, and the only honest fixes are getting more information or accepting the abstraction. Pushing a model to clear that flag invites fabrication.

**Use `--hook`** for opening lines, subject lines, and headlines. It swaps in length and opener checks and skips rhythm checks that need multiple sentences.

**Use `--no-contractions`** for legal, academic, reference, and on-image copy. Formal register is correct there, and `no_contractions` would fire on every paragraph.

## What the score can't do

It can't tell whether a claim is true, whether a source exists, or whether the piece is worth publishing. A fabricated statistic scores as `dense_specifics` and gains credit. Verification is a separate job and this number does not do it.

It also doesn't predict detector output. The two correlate loosely — both look at rhythm and predictability — but they're measuring different things, and a score of 90 here doesn't guarantee a low score there.

---

## The discourse score

`--narrative` returns a second 0–100, reported separately and never folded into the register score above. Two layers, two numbers, because a draft can be clean at one and machine-written at the other — that is the whole reason the layer exists. The register score stays calibrated exactly as it was.

Same build order: start at 100, subtract, apply the cluster rule at the same 0.5 / 0.8 / 1.15 thresholds, then add credit. `--check FILE --narrative` prints both and exits non-zero if *either* falls under 70.

**Mode.** The scan picks fiction or non-fiction from a weighted read of dialogue count, speech tags, third-person and past-tense density, minus document furniture (headings, bullets, links, CTA verbs). Fiction gets every check; non-fiction gets the transferable subset in `narrative.md` §5. Force it with `--fiction` or `--nonfiction`.

Every threshold below traces to a measured gap in `narrative-features.md` §4; the parenthetical is the human/AI split it approximates.

| Check | Penalty | Fires when | Mode |
|---|---:|---|---|
| `theme_stated` | 18 | 2+ narrator statements of what it meant, 1 in short text (52% / 77%) | both |
| `internal_resolution` | 15 | 2+ understanding or acceptance verbs in the closing 15% (27% / 47%) | both |
| `vague_allusion` | 12 | unnamed poem, book, philosopher (50% / 72% implicit echoes) | both |
| `no_named_reference` | 12 | no named work, author or source, 400+ words (47% / 24%) | both |
| `somatic_emotion_stack` | 20 | 2+ body-state clichés per 1,000 words and zero named emotions (38% / 81%) | fiction |
| `somatic_density` | 12 | 3.5+ per 1,000 words | fiction |
| `no_named_emotion` | 12 | no feeling named plainly, 400+ words (29% / 8%) | fiction |
| `linear_only` | 18 | no time jump and no scene break, 600+ words (57% / 79% no subplots) | fiction |
| `no_time_jump` | 8 | no time jump, 600+ words (2.40 / 2.12 discontinuity) | fiction |
| `philosophical_dialogue` | 12 | dialogue about meaning, nature, what it means to be (34% / 59%) | fiction |
| `setting_as_mirror` | 10 | 2+ instances of weather or room matching mood (3.58 / 4.07) | fiction |
| `smell_density` | 10 | 1.5+ scent references per 1,000 words (57% / 82% olfactory) | fiction |
| `external_description_intro` | 10 | 2+ physical-description phrases in the opening with almost no dialogue (30% / 52%) | fiction |
| `low_dialogue` | 10 | dialogue under 3% of characters, 600+ words (2.95 / 2.70) | fiction |
| `environmental_emphasis` | 8 | 12+ nature words per 1,000 (2.83 / 3.21) | fiction |
| `no_reader_address` | 8 | no fourth-wall moment, 600+ words (0.28 / 0.07) | fiction |
| `unnamed_authority` | 15 | "studies show", "experts argue", "industry reports" | non-fiction |
| `authority_ceremony` | 12 / 6 | 2+ / 1 of "the real question is", "at its core" | non-fiction |
| `no_counter_case` | 15 | no concession or objection anywhere, 300+ words | non-fiction |

**Credit.** `nonlinear_time` +8 (2+ jumps), `loose_end` +8, `named_reference` +8, `subplot_or_break` +6, `named_emotion` +6, `reader_address` +6, `dialogue_present` +6 (12%+ of characters, fiction).

**Fingerprints** are reported, never scored. They name a house habit worth stripping, not an author: `epilogue_coda` and `no_dream_or_vision` (Claude), `gossip_plot` and `distant_retrospective_frame` (GPT), `bleak_setting` (Gemini), `front_loaded_context` (DeepSeek). Fiction mode only, since running "bleak setting" over a landing page produces confident nonsense. Per-class F1 for the five models runs 0.55–0.89, so none of these supports an attribution claim — see `model-fingerprints.md` §10.

**What the score cannot reach.** Four of the largest measured gaps have no regex approximation: causal chain continuity, depth of recontextualization after a surprise, moral polarity toward the protagonist, and strength of event escalation. Three are core features and the fourth is the highest-importance fingerprint feature of any source. The scan prints them as hand checks and a clean scan is not a pass.

**Thresholds are calibrated by hand, not fitted.** The register weights were tuned against a fixture set. These were set from the published rates and adjusted until the two story fixtures separated. Treat the number as triage and the hand checks as the actual test.
