# The discourse layer

Everything else in this skill edits sentences. This edits decisions — what gets told, in what order, who resolves it, whether the narrator explains what it meant, and whether anything real gets named. Those choices survive a rewrite pass, which is exactly why they matter.

**Source.** Russell, Rajendhran, Pham, Iyyer and Wieting, *StoryScope: Investigating idiosyncrasies in AI fiction*, COLM 2026 (arXiv 2604.03136v6). 10,272 writing prompts, each written by a human author and five LLMs — Claude Sonnet 4.6, GPT-5.4, Gemini 3 Flash, DeepSeek V3.2, Kimi K2.5 — giving 61,608 stories at a mean of 4,753 words, featurised into 304 interpretable narrative features across ten NarraBench dimensions.

This file is the operational one: what to change and how. Three companions carry the detail.

- `narrative-features.md` — all 30 core features with their exact questions, response options and measured human/AI values. The audit battery.
- `model-fingerprints.md` — per-source house habits, including Claude's own.
- `evidence.md` — study design, every classifier result, and the limits of what any of it supports.

**Contents**
1. [Why this layer exists](#1-why-this-layer-exists)
2. [The seven clusters](#2-the-seven-clusters)
3. [The rarity rule](#3-the-rarity-rule)
4. [Which dimensions to work first](#4-which-dimensions-to-work-first)
5. [Non-fiction transfer](#5-non-fiction-transfer)
6. [Running the scan](#6-running-the-scan)
7. [Over-correction and false positives](#7-over-correction-and-false-positives)

---

## 1. Why this layer exists

Not because style doesn't work. It does. Style features alone (39 of them) reach 85.8% macro-F1 on human-vs-AI detection, and raw-text baselines do far better — a fine-tuned ModernBERT hits 99.9%. If the only goal were a detector, nobody would need this file.

The reason is durability. Style is the layer that moves. GPT-5.4 cut its own em-dash usage; fine-tuning on human prose dropped AI detection rates on creative writing from 97% to 3%. When 278 AI stories were put through a span-level rewriter that strips seven categories of AI artifact — cliché, redundant exposition, purple prose — using 25 few-shot examples from professional writers, the narrative classifier still caught them at 93.9% macro-F1, down 1.6 points from 95.5% on the unedited originals. Editing out purple prose does not change who resolves the plot.

The two layers behave differently under editing, and that difference is the point:

| | Detects AI | Survives a style rewrite |
|---|---|---|
| Style / register | Very well: 85.8% alone, 99%+ for raw-text models | No |
| Narrative structure | Well: 93.2% macro-F1 from 257 features | Yes — 1.6-point drop |

Narrative features alone recover 97% of what a combined narrative+style model achieves (93.2 vs 96.0). A compact set of 30 core features holds 84.8 on its own; adding source-specific fingerprints brings it to 91.1 using 101 features.

The practical consequence: **a draft can pass `--check` at 90 and still be structurally machine-written.** Register work removes the tells a reader notices. This file removes the ones that persist after every tell is gone.

Order of operations does not change. Fix register first, because it is cheap and mechanical. Then come back here.

---

## 2. The seven clusters

The paper groups its 30 core features into seven themes — three where AI runs high, four where humans do. Work them in this order; the largest gaps sit in the first three.

Notation: the human mean and the AI mean, the AI column averaged across all five models. Features marked *(1–5)* are Likert means, *(ord)* are means over integer codes, and percentages are the prevalence of one specific option.

### 2.1 AI-elevated: thematic over-determination

| Feature | Human | AI |
|---|---:|---:|
| Thematic Explicitness & Moralizing *(1–5)* | 3.28 | 3.94 |
| Moral / Philosophical Weighting *(1–5)* | 3.26 | 3.68 |
| Thematic Unity *(1–5)* | 4.41 | 4.74 |
| Narratorial Thematic Commentary → yes | 52% | 77% |
| Dialogue Function → philosophical debate | 34% | 59% |
| Reference Explicitness → implicit echoes | 50% | 72% |

The pattern is over-determination: AI spells out meaning rather than trusting the reader to infer it. A grieving character's arc ends with the narrator stating the lesson learned. Note that thematic unity is already high for both — 4.41 against 4.74 — so the fix is not incoherence, it is restraint about announcing the coherence.

**The moves.**

- Delete the sentence that says what it meant. Usually the last one in a section. If the scene worked it was already doing that job; if it did not, a summary will not save it.
- Let dialogue be about the thing, not about the theme of the thing. Two people arguing over who forgot to call the hospital beats two people discussing what memory owes the dead.
- Let one element carry no thematic freight at all. Not every object needs to rhyme with the ending.
- Where a character reaches an understanding, cut the paragraph that states it and keep the action that implies it.

> He looked at the empty chair and understood, finally, that grief was not something you finished but something you learned to carry.

> He moved the chair back against the wall. It had been at the table for nine months.

### 2.2 AI-elevated: sensory and embodied performativity

| Feature | Human | AI |
|---|---:|---:|
| Emotional Expression → embodied | 38% | 81% |
| Setting as Psychological Mirror *(1–5)* | 3.58 | 4.07 |
| Environmental & Ecological Emphasis *(1–5)* | 2.83 | 3.21 |
| Sensory Modalities → olfactory | 57% | 82% |
| Sensory Density *(1–5)* | 3.66 | 3.93 |
| Depth of Interior Access *(1–5)* | 3.67 | 3.93 |

Embodied emotional expression is the largest single gap in the entire core set: 43 points. And it inverts the usual advice. "Show, don't tell" has been absorbed so completely that showing is now the machine default. Where a human author writes that a character felt afraid, AI renders fear as a tightening chest, cold sweat and dimming lamplight. Humans use explicit emotion labels 29% of the time against 8% for AI.

**The moves.**

- Name an emotion in plain words. Once or twice in a piece is enough to break the pattern, and it is the cheapest single fix in this file.
- Cut most of the body inventory. Keep the one physical detail specific to this character in this moment; delete the tightened throats, dropped stomachs and held breaths around it.
- Audit smell specifically. It is the modality AI reaches for most disproportionately.
- Let the weather be indifferent to the plot at least once. Setting that always agrees with the protagonist's mood is the tell.
- Stay out of the character's head for a stretch. Depth of interior access is elevated too; not every beat needs its interior gloss.

> Her chest tightened and the room seemed to shrink around her, the air thick with the smell of old paper and something sour underneath.

> She was embarrassed, and then annoyed at being embarrassed. The room smelled like every other records office.

### 2.3 AI-elevated: structural streamlining

| Feature | Human | AI |
|---|---:|---:|
| Causal Chain Continuity *(1–5)* | 3.92 | 4.20 |
| Spatial Granularity *(ord)* | 2.27 | 2.53 |
| Agency in Resolution → protagonist choice | 46% | 69% |
| Character Introduction → external description | 30% | 52% |
| Subplot Integration → no subplots | 57% | 79% |
| Resolution Mode → internal understanding | 27% | 47% |
| Opening Spatial Grounding *(ord)* | 2.12 | 2.33 |
| Pre-Threat Character Investment *(1–5)* | 2.76 | 2.99 |

AI builds tight causal chains and single-track narratives with few loose ends. A human mystery might open at the funeral and spiral backward through decades; AI tells the same story from first clue to grand reveal.

**The moves.**

- Give someone other than the protagonist a hand in the resolution — an accident, a bystander, a decision made years earlier by someone offstage.
- Resolve at least partly in the world rather than inside the character's head. Internal acceptance as the ending is the most overused AI resolution.
- Add a second thread that touches the main one twice and is not subordinate to it.
- Break at least one causal link. Let something happen for a reason the story never connects up.
- Introduce the central character some way other than describing them. In dialogue is the strongest single human marker in the whole study.
- Leave a loose end. Something never explained, someone who does not come back.

### 2.4 Human-elevated: intertextual richness

| Feature | Human | AI |
|---|---:|---:|
| Intertextual Strategy → explicit named reference | 47% | 24% |
| Reference Explicitness → balanced mix | 37% | 16% |

AI avoids naming real brands, places and works, and reaches for the unnamed allusion instead: an old poem, some philosopher, a song she half-remembered.

**The moves.**

- Name the thing. The actual book, the actual band, the actual road.
- Mix explicit and implicit reference rather than committing to one mode. The balanced mix is more human than either pure strategy.
- **Never invent a fact about a real work to satisfy this.** If the source or brief supplies no real reference, ask, or leave it and say why. See the fabrication rule in `SKILL.md`.

### 2.5 Human-elevated: reader engagement

| Feature | Human | AI |
|---|---:|---:|
| Fourth-Wall Permeability *(ord, 1–4)* | 0.67 | 0.39 |
| Direct Reader Address *(ord)* | 0.28 | 0.07 |

Human writing acknowledges its audience as a co-participant. AI writes as though no one is watching. (The paper's prose reports these as 67% vs 39% and 28% vs 7%; Table 16 gives them as means over integer codes. Same finding, two presentations — quote the means if precision matters.)

**The moves.**

- Where the register permits it, let the narrator acknowledge the reader once. In an essay this is ordinary; in fiction it is a deliberate choice, and one AI almost never makes.
- An aside is enough. The scale runs from no breaking to radical violation, and the human mean sits near the bottom of it. This is a small, deliberate touch, not a postmodern turn.

### 2.6 Human-elevated: temporal complexity

| Feature | Human | AI |
|---|---:|---:|
| Depth of Recontextualization After Surprise *(1–5)* | 3.28 | 2.95 |
| Chronological Discontinuity *(1–5)* | 2.40 | 2.12 |
| Nonlinear Framing for Delayed Disclosure *(1–5)* | 1.96 | 1.68 |
| Anachrony Intensity *(1–5)* | 2.58 | 2.31 |

Humans use time jumps, flashbacks and flash-forwards, and nonlinear structure to delay key revelations.

**The moves.**

- Break chronology at least once, and make the break structural rather than decorative. A flashback that could be deleted without loss is decoration.
- Withhold one fact past the point where the reader expects it, and place its reveal out of causal order.
- Make the revelation do retrospective work. The largest gap in this cluster is *depth of recontextualization* — not whether there is a twist, but whether it forces the reader to reread earlier scenes differently.

Note the absolute levels. Human means here run 1.96 to 3.28 on a 1–5 scale; most human stories are not fragmented. The gap is a nudge, not a mandate.

### 2.7 Human-elevated: narrative diversity

| Feature | Human | AI |
|---|---:|---:|
| Location Variety Scope *(ord)* | 1.34 | 1.08 |
| Dialogue-to-Narration Proportion *(1–5)* | 2.95 | 2.70 |
| Subplot Integration → thematically parallel | 42% | 21% |
| Moral Polarity → ambivalent/mixed | 59% | 38% |
| Emotional Expression → explicit labels | 29% | 8% |

Human stories span more locations, carry more dialogue relative to narration, integrate more subplots into overarching themes, and present morally ambivalent protagonists more often, resisting the pull to a narrow set of defaults.

**The moves.**

- Move the story somewhere else at least once.
- Let the protagonist be wrong in a way the narrative does not resolve into being right. Moral ambivalence is a 21-point gap and the least mechanical item in this file.
- Add dialogue. The proportion gap is modest but real, and dialogue also carries the character-introduction fix from 2.3.
- Where you add a subplot, let it run thematically parallel rather than either absent or fully independent.

---

## 3. The rarity rule

The paper measures originality as statistical rarity in narrative feature space — the mean Euclidean distance from a story to its 25 nearest neighbours, expressed as a percentile. It is offered as a proxy for the legal notion of originality, which requires a minimal degree of human creative control.

It splits cleanly. Human stories sit at a mean rarity percentile of 0.71 against 0.49 for AI (Cohen's *d* = 0.83, AUC = 0.73). Humans are overrepresented in the rare tail: 24.7% of human stories fall in the corpus-wide rarest 10% against 7.1% of AI stories, and 3.0% vs 0.6% in the rarest 1%. Given the same prompt, the human version is the rarest of all six versions 57.8% of the time, where chance is 16.7%.

The spatial picture agrees. Mean human-AI centroid distance is 1.6× the mean AI-AI distance (6.6 vs 4.3), and even the closest human-AI pair is farther apart than the two most distant AI models (6.2 vs 6.0). Human stories are also more dispersed: mean distance to their own centroid is 22% greater than the average AI radius (33.2 vs 27.4).

The operational form is a rule for every structural decision:

**Take the third option.** When a choice presents itself — who resolves this, where does it end, whose point of view, what order — the first answer is the modal one and the second is its obvious inverse. The third is where human writing lives. This is not a licence to be strange; the rarest choice still has to be right for the piece. It is a bias correction against a model whose defaults are, by construction, the average of everything.

Applied to a draft: list the five biggest structural decisions in it. If four or more are the choice most writers would make, the draft sits in the dense centre of the distribution, and that is measurable regardless of how the sentences read.

**The honest caveat.** The distributions overlap heavily. 7.1% of AI stories still land in the rarest 10%, and the rarest 1% of the test set holds 42 human stories against 41 AI ones. Rarity is a population-level signal for steering a rewrite, not a test any individual story passes or fails.

---

## 4. Which dimensions to work first

The paper retrains its classifier on one NarraBench dimension at a time. Binary macro-F1 from that dimension alone, and the cost of removing it from the full model:

| Dimension | Alone | Cost of removing |
|---|---:|---:|
| Agents (character construction) | 80.2 | −1.2 |
| Situatedness (theme, reference, reader address) | 77.3 | −0.8 |
| Plot | 74.5 | −0.4 |
| Perspective | 71.3 | −0.6 |
| Setting | 70.6 | −0.4 |
| Social networks | 67.9 | −0.2 |
| Events | 67.8 | −0.4 |
| Revelation | 67.2 | +0.3 |
| Temporal structure | 62.0 | −0.2 |
| All narrative | 93.2 | — |

Read it two ways. Agents and situatedness carry the most signal alone, so character construction and thematic handling are where a rewrite buys the most. But no dimension is necessary — removing any one costs at most 1.2 points, and dropping revelation slightly *helps*. The signal is redundant across correlated dimensions, because AI fiction has a coherent profile: more linear plots, tighter causal structure, more explicit thematic framing, and less diverse character and social structure tend to co-occur.

The practical read: fixing one dimension will not move the piece. The profile is the thing.

---

## 5. Non-fiction transfer

The corpus is fiction, and most of section 2 assumes a narrator, characters and a plot. Do not force flashbacks into an API reference. This is the subset that survives the move to essays, blog posts, landing pages and reports, and it is the subset the script checks in non-fiction mode.

| Fiction finding | Non-fiction form | Fix |
|---|---|---|
| Narratorial thematic commentary (77% vs 52%) | The closing paragraph restating what the piece just argued: "the takeaway is", "what this ultimately shows" | Cut it. End on the last concrete thing. |
| Dialogue as philosophical debate (59% vs 34%) | Ceremony before an ordinary point: "the real question is", "at its core" | Make the point without the throat-clearing. Overlaps the register-layer authority tropes. |
| Implicit echoes over named reference (72% vs 50%) | "Studies show", "industry reports suggest", "experts argue" | Name the source or cut the claim. Same rule as `vague_attribution`: never invent one. |
| Resolution as internal understanding (47% vs 27%) | Every section resolving into a lesson; no unanswered questions anywhere | Leave one question open and say it is open. |
| No subplots (79% vs 57%) | A single argumentative line with no tension, no counter-case, no digression | Include the objection you cannot fully answer. |
| Protagonist-driven resolution (69% vs 46%) | The product or method as sole cause of every outcome | Name what else has to be true for it to work. |
| Moral polarity ambivalent (59% human vs 38% AI) | Every trade-off resolving in favour of the recommendation | Name the case where the recommendation is wrong. |
| Direct reader address (0.28 vs 0.07) | Second person, an acknowledged reader | Already standard in marketing copy; the gap is real in essays and reports. |
| Explicit named reference (47% vs 24%) | Named tools, companies, dates, standards, documents | Name them, within whatever accuracy rules govern the piece. |
| Rarity (0.71 vs 0.49) | Structure, framing and examples that are not the modal ones for the topic | Take the third option on the outline, not just the sentences. |

Two conflicts worth stating plainly. Business and reference writing is often *supposed* to resolve cleanly, and SEO copy is often supposed to answer the question in the first two sentences. Where a genre convention and a human-writing signal disagree, the convention wins and the signal is spent elsewhere. Deliberate structure is not an AI tell.

---

## 6. Running the scan

```bash
python scripts/humanize.py --narrative draft.md          # discourse report
python scripts/humanize.py --narrative draft.md --json   # machine-readable
python scripts/humanize.py --check draft.md --narrative  # both layers
```

The scan auto-detects fiction from dialogue, speech tags and past-tense density, and falls back to the non-fiction subset above otherwise. Override with `--fiction` or `--nonfiction`. It reports a separate 0–100 discourse score and leaves the register score untouched. Weights are documented in `scoring.md`.

The scan is heuristic and weaker than the register scorer. Regex can see a stated theme, a named reference, a body-state cliché and a time jump. It cannot see causal chain continuity, depth of recontextualization, moral ambivalence, event escalation or voice uniformity — and several of those carry the largest gaps in the study. **A clean discourse scan is not a pass.** Work the battery in `narrative-features.md` by hand.

There is no `--fix` for this layer, deliberately. Every fix here is a rewrite of what happens in the piece, and a script that automated it would be inventing content.

---

## 7. Over-correction and false positives

Over-correcting this layer produces writing worse than what it replaced, and the failure mode is specific: a story that jumps in time for no reason, refuses to mean anything, and names three bands in the first paragraph is not more human. It is differently machine-written.

**Not evidence on its own.** Every number in section 2 is a rate, not a rule, and the human rate is rarely low:

- Half of human stories state their theme too (52%), and human thematic unity is 4.41 out of 5.
- 38% of human stories convey emotion through the body, and 57% use smell imagery.
- 57% of human stories have no subplots either, and human causal chain continuity is 3.92 out of 5.
- 46% of human resolutions are protagonist-driven.
- Human anachrony intensity is 2.58 and nonlinear framing 1.96 — most human stories are broadly linear.
- Any of this in text written before 30 November 2022.

**Length is not one of the signals.** A classifier trained on story word count alone reaches 55.9% macro-F1, barely above chance, and the narrative model scores 93.2% both before and after length-matching. Cutting or padding a draft to hit a human-looking word count changes nothing that matters.

**Topic is not one either.** Across six topics with enough test data, binary macro-F1 ranges from 90.0% (mystery/detective) to 96.2% (historical), with no statistically significant difference (H = 4.69, p = 0.46). Switching genre does not help.

**Rules from `SKILL.md` that are not suspended here.**

- Rewrite, don't delete. Removing a section to clear a discourse flag is a failure, not a fix.
- Never invent specifics. The named-reference gap is the most tempting flag in this file to fabricate against, and fabricating against it is the worst outcome available.
- Clusters, not isolated tells. Four co-occurring discourse flags is a finding; one is a coincidence.
- Genre and register outrank every number above. A case study that ends without resolution has failed at being a case study.

**And the honest limit.** These are population-level differences in a corpus of long-form fiction, annotated by an LLM rather than by human raters — a reliable one (mean human–model Cohen's κ = 0.84, higher than the 0.74 the two human annotators managed with each other), but an annotator nonetheless. The findings describe distributions, not rules, and no individual sentence in a draft is proof of anything. Use them to steer a rewrite. Never use them to accuse a writer. `evidence.md` has the full basis and the caveats.
