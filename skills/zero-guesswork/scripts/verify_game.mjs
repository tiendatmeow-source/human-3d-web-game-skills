#!/usr/bin/env node
/**
 * verify_game.mjs — Playwright verification driver (zero-guesswork, human-3d-web-game-skills)
 *
 * Opens the REAL game in Chromium, captures console errors/warnings + page errors,
 * takes desktop and mobile screenshots, runs a canvas non-blank heuristic, and
 * exits non-zero on any error (or on warnings with --fail-on-warn).
 *
 * Usage:
 *   node verify_game.mjs <url> [--out qa] [--fail-on-warn] [--wait 3]
 *                              [--desktop-only] [--mobile-only] [--json]
 *
 * Requires: npm i -D playwright && npx playwright install chromium
 */
import { createRequire } from 'node:module';
import fs from 'node:fs';
import path from 'node:path';

// Resolve playwright from the pack's tree OR the game project's (cwd) — either works.
const requireFrom = (base) => createRequire(path.join(base, 'index.js'));
let chromium;
try {
  ({ chromium } = requireFrom(import.meta.url)('playwright'));
} catch {
  try {
    ({ chromium } = requireFrom(process.cwd())('playwright'));
  } catch {
    console.error('verify_game: playwright not found. Install it: npm i -D playwright && npx playwright install chromium');
    process.exit(2);
  }
}

const args = process.argv.slice(2);
const url = args.find((a) => !a.startsWith('--'));
if (!url) {
  console.error('usage: node verify_game.mjs <url> [--out qa] [--fail-on-warn] [--wait 3] [--desktop-only] [--mobile-only] [--json]');
  process.exit(2);
}
const opt = (name) => args.includes(`--${name}`);
const val = (name, dflt) => {
  const i = args.indexOf(`--${name}`);
  return i >= 0 && args[i + 1] ? args[i + 1] : dflt;
};
const outDir = path.resolve(val('out', 'qa'));
const waitSec = Number(val('wait', '2'));
const failOnWarn = opt('fail-on-warn');
const asJson = opt('json');
fs.mkdirSync(outDir, { recursive: true });

const VIEWPORTS = [];
if (!opt('mobile-only')) VIEWPORTS.push({ name: 'desktop', width: 1280, height: 800, mobile: false });
if (!opt('desktop-only')) VIEWPORTS.push({ name: 'mobile', width: 390, height: 844, mobile: true });

const report = { url, startedAt: new Date().toISOString(), viewports: [], console: [], pageErrors: [], failedRequests: [] };
const browser = await chromium.launch();

for (const vp of VIEWPORTS) {
  const context = await browser.newContext({
    viewport: { width: vp.width, height: vp.height },
    deviceScaleFactor: vp.mobile ? 2 : 1,
    hasTouch: vp.mobile,
    isMobile: vp.mobile,
  });
  const page = await context.newPage();
  page.on('console', (msg) => {
    const type = msg.type();
    if (type === 'error' || type === 'warning') {
      report.console.push({ viewport: vp.name, type, text: msg.text().slice(0, 500) });
    }
  });
  page.on('pageerror', (err) => report.pageErrors.push({ viewport: vp.name, text: String(err).slice(0, 500) }));
  page.on('requestfailed', (req) =>
    report.failedRequests.push({ viewport: vp.name, url: req.url().slice(0, 200), reason: req.failure()?.errorText || 'unknown' })
  );

  let navError = null;
  try {
    await page.goto(url, { waitUntil: 'load', timeout: 30000 });
    await page.waitForTimeout(waitSec * 1000);
  } catch (e) {
    navError = String(e);
  }

  const shot = path.join(outDir, `${vp.name}.png`);
  await page.screenshot({ path: shot, fullPage: false }).catch(() => {});

  // canvas non-blank heuristic: element screenshot size + byte diversity
  let canvasCheck = { present: false, nonBlank: null, note: '' };
  try {
    const canvas = page.locator('canvas').first();
    const count = await page.locator('canvas').count();
    if (count > 0) {
      const buf = await canvas.screenshot();
      const uniq = new Set(buf).size; // unique byte values in PNG buffer
      const estColors = Math.min(1, uniq / 200);
      canvasCheck = {
        present: true,
        nonBlank: buf.length > 5000 && estColors > 0.15,
        note: `pngBytes=${buf.length}, uniqueByteValues=${uniq}`,
      };
    }
  } catch (e) {
    canvasCheck.note = `canvas check failed: ${String(e).slice(0, 120)}`;
  }

  report.viewports.push({
    name: vp.name,
    size: `${vp.width}x${vp.height}`,
    screenshot: shot,
    navError,
    canvas: canvasCheck,
  });
  await context.close();
}
await browser.close();

report.finishedAt = new Date().toISOString();
report.totals = {
  consoleErrors: report.console.filter((c) => c.type === 'error').length,
  consoleWarnings: report.console.filter((c) => c.type === 'warning').length,
  pageErrors: report.pageErrors.length,
  failedRequests: report.failedRequests.length,
};
fs.writeFileSync(path.join(outDir, 'report.json'), JSON.stringify(report, null, 2));

if (asJson) console.log(JSON.stringify(report, null, 2));
else {
  console.log(`verify_game: ${url}`);
  for (const v of report.viewports) {
    console.log(`  [${v.name}] shot: ${v.screenshot}`);
    console.log(`  [${v.name}] canvas: ${v.canvas.present ? (v.canvas.nonBlank ? 'non-blank OK' : 'BLANK!') : 'no canvas'} (${v.canvas.note})`);
    if (v.navError) console.log(`  [${v.name}] NAV ERROR: ${v.navError}`);
  }
  for (const c of report.console) console.log(`  console.${c.type}: ${c.text}`);
  for (const e of report.pageErrors) console.log(`  pageerror: ${e.text}`);
  for (const r of report.failedRequests) console.log(`  requestfailed: ${r.url} (${r.reason})`);
  console.log(`totals: ${report.totals.consoleErrors} errors, ${report.totals.consoleWarnings} warnings, ${report.totals.pageErrors} page errors, ${report.totals.failedRequests} failed requests`);
  console.log(`report: ${path.join(outDir, 'report.json')} — READ THE SCREENSHOTS before trusting anything.`);
}

const bad = report.totals.consoleErrors + report.totals.pageErrors > 0 ||
  report.viewports.some((v) => v.navError) ||
  (failOnWarn && report.totals.consoleWarnings > 0);
process.exit(bad ? 1 : 0);
