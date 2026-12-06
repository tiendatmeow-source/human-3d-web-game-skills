# Pattern catalogue

Every pattern the skill detects, with a before and after. Grouped by what fixes them.

Much of this derives from [Wikipedia:Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing), maintained by WikiProject AI Cleanup, whose patterns come from cleaning up thousands of real instances.

**Contents**
1. [Auto-fixed by the script](#1-auto-fixed-by-the-script)
2. [Flagged for you to fix](#2-flagged-for-you-to-fix)
3. [False positives: do not flag these](#3-false-positives-do-not-flag-these)
4. [Positive signals: preserve these](#4-positive-signals-preserve-these)

---

## 1. Auto-fixed by the script

### Em dashes and en dashes
The most reliable single tell. Replace with a period (new sentence), a comma (tight aside), a colon (explanation), or parentheses (true aside). The script picks period-before-capital, comma otherwise.

> The policy — announced without warning — affects thousands.

> The policy, announced without warning, affects thousands.

### Copula avoidance
Models substitute elaborate constructions for plain `is` and `has`.

> Gallery 825 serves as LAAA's exhibition space. The gallery features four rooms and boasts 3,000 square feet.

> Gallery 825 is LAAA's exhibition space. The gallery has four rooms totaling 3,000 square feet.

### Superficial `-ing` analyses
Present participles tacked on to fake depth. The clause almost never adds information.

> The palette resonates with the region's beauty, symbolizing bluebonnets and the Gulf, reflecting the community's connection to the land.

> The temple uses blue, green, and gold. The architect chose these to reference local bluebonnets and the Gulf coast.

### Negative parallelism
> It's not just about the beat, it's part of the aggression and atmosphere.

> The heavy beat adds to the aggressive tone.

### Significance inflation
Puffing up importance by claiming an arbitrary thing represents a broader trend.

> The Institute was established in 1989, marking a pivotal moment in the evolution of regional statistics.

> The Institute was established in 1989 to publish regional statistics independently.

### Promotional register
`nestled`, `in the heart of`, `breathtaking`, `stunning`, `renowned`, `groundbreaking`, `vibrant`, `must-visit`, `our commitment to`.

> Nestled within the breathtaking region of Gonder, Alamata stands as a vibrant town with rich heritage.

> Alamata is a town in the Gonder region, known for its weekly market and 18th-century church.

### AI vocabulary
`delve`, `leverage`, `utilize`, `elevate`, `robust`, `seamless`, `streamline`, `harness`, `empower`, `foster`, `pivotal`, `realm`, `landscape`, `tapestry`, `testament`, `underscore`, `showcase`, `align with`, `garner`, `interplay`, `intricate`, `enhance`, `comprehensive`, `holistic`, `myriad`.

Participles come first in the table — a bare stem swap turns `leveraging` into `use` and breaks the sentence.

### Signposting
> Let's dive into how caching works. Here's what you need to know.

> Next.js caches at multiple layers: request memoization, the data cache, and the router cache.

### Chatbot artifacts
`I hope this helps`, `Let me know if`, `Would you like me to`, `Great question`, `You're absolutely right`, `Certainly`. Correspondence pasted in as content.

### Knowledge-cutoff disclaimers
`As of my last update`, `While specific details are limited`, `Based on available information`. Say what isn't known or cut the sentence — don't dress a guess as fact.

### Generic positive conclusions
> The future looks bright. Exciting times lie ahead on their journey toward excellence.

> The company plans to open two more locations next year.

### Authority tropes
`The real question is`, `At its core`, `What really matters`, `Fundamentally`, `In reality`. Ceremony before an ordinary point.

### Filler and stacked hedging
`in order to` → `to`. `due to the fact that` → `because`. `has the ability to` → `can`. `could potentially possibly` → `may`.

### Predicate-position hyphens
Humans hyphenate attributively and usually drop it after the noun. Models hyphenate uniformly.

> The team is cross-functional, the report is high-quality.

> The team is cross functional, the report is high quality.

Keep `a high-quality report`. That one's correct.

### Contractions
Uncontracted prose in a casual register is a strong tell. `it is` → `it's`, `do not` → `don't`. Suppress with `--no-contractions` for legal, academic, or on-image copy where formal register is deliberate.

### Smart quotes, emoji, semicolons
Curly quotes to straight, emoji stripped, semicolons to periods. Curly quotes alone mean little — most editors auto-curl — so they only count inside a cluster.

---

## 2. Flagged for you to fix

The script won't touch these. Fixing them needs judgement or information a regex doesn't have.

### `vague_attribution`
`Industry reports show`, `Experts argue`, `Studies show`, `Some critics say`. Name the actual source or delete the claim. **Never invent a source to satisfy this flag.**

> Experts believe it plays a crucial role in the ecosystem.

> The river supports several endemic fish species, according to a 2019 Chinese Academy of Sciences survey.

### `rule_of_three`
Ideas forced into threes to sound comprehensive. Use two items or four. Fires only at two or more occurrences, since one triple is just a sentence.

> The event features keynotes, panels, and networking. Attendees can expect innovation, inspiration, and insight.

> The event includes talks and panels, with time for informal networking between sessions.

### `aphorism_formula`
`X is the Y of Z`, `the language of`, `the currency of`, `the architecture of`. Reusable profundity that adds no precision.

> Symmetry is the language of trust.

> Symmetric layouts feel more predictable to users.

### `no_concrete_detail` / `thin_concrete_detail`
The most important flag and the hardest. If the source has no specifics, adding them means fabricating. Ask for them, or leave the abstraction and say why.

### `false_range`
`from X to Y` where X and Y aren't on a scale.

> From the singularity of the Big Bang to the enigmatic dance of dark matter.

> The book covers the Big Bang, star formation, and dark matter theories.

### `inline_header_list`
Bolded header, colon, restatement. A very strong tell in posts and docs.

> **Performance:** Performance has been enhanced through optimized algorithms.

> Optimized algorithms cut load times by about a third.

### `subjectless_fragment`
> No configuration file needed. The results are preserved automatically.

> You don't need a configuration file. The system preserves results automatically.

### `tailing_negation`
Clipped fragments bolted onto a sentence: `no guessing`, `no wasted motion`.

> The options come from the selected item, no guessing.

> The options come from the selected item, so nobody has to guess.

### `staccato_drama`
Three or more consecutive sub-8-word sentences. One short sentence lands a point; a run of them manufactures drama and reads engineered.

> Then AlphaEvolve arrived. It had no preference for symmetry. No aesthetic prior. No nostalgia. The old rules were gone.

> AlphaEvolve changed the search because it didn't favor symmetry or human-looking designs, which made some older assumptions less useful.

### `uniform_rhythm`
Sentence-length standard deviation under 4. The inverse failure of staccato. Fix by varying length hard, not by splitting everything.

### `speculative_gapfill`
`maintains a low profile`, `it is believed that`, `likely grew up`. Invented filler covering a gap in sources. Say what isn't documented, or cut it.

### `elegant_variation` — not implemented
Synonym cycling: `the protagonist` → `the main character` → `the central figure` → `the hero`. Detecting it needs coreference resolution, and every regex approximation fires wrongly on prose that legitimately alternates between a company name and `the platform`. Watch for it by hand.

---

## 3. False positives: do not flag these

A clean human writer hits several patterns above with no AI involved. None of these is reliable alone:

- **Polish.** Perfect grammar means edited, not generated.
- **Mixed registers.** Often a technical writer, a young writer, or neurodivergent prose habits.
- **Blandness.** AI has *specific* tells. Dry writing without them is just dry.
- **Formal vocabulary.** Models overuse specific fancy words, not all of them. Leave `ostensibly` alone.
- **Curly quotes alone.** macOS, Word, and most CMSes auto-curl by default.
- **Em dashes alone.** Evidence only alongside formulaic rhythm.
- **One transition word.** A single `however` is not a tell. Piled up, they are.
- **One short emphatic sentence.** Humans do this constantly.
- **Unsourced claims.** Most writing is unsourced.
- **Anything before 30 November 2022.** ChatGPT's public launch.

The cluster rule exists because of this list. Weight co-occurrence, not individual hits.

---

## 4. Positive signals: preserve these

Evidence of a real writer. Over-editing destroys exactly what makes prose sound human. The scorer awards credit for several of these.

- **Hard-to-fabricate detail.** A real address, an odd quote, "the lawyer who used to work above my dentist." Models round specifics off; humans hoard them.
- **Mixed feelings.** Unresolved tension, admitted uncertainty.
- **Era-bound references.** Slang and in-jokes that map to a specific year and subculture. Models lag.
- **Defensible choices.** A writer who can explain why they cut a word.
- **Length variety.** Real writing alternates hard.
- **Genuine asides and self-corrections.** "(I keep wanting to say almost here, but it really was certain.)" Models rarely interrupt themselves.
