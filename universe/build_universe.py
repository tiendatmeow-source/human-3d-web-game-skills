#!/usr/bin/env python3
"""build_universe.py — generate the universe micro-skill library from seed files.

Seed format (universe/seed/*.txt), one skill per line, `|`-separated:
  slug|Title|domain|Knowledge sentence.|param=value;param=value|trigger text

Output: universe/generated/<domain>/<slug>.md (frontmatter + skill card).
Run: python3 build_universe.py   → prints counts per domain and total.
"""
import os, re, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
SEED = os.path.join(ROOT, 'seed')
OUT = os.path.join(ROOT, 'generated')

def slug_ok(s):
    return re.fullmatch(r'[a-z0-9][a-z0-9-]{2,60}', s) is not None

seen = set()
counts, problems = {}, []

for fn in sorted(os.listdir(SEED)):
    if not fn.endswith('.txt'):
        continue
    with open(os.path.join(SEED, fn), encoding='utf-8') as f:
        for ln, raw in enumerate(f, 1):
            line = raw.strip()
            if not line or line.startswith('#'):
                continue
            parts = [p.strip() for p in line.split('|')]
            if len(parts) != 6:
                problems.append(f'{fn}:{ln} — {len(parts)} fields (need 6)')
                continue
            slug, title, domain, know, params, trigger = parts
            if not slug_ok(slug):
                problems.append(f'{fn}:{ln} — bad slug {slug!r}')
                continue
            if slug in seen:
                problems.append(f'{fn}:{ln} — duplicate slug {slug!r}')
                continue
            seen.add(slug)
            # frontmatter description: no angle brackets, includes trigger
            desc = f'{title}. {know} Params: {params}. Use when {trigger}'
            desc = desc.replace('<', '(').replace('>', ')')
            card = (
                '---\n'
                'license: MIT\n'
                f'name: {slug}\n'
                'description: >-\n  '
                + desc.replace('\n', ' ') + '\n'
                '---\n\n'
                f'# {title}\n\n'
                f'{know}\n\n'
                f'**Params:** `{params}`\n\n'
                f'**Use when:** {trigger}\n\n'
                '## Pack integration\n\n'
                'Micro-skill in the `universe/` library (category: '
                f'{domain}). Read alongside its category deep skills and '
                '`game-plugin-library` shelves; verify every application the '
                '`zero-guesswork` way. Seed provenance: curated for '
                'human-3d-web-game-skills v7.\n'
            )
            ddir = os.path.join(OUT, domain)
            os.makedirs(ddir, exist_ok=True)
            with open(os.path.join(ddir, slug + '.md'), 'w', encoding='utf-8') as f:
                f.write(card)
            counts[domain] = counts.get(domain, 0) + 1

total = sum(counts.values())
for d in sorted(counts):
    print(f'  {d}: {counts[d]}')
print(f'total: {total} micro-skills generated')
if problems:
    print(f'PROBLEMS ({len(problems)}):')
    for p in problems[:20]:
        print('  ' + p)
    sys.exit(1)
