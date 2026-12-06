# Model fingerprints

Every model has house habits that are distinct from the general AI profile in `narrative.md`. If a draft came from one of these, those habits are the first structural things to strip — and if the draft came from Claude, the first section is about this skill's own defaults.

Source: StoryScope (COLM 2026), Table 17 and §5. Fingerprint features are identified from the six-way authorship task: a feature qualifies when its SHAP importance concentrates in a single source class and that source's observed values visibly differ from the others.

**Contents**
1. [How many habits each model has](#1-how-many-habits-each-model-has)
2. [Claude](#2-claude)
3. [GPT](#3-gpt)
4. [Gemini](#4-gemini)
5. [DeepSeek](#5-deepseek)
6. [Kimi](#6-kimi)
7. [Human](#7-human)
8. [How separable the sources actually are](#8-how-separable-the-sources-actually-are)
9. [Length adherence](#9-length-adherence)
10. [What this does not license](#10-what-this-does-not-license)

---

## 1. How many habits each model has

| Source | Fingerprint features |
|---|---:|
| Human | 32 |
| Claude | 26 |
| GPT | 11 |
| Gemini | 11 |
| DeepSeek | 7 |
| Kimi | 3 |

More fingerprints means more idiosyncrasy, not more humanity. Kimi has three, sits at the generic centre of the AI distribution, and has the *lowest* per-class F1 of any source in six-way attribution. Being hard to tell apart from other models is not the same as being hard to tell apart from a person: the human class remains separately and reliably identifiable throughout.

In each table below, SHAP is mean class importance and Uniq. is the uniqueness ratio against the next-best class. The five listed are each source's top five by uniqueness; the count in section 1 is the total.

---

## 2. Claude

Relevant to this skill in a way the others are not: it is the house style of whatever is reading this file.

| # | Feature | Dim | SHAP | Uniq. |
|---|---|---|---:|---:|
| 1 | Strength of event escalation | EVT | 0.402 | 22.4 |
| 2 | Event-type diversity | EVT | 0.491 | 10.7 |
| 3 | Ending temporal scope → epilogue/flashforward | TMP | 0.096 | 8.9 |
| 4 | Dreams/visions as temporal distortion → no | TMP | 0.116 | 7.7 |
| 5 | Setting mood → uncanny/haunted | SET | 0.059 | 4.6 |

Plus 21 more, including event density, conflict modality, relationship trajectory, heteroglossia and closure.

In prose, from §5: Claude has the most distinctive narrative profile of the five models, defined by restraint. Event intensity escalates less than in any other source and narrative voice is the most uniform. Claude takes a reverent, continuist approach to literary tradition, honouring and extending storytelling conventions rather than subverting or challenging them — 62% of Claude stories against 39–56% across other sources. It favours epilogues, avoids dream sequences, and produces careful, consistent stories that prefer quiet endings over "avalanche" endings.

**Strip list, in order of how strongly it marks the text.**

1. **Flat escalation.** The highest-importance fingerprint feature in the entire study, for any source. Check whether the middle of the piece raises the stakes over the opening, and whether the end raises them over the middle. If the intensity curve is flat, that is the signature. Fix by making something worse at the two-thirds mark, not by adding volume.
2. **Low event-type diversity.** Second-highest SHAP of any fingerprint feature. Count the *kinds* of thing that happen, not the number. If every beat is a conversation or every beat is a discovery, the repertoire is too narrow.
3. **The epilogue.** Ending temporal scope that jumps forward to tell you how it all settled. Cut it and end on the last scene, or make the forward jump do work the scene cannot.
4. **Uniform voice.** Every character and every passage in the same register. This one is hard to self-detect; read the dialogue aloud with the tags removed and see whether anyone is distinguishable.
5. **Reverence.** Extending the convention rather than breaking it. Where the piece is honouring a form, break one rule of that form on purpose.
6. **Uncanny/haunted setting mood** as a reflex. And note the inverse habit: no dreams or visions. Both are defaults, not decisions.

Claude is also the *second* most identifiable source overall, behind only human writing: per-class F1 of 0.89 with style features and 0.77 on narrative features alone. Being the most stylistically distinct model in the set means these habits are unusually load-bearing.

---

## 3. GPT

| # | Feature | Dim | SHAP | Uniq. |
|---|---|---|---:|---:|
| 1 | Role of gossip and rumor → salient | SOC | 0.200 | 22.1 |
| 2 | Narrator temporal distance → distant retrospective | TMP | 0.119 | 6.8 |
| 3 | Reader expectation strategy → subverts | REV | 0.098 | 3.9 |
| 4 | Iterative/habitual narration → no | TMP | 0.144 | 3.2 |
| 5 | Reconciliation/forgiveness → partial/ambiguous | SOC | 0.066 | 2.6 |

Plus 6 more, including community salience, social emphasis, reader competence, individualization and psychological depth.

In prose: GPT centres socially-oriented storytelling. Gossip and rumour as a plot mechanism appears in 64% of GPT stories against 44–55% for other sources. It tends to frame stories as reflections on events from years or decades ago, and its ensemble-heavy social networks match human levels. GPT subverts expectations more than other AI (41% vs 27–36%) and leaves reconciliations ambiguous.

**Strip list.** The rumour engine, the retrospective frame ("looking back now"), the ambiguous reconciliation that avoids committing, and the habitual-narration gap — GPT rarely writes what characters *used to* do, only what they did once.

---

## 4. Gemini

| # | Feature | Dim | SHAP | Uniq. |
|---|---|---|---:|---:|
| 1 | Protagonist social trajectory → expands | SOC | 0.058 | 5.0 |
| 2 | Balance of speech → primarily direct | PER | 0.119 | 3.6 |
| 3 | Global narrative schema → siege/ordeal | EVT | 0.037 | 3.5 |
| 4 | Naming practice → named personal name | AGENT | 0.033 | 3.2 |
| 5 | Global chronological structure → frequent flashbacks | TMP | 0.060 | 3.1 |

Plus 6 more: secondary character density, batch introduction, authority stance, setting mood, community, closure.

In prose: Gemini produces the tidiest endings, extended denouements, and the bleakest settings — 88% tagged bleak and oppressive. The abstract adds that Gemini defaults to external character description.

**Strip list.** The extended denouement after the climax has landed, the uniformly bleak setting, the siege/ordeal shape, and the protagonist whose social world only ever widens.

Note the tension worth carrying: Gemini's fingerprints include *frequent flashbacks*, which is a human-elevated trait in the core set. Fingerprint features answer a different question from core features — they mark one model against the other five, not AI against humans. A model can be unusual among models on exactly the axis where AI as a class is under-represented.

---

## 5. DeepSeek

| # | Feature | Dim | SHAP | Uniq. |
|---|---|---|---:|---:|
| 1 | Narrator presence/visibility | PER | 0.153 | 4.1 |
| 2 | Emotional expression → behavioral cues | AGENT | 0.069 | 3.6 |
| 3 | Plot vs. atmosphere orientation | SIT | 0.117 | 2.9 |
| 4 | Backstory placement → evenly interleaved | TMP | 0.096 | 2.7 |
| 5 | Embedded storytelling scenes | SIT | 0.078 | 2.2 |

Plus 2 more, including seasons and cyclical time.

In prose: DeepSeek front-loads crucial context that other sources leave until later.

Two things to hold together here rather than pick between: the prose describes front-loading, and the fingerprint table lists backstory placement as *evenly interleaved*. Both are in the paper and they measure different things — when the crucial context lands, versus how backstory is distributed overall.

---

## 6. Kimi

| # | Feature | Dim | SHAP | Uniq. |
|---|---|---|---:|---:|
| 1 | Character introduction → in-action event | AGENT | 0.163 | 3.7 |
| 2 | Narrative entry frame → in medias res | PLT | 0.035 | 3.0 |
| 3 | Explicit trait labeling → no | AGENT | 0.136 | 2.0 |

That is the complete list — three features, the fewest of any source.

In prose: Kimi has the fewest fingerprints and the lowest F1, sitting at the generic centre of the AI distribution with no distinctive narrative choices.

The lesson is the one from section 1. Kimi has the most centrally-AI profile and the fewest tells, and its per-class F1 is 0.55 on narrative features — worse than every other source. Erasing idiosyncrasy moves a text toward the middle of the AI cluster, not toward the human region.

---

## 7. Human

Included because these are targets, not habits to strip.

| # | Feature | Dim | SHAP | Uniq. |
|---|---|---|---:|---:|
| 1 | Character introduction → in-dialogue | AGENT | 0.110 | 21.4 |
| 2 | Breadth of focalization → single focal | PER | 0.083 | 15.7 |
| 3 | Narrator address mode → no direct address | SIT | 0.069 | 12.6 |
| 4 | Overall revelation pacing → back-loaded | REV | 0.094 | 7.7 |
| 5 | Literary ambition → crossover genre | SIT | 0.116 | 6.8 |

Plus 27 more, including visibility of withholding, atmospheric techniques, subplot density, naming and twist placement.

The most useful of these is the first, and it is actionable immediately: **introduce the central character in dialogue.** A uniqueness ratio of 21.4 makes it one of the sharpest single markers in the study, and it directly opposes the AI-elevated *character introduction → external description* (52% AI vs 30% human) in the core set. Two features, one rewrite.

The others: stay with one focal character rather than distributing perspective; hold the revelation until late; and let the piece sit across genre lines rather than executing one cleanly.

**Read #3 carefully.** *Narrator address mode → no direct address* is a human fingerprint, while *Frequency of Direct Reader Address* and *Fourth-Wall Permeability* are human-elevated core features. That looks contradictory and the paper does not reconcile it. The consistent reading is that these answer different questions — the core features measure how much reader address appears on average, the fingerprint marks what distinguishes human writing from the five models specifically — and one plausible account is that human writing is bimodal here where AI is not. That account is inference, not a finding. Take from it only this: address the reader *deliberately* if the piece wants it, and do not sprinkle asides to hit a number.

---

## 8. How separable the sources actually are

Six-way attribution is far harder than binary detection. Per-class F1:

| Source | Narrative + style | Narrative only |
|---|---:|---:|
| Human | 0.93 | 0.89 |
| Claude | 0.89 | 0.77 |
| GPT | 0.82 | 0.73 |
| Gemini | 0.67 | 0.60 |
| DeepSeek | 0.66 | 0.57 |
| Kimi | 0.67 | 0.55 |

And the narrative-model confusion matrix, as row percentages — each row is the true source, each column the prediction:

| Actual ↓ | Human | Claude | GPT | Gemini | DeepSeek | Kimi |
|---|---:|---:|---:|---:|---:|---:|
| Human | **88.5** | 2.8 | 2.5 | 1.2 | 1.7 | 3.3 |
| Claude | 2.7 | **78.1** | 6.3 | 2.6 | 6.0 | 4.3 |
| GPT | 2.3 | 6.8 | **72.2** | 4.3 | 6.9 | 7.5 |
| Gemini | 1.9 | 3.3 | 3.9 | **59.5** | 16.1 | 15.3 |
| DeepSeek | 2.1 | 7.0 | 4.6 | 15.0 | **57.4** | 13.8 |
| Kimi | 2.5 | 4.5 | 8.3 | 17.0 | 12.8 | **55.0** |

The six most-confused source pairs are exclusively AI↔AI. The largest is Gemini↔DeepSeek at 222 and 207 stories, which dwarfs the most common human misclassification (human predicted as Kimi, 46). Overall six-way macro-F1 is 68.4% on narrative features against a 16.7% chance baseline, and 77.3% with style added.

The takeaway for a rewrite: stripping a habit shared with another model still leaves an AI habit. The models overlap with each other much more than any of them overlaps with human writing.

---

## 9. Length adherence

Every prompt embedded an explicit "approximately N words" instruction. How well each source hit it:

| Source | Mean words | Median | Mean Δ vs target | Mean abs. % error | Within 10% |
|---|---:|---:|---:|---:|---:|
| Human corpus | 6,403 | 5,035 | — | — | — |
| Claude Sonnet 4.6 | 6,817 | 6,187 | +575 | 16.6% | 38.4% |
| GPT-5.4 | 6,651 | 6,515 | +409 | 40.2% | 9.6% |
| Kimi K2.5 | 3,274 | 3,005 | −2,968 | 35.2% | 15.6% |
| Gemini 3 Flash | 3,155 | 2,967 | −3,089 | 36.9% | 19.4% |
| DeepSeek V3.2 | 2,946 | 2,693 | −3,296 | 39.9% | 12.8% |

Claude is by a wide margin the most obedient to a word target: 16.6% mean absolute error against 35–40% for everything else, and four times GPT's rate of landing within 10%. Three of the five models undershoot by roughly 3,000 words on average.

**This is a capability note, not a tell.** A classifier trained on word count alone reaches 55.9% macro-F1 — barely above chance — and the narrative model scores 93.2% both before and after length-matching. Length tells you which model probably wrote something; it does not tell you whether a model did.

---

## 10. What this does not license

**No attribution claims.** Even the best per-class F1 among models is 0.89, and the bottom three sit at 0.55–0.60. Nothing in this file identifies which model wrote a given piece with defensible confidence, and the fingerprints are population tendencies with wide overlap. Use them to strip habits from your own draft. Do not use them to tell someone what wrote theirs.

**No memorization inferences either.** The paper's contamination audit flagged 0.70% of generated-story comparisons as high risk, concentrated in canonical or heavily reprinted texts — *The Yellow Wallpaper*, *The Legend of Sleepy Hollow*, *Heart of Darkness*, *The Call of Cthulhu*, and Poe, Doyle, Wilde and Dickens stories. Rates by model, as exact 13-gram overlaps and near-verbatim matches: Gemini 1.17% / 0.32%, Claude 0.66% / 0.14%, GPT 0.63% / 0.07%, DeepSeek 0.57% / 0.13%, Kimi 0.43% / 0.07%. The authors call this a sensitivity analysis measuring output overlap, explicitly not proof that a model saw a specific story in training. Dropping every high-risk prompt changed the headline results by less than 0.3 points in either direction.

**And the habits move.** These are five specific model versions measured at one point in time. GPT-5.4 already cut its own em-dash usage between versions. A fingerprint table has a shelf life; the core features in `narrative-features.md` are the durable part.
