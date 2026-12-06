# The evidence

What the study actually did, every result the discourse layer rests on, and what none of it supports. Read this when someone asks "says who?", when a claim in `narrative.md` needs sourcing, or before repeating any number from this skill somewhere it matters.

**Source.** Jenna Russell, Rishanth Rajendhran, Chau Minh Pham, Mohit Iyyer (University of Maryland, College Park) and John Wieting (Google DeepMind). *StoryScope: Investigating idiosyncrasies in AI fiction.* Published as a conference paper at COLM 2026; arXiv:2604.03136v6, 10 August 2026.

**Contents**
1. [What was built](#1-what-was-built)
2. [How the features were made](#2-how-the-features-were-made)
3. [Binary detection results](#3-binary-detection-results)
4. [Robustness to style editing](#4-robustness-to-style-editing)
5. [Six-way attribution results](#5-six-way-attribution-results)
6. [Length and topic confounds](#6-length-and-topic-confounds)
7. [Annotation reliability](#7-annotation-reliability)
8. [Rarity and originality](#8-rarity-and-originality)
9. [Limits](#9-limits)

---

## 1. What was built

A parallel corpus. 10,272 human-written short stories were extracted from Books3, and a writing prompt was reverse-engineered from each one by prompting Gemini 2.5 Flash to infer the underlying premise. Each prompt was then given, unchanged, to five models: Claude Sonnet 4.6, GPT-5.4, Gemini 3 Flash, DeepSeek V3.2 and Kimi K2.5. With the human original, that yields six *sources* per prompt and 61,608 stories, at a mean length of 4,753 words. Models refused to generate 24 stories.

Every prompt embedded an explicit word target. Human targets had a mean of 6,242 and a median of 5,000 words; the human stories themselves came in at a mean of 6,403 and a median of 5,035.

Costs, for scale: roughly $2,800 to generate the stories and $1,600 to extract features, about $4.4k total. Stories were generated with a 128,000-token maximum, except Gemini 3 Flash at 65,536.

Source identities are anonymised in every LLM-facing prompt, and presentation order is randomised within pairwise comparisons.

**Released:** the pipeline code, the 10,272 prompts, 51,336 AI-generated narratives, and per-story narrative features. The human stories are not released, for copyright reasons. The authors state they do not endorse Books3 for model training or commercial generation and restrict their use to academic analysis.

---

## 2. How the features were made

Three stages.

**Structured representation.** Each story was converted by GPT-5.1 into a JSON template organised along ten narrative dimensions, using a zero-shot prompt with a detailed schema. The dimensions come from the NarraBench taxonomy: agent, social network, event, plot, structure, setting, time, revelation, perspective and style — ten of NarraBench's twelve aspects, excluding paratext and motivation. The point of the template is to force the downstream stages to reason over narrative content rather than prose surface.

That this matters was tested directly. Running the pipeline with and without template extraction produces qualitatively different features: of the top-20 discriminative features from each, only 6 overlap. The direct-from-prose variant produces style-heavy features (humour usage, vocabulary register, allusion types, dominant imagery); the template variant produces structure-heavy ones (emotional arcs, relationship trajectories, event density, flashback usage).

**Comparative analysis.** A discovery pool of 600 stories over 100 prompts, held out from the main corpus. All six templates for a prompt were presented together to GPT-5.1, which produced per-source dimension notes, cross-source comparisons and a summary of recurring patterns. This compressed roughly 2.7M tokens of raw text into about 686K.

**Feature discovery and application.** Ten specialised expert prompts, one per NarraBench dimension, proposed discriminative features as closed-form questions with discrete answers. Three discovery runs gave 408 candidates; embedding-based clustering at cosine similarity 0.85 merged 65 clusters down to 304 features. The threshold was chosen deliberately — 0.90 left many clear duplicates unmerged (372 features), and above 0.85 merging of near-identical wordings stopped.

Application used Gemini 3 Flash with minimal thinking, one call per narrative dimension rather than one call per story. That choice was tested too: aspect-based application raised average feature coverage from 68.4% to 95.4%, because single-call application dropped later dimensions systematically, especially revelation and temporal structure.

**Variants.** Narrative (257 features) excludes all 39 style-dimension features plus 8 flagged as style-related elsewhere, 47 in total. Style Only uses those 39. Narrative + Style uses all 304. Core Only uses the 30 stable human-vs-AI markers; Core + Fingerprint adds 71 source-specific ones for 101.

Classifiers are XGBoost, chosen over linear models and random forests on the validation split and because gradient-boosted trees pair cleanly with SHAP attribution. Feature roles were assigned by bootstrap SHAP analysis with 50 iterations and prompt-level resampling.

**One inconsistency to know about.** The paper reports its split twice with slightly different numbers: §3 gives 52,434 training stories over 8,739 prompts and a held-out set of 1,377 prompts / 8,262 stories, while Appendix D gives 7,383 train / 1,405 val / 1,384 test prompts, 52,707 train+val stories and 8,301 test stories. The discrepancy is small and does not affect any headline result, but quote §3's figures if quoting either, and don't present them as exact.

---

## 3. Binary detection results

Human vs AI. F1 is macro-F1 as a percentage; AP is AUPRC. Class ratio is 5:1 AI-to-human, so a trivial all-AI classifier gets 83.3% accuracy — which is why accuracy is omitted here.

| Method | Features | F1 | AP |
|---|---:|---:|---:|
| **Narrative** | 257 | **93.2** | .959 |
| Core Only | 30 | 84.8 | .828 |
| Core + Fingerprint | 101 | 91.1 | .934 |
| Narrative + Style | 304 | 96.0 | .982 |
| Style Only | 39 | 85.8 | .867 |
| ModernBERT (fine-tuned on raw text) | — | 99.9 | 1.00 |
| Stylometric + XGBoost | 144 | 99.8 | .999 |
| TF-IDF + XGBoost | 5,000 | 99.7 | .999 |
| Binoculars (zero-shot) | — | 55.9 | .404 |

Narrative alone is 2.8 points below narrative+style (95% prompt-bootstrap CI 2.09–3.54), recovering 97% of the combined model's macro-F1.

Three things this table says that are easy to get backwards.

**Style is not weak.** 39 style features reach 85.8, essentially matching the 30-feature core model at 84.8. Anyone claiming style signals don't work is misreading this.

**Raw-text supervised baselines beat everything here.** ModernBERT at 99.9 is a ceiling the feature-based models do not approach. The narrative model's value is interpretability and durability, not raw accuracy.

**Zero-shot detection is poor on this data.** Binoculars at 55.9 macro-F1 and 0.404 AUPRC, on long-form fiction, is close to useless. This is the number to reach for when someone treats a zero-shot detector score as evidence.

---

## 4. Robustness to style editing

The experiment the whole discourse layer rests on.

278 Gemini-generated stories were rewritten using LAMP, a span-level rewriting framework that identifies and rewrites seven categories of AI writing artifact — cliché, redundant exposition, purple prose among them — using 25 few-shot examples drawn from professional writers. Gemini itself did the rewriting. The narrative classifier, unchanged, was then run on the edited stories.

| | Macro-F1 | AUPRC |
|---|---:|---:|
| Original unedited stories | 95.5 | 0.996 |
| After span-level artifact removal | 93.9 | 0.988 |

A 1.6-point drop. The authors read this near-zero effect as evidence that narrative features are largely orthogonal to the surface artifacts LAMP targets: editing out clichéd phrasing or purple prose does not alter causal linearity, thematic explicitness or sensory over-description.

Set against the surrounding context — style-based detectors are known to be brittle to paraphrasing and light editing, GPT-5.4 reduced its own em-dash usage, and fine-tuning to mimic human style dropped detection from 97% to 3% — this is the durability argument in full.

---

## 5. Six-way attribution results

Identifying which of the six sources wrote a story. Chance is 16.7%.

| Method | Features | F1 | Accuracy |
|---|---:|---:|---:|
| **Narrative** | 257 | **68.4** | 68.4% |
| Core Only | 30 | 46.5 | 46.8% |
| Core + Fingerprint | 101 | 63.4 | 63.6% |
| Narrative + Style | 304 | 77.3 | 77.3% |
| Style Only | 39 | 60.4 | 60.5% |
| ModernBERT | — | 99.8 | 99.8% |
| Stylometric + XGBoost | 144 | 99.6 | 99.6% |
| TF-IDF + XGBoost | 5,000 | 99.5 | 99.5% |

Narrative exceeds Style Only by 8.0 macro-F1 points (95% prompt-bootstrap CI 6.7–9.2). Core + Fingerprint exceeds Core Only by 16.8 points (15.7–17.9), which is the evidence that fingerprint features add attribution signal the core set does not carry.

Per-class results and the confusion matrix are in `model-fingerprints.md` §8.

**Dimension ablations.** Retraining on one NarraBench dimension at a time, and removing one at a time, in binary macro-F1: agents 80.2 alone / −1.2 to remove; situatedness 77.3 / −0.8; plot 74.5 / −0.4; perspective 71.3 / −0.6; setting 70.6 / −0.4; social networks 67.9 / −0.2; events 67.8 / −0.4; revelation 67.2 / **+0.3**; temporal structure 62.0 / −0.2. No dimension is individually sufficient and none is individually necessary, so the signal is redundant across correlated dimensions.

---

## 6. Length and topic confounds

**Length.** Human stories are longer than AI stories on the test split (human mean/median 6,418/4,973 words; AI 4,523/3,355), so length could in principle be doing the work. Three checks say it is not.

| Variant | Setting | Macro-F1 | Human-F1 | Bal. acc. | AUPRC |
|---|---|---:|---:|---:|---:|
| Length only | Full test | 55.9 | 0.330 | 0.597 | 0.261 |
| Style Only | Full test | 85.8 | 0.766 | 0.871 | 0.867 |
| Style Only | Length-matched | 86.8 | 0.859 | 0.869 | 0.956 |
| Narrative | Full test | 93.2 | 0.886 | 0.932 | 0.959 |
| Narrative | Length-matched | 93.2 | 0.929 | 0.932 | 0.990 |
| Narrative + Style | Full test | 96.0 | 0.933 | 0.956 | 0.982 |
| Narrative + Style | Length-matched | 95.7 | 0.956 | 0.957 | 0.996 |

A logistic regression on word counts alone reaches 55.9. The length-matched subset has 2,754 stories (1,377 human, 1,377 AI) with near-identical medians (4,973 vs 4,951), and the narrative model is unchanged at 93.2 across it. Split further into short, medium and long tertiles, narrative holds 91.6 / 94.3 / 93.7.

**Topic.** Stories were assigned BISAC subject codes by Qwen3.5-9B, giving 12 topics of which 6 have at least 20 test prompts. Binary macro-F1 ranges 90.0% (mystery/detective) to 96.2% (historical); six-way ranges 65.8% (mystery/detective) to 70.8% (science fiction). A Kruskal–Wallis test across the six topics finds no significant difference (H = 4.69, p = 0.46).

**Memorization.** A contamination audit flagged 352 of 50,672 generated-story comparisons (0.70%) as high risk, removing 169 of 10,139 audited prompts (1.67%) under a conservative prompt-level rule. Dropping them changes nothing material: narrative+style moves from 96.00 to 96.06 binary and 77.29 to 77.56 six-way; narrative-only from 93.18 to 93.23 and 68.42 to 68.68. Per-model rates are in `model-fingerprints.md` §10.

---

## 7. Annotation reliability

All 304 features were assigned by Gemini 3 Flash with minimal thinking. Two questions follow: is it consistent, and is it right?

**Consistent.** Five independent runs over a repeated-measures design (300 extraction outputs, 600 within-item run pairs) give Krippendorff's α = 0.90 and mean pairwise Cohen's κ = 0.89. Minimal thinking was chosen for cost; on a smaller test it cost 0.45% on the binary task and *gained* 11.61% on six-way attribution against full thinking.

**Right, by the standard available.** Two human annotators each labelled the same 240 story-feature items across 12 stories.

| Comparison | Exact agreement | Cohen's κ |
|---|---:|---:|
| Annotator 1 vs model | 91.67% | 0.91 |
| Annotator 2 vs model | 79.86% | 0.77 |
| Mean human vs model | 85.76% | 0.84 |
| Human vs human | 76.85% | 0.74 |

The model agrees with each human more than the humans agree with each other. That is a real result and it is also a small sample — 12 stories, two annotators.

---

## 8. Rarity and originality

The framing: US legal precedent requires protected works to show a minimal degree of originality, and 2023 US Copyright Office guidance ties eligibility to sufficient human creative control. The paper uses statistical rarity in narrative feature space as a measurable proxy.

Per-story rarity is the mean Euclidean distance to a story's 25 nearest neighbours in the pooled train+val narrative space, expressed as a percentile against the train+val distribution. Effect sizes are computed over individual stories, not per-prompt summaries.

- Human mean rarity percentile 0.71 vs 0.49 for AI; AUC 0.73.
- Cohen's *d* = 0.83, using a sample-size-weighted pooled SD over 1,377 human and 6,885 AI test stories (sample SDs 0.227 human, 0.274 AI; pooled 0.267).
- At prompt level, the human story is rarer than all five AI alternatives 57.8% of the time, mean margin 0.96 raw distance units, against 16.7% by chance.

Composition of the rarest tails, out of 8,262 test stories at 1,377 per source:

| Tail | Human | Claude | GPT | DeepSeek | Kimi | Gemini |
|---|---:|---:|---:|---:|---:|---:|
| Top 1% | 42 | 5 | 5 | 11 | 6 | 14 |
| Top 5% | 180 | 33 | 34 | 58 | 64 | 45 |
| Top 10% | 340 | 66 | 71 | 127 | 135 | 88 |

So 24.7% of human stories fall in the rarest 10% against 7.1% of AI stories, and 3.0% vs 0.6% in the rarest 1%. But the tails are mixed throughout — the rarest 1% holds 42 human and 41 AI stories. Human writing is shifted rarer; it does not own the tail.

**Geometry.** In the z-scored encoded feature space: mean human-AI centroid distance 6.6 against mean AI-AI 4.3, a ratio of 1.6×. The closest human-AI centroid pair (6.2) is farther apart than the most distant AI-AI pair (6.0). Human dispersion is higher too — mean distance to the human centroid 33.2 against an average AI radius of 27.4, 22% greater, and median 10-nearest-neighbour radius 33.1 vs 29.2, a ratio of 1.13×.

---

## 9. Limits

Take these seriously before repeating anything from this skill as fact.

**It is fiction.** Long-form short stories averaging 4,753 words. The authors note that story length enables extraction of fine-grained features that shorter texts cannot support. Nothing in the study establishes that any of it transfers to a 900-word blog post, a landing page or an email — the non-fiction mapping in `narrative.md` §5 is this skill's inference, not the paper's finding, and it is labelled as such there.

**The human corpus is published fiction from Books3.** Professionally written and edited work. "Human writing" throughout means that, not a first draft, not a student essay, not a Slack message.

**The prompts are reverse-engineered.** AI stories were written to a premise inferred from the human story by another model. That is the right design for a controlled comparison and it is not how anyone actually writes with AI.

**Population, not individual.** Every number is a rate over tens of thousands of stories. Gaps of 20 points are large in aggregate and invisible in one draft. Half of human stories state their theme; 38% convey emotion through the body; 57% have no subplots. No single feature value in a single piece of writing is evidence of anything about who wrote it.

**Annotation is model-generated.** Reliable by the measures in §7 and still a model reading a story and answering 304 questions about it.

**Five model versions, one moment.** Claude Sonnet 4.6, GPT-5.4, Gemini 3 Flash, DeepSeek V3.2, Kimi K2.5. The fingerprints are the most perishable part; the paper's own framing is that surface signatures are transient and narrative features more durable, but "more durable" is not permanent.

**It is a detection study, not a writing-quality study.** Nothing here says human narrative choices are better. Distinctive is not the same as good, and rare is not the same as effective. A story can be maximally rare in feature space and unreadable.

**And the use limit, which is this skill's rule rather than the paper's.** Never use any of this to accuse a person of using AI, and never use it to help someone misrepresent authorship where authorship is the point — coursework, credentials, anything under an honesty policy. Improving writing is fine. Defeating an integrity check is not.
