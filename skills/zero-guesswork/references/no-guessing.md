# Never guess — verification habits that replace guessing

Guessing is fast once and expensive forever. These habits make "I think so" rare.

## 1. Verify APIs against the installed version

```bash
# does this symbol exist in the installed package?
grep -rn "class Timer" node_modules/three/src/ | head
node -e "const t=require('three'); console.log(typeof t.Timer)"
cat node_modules/three/package.json | grep '"version"'
```

- Pin versions in the project note; when docs and installed code disagree, the
  installed code wins.
- TypeScript users: let `tsc` verify — if the type does not exist, it does not exist.
- Never copy an API from memory of a tutorial written for another major version.

## 2. Verify project facts by reading, not recalling

| Temptation | Instead |
| --- | --- |
| "The config probably lives in game.config.ts" | `find src -name "*config*"` |
| "The level registry surely has 3 levels" | read `src/levels/index.ts` |
| "We already dispose textures in cleanup" | read the unmount code |
| "The test passed before" | re-run it |

## 3. Read errors completely

- The first line says what failed; the stack says where; the **cause** is often in
  the second or third frame, or in a "caused by" section.
- Reproduce once yourself before fixing. A fix for a guessed cause is a second bug.
- Keep the exact error text in the report when you fix it.

## 4. Ask when the answer changes the outcome

Use the ask_user tool when:
- The game type, art direction, or core verb is genuinely ambiguous.
- Two reasonable interpretations produce different games.
- A destructive choice appears (overwrite content, delete working systems).

Decide silently (and say so in one line) only for small stylistic details.

## 5. Never fabricate results

- "Tests pass" only after running them. "Screenshot looks good" only after reading
  the image. "Performance is fine" only after a measurement.
- If you could not run something, write "not verified: <reason>" in the report.
  Honest gaps build trust; smooth lies destroy it.

## 6. External facts need sources

Search and cite for anything outside the project (library releases, store rules,
prices, dates). If unverifiable, mark uncertain and proceed carefully.

## 7. The 30-second rule

A verification that takes ≤ 30 seconds (grep, run the script, open the file) is
ALWAYS cheaper than a confident guess. Do the 30-second check. Every time.
