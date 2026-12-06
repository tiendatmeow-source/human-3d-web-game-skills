#!/usr/bin/env python3
"""
humanize.py - deterministic AI-tell removal and genericness scoring.

Two things regex does better than a model: it never misses a token it was told
to catch, and it never quietly reintroduces one while fixing something else.
Everything here is mechanical. Judgement calls are left to the caller.

Usage:
    python humanize.py --check draft.md          # report only, no changes
    python humanize.py --fix draft.md            # print cleaned text
    python humanize.py --fix draft.md -o out.md  # write cleaned text
    python humanize.py --check draft.md --json   # machine-readable report
    echo "text" | python humanize.py --check -   # read stdin

Exit codes: 0 clean, 1 tells found (useful in a pre-commit hook or CI).
"""

import argparse
import json
import re
import sys
from statistics import pstdev

# --------------------------------------------------------------------------
# 1. PROTECTION
# Quoted text, hashtags, handles, URLs and code spans belong to someone else.
# A watched phrase inside quotation marks is being reported, not written.
# Mask before rewriting, restore verbatim after.
# --------------------------------------------------------------------------

PROTECT = [
    re.compile(r'```.*?```', re.S),
    re.compile(r'`[^`\n]{1,200}`'),
    re.compile(r'"[^"\n]{1,300}"'),
    re.compile(r'[\u201C][^\u201D\n]{1,300}[\u201D]'),
    re.compile(r'https?://\S+'),
    re.compile(r'[#@][A-Za-z0-9_]+'),
]


def protect(text):
    vault = []

    def stash(m):
        vault.append(m.group(0))
        return '\x00%d\x00' % (len(vault) - 1)

    for pat in PROTECT:
        text = pat.sub(stash, text)
    return text, vault


def restore(text, vault):
    return re.sub(r'\x00(\d+)\x00', lambda m: vault[int(m.group(1))], text)


# --------------------------------------------------------------------------
# 2. REWRITE TABLES
# --------------------------------------------------------------------------

LEXICON = [
    # Participles first: a bare stem swap turns "leveraging" into "use" and
    # breaks the sentence. Order matters, these must win.
    (r'\bleveraging\b', 'using'),
    (r'\butilizing\b', 'using'),
    (r'\bstreamlining\b', 'simplifying'),
    (r'\bharnessing\b', 'using'),
    (r'\bempowering\b', 'helping'),
    (r'\bfostering\b', 'building'),
    (r'\benhancing\b', 'improving'),
    (r'\bensuring that\b', 'making sure'),
    (r'\belevating\b', 'lifting'),
    (r'\bnavigating\b', 'handling'),
    (r'\bshowcasing\b', 'showing'),
    (r'\bunderscoring\b', 'showing'),
    (r'\bembarking on\b', 'starting'),
    (r'\bdelving into\b', 'digging into'),
    (r'\bleverag(e|es|ed)\b', 'use'),
    (r'\butiliz(e|es|ed|ing)\b', 'use'),
    (r'\bdelv(e|es|ed|ing)\s+into\b', 'dig into'),
    (r'\belevat(e|es|ed|ing)\b', 'lift'),
    (r'\brobust\b', 'solid'),
    (r'\bseamless(ly)?\b', 'smooth'),
    (r'\bstreamlin(e|es|ed|ing)\b', 'simplify'),
    (r'\bharness(es|ed|ing)?\b', 'use'),
    (r'\bempower(s|ed|ing)?\b', 'help'),
    (r'\bfoster(s|ed|ing)?\b', 'build'),
    (r'\bpivotal\b', 'key'),
    (r'\brealm\b', 'area'),
    (r'\btapestry\b', 'mix'),
    (r'\btestament to\b', 'proof of'),
    (r'\bembark(s|ed|ing)? on\b', 'start'),
    (r'\bunderscor(e|es|ed|ing)\b', 'shows'),
    (r'\bshowcas(e|es|ed|ing)\b', 'show'),
    (r'\bspearhead(s|ed|ing)?\b', 'lead'),
    (r'\bcutting[\u2010-\u2015 -]?edge\b', 'new'),
    (r'\bstate[\u2010-\u2015 -]?of[\u2010-\u2015 -]?the[\u2010-\u2015 -]?art\b', 'new'),
    (r'\bholistic\b', 'complete'),
    (r'\bmyriad of\b', 'many'),
    (r'\bcomprehensive\b', 'full'),
    (r'\bin order to\b', 'to'),
    (r'\bprior to\b', 'before'),
    (r'\ba wide range of\b', 'many'),
    (r'\bplays? a (key|vital|significant) role in\b', 'drives'),
    (r'\bnavigat(e|es|ed|ing)\b', 'handle'),
    (r'\bcurated\b', 'picked'),
    (r'\bbespoke\b', 'custom'),
    (r'\bvibrant\b', 'lively'),
    (r'\binnovative\b', 'new'),
    (r'\btransformative\b', 'major'),
    (r'\bensure that\b', 'make sure'),
    (r'\bdiv(e|es|ed|ing)\s+into\b', 'get into'),
    (r'\bgame[\u2010-\u2015 -]?chang(er|ing)\b', 'shift'),
    (r'\balign(s|ed|ing)? with\b', 'match'),
    (r'\bgarner(s|ed|ing)?\b', 'get'),
    (r'\binterplay\b', 'relationship'),
    (r'\bintricacies\b', 'details'),
    (r'\bintricate\b', 'complex'),
    (r'\benhanc(e|es|ed|ing)\b', 'improve'),
    (r'\bprofound\b', 'deep'),
    (r'\brenowned\b', 'well known'),
    (r'\bgroundbreaking\b', 'new'),
    (r'\bexemplifies\b', 'shows'),
    (r'\bnestled (in|within|along)\b', 'in'),
    (r'\bin the heart of\b', 'in'),
    (r'\bbreathtaking\b', 'striking'),
    (r'\bstunning\b', 'striking'),
    (r'\bdue to the fact that\b', 'because'),
    (r'\bat this point in time\b', 'now'),
    (r'\bin the event that\b', 'if'),
    (r'\bhas the ability to\b', 'can'),
    (r'\bfor the purpose of\b', 'to'),
    (r'\bhelp you to\b', 'help you'),
]

CONSTRUCTIONS = [
    # negative parallelism
    (r'\bnot just ([^,.;]{1,60}),\s*but (also\s*)?', r'\1 and '),
    (r"\bit'?s not just ([^,.;]{1,60}),\s*it'?s ([^.!?]{1,80})", r'\2, not just \1'),
    (r'\bnot only ([^,.;]{1,60}),?\s*but also\s*', r'\1 and '),
    (r'\bmore than just\b', 'more than'),
    # copula avoidance
    (r'\b(serves|stands|functions)\s+as\s+', 'is '),
    (r'\brepresents\s+a\b', 'is a'),
    (r'\bmarks\s+a\b', 'is a'),
    (r'\bboasts\s+', 'has '),
    # superficial -ing tack-ons
    (r',\s*(highlighting|underscoring|emphasising|emphasizing|reflecting|symbolising|'
     r'symbolizing|showcasing|demonstrating|cultivating|fostering|encompassing|'
     r'exemplifying|solidifying|reinforcing)\b[^.!?]*', ''),
    (r',\s*(ensuring|contributing to|allowing|enabling|helping)\b[^.!?]{0,80}(?=[.!?])', ''),
    # significance inflation
    (r',?\s*mark(s|ing|ed)?\s+a\s+(pivotal|key|significant|major|defining)\s+'
     r'(moment|milestone|shift|turning point)[^.!?]*', ''),
    (r'\bis\s+a\s+testament\s+to\b', 'shows'),
    (r',?\s*(reflecting|representing)\s+(a\s+)?broader\b[^.!?]*', ''),
    (r'\bsett?ing\s+the\s+stage\s+for\b', 'leading to'),
    # challenges / future prospects formula
    (r'\bDespite (these challenges|its [a-z ]{3,30}),\s*', ''),
    # signposting and chatbot artifacts
    (r"\b(Let'?s (dive in|dive into|explore|break this down|be honest)|"
     r"Here'?s what you need to know|Without further ado|Real talk)[:,.]?\s*", ''),
    (r'\b(I hope this helps|Let me know if|Would you like me to|Want me to)\b[^.!?]*[.!?]?\s*', ''),
    (r"\b(Great question|Excellent point|You'?re absolutely right|Of course|Certainly)[!,.]?\s*", ''),
    # generic positive conclusions
    (r'\bThe future looks bright[^.!?]*[.!?]\s*', ''),
    (r'\bExciting times (lie ahead|await)[^.!?]*[.!?]\s*', ''),
    (r'\ba (major )?step in the right direction\b', 'a change'),
    # authority tropes and rhetorical openers
    (r'\b(The real question is|At its core|What really matters is|Fundamentally|'
     r'The deeper issue is|In reality)[,]?\s*', ''),
    (r'^(Honestly|Look|Real talk)[?,.]\s*', ''),
    (r"\bHere'?s the thing[:,.]?\s*", ''),
    (r'\bThe result\?\s*', ''),
    (r'\bThe bottom line\?\s*', ''),
    (r"\bThat'?s where [^.!?]{1,60}\bcomes? in\.?", ''),
    # hedges and disclaimers
    (r"\bIt'?s worth noting that\s*", ''),
    (r'\bIt is important to note that\s*', ''),
    (r'\bSimply put[,]?\s*', ''),
    (r'\bIn essence[,]?\s*', ''),
    (r'\bWhen it comes to\b', 'For'),
    (r"\bIn today'?s [a-z\- ]{0,30}(world|era|market|landscape)[,]?\s*", ''),
    (r'\bNeedless to say[,]?\s*', ''),
    (r'\bWhile specific details [^,.]{0,60}(are|is) (limited|scarce|not [a-z ]{2,30}),\s*', ''),
    (r'\bBased on available information[,]?\s*', ''),
    (r'\bAs of my (last|latest) [a-z ]{2,30}[,]?\s*', ''),
    (r'\bcould potentially possibly\b', 'may'),
    (r'\bmight potentially\b', 'might'),
    (r'\bcould possibly\b', 'could'),
]

CONNECTIVES = re.compile(
    r'^(Moreover|Furthermore|Additionally|Ultimately|Overall|Notably|Importantly|'
    r'Indeed|Consequently|In conclusion)[,]?\s+', re.I)

CONTRACTIONS = [
    (r'\bit is not\b', "it isn't"), (r'\bIt is not\b', "It isn't"),
    (r'\bthat is not\b', "that isn't"), (r'\bthere is not\b', "there isn't"),
    (r'\bit is\b', "it's"), (r'\bIt is\b', "It's"),
    (r'\byou are\b', "you're"), (r'\bYou are\b', "You're"),
    (r'\byou will\b', "you'll"), (r'\bYou will\b', "You'll"),
    (r'\byou have\b', "you've"), (r'\bwe are\b', "we're"), (r'\bWe are\b', "We're"),
    (r'\bwe have\b', "we've"), (r'\bwe will\b', "we'll"),
    (r'\bthey are\b', "they're"), (r'\bThey are\b', "They're"),
    (r'\bthat is\b', "that's"), (r'\bThat is\b', "That's"),
    (r'\bdo not\b', "don't"), (r'\bDo not\b', "Don't"),
    (r'\bdoes not\b', "doesn't"), (r'\bdid not\b', "didn't"),
    (r'\bis not\b', "isn't"), (r'\bare not\b', "aren't"),
    (r'\bwill not\b', "won't"), (r'\bcannot\b', "can't"),
    (r'\bhas not\b', "hasn't"), (r'\bhave not\b', "haven't"),
    (r'\bwould not\b', "wouldn't"),
]

# Detection only. These need a human decision or a rewrite with real content,
# so flagging beats mangling.
DETECT = {
    'vague_attribution': r'\b(industry reports|experts (argue|believe|say)|observers have|'
                         r'some critics|several sources|studies show)\b',
    'false_range': r'\bfrom [^,.]{3,40} to [^,.]{3,40}\b',
    'aphorism_formula': r'\b(is the [a-z]+ of [a-z]+|the (language|currency|architecture|backbone) of)\b',
    'tailing_negation': r',\s*no [a-z]+(\s[a-z]+)?[.!?]',
    'rule_of_three': r'\b\w+, \w+,? and \w+\b',
    'speculative_gapfill': r'\b(maintains a low profile|it is believed that|likely (began|started|grew))\b',
    'inline_header_list': r'(^|\n)\s*[-*\u2022]?\s*[A-Z][A-Za-z ]{2,24}:\s+[A-Z]',
    'subjectless_fragment': r'(^|[.!?]\s)No [a-z]+( [a-z]+)? (needed|required)\b',
    'bold_overuse': r'\*\*[^*]{1,60}\*\*',
    'em_dash': r'[\u2014\u2013]',
    'smart_quote': r'[\u2018\u2019\u201C\u201D]',
    'emoji': r'[\U0001F300-\U0001FAFF\u2600-\u27BF]',
}

FILLER_NOUNS = (r'\b(solution|platform|journey|experience|ecosystem|framework|approach|'
                r'strategy|process|initiative|capability|offering|value|impact|growth|'
                r'success|efficiency|productivity|innovation|excellence|synergy)s?\b')

HEDGES = (r'\b(can|could|may|might|help|helps|aims?|seeks?|strives?|designed to|'
          r'built to|enables?|allows?)\b')

# Scored separately from the rewrite table: a draft can be stuffed with these
# and still pass every structural check, which is exactly the case the score
# needs to catch.
AI_LEXICON = (r'\b(delve|leverag\w*|utiliz\w*|elevat\w*|robust|seamless\w*|streamlin\w*|'
              r'harness\w*|empower\w*|foster\w*|pivotal|crucial|realm|tapestry|testament|'
              r'underscor\w*|showcas\w*|spearhead\w*|holistic|myriad|vibrant|profound|'
              r'intricate|intricacies|interplay|garner\w*|enhanc\w*|comprehensive|'
              r'transformative|innovative|groundbreaking|renowned|cutting-edge|bespoke|'
              r'curated|nestled|breathtaking|stunning|evolving landscape)\b')


FORMAL_MARKERS = re.compile(
    r'\b(shall|hereby|herein|hereto|thereof|pursuant to|whereas|the parties|'
    r'notwithstanding|aforementioned|in accordance with|set forth|liability|'
    r'indemnif|warrant|covenant|jurisdiction|plaintiff|defendant|statute|'
    r'et al\.|ibid|op\. cit\.|this paper|this study|we hypothesise|we hypothesize)\b',
    re.I)


def looks_formal(text):
    """Legal, contractual, or academic register where contractions are wrong.

    Contractions are the single most aggressive change this script makes. In a
    contract or a journal article they are not a fix, they are damage, so the
    default is to detect and skip rather than rely on the caller remembering.
    """
    hits = len(FORMAL_MARKERS.findall(text))
    words = max(1, len(text.split()))
    return hits >= 2 or hits / words > 0.01


def _case(orig, rep):
    if re.match(r'^[A-Z][a-z]', orig):
        return rep[0].upper() + rep[1:]
    if orig.isupper() and len(orig) > 1:
        return rep.upper()
    return rep


# --------------------------------------------------------------------------
# 3. THE FIX PASS
# --------------------------------------------------------------------------

def sentences(text):
    return [s for s in re.split(r'(?<=[.!?])\s+', text.strip()) if s.strip()]


def wc(s):
    return len([w for w in s.split() if w])


FENCE = re.compile(r'^\s*(```|~~~)')
# Leading markdown furniture that must survive untouched: heading hashes, list
# bullets, ordered markers, blockquote carets, table pipes, indentation.
PREFIX = re.compile(r'^(\s*(?:#{1,6}\s+|[-*+\u2022]\s+|\d+[.)]\s+|>\s*)*)(.*)$')


def _fix_line(text, prose, contractions, note):
    """Clean a single line. Never merges lines, never invents line breaks."""
    if not text.strip():
        return text
    original = text
    text, vault = protect(text)

    if prose and contractions:
        before = text
        for pat, rep in CONTRACTIONS:
            text = re.sub(pat, rep, text)
        if text != before:
            note('contractions')

    before = text
    text = (text.replace('\u2018', "'").replace('\u2019', "'").replace('\u201B', "'")
                .replace('\u201C', '"').replace('\u201D', '"')
                .replace('\u2026', '').replace('\u00A0', ' '))
    if text != before:
        note('smart_punctuation')

    before = text
    text = re.sub(r'\s*[\u2014\u2013]\s*([a-z])', r', \1', text)
    text = re.sub(r'\s*[\u2014\u2013]\s*([A-Z])', r'. \1', text)
    text = re.sub(r'\s*[\u2014\u2013]\s*', ', ', text)
    text = re.sub(r'\s+--\s+', ', ', text)
    if text != before:
        note('dashes')

    text = re.sub(r';\s*', '. ', text)

    for pat, rep in CONSTRUCTIONS:
        new = re.sub(pat, rep, text, flags=re.I)
        if new != text:
            note('constructions')
            text = new

    for pat, rep in LEXICON:
        new = re.sub(pat, lambda m: _case(m.group(0), rep), text, flags=re.I)
        if new != text:
            note('lexicon')
            text = new

    # Connectives at the start of each sentence. Rejoin with a single space,
    # which is safe here because this operates within one line only.
    before = text
    parts = []
    for s in sentences(text):
        s2 = CONNECTIVES.sub('', s)
        parts.append(s2[:1].upper() + s2[1:] if s2 else s2)
    if parts:
        text = ' '.join(parts)
    if text != before:
        note('connectives')

    before = text
    text = re.sub(r'\b(is|are|was|were|feels?|looks?|remains?|seems?|stays?)\s+'
                  r'([a-z]{3,})-([a-z]{3,})\b',
                  lambda m: '%s %s %s' % (m.group(1), m.group(2), m.group(3)),
                  text, flags=re.I)
    if text != before:
        note('predicate_hyphens')

    before = text
    text = re.sub(r'[\U0001F300-\U0001FAFF\u2600-\u27BF]', '', text)
    if text != before:
        note('emoji')

    text = re.sub(r'\s+([,.!?])', r'\1', text)
    text = re.sub(r'([,.!?])([A-Za-z])', r'\1 \2', text)
    text = re.sub(r'\.\s*\.', '.', text)
    text = re.sub(r',\s*,', ',', text)
    text = re.sub(r'[ \t]{2,}', ' ', text)
    text = text.strip()
    if text and text[0].islower() and original.strip()[0].isupper():
        text = text[0].upper() + text[1:]

    return restore(text, vault)


def fix(text, prose=True, contractions=None):
    """Return (cleaned_text, changelog).

    contractions=None auto-detects: applied to ordinary prose, skipped for
    legal and academic register.

    Processes line by line. Blank lines, fenced code blocks, and markdown
    furniture (headings, bullets, blockquotes, tables) are preserved exactly,
    because a cleanup pass that reflows someone's document structure is worse
    than the tells it removed.
    """
    log = {}
    if contractions is None:
        contractions = not looks_formal(text)
        if not contractions:
            log['formal_register_detected'] = 1

    def note(k):
        log[k] = log.get(k, 0) + 1

    out, in_fence = [], False
    for line in text.split('\n'):
        if FENCE.match(line):
            in_fence = not in_fence
            out.append(line)
            continue
        if in_fence or not line.strip():
            out.append(line)
            continue
        if line.startswith('    ') or line.startswith('\t'):
            out.append(line)          # indented code block
            continue
        if set(line.strip()) <= set('|-: '):
            out.append(line)          # table rule
            continue
        prefix, body = PREFIX.match(line).groups()
        out.append(prefix + _fix_line(body, prose, contractions, note))

    result = '\n'.join(out)

    # Rewrite, do not delete. If cleanup removed most of the text, the fix is
    # worse than the tell: hand it back and let a human or a model rewrite it.
    if len(result.strip()) < max(8, int(len(text.strip()) * 0.3)):
        return text, {'reverted_gutted': 1}

    return result, log


# --------------------------------------------------------------------------
# 4. THE SCORE
# --------------------------------------------------------------------------

def score(text, is_hook=False):
    """0-100. Higher is more human. Under 70 is worth rewriting."""
    t = (text or '').strip()
    if not t:
        return {'score': 0, 'flags': ['empty'], 'warnings': [], 'metrics': {}}

    # Score prose only. Code blocks and quoted text are not the author's
    # register, and counting tells inside them produces confident nonsense.
    t = re.sub(r'```.*?```', ' ', t, flags=re.S)
    t = re.sub(r'^(?: {4}|\t).*$', ' ', t, flags=re.M)
    t, _ = protect(t)
    t = re.sub(r'\x00\d+\x00', ' ', t).strip()
    if not t:
        return {'score': 0, 'flags': ['no_prose_content'], 'warnings': [], 'metrics': {}}

    words = [w for w in t.split() if w]
    n = len(words) or 1
    flags = []

    # Confidence guards. Every pattern in this file is English-specific, and
    # detectors themselves are unreliable under roughly 100 words. Emitting a
    # confident number outside those bounds would be the wrong kind of helpful.
    warnings = []
    # Function-word density beats character-set checks here: French and Spanish
    # are mostly ASCII, so accents don't separate them from English.
    stop = len(re.findall(r'\b(the|and|of|to|is|in|that|it|for|with|as|are|was|'
                          r'this|be|on|at|by|from|but|not|you|we|they|have|has)\b',
                          t, re.I))
    if n >= 20 and stop / n < 0.10:
        warnings.append('probably_not_english: patterns are English-only, score unreliable')
    if n < 40:
        warnings.append('short_sample: under 40 words, treat the score as indicative only')

    numerals = len(re.findall(r'\b\d+([.,]\d+)?%?\b', t))
    propers = len(re.findall(r'(?!^)\b[A-Z][a-z]{2,}\b', t))
    concrete = numerals + propers
    abstract = len(re.findall(r'\b\w{5,}(tion|ment|ity|ance|ence|ness|ism|ology|ability)s?\b', t, re.I))
    filler = len(re.findall(FILLER_NOUNS, t, re.I))
    hedges = len(re.findall(HEDGES, t, re.I))

    lens = [wc(s) for s in sentences(t)]
    sd = pstdev(lens) if len(lens) > 1 else 0.0

    s = 100
    if concrete / n * 100 < 3:
        s -= 25; flags.append('no_concrete_detail')
    elif concrete / n * 100 < 6:
        s -= 10; flags.append('thin_concrete_detail')
    if abstract / n * 100 > 8:
        s -= 20; flags.append('abstraction_heavy')
    if filler / n * 100 > 4:
        s -= 20; flags.append('filler_nouns:%d' % filler)
    if hedges / n * 100 > 8:
        s -= 15; flags.append('hedged_assertion')
    if not is_hook and len(lens) > 2 and sd < 4:
        s -= 15; flags.append('uniform_rhythm')
    if is_hook:
        if n > 14:
            s -= 20; flags.append('hook_too_long:%d' % n)
        if re.match(r'^(In|As|With|At|For|When|Whether)\b', t, re.I):
            s -= 15; flags.append('subordinate_clause_opener')

    for name, pat in DETECT.items():
        hits = len(re.findall(pat, t, re.I | re.M))
        if not hits:
            continue
        if name == 'rule_of_three' and hits < 2:
            continue
        weight = {'vague_attribution': 20, 'aphorism_formula': 15, 'em_dash': 10,
                  'inline_header_list': 15, 'bold_overuse': 10}.get(name, 8)
        s -= weight
        flags.append(name)

    ai_hits = len(re.findall(AI_LEXICON, t, re.I))
    if ai_hits / n * 100 > 3:
        s -= 20; flags.append('ai_lexicon:%d' % ai_hits)
    elif ai_hits >= 2:
        s -= 10; flags.append('ai_lexicon:%d' % ai_hits)

    if re.search(r',\s*(highlighting|underscoring|showcasing|reflecting|ensuring|fostering)\b', t, re.I):
        s -= 15; flags.append('ing_tackon')

    # uncontracted formal register
    # Formal register is the correct human voice for legal, contractual and
    # academic text. Penalising it there would push an editor to damage the
    # document, so the check is skipped rather than merely reported.
    formal = looks_formal(t)
    if formal:
        warnings.append('formal_register: contraction check skipped')
    else:
        opps = len(re.findall(r'\b(it is|you are|you will|we are|do not|does not|is not|'
                              r'are not|will not|cannot|that is)\b', t, re.I))
        has = len(re.findall(r"\b\w+'(s|re|ll|ve|t|d)\b", t))
        if opps >= 2 and has == 0:
            s -= 20; flags.append('no_contractions:%d' % opps)

    # staccato drama: the inverse failure of uniform rhythm
    run = 0
    for L in lens:
        run = run + 1 if L < 8 else 0
        if run >= 3:
            s -= 15; flags.append('staccato_drama')
            break

    # CLUSTER RULE
    # A single em dash means nothing. Em dashes plus rule-of-three plus vibrant
    # tapestry is a confession. Damp isolated tells, compound co-occurring ones.
    penalty = 100 - s
    if len(flags) == 1:
        penalty *= 0.5
    elif len(flags) == 2:
        penalty *= 0.8
    elif len(flags) >= 4:
        penalty *= 1.15
    s = 100 - penalty

    # HUMAN SIGNAL CREDIT
    # Positive evidence of a real writer. Without this the scorer only ever
    # subtracts, so good writing cannot clear a soft flag.
    credit, signals = 0, []
    if re.search(r'\([^)]{12,120}\)', t):
        credit += 6; signals.append('aside')
    if re.search(r'\b(I|we|my|our)\b', t) and \
       re.search(r'\b(think|found|learned|tried|got|kept|noticed)\b', t, re.I):
        credit += 6; signals.append('first_person_editorial')
    if re.search(r'\b(but|though|although)\b[^.!?]{0,80}\b(still|anyway|even so|not sure)\b', t, re.I):
        credit += 8; signals.append('unresolved_tension')
    if re.search(r'\b\d{1,4}(am|pm|:\d{2})\b|\b(Monday|Tuesday|Wednesday|Thursday|Friday|'
                 r'last (week|month|year)|Q[1-4])\b', t, re.I):
        credit += 8; signals.append('time_anchored_detail')
    if concrete >= 4:
        credit += 6; signals.append('dense_specifics')
    if credit:
        s += credit
        flags.append('human_credit:+%d(%s)' % (credit, '/'.join(signals)))

    s = max(0, min(100, round(s, 1)))
    return {'score': s, 'flags': flags, 'warnings': warnings,
            'metrics': {'words': n, 'concrete': concrete, 'abstract': abstract,
                        'filler': filler, 'hedges': hedges, 'sentences': len(lens),
                        'sentence_lengths': lens, 'sentence_sd': round(sd, 2)}}


# --------------------------------------------------------------------------
# 5. THE DISCOURSE LAYER
# --------------------------------------------------------------------------
# Everything above scores sentences. This scores decisions: whether the piece
# explains its own meaning, runs in a straight line, ever names a feeling, or
# names anything real. Those survive a full register rewrite, which is why they
# are worth a separate pass. Rates in the comments are AI vs human from a
# 61,608-story parallel corpus; see references/narrative.md.
#
# Heuristic and deliberately weaker than the register scorer. Regex can see a
# stated theme and a named reference. It cannot see causal chain tightness,
# escalation curve, or voice uniformity. Those stay hand checks.

THEME_STATED = (
    r'\b(what (he|she|they|I|we) (had )?learned|the lesson (was|of|here)|'
    r'(he|she|they|I|we) (had )?(finally |at last |suddenly )?(understood|reali[sz]ed)'
    r'( then| now| finally| at last)?|that was when .{0,40}?reali[sz]ed|'
    r'and (that|this) was the (whole )?point|the truth was that|perhaps that was|'
    r'came to (understand|reali[sz]e)|it was in that moment that|'
    r'the (real )?(takeaway|lesson|meaning) (is|was)|what this (ultimately )?(shows|means|tells us)|'
    r'in the end,? it (all )?comes down to|ultimately,? (this|it) is about)\b')

VAGUE_ALLUSION = (
    r'\b(an old (poem|song|book|story|proverb|saying|film|movie)|'
    r'some (philosopher|poet|writer|novelist|book|essay)|'
    r'a (poem|book|song|line|story) (he|she|they) (had )?(once |half.)?(read|heard|remembered)|'
    r'a famous (painter|writer|poet|novel|poem|painting)|an ancient (text|saying|story)|'
    r'something (he|she|they) had (once )?read|a half.remembered (song|line|poem)|'
    r'as (the|some) (poet|writer|philosopher) (once )?said)\b')

SOMATIC = (
    r'\b((chest|throat|stomach|jaw|shoulders?|hands?|fingers?) (tighten|clench|constrict|'
    r'drop|lurch|knot|tremble|shake)\w*|(a )?(cold sweat|knot in (his|her|their) stomach)|'
    r'breath (caught|hitched|snagged)|heart (hammer|pound|thunder|stutter)\w*|'
    r'something (cold|hot) (settled|bloomed|uncoiled)|pulse (quicken|race)\w*|'
    r'blood (ran cold|roared)|(his|her|their) skin (prickled|crawled))\b')

NAMED_EMOTION = (
    r'\b(was|were|felt|seemed|got|looked) (very |quite |a little |so |completely )?'
    r'(afraid|scared|angry|furious|sad|happy|ashamed|embarrassed|jealous|lonely|'
    r'anxious|guilty|proud|relieved|bored|disappointed|grateful|resentful|content)\b')

SMELL = (r'\b(smell\w*|scent\w*|odou?r|reek\w*|aroma|fragranc\w*|stank|stunk|'
         r'whiff of|sme[lt]{2} of)\b')

TIME_JUMP = (
    r'\b(years? (earlier|later|before|after)|months? (earlier|later)|'
    r'(back )?in (19|20)\d\d|the (summer|winter|spring|autumn|fall|year) (before|after)|'
    r'(long )?before (any of )?(this|that)|(he|she|they|I) would (later|never)|'
    r'decades? (earlier|later)|when (he|she|they|I) was (a child|young|\w+teen|\d+)|'
    r'that had been|it would be (years|months|weeks))\b')

SUBPLOT = (r'(^\s*(\*\s*){3,}\s*$|^\s*(-\s*){3,}\s*$|^\s*#{1,6}\s|'
           r'\b(meanwhile|elsewhere|across town|at the same time,|in another)\b)')

LOOSE_END = (
    r'\b(never (did )?(find out|learn of|come back|return|reappear\w*)|'
    r'no one ever (knew|explained|found|asked|answered)|'
    r'(he|she|they) never (told|mentioned) (him|her|them|anyone)|'
    r'(was|were) never (found|explained|resolved|answered|spoken of)|'
    r'nobody (ever )?(knew|could say|explained|found out))\b')

NAMED_REFERENCE = re.compile(
    r'("[^"]{2,60}"|\u201c[^\u201d]{2,60}\u201d)\s*(by|,)\s*[A-Z]|'
    r'\b(by|read|reading|quoting|quoted|wrote|written by|directed by|painted by|'
    r'published (by|in)|according to)\s+[A-Z][a-z]+\s+[A-Z][a-z]+\b|'
    r"\b[A-Z][a-z]+('s)? (novel|poem|album|essay|paper|report|study|film)\b")

READER_ADDRESS = (
    r'\b(dear reader|you may (recall|remember|wonder|be wondering)|'
    r'(as )?you (can )?(see|know|might imagine)|reader,|'
    r'I should (say|admit|explain)|let me (tell you|be clear)|'
    r'if you have ever)\b')

PHIL_DIALOGUE = (
    r'["\u201c][^"\u201d]{0,200}\b(what (is|are) \w+,? really|the nature of|'
    r'what it means to be|meaning of (it all|life)|we are all|'
    r'do you ever (wonder|think)|is anything (ever )?really)\b')

SETTING_MIRROR = (
    r'\b(sky|rain|light|wind|air|room|city|house|silence)\b[^.!?]{0,50}\b'
    r'(seemed to|as if it|as though it|mirror\w*|echo\w*|match\w* (his|her|their) mood)\b')

INTERNAL_RESOLUTION = (
    r'\b(understood|accepted|reali[sz]ed|made (his|her|their) peace|forgave|'
    r'came to terms|at last knew|finally saw|let (it|him|her|them) go|'
    r'was (at last |finally )?(at peace|ready|whole))\b')

EPILOGUE = (r'\b(years later|in the years that followed|long after|epilogue|'
            r'and so,|in the end,)\b')

GOSSIP = (r'\b(rumou?rs?|gossip\w*|word (spread|got around)|people said|'
          r'they say|the story went|whispers? (about|that))\b')

BLEAK = (r'\b(bleak|grim|oppressive|derelict|rotting|ash|soot|'
         r'grey|gray|damp|crumbling|desolate|ruined|decaying)\b')

# Physical description of a person, for the character-introduction check.
# AI introduces the central character by external description 52% of the time
# against 30% for humans; introducing them in dialogue is the single sharpest
# human fingerprint in the study (uniqueness ratio 21.4).
EXTERNAL_DESC = (
    r'\b((his|her|their) (hair|eyes|face|hands|skin|shoulders|jaw|mouth)|'
    r'(was|were) (a )?(tall|short|thin|slight|heavy|broad|slender|stocky|lean)|'
    r'wore (a|an|the|his|her|their)|dressed in|in (his|her|their) (fifties|sixties|'
    r'forties|thirties|twenties)|(a|the) (tall|short|thin|old|young|grey|gray)[- ]?'
    r'(haired |eyed )?(man|woman|girl|boy|figure))\b')

# Environmental and ecological emphasis: AI 3.21 vs human 2.83 on a 1-5 scale.
NATURE = (r'\b(trees?|forest|river|sky|wind|rain|snow|sun(light|set|rise)?|moon|'
          r'grass|field|leaves|birds?|ocean|sea|mountains?|storm|clouds?|earth|'
          r'soil|roots?|branches|frost|mist|fog)\b')

# Claude house habits: epilogue/flash-forward endings, and the absence of dreams
# or visions as temporal distortion.
DREAM = r'\b(dream(ed|s|t|ing)?|nightmare|vision|hallucinat\w+)\b'
RETROSPECT = (r'\b(years later|looking back|(all )?these years (later|on)|'
              r'that was (years|decades) ago|I still (think|remember)|'
              r'it was (years|decades) before)\b')
IN_MEDIAS = r'^\s*(?:#+\s*)?["\u201c]|^\s*\w+ (was already|had already|ran|shouted|hit)\b'

# Non-fiction equivalents of the fiction findings. Vague allusion becomes the
# unnamed authority; philosophical dialogue becomes ceremony before an ordinary
# point; the missing subplot becomes an argument with no counter-case.
NF_VAGUE = (r'\b(studies show|research (shows|suggests|indicates)|industry reports?|'
            r'experts? (argue|believe|say|agree)|it is (widely )?(believed|known|understood)|'
            r'many (companies|teams|organi[sz]ations) (find|report|struggle)|'
            r'some (critics|observers|analysts)|data (shows|suggests) that)\b')

NF_CEREMONY = (r'\b(the real question is|at its core|what really matters|'
               r'fundamentally,|in reality,|the (simple |hard )?truth is|'
               r'it is worth (asking|noting)|make no mistake)\b')

NF_COUNTER = (r'\b(however|although|though|but |that said|even so|on the other hand|'
              r'the (catch|trade.?off|objection|exception)|critics|the risk is|'
              r'this (breaks|fails|does not work) (when|if)|unless)\b')


# The four core features with the largest gaps that no regex can see. Three are
# in the study's core set and the fourth is the highest-importance fingerprint
# feature of any source. A draft that clears the scan and fails these has been
# proofread, not rewritten. Full battery in references/narrative-features.md.
_HAND_CHECKS = [
    'Emotional expression: labels, embodied metaphor, behaviour, or ambiguous? '
    '(embodied AI 81% / human 38%; explicit labels human 29% / AI 8%)',
    'Causal chain continuity, inciting incident to ending, 1-5? (AI 4.20 / human 3.92)',
    'Does a revelation force a reread of earlier scenes, 1-5? (human 3.28 / AI 2.95)',
    'Moral polarity toward the protagonist: clear or ambivalent? '
    '(ambivalent human 59% / AI 38%)',
    'Does event intensity escalate across the piece? '
    '(flat escalation is the strongest Claude fingerprint in the study)',
    'Who resolves it, and is the resolution internal or external? '
    '(protagonist choice AI 69% / human 46%; internal AI 47% / human 27%)',
]

_HAND_CHECKS_NF = [
    'Does the piece explain its own point anywhere? Cut that.',
    'Is there a single unbroken argument line, with no objection and no dependency?',
    'Does every section resolve, or is one question left genuinely open?',
    'Does it name real sources and tools, or only allude to them? Never invent one.',
    'Is the outline the modal one for this topic, or the third option?',
]


def _looks_like_fiction(t):
    """Dialogue, speech tags, past-tense narration, third person, no doc furniture.

    Weighted rather than all-or-nothing: plenty of short fiction has one line of
    dialogue and plenty of blog posts have none, so no single signal decides it.
    """
    words = max(1, len(t.split()))
    dialogue = len(re.findall(r'["\u201c][^"\u201d]{10,}["\u201d]', t))
    tags = len(re.findall(r'\b(said|asked|replied|whispered|shouted|murmured|'
                          r'muttered|answered)\b', t, re.I))
    third = len(re.findall(r'\b(he|she|they|him|her)\b', t, re.I)) / words
    past = len(re.findall(r'\b(was|were|had|went|looked|turned|walked|stood|sat|'
                          r'took|came|felt|knew|watched)\b', t, re.I)) / words
    # Documentation and marketing furniture: headings, bullets, links, CTAs.
    doc = len(re.findall(r'(^\s*[-*\u2022]\s|^\s*#{1,6}\s|\bhttps?://|'
                         r'\b(click|sign up|contact us|our (team|clients|services)|'
                         r'we (offer|provide|help)|solutions?|pricing)\b)',
                         t, re.I | re.M)) / words

    v = 0.0
    v += min(dialogue, 4) * 0.8
    v += min(tags, 5) * 0.6
    v += 25 * third
    v += 20 * past
    v -= 200 * doc
    return v >= 3.0


def narrative_scan(text, mode=None):
    """Discourse-level report. Separate 0-100, never folded into the register score."""
    t = (text or '').strip()
    t = re.sub(r'```.*?```', ' ', t, flags=re.S)
    if not t:
        return {'discourse_score': 0, 'mode': 'unknown', 'flags': ['empty'],
                'signals': [], 'warnings': [], 'metrics': {}}

    words = [w for w in t.split() if w]
    n = len(words) or 1
    per_k = lambda h: h / n * 1000

    if mode is None:
        mode = 'fiction' if _looks_like_fiction(t) else 'nonfiction'
    fiction = mode == 'fiction'

    warnings = []
    if n < 250:
        warnings.append('short_sample: discourse features need roughly 250+ words')
    warnings.append('heuristic_layer: causal tightness, escalation and voice '
                    'uniformity are hand checks, see the discourse-layer reference')

    tail = ' '.join(words[int(n * 0.85):])
    head = ' '.join(words[:max(30, int(n * 0.10))])

    hits = {k: len(re.findall(v, t, re.I | re.M)) for k, v in {
        'theme': THEME_STATED, 'vague': VAGUE_ALLUSION, 'somatic': SOMATIC,
        'emotion': NAMED_EMOTION, 'smell': SMELL, 'jump': TIME_JUMP,
        'subplot': SUBPLOT, 'loose': LOOSE_END,
        'address': READER_ADDRESS, 'phil': PHIL_DIALOGUE, 'mirror': SETTING_MIRROR,
        'epilogue': EPILOGUE, 'gossip': GOSSIP, 'bleak': BLEAK}.items()}
    hits['ref'] = len(NAMED_REFERENCE.findall(t))
    hits['resolve_tail'] = len(re.findall(INTERNAL_RESOLUTION, tail, re.I))
    hits['dream'] = len(re.findall(DREAM, t, re.I))
    hits['retro'] = len(re.findall(RETROSPECT, t, re.I))
    hits['nature'] = len(re.findall(NATURE, t, re.I))
    # Character introduction and opening grounding are judged on the opening only.
    hits['extdesc_open'] = len(re.findall(EXTERNAL_DESC, head, re.I))
    # Dialogue-to-narration proportion: human 2.95 vs AI 2.70 on a 1-5 scale.
    dialogue_chars = sum(len(m) for m in
                         re.findall(r'["\u201c][^"\u201d]{4,}["\u201d]', t))
    hits['dialogue_pct'] = round(100.0 * dialogue_chars / max(1, len(t)), 1)

    s, flags = 100, []

    # AI states the theme 77% of the time vs 52% for humans. Rate, not instance:
    # one is ordinary, a habit is the tell.
    if hits['theme'] >= 2 or (hits['theme'] and n < 600):
        s -= 18; flags.append('theme_stated:%d' % hits['theme'])
    # Vague allusion 72% vs 50%; specific named references 24% vs 47%.
    if hits['vague'] >= 1:
        s -= 12; flags.append('vague_allusion:%d' % hits['vague'])
    if not fiction:
        nf_vague = len(re.findall(NF_VAGUE, t, re.I))
        nf_cer = len(re.findall(NF_CEREMONY, t, re.I))
        nf_cnt = len(re.findall(NF_COUNTER, t, re.I))
        if nf_vague >= 1:
            s -= 15; flags.append('unnamed_authority:%d' % nf_vague)
        if nf_cer >= 2:
            s -= 12; flags.append('authority_ceremony:%d' % nf_cer)
        elif nf_cer == 1:
            s -= 6; flags.append('authority_ceremony:1')
        if nf_cnt == 0 and n >= 300:
            s -= 15; flags.append('no_counter_case')
    if hits['ref'] == 0 and n >= 400:
        s -= 12; flags.append('no_named_reference')
    # Internal understanding or acceptance as the resolution: 47% vs 27%.
    if hits['resolve_tail'] >= 2:
        s -= 15; flags.append('internal_resolution:%d' % hits['resolve_tail'])

    if fiction:
        # Emotion as physical sensation 81% vs 38%; explicit labels 8% vs 29%.
        # The tell is doing the first instead of ever doing the second.
        if per_k(hits['somatic']) >= 2.0 and hits['emotion'] == 0:
            s -= 20; flags.append('somatic_emotion_stack:%d' % hits['somatic'])
        elif per_k(hits['somatic']) >= 3.5:
            s -= 12; flags.append('somatic_density:%d' % hits['somatic'])
        if hits['emotion'] == 0 and n >= 400:
            s -= 12; flags.append('no_named_emotion')
        if per_k(hits['smell']) >= 1.5:
            s -= 10; flags.append('smell_density:%d' % hits['smell'])
        # 79% of AI stories have no subplots at all, vs 57% of human stories.
        if hits['jump'] == 0 and hits['subplot'] == 0 and n >= 600:
            s -= 18; flags.append('linear_only')
        elif hits['jump'] == 0 and n >= 600:
            s -= 8; flags.append('no_time_jump')
        # Dialogue as philosophical debate 59% vs 34%.
        if hits['phil'] >= 1:
            s -= 12; flags.append('philosophical_dialogue:%d' % hits['phil'])
        if hits['mirror'] >= 2:
            s -= 10; flags.append('setting_as_mirror:%d' % hits['mirror'])
        # Fourth wall 39% vs 67%; direct address 7% vs 28%.
        if hits['address'] == 0 and n >= 600:
            s -= 8; flags.append('no_reader_address')
        # Character Introduction -> external description: AI 52% vs human 30%.
        if hits['extdesc_open'] >= 2 and hits['dialogue_pct'] < 5:
            s -= 10; flags.append('external_description_intro:%d' % hits['extdesc_open'])
        # Dialogue-to-Narration Proportion, and Location Variety Scope's proxy.
        if hits['dialogue_pct'] < 3.0 and n >= 600:
            s -= 10; flags.append('low_dialogue:%.1f%%' % hits['dialogue_pct'])
        # Environmental & Ecological Emphasis: AI 3.21 vs human 2.83.
        if per_k(hits['nature']) >= 12.0:
            s -= 8; flags.append('environmental_emphasis:%d' % hits['nature'])

    penalty = 100 - s
    if len(flags) == 1:
        penalty *= 0.5
    elif len(flags) == 2:
        penalty *= 0.8
    elif len(flags) >= 4:
        penalty *= 1.15
    s = 100 - penalty

    credit, signals = 0, []
    for cond, pts, name in (
            (fiction and hits['dialogue_pct'] >= 12.0, 6, 'dialogue_present'),
            (hits['jump'] >= 2, 8, 'nonlinear_time'),
            (hits['subplot'] >= 1, 6, 'subplot_or_break'),
            (hits['loose'] >= 1, 8, 'loose_end'),
            (hits['ref'] >= 1, 8, 'named_reference'),
            (hits['emotion'] >= 1, 6, 'named_emotion'),
            (hits['address'] >= 1, 6, 'reader_address')):
        if cond:
            credit += pts; signals.append(name)
    s = max(0, min(100, round(s + credit, 1)))

    # House habits worth stripping. Informational only: model confusion is high
    # and nothing here identifies an author. See the fingerprint table.
    fp = []
    if not fiction:
        hits['epilogue'] = hits['gossip'] = hits['bleak'] = 0
    if hits['epilogue'] >= 1 and hits['jump'] >= 1:
        fp.append('epilogue_coda (Claude habit: ending temporal scope)')
    if fiction and n >= 600 and hits['dream'] == 0:
        fp.append('no_dream_or_vision (Claude habit)')
    if hits['retro'] >= 2:
        fp.append('distant_retrospective_frame (GPT habit)')
    if hits['gossip'] >= 3 and per_k(hits['gossip']) >= 1.0:
        fp.append('gossip_plot (GPT habit)')
    if hits['bleak'] >= 4 and per_k(hits['bleak']) >= 3.0:
        fp.append('bleak_setting (Gemini habit)')
    head_c = len(re.findall(r'(?!^)\b[A-Z][a-z]{2,}\b|\b\d{4}\b', head))
    if fiction and n >= 600 and head_c / max(1, len(head.split())) > 2.5 * (
            len(re.findall(r'(?!^)\b[A-Z][a-z]{2,}\b|\b\d{4}\b', t)) / n):
        fp.append('front_loaded_context (DeepSeek habit)')

    return {'discourse_score': s, 'mode': mode, 'flags': flags,
            'signals': signals, 'fingerprints': fp, 'warnings': warnings,
            'metrics': {'words': n, 'named_emotions': hits['emotion'],
                        'somatic': hits['somatic'], 'smell': hits['smell'],
                        'time_jumps': hits['jump'], 'named_refs': hits['ref'],
                        'theme_statements': hits['theme'],
                        'dialogue_pct': hits['dialogue_pct'],
                        'nature_words': hits['nature']},
            'hand_checks': _HAND_CHECKS if fiction else _HAND_CHECKS_NF}


# --------------------------------------------------------------------------
# 6. CLI
# --------------------------------------------------------------------------

def _report_narrative(d, as_json):
    if as_json:
        print(json.dumps(d, indent=2))
        return
    print('discourse  %s/100  %s  (%s mode)'
          % (d['discourse_score'],
             'PASS' if d['discourse_score'] >= 70 else 'REWRITE', d['mode']))
    print('flags      %s' % (', '.join(d['flags']) or 'clean'))
    print('signals    %s' % (', '.join(d['signals']) or 'none'))
    if d.get('fingerprints'):
        print('house      %s' % ', '.join(d['fingerprints']))
    for w in d.get('warnings', []):
        print('WARN       %s' % w)
    print('hand checks (the script cannot see these):')
    for q in d.get('hand_checks', []):
        print('  - %s' % q)


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    g = p.add_mutually_exclusive_group()
    g.add_argument('--check', metavar='FILE', help='report tells, change nothing')
    g.add_argument('--fix', metavar='FILE', help='apply deterministic rewrites')
    p.add_argument('--narrative', nargs='?', const=True, metavar='FILE',
                   help='discourse-layer report; alone, or alongside --check for both')
    p.add_argument('-o', '--out', help='write output to FILE instead of stdout')
    p.add_argument('--json', action='store_true', help='machine-readable report')
    p.add_argument('--hook', action='store_true', help='score as an opening line')
    p.add_argument('--no-contractions', action='store_true',
                   help='force formal register (headlines, legal, academic)')
    p.add_argument('--contractions', action='store_true',
                   help='force contractions even if the text reads as formal')
    p.add_argument('--fiction', action='store_true', help='force fiction mode')
    p.add_argument('--nonfiction', action='store_true', help='force non-fiction mode')
    a = p.parse_args()

    narr_path = a.narrative if isinstance(a.narrative, str) else None
    path = a.check or a.fix or narr_path
    if not path:
        p.error('one of --check, --fix or --narrative is required')
    text = sys.stdin.read() if path == '-' else open(path, encoding='utf-8').read()

    if a.fix:
        want = None
        if a.no_contractions:
            want = False
        elif a.contractions:
            want = True
        out, log = fix(text, contractions=want)
        if a.out:
            open(a.out, 'w', encoding='utf-8').write(out)
            print('wrote %s' % a.out, file=sys.stderr)
        else:
            sys.stdout.write(out)
        print('changes: %s' % (json.dumps(log) if log else 'none'), file=sys.stderr)
        return 0

    mode = 'fiction' if a.fiction else ('nonfiction' if a.nonfiction else None)

    if not a.check:
        d = narrative_scan(text, mode=mode)
        _report_narrative(d, a.json)
        return 0 if d['discourse_score'] >= 70 else 1

    r = score(text, is_hook=a.hook)
    if a.narrative:
        r['narrative'] = narrative_scan(text, mode=mode)
    if a.json:
        print(json.dumps(r, indent=2))
    else:
        print('score  %s/100  %s' % (r['score'], 'PASS' if r['score'] >= 70 else 'REWRITE'))
        print('flags  %s' % (', '.join(r['flags']) or 'clean'))
        for w in r.get('warnings', []):
            print('WARN   %s' % w)
        m = r['metrics']
        print('rhythm %d sentences, sd %.2f, lengths %s'
              % (m.get('sentences', 0), m.get('sentence_sd', 0), m.get('sentence_lengths', [])))
        if 'narrative' in r:
            print()
            _report_narrative(r['narrative'], False)
    worst = r['score']
    if 'narrative' in r:
        worst = min(worst, r['narrative']['discourse_score'])
    return 0 if worst >= 70 else 1


if __name__ == '__main__':
    sys.exit(main())
