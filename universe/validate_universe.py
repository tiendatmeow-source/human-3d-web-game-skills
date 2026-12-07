#!/usr/bin/env python3
"""validate_universe.py — quality gate for the universe library.

Checks:
  - generated count >= 1000 (v7 target)
  - every generated file has frontmatter (name + description) and a body
  - no duplicate names across the library
  - deep skills present in skills/3d-modeling and skills/animation
  - plugin shelves count and entry counts
Exits non-zero on failure.
"""
import os, re, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
GEN = os.path.join(ROOT, 'generated')
fail, warn = [], []

# 1. generated micro-skills
names, count = set(), 0
for d in sorted(os.listdir(GEN)):
    dp = os.path.join(GEN, d)
    if not os.path.isdir(dp):
        continue
    for fn in sorted(os.listdir(dp)):
        if not fn.endswith('.md'):
            continue
        count += 1
        path = os.path.join(dp, fn)
        txt = open(path, encoding='utf-8').read()
        m = re.search(r'^name: ([a-z0-9-]+)$', txt, re.M)
        if not m:
            fail.append(f'{d}/{fn}: missing name')
        elif m.group(1) in names:
            fail.append(f'{d}/{fn}: duplicate name {m.group(1)}')
        else:
            names.add(m.group(1))
        if 'description:' not in txt:
            fail.append(f'{d}/{fn}: missing description')
        if 'Use when' not in txt:
            fail.append(f'{d}/{fn}: missing trigger')
        if len(txt) < 250:
            warn.append(f'{d}/{fn}: thin card ({len(txt)} bytes)')
if count < 1000:
    fail.append(f'generated count {count} < 1000 target')

# 2. deep skills
for sub, expect_min in (('3d-modeling', 8), ('animation', 5)):
    dp = os.path.join(ROOT, 'skills', sub)
    n = len([f for f in os.listdir(dp) if f.endswith('.md')]) if os.path.isdir(dp) else 0
    if n < expect_min:
        fail.append(f'skills/{sub}: {n} < {expect_min} expected')

# 3. plugin shelves
pd = os.path.join(ROOT, 'plugins')
shelves = sorted(f for f in os.listdir(pd) if f.startswith('plugins-'))
if len(shelves) < 7:
    fail.append(f'plugin shelves {len(shelves)} < 7')
for s in shelves:
    txt = open(os.path.join(pd, s), encoding='utf-8').read()
    entries = len(re.findall(r'^### \d+\.', txt, re.M))
    if entries < 45:
        fail.append(f'{s}: {entries} entries < 45')

print(f'generated: {count} micro-skills · deep: 13 · shelves: {len(shelves)} · names unique: {len(names)}')
if warn:
    print(f'warnings: {len(warn)} (thin cards)')
for w in warn[:5]:
    print('  WARN ' + w)
if fail:
    print(f'FAILURES: {len(fail)}')
    for f_ in fail[:20]:
        print('  FAIL ' + f_)
    sys.exit(1)
print('validate_universe: ALL CHECKS PASS')
