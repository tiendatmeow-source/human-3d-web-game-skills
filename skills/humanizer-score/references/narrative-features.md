# The core feature battery

The 30 features that reliably separate human from AI writing, with the exact question asked of each story, the answer options, and the measured split. This is the hand-audit tool: the script cannot answer most of these, and several of the ones it cannot answer carry the largest gaps in the study.

Everything here is from StoryScope (COLM 2026), Tables 14, 15, 16 and 8. `narrative.md` has the rewrite moves; this file has the questions and the numbers.

**Contents**
1. [How to use this](#1-how-to-use-this)
2. [The 20 AI-characterizing features](#2-the-20-ai-characterizing-features)
3. [The 13 human-characterizing features](#3-the-13-human-characterizing-features)
4. [All 30, with values, by theme](#4-all-30-with-values-by-theme)
5. [Where the features come from](#5-where-the-features-come-from)
6. [Reading notes](#6-reading-notes)

---

## 1. How to use this

Answer the questions about the draft, honestly, in one pass. Do not answer them about the draft you intend to write.

Two shortcuts that work when there is no time for all thirty.

**The six-question version.** These are the largest gaps in the set, one from each theme that has a large one:

1. How are the characters' emotions most commonly conveyed — explicit labels, embodied metaphors, behavioural cues, or ambiguously? *(embodied: AI 81%, human 38%. Explicit labels: human 29%, AI 8%.)*
2. Does the narrator explicitly comment on themes beyond the characters' perspectives? *(yes: AI 77%, human 52%)*
3. What kinds of intertextual engagement does the story employ — explicit named references, or diffuse echoes? *(explicit named: human 47%, AI 24%. Implicit echoes: AI 72%, human 50%.)*
4. Is the resolution driven by the protagonist's choices or by external events? *(protagonist choice: AI 69%, human 46%)*
5. How directly do subplots echo the central theme — or are there none? *(no subplots: AI 79%, human 57%. Thematically parallel: human 42%, AI 21%.)*
6. Does the narrative frame the protagonist's choices as morally clear or ambiguous? *(ambivalent/mixed: human 59%, AI 38%)*

**The four the script is blindest to.** Regex can approximate stated themes, named references, body-state clichés and time jumps. It cannot see these at all, and three of them are core:

- Continuity of the main causal chain, inciting incident to ending *(AI 4.20, human 3.92 on 1–5)*
- Depth of recontextualization after a surprise — does the revelation force a reread of earlier scenes? *(human 3.28, AI 2.95)*
- Moral polarity toward the protagonist *(ambivalent: human 59%, AI 38%)*
- Strength of event escalation — the single highest-importance fingerprint feature in the study, and Claude's most distinctive trait

A draft that clears the script and fails these four is a draft that has been proofread, not rewritten.

---

## 2. The 20 AI-characterizing features

Ranked by core score: mean SHAP importance × stability, weighted by one plus the absolute human–AI gap. An arrow (→) marks the specific option elevated for AI; features without one are scales where AI simply runs higher.

Dimension codes: SIT = situatedness, AGENT = agents, PLT = plot, SET = setting, EVT = events, PER = perspective, REV = revelation, TMP = temporal structure, SOC = social networks.

| # | Feature | Question | Dim | Options |
|---|---|---|---|---|
| 1 | Thematic Explicitness and Moralizing | How explicitly does the story articulate its themes or morals? | SIT | 1–5 |
| 2 | Dominant Emotional Expression → embodied | How are characters' emotions most commonly conveyed? | AGENT | explicit labels, embodied metaphors, behavioral cues, ambiguous |
| 3 | Thematic Unity | To what extent do subplots and flourishes serve a central thematic concern? | PLT | 1–5 |
| 4 | Dominant Sensory Modalities → olfactory | Which sensory modalities does the story most frequently engage? | SET | visual, auditory, olfactory, tactile, gustatory, kinesthetic |
| 5 | Character Introduction → external description | What narrative device primarily introduces the central character? | AGENT | external_desc, in-action, in-dialogue, inner_thought, others_reports |
| 6 | Setting as Psychological Mirror | To what degree does physical environment mirror characters' inner states? | SET | 1–5 |
| 7 | Continuity of Main Causal Chain | How continuous is the single causal chain from inciting incident to ending? | EVT | 1–5 |
| 8 | Sensory Density | How dense is sensory description across the narrative? | SET | minimal–lush |
| 9 | Agency in Resolution → protagonist choice | Is resolution driven by protagonist's choices or external events? | PLT | protagonist_choice, mixed, external_fate |
| 10 | Narratorial Thematic Commentary → yes | Does the narrator explicitly comment on themes beyond characters' perspectives? | SIT | no, yes |
| 11 | Opening Spatial Grounding | How clearly does the opening ground the reader in a specific physical setting? | SET | none/vague, minimal, clear local, clear local+global |
| 12 | Dialogue Function → philosophical debate | What main functions does dialogue serve? | PER | advance plot, reveal character, worldbuilding, philosophical, comic |
| 13 | Spatial Granularity Level | How fine-grained is the story's depiction of physical space? | SET | very_low–high |
| 14 | Subplot Integration → no subplots | How directly do subplots echo the central theme? | PLT | no_subplots, thematically_parallel, contrasting, independent |
| 15 | Moral / Philosophical Weighting | How heavily does the story foreground moral or philosophical questions? | SIT | 1–5 |
| 16 | Reference Explicitness → implicit echoes | Are intertextual gestures primarily explicit or diffuse? | SIT | none, explicit named, implicit echoes, balanced mix |
| 17 | Environmental and Ecological Emphasis | How prominent is the natural environment or ecology in the narrative? | SET | 1–5 |
| 18 | Mode of Resolution → internal understanding | Is the main event chain resolved through internal acceptance or external action? | EVT | resolved externally, resolved internally, unresolved |
| 19 | Pre-Threat Character Investment | How much does the story build investment before major jeopardy? | REV | 1–5 |
| 20 | Depth of Interior Access | How deep into characters' inner life does narration go? | PER | 1–5 |

---

## 3. The 13 human-characterizing features

Same ranking method. The arrow marks the option elevated for human authors.

| # | Feature | Question | Dim | Options |
|---|---|---|---|---|
| 1 | Intertextual Strategy Types → explicit named reference | What kinds of intertextual engagement does the story employ? | SIT | explicit named, retelling, pastiche, myth/religion, self referential |
| 2 | Frequency of Direct Reader Address | How often does the text directly address the reader? | PER | never, occasional asides, frequent/structural |
| 3 | Reference Explicitness → balanced mix | Are intertextual gestures explicit or diffuse? | SIT | none, explicit named, implicit echoes, balanced mix |
| 4 | Depth of Recontextualization After Surprise | How extensively does a revelation force reinterpretation of earlier scenes? | REV | 1 (none) – 5 (complete re-reading) |
| 5 | Dialogue-to-Narration Proportion | What proportion of text is direct dialogue vs narration? | PER | 1 (no dialogue) – 5 (dialogue dominates) |
| 6 | Fourth-Wall Permeability | To what extent does the story break the boundary between story-world and reader? | SIT | 1 (no breaking) – 4 (radical violations) |
| 7 | Subplot Integration → thematically parallel | How directly do subplots echo the central theme? | PLT | no subplots, thematically parallel, contrasting, independent |
| 8 | Degree of Chronological Discontinuity | How often does the narrative jump across time? | TMP | 1–5 |
| 9 | Location Variety Scope | How many distinct physical locales does the story inhabit? | SET | single – multiworld |
| 10 | Anachrony Intensity | How heavily does the narrative rely on flashbacks or flash-forwards? | TMP | 1 (absent) – 5 (dominant anachronic) |
| 11 | Moral Polarity Toward Protagonist → ambivalent | Does the narrative frame the protagonist's choices as morally clear or ambiguous? | PLT | clearly positive, ambivalent/mixed, clearly negative |
| 12 | Dominant Emotional Expression → explicit labels | How are characters' emotions most commonly conveyed? | AGENT | explicit labels, embodied metaphors, behavioral cues, ambiguous |
| 13 | Nonlinear Framing for Delayed Disclosure | To what extent does the story use time jumps to stage revelations? | REV | 1 (linear) – 5 (heavily fragmented) |

Three features appear in both lists at different option values — Reference Explicitness, Subplot Integration and Dominant Emotional Expression — which is why 20 + 13 describes 30 distinct features.

---

## 4. All 30, with values, by theme

Human and AI means; the AI column averages all five models. Gap = human − AI, so negative means AI-elevated. `s` marks a 1–5 Likert mean, `o` an ordinal mean over integer codes, and a percentage is the prevalence of that specific option.

**AI-elevated: thematic over-determination**

| Feature | Human | AI | Gap |
|---|---:|---:|---:|
| Thematic Explicitness & Moralizing `s` | 3.28 | 3.94 | −0.65 |
| Moral / Philosophical Weighting `s` | 3.26 | 3.68 | −0.42 |
| Thematic Unity `s` | 4.41 | 4.74 | −0.33 |
| Narratorial Thematic Commentary → yes | 52% | 77% | −25 |
| Dialogue Function → philosophical debate | 34% | 59% | −25 |
| Reference Explicitness → implicit echoes | 50% | 72% | −22 |

**AI-elevated: sensory and embodied performativity**

| Feature | Human | AI | Gap |
|---|---:|---:|---:|
| Emotional Expression → embodied | 38% | 81% | −42 |
| Setting as Psychological Mirror `s` | 3.58 | 4.07 | −0.49 |
| Environmental & Ecological Emphasis `s` | 2.83 | 3.21 | −0.38 |
| Sensory Modalities → olfactory | 57% | 82% | −26 |
| Sensory Density `s` | 3.66 | 3.93 | −0.26 |
| Depth of Interior Access `s` | 3.67 | 3.93 | −0.26 |

**AI-elevated: structural streamlining**

| Feature | Human | AI | Gap |
|---|---:|---:|---:|
| Causal Chain Continuity `s` | 3.92 | 4.20 | −0.28 |
| Spatial Granularity `o` | 2.27 | 2.53 | −0.26 |
| Agency in Resolution → protagonist choice | 46% | 69% | −23 |
| Character Introduction → external description | 30% | 52% | −22 |
| Subplot Integration → no subplots | 57% | 79% | −22 |
| Resolution Mode → internal understanding | 27% | 47% | −21 |
| Opening Spatial Grounding `o` | 2.12 | 2.33 | −0.20 |
| Pre-Threat Character Investment `s` | 2.76 | 2.99 | −0.23 |

**Human-elevated: intertextual richness**

| Feature | Human | AI | Gap |
|---|---:|---:|---:|
| Intertextual Strategy → explicit named reference | 47% | 24% | +23 |
| Reference Explicitness → balanced mix | 37% | 16% | +21 |

**Human-elevated: reader engagement**

| Feature | Human | AI | Gap |
|---|---:|---:|---:|
| Fourth-Wall Permeability `o` | 0.67 | 0.39 | +0.28 |
| Direct Reader Address `o` | 0.28 | 0.07 | +0.21 |

**Human-elevated: temporal complexity**

| Feature | Human | AI | Gap |
|---|---:|---:|---:|
| Depth of Recontextualization After Surprise `s` | 3.28 | 2.95 | +0.34 |
| Chronological Discontinuity `s` | 2.40 | 2.12 | +0.28 |
| Nonlinear Framing for Delayed Disclosure `s` | 1.96 | 1.68 | +0.28 |
| Anachrony Intensity `s` | 2.58 | 2.31 | +0.27 |

**Human-elevated: narrative diversity**

| Feature | Human | AI | Gap |
|---|---:|---:|---:|
| Location Variety Scope `o` | 1.34 | 1.08 | +0.26 |
| Dialogue-to-Narration Proportion `s` | 2.95 | 2.70 | +0.24 |
| Subplot Integration → thematically parallel | 42% | 21% | +22 |
| Moral Polarity → ambivalent/mixed | 59% | 38% | +21 |
| Emotional Expression → explicit labels | 29% | 8% | +21 |

---

## 5. Where the features come from

Worth knowing, because it bounds what the battery can tell you.

The features were not written by hand. Stories were first converted into structured JSON templates along ten narrative dimensions, deliberately abstracting away surface wording. Six versions of the same prompt — one human, five model — were then compared against each other by an LLM judge over a 600-story discovery pool, and discriminative features were proposed from those comparisons. Running discovery three times gave 408 candidates, deduplicated by embedding clustering to 304. Each was then applied to all 61,608 stories.

The 304 span five response types: categorical (124), ordinal (59), scale (45), binary (44) and multi-select (32). Illustrative examples of each, from the paper: *Dominant narrative person* (categorical), *Secondary character density* (ordinal), *Dyadic vs group scene emphasis* (scale), *Fourth-wall breaking* (binary), *Global narrative schema* (multi-select, with options like quest/journey, investigation/mystery, transformation/redemption, siege/ordeal, slice_of_life, trial/test/game, heist/caper, frame_confession/memoir).

Of the 304, a style audit excluded 47 as style-dependent, leaving 257 in the strict non-style taxonomy. The 30 in this file are the subset that survived a stability screen on the binary task: stable-important SHAP quadrant membership, null significance, a stability score of at least 0.55, a top-25 rate of at least 0.60, an absolute human–AI mean gap of at least 0.20, and cross-model AI spread of at most 0.35 — that last criterion being what makes them *human-vs-AI* markers rather than one model's quirk.

The style boundary is worth quoting because it decides what counts as this layer at all. Style means sentence- and phrase-level texture: diction, syntax, rhythm, figurative density, tonal register, prose-level allusion. Non-style means narrative content and structure: events, causality, closure, character roles, relationship topology, setting, temporal arrangement. The tiebreak: if a feature can only be answered from prose texture it is style; if it is primarily about narrative content and prose choices are incidental, it is not. Sensory Density, Depth of Interior Access and Chronological Discontinuity were all judged non-style under that rule.

---

## 6. Reading notes

**The AI column is an average of five models.** Individual models diverge, sometimes sharply — Claude's event escalation and Gemini's flashback rate are both far from the pooled mean. `model-fingerprints.md` has the per-source picture. Do not treat the AI column as a description of any one model's output.

**Percentages and ordinal means are not the same thing.** Rows marked `o` are means over integer codes, not prevalence rates. Fourth-Wall Permeability at 0.67 vs 0.39 is a mean on a 1–4 coded scale; the paper's prose also reports these as "67% vs 39%". Both are in the paper. Quote the means when precision matters.

**Gaps of 0.2–0.3 on a five-point scale are small.** They are real and consistent across 61,608 stories, and they are not visible in any single story. The percentage-based rows carry much larger separations and are the ones worth optimising against.

**The annotations are model-generated.** Gemini 3 Flash assigned all 304 features to every story. Repeatability across five runs is high (Krippendorff's α = 0.90, mean pairwise Cohen's κ = 0.89), and agreement with human annotators is 85.76% (mean κ = 0.84) — above the 76.85% the two human annotators achieved with each other. Good enough to trust the direction of a 20-point gap; not a substitute for reading the draft.

**None of this licenses an accusation.** The battery is a rewrite tool. `evidence.md`, section on limits, covers why individual-level inference does not follow from any of it.
