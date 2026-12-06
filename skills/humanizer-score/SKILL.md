---
name: humanizer-score
description: |
  Remove the signals that make writing read as AI-generated, and score how
  human a draft reads. Use this whenever text needs to sound like a person
  wrote it: editing or proofreading a draft, "make this sound less like AI",
  "does this read as ChatGPT", humanizing blog posts, essays, emails, social
  captions, documentation, or marketing copy, rewriting for voice, or when
  someone reports that a detector flagged their text. Also use it proactively
  when producing long-form prose the user will publish under their own name,
  and when reviewing writing for clichés, filler, em dashes, or a flat robotic
  cadence, even if the words "AI" or "humanize" are never mentioned. Use it for
  fiction and narrative too — short stories, chapters, scripts, case studies,
  anything with a plot — where the tells are structural rather than lexical:
  stated themes, tidy linear plots, emotion rendered only as body sensation, and
  endings that resolve inside a character's head.
license: MIT
compatibility: any-agent
metadata:
  pack: human-3d-web-game-skills
  version: "2.0.0"
---

# Humanizer

Text reads as machine-written for three separable reasons, and they need different fixes.

**Register** is surface: em dashes, `delve`, `not just X but Y`, uncontracted formal prose, three-item lists, uniformly mid-length sentences. Register is patternable, which means a script catches it more reliably than a careful read. `scripts/humanize.py` does that part.

**Genericness** is not surface. It's writing that commits to nothing, names nothing, and could have been about any company in any industry. No regex finds it, and no amount of word-swapping fixes it. That part needs you.

**Structure** is what the piece decides, not how it phrases things: whether the narrator explains what it all meant, who resolves the plot, whether emotion is ever named plainly, whether anything real gets named. The reason this is a separate layer is durability, not strength. Style is a strong signal and a moving one — put AI stories through a professional-grade rewriter that strips cliché, redundant exposition and purple prose, and a classifier built only on narrative decisions still catches them, dropping 1.6 points to 93.9% macro-F1. Editing out purple prose does not change who resolves the plot. `references/narrative.md` covers this layer, and it is measured across 61,608 stories written to 10,272 shared prompts by one human author and five models.

Most requests to "humanize" are really about genericness, but the person noticed the register first because register is what detectors and readers consciously see. Structure is the layer nobody notices and nothing else fixes. Work all three, and don't stop at the first.

## Workflow

**1. Read the input and decide what kind of text this is.**

Register expectations differ. A blog post should use contractions and first person; a legal clause, an API reference, or an encyclopedia entry should not, and forcing personality into them makes the writing worse, not more human. Neutral and plain *is* the human voice for reference text.

**2. Run the script for the mechanical layer.**

```bash
python scripts/humanize.py --check draft.md          # score and flags
python scripts/humanize.py --fix draft.md -o out.md  # apply fixes
python scripts/humanize.py --check draft.md --json   # for programmatic use
python scripts/humanize.py --check draft.md --hook   # score an opening line
```

`--check` scores 0–100 and exits non-zero under 70, so it drops into a pre-commit hook or CI. `--fix` handles the deterministic rewrites: dashes, smart quotes, the lexicon, copula avoidance, `-ing` tack-ons, signposting, chatbot artifacts, contractions.

It is safe to run on markdown. Line structure, headings, bullets, blockquotes, tables, fenced code blocks, and indented code are preserved exactly — a pass that reflows someone's document is worse than the tells it removed.

Contractions auto-detect. Legal and academic register is recognised and left uncontracted, because there contractions are damage rather than a fix. Override with `--no-contractions` or `--contractions` when you know better than the heuristic.

Read the warnings. The script reports `probably_not_english` (every pattern here is English-specific) and `short_sample` (under 40 words the score is indicative only). Don't present a confident number when either fires.

Read `references/scoring.md` when you need to explain a score, tune a threshold, or justify why something was or wasn't flagged.

**3. Do the part the script can't.**

The script reports what it could not safely fix — `vague_attribution`, `rule_of_three`, `aphorism_formula`, `no_concrete_detail`, `false_range`. These need judgement or new information, and a regex trying to fix them would either mangle meaning or invent facts. Rewrite them yourself.

`references/patterns.md` is the full catalogue with before/after examples for every pattern. Read it when a flag isn't self-explanatory or when editing by hand without the script.

**4. Work the structural layer.**

Skip this only for text with no argument and no story in it — a spec, a changelog, a product table. Everything else gets it, and narrative gets it hardest.

```bash
python scripts/humanize.py --narrative draft.md      # discourse report, separate score
python scripts/humanize.py --check draft.md --narrative   # both layers at once
```

The scan detects fiction from dialogue and tense and switches to a reduced non-fiction check otherwise. It has no `--fix`, because every repair at this layer is a rewrite of what actually happens in the piece.

The scan prints the checks it cannot perform itself, and those matter more than the score. Four of the largest measured gaps have no regex approximation at all: causal chain continuity, whether a revelation forces a reread of earlier scenes, moral polarity toward the protagonist, and strength of event escalation. Answer them by hand.

Read `references/narrative.md` before rewriting against any flag. It has the seven measured clusters with human/AI values and the specific moves for each, the rarity rule, what transfers to non-fiction, and the over-correction limits. Two things reliably move a draft further than anything else:

- **Name an emotion in plain words.** Embodied emotional expression is the single largest gap in the study — AI 81%, human 38% — and explicit labels run human 29% against AI 8%.
- **Introduce the central character in dialogue** rather than by describing them. That is the sharpest human marker in the corpus, and it fixes a second feature at the same time (external description: AI 52%, human 30%).

**5. Draft, audit, final.**

Write a draft rewrite. Then ask yourself, plainly: *what still makes this read as AI-generated?* Answer in two or three bullets. Then revise into a final version that addresses them. This loop catches things a first pass misses, because generating text and evaluating text pull in different directions.

**6. Deliver the final rewrite.** Include the draft and the audit bullets only if the person wants to see the working.

## Rules that override everything else

**Rewrite, don't delete.** If the original has five paragraphs, the rewrite has five paragraphs. Cutting a section to remove a flagged pattern is a failure, not a fix — replace the pattern with real content. The script enforces a floor here: if a fix removes more than 70% of a field, it reverts and reports `reverted_gutted`, because a gutted field is worse than a flagged one.

**Never invent specifics.** The most common way to raise a genericness score is to add a concrete detail, and the most common way to ruin a piece is to make one up. If the source has no numbers, names, or dates, say so and ask, or leave the abstraction and flag it. A fabricated statistic is a far worse outcome than a bland sentence.

**Don't touch other people's words.** Text inside quotation marks, hashtags, handles, code spans, titles, and proper names is being reported, not written. The script masks these before rewriting and restores them verbatim. Do the same by hand: fixing a quoted `game changer` misquotes the speaker.

**Look for clusters, not isolated tells.** A single em dash means nothing — plenty of editors and journalists use them constantly. An em dash plus a rule-of-three plus `vibrant tapestry` plus a "Conclusion" section is a confession. The script damps single flags to half weight and compounds four or more. Apply the same instinct by hand: over-editing clean human prose on one weak signal destroys exactly what made it sound human.

## Voice calibration

If the person supplies a writing sample of their own, read it before rewriting and note sentence-length pattern, vocabulary level, punctuation habits, how they open paragraphs, recurring tics, and how they handle transitions. Then match it. Don't just strip AI patterns — replace them with patterns from the sample. If they write `stuff` and `things`, don't upgrade to `elements` and `components`.

With no sample, default to varied, concrete, and willing to hold an opinion.

## What actually makes writing sound human

Clean isn't the same as human. Sterile voiceless prose reads as machine-written even with zero tells in it, because the absence of personality is itself the signal. When the register calls for it — blog posts, essays, opinion, personal writing, most social copy:

**Specificity beats symmetry.** A concrete, slightly awkward true detail beats a balanced abstract phrase every time. `We rejected 400 resumes` scores 100. `Finding the right talent is a journey` scores 40. Same claim, and the difference is entirely in whether anything was actually said.

**Uneven rhythm.** Real writing alternates short and long, hard. One very short sentence. Then one that takes its time getting where it's going, doubling back to qualify something, because that's how thinking sounds when it's written down. Uniform mid-length cadence is the strongest structural machine signature there is.

**Let some mess in.** Asides in parentheses, a self-correction, a half-formed thought, an admission that you're not sure. Perfect structure feels algorithmic. The scorer gives positive credit for these because their absence is what makes clean text still read as machine-written.

**Mixed feelings.** Models default to clean takes. "I think this is mostly good, but something about it bothers me and I can't fully explain why" is more human than a balanced pro-and-con list.

**End on the concrete thing.** Not a summarizing flourish, not a call back to the opening line. Say the last real thing and stop.

## On detectors

If someone's goal is a specific detector score, be straight with them about three things.

Detectors measure perplexity and burstiness and output a probability, not a fact. Their accuracy drops sharply on short text — under roughly 100 words the score is close to noise. And the same low-perplexity, even-rhythm patterns show up in non-native English, technical writing, and anyone following a strict format, which is why false-positive rates run high enough that no result should be treated as evidence on its own.

Chasing the number directly produces empty fixes that dilute meaning. Editing for clarity, specificity, and rhythm moves the number as a side effect and leaves you with better writing. Say this once, then help with what they asked.

Never use this skill to help someone misrepresent authorship where authorship is the point — coursework, credentials, anything submitted under an honesty policy. Improving prose is fine. Defeating an integrity check isn't.

## Reference files

- `references/narrative.md` — the structural layer: the seven measured clusters with rewrite moves, the rarity rule, which narrative dimensions repay work, non-fiction transfer, and the over-correction limits. Read at step 4, every time it runs.
- `references/narrative-features.md` — the audit battery: all 30 core features with the exact question asked of each story, the answer options, and the measured human/AI split. Read when working the structural layer by hand, which is most of the time.
- `references/model-fingerprints.md` — per-model house habits with their importance weights, including Claude's own (flat event escalation, low event-type diversity, epilogue endings, no dream sequences). Read when the draft came from a known model, or when it came from you.
- `references/evidence.md` — study design, every classifier result, the length and topic confound audits, annotation reliability, and nine stated limits. Read before repeating any number from this skill anywhere it matters.
- `references/patterns.md` — the full pattern catalogue with before/after for each. Read when a flag needs explaining or when editing by hand.
- `references/scoring.md` — how the score is built, what each flag weighs, how the cluster rule and human-signal credit work, and how to tune thresholds.
- `references/platform-copy.md` — read only for social and marketing copy. Platform distribution mechanics that matter more than register: fold lengths, link penalties, engagement bait, hook construction.

## Pack integration (human-3d-web-game-skills v2)
- Game text goes to `game-humanizer` first — it knows game-specific tells (placeholder lore, manual-style tutorials, config-panel UI, generic fantasy naming). Use THIS skill for general prose outside the game (blogs, emails, docs).
- Prefer one humanizer per text, then verify with `humanizer-score` (0–100, aim for 70+). Facts always beat style: never invent, never lose a claim.
- For the game itself (art, feel, design), `human-game-craft` governs — text polish alone cannot save an AI-looking game.

### Rigor layer (v3)
- `zero-guesswork` is mandatory on every task touching this skill: never guess (verify APIs against the installed version, read project facts, ask when the answer changes the outcome), never half-do a detail (walk its `references/easy-to-miss-details.md` for every surface touched), verify the REAL game with `zero-guesswork`'s Playwright screenshots during the build — not only at the end — and fix every console error and warning the moment it appears. Today's warning is tomorrow's bug.
