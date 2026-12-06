# Platform copy

Read this only for social and marketing copy. For essays, docs, and general prose it doesn't apply.

The premise behind most "make this sound human" requests in marketing is that AI-sounding copy gets suppressed reach. The observation is right and the mechanism is wrong, and the difference decides what's worth fixing.

**No major platform runs an AI detector on posts.** LinkedIn and X don't classify your caption for machine-ness and throttle it. AI-written copy underperforms because model-default copy is generic, and generic copy doesn't earn a stop-scroll or a comment. The detector score is a symptom that correlates with the disease. It isn't the disease.

Which means: for social copy, the genericness work in the main skill matters, and the mechanics below matter more than either. Check these first, because they're cheap, binary, and frequently broken.

## LinkedIn mechanics

Verify against current platform documentation before relying on any specific number — these shift.

**The fold.** Posts truncate at roughly 210 characters on desktop and around 140 on mobile before "see more". A paragraph break also ends the snippet early. Treat 140 as the safe zone and write the opening as though it's the entire post. Everything after the fold only reaches people the first two lines already convinced.

**Links in the body cost roughly 60% of distribution.** Platforms deprioritize posts that send people off-platform. Move the URL to the first comment.

**Engagement bait is actively suppressed**, not merely ignored. `Comment YES if you agree`, `Tag someone who`, `Repost if`, reaction polling. This used to be neutral-to-positive and now carries a penalty.

**Hashtags: two or three.** They help topic matching and do very little for reach. More reads as a quality signal in the wrong direction.

**Dwell time is the ranking signal**, measured as time-on-post rather than reactions. A 700-character wall of text with no paragraph breaks gets skimmed and skipped. Break it up. Paragraph breaks are free dwell time.

**Roughly 80% of total reach happens in the first 24 hours**, and posts without early traction decay fast. No copy change compensates for a dead first hour.

**Personal profiles dominate feed allocation over company pages** by a wide margin. If a brand is posting from a company page, that single fact usually explains more of a reach problem than every AI tell in the copy. Publishing the same words from a founder or employee profile is generally the highest-leverage change available.

**Document and carousel posts substantially outperform plain text** on engagement rate. Format choice beats copy tuning.

## Hook construction

The opening line does nearly all the work. Formulas that reliably earn the expand:

- A specific number: `We rejected 400 resumes for this role.`
- A counterintuitive claim: `Most advice about posting frequency is backwards.`
- An admitted failure: `We shipped it, and inference costs tripled.`
- A concrete scene: `The call ended before I finished the second slide.`

What fails: opening on a subordinate clause (`In today's competitive market,`), a rhetorical question answered immediately after, and anything that describes the post instead of starting it.

Score hooks with `--hook`, which checks length and opener shape rather than rhythm.

## X

280 characters, so most rhythm checks don't apply. Contractions matter more, not less. Two hashtags is the ceiling. The same genericness problem applies in less space, which makes specificity the only lever that reliably works.

## Order of operations

For a social or marketing brief, work in this order:

1. Fix the mechanics above. Binary, cheap, often broken.
2. Fix genericness. Name something real.
3. Fix register with the script.
4. Ignore the detector score.

The last one is deliberate. A caption is far below the length where detector output means anything, and a marketing team optimizing a 60-character headline against GPTZero is tuning against noise.

## The real ceiling

No rewrite layer manufactures specifics from a brief that doesn't contain any. If the input says `hiring AI Engineer, Bengaluru`, the scorer will correctly flag `no_concrete_detail`, a rewrite will try to fix it, and it will either fail or invent something.

Adding two or three concrete facts at the intake stage is worth more than every technique in this skill.
