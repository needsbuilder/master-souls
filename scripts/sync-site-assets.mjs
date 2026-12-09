#!/usr/bin/env node
/**
 * Sync showcase PNGs, all 10 skill visual reference plates, and live HTML demos
 * into site/ so GitHub Pages can deploy ./site as a 100% self-contained directory.
 */

import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const ROOT = path.resolve(__dirname, '..');

const SITE_ASSETS = path.join(ROOT, 'site', 'assets');
const SITE_DEMOS = path.join(ROOT, 'site', 'demos');

const IMAGE_COPIES = [
  // One Prompt, Three Worlds (NotePulse Korean Investor Deck)
  ['showcase/experiments/exp1-korean-deck/baseline-s2.png', 'exp1-baseline.png'],
  ['showcase/experiments/exp1-korean-deck/steve-jobs-s2.png', 'exp1-jobs.png'],
  ['showcase/experiments/exp1-korean-deck/mckinsey-s2.png', 'exp1-mckinsey.png'],

  // Korean Executive Chart Report (Dual-Axis vs Tufte)
  ['showcase/experiments/exp3-korean-chart/baseline.png', 'exp3-baseline.png'],
  ['showcase/experiments/exp3-korean-chart/tufte.png', 'exp3-tufte.png'],

  // 5 Flagship Visual & Document A/B Benchmarks
  ['showcase/assets/dieter-rams-ui-baseline.png', 'rams-baseline.png'],
  ['showcase/assets/dieter-rams-ui-with-skill.png', 'rams-after.png'],
  ['showcase/assets/steve-jobs-keynote-baseline.png', 'jobs-baseline.png'],
  ['showcase/assets/steve-jobs-keynote-with-skill.png', 'jobs-after.png'],
  ['showcase/assets/mckinsey-deck-baseline.png', 'mckinsey-baseline.png'],
  ['showcase/assets/mckinsey-deck-with-skill.png', 'mckinsey-after.png'],
  ['showcase/assets/amazon-6pager-baseline.png', 'amazon-baseline.png'],
  ['showcase/assets/amazon-6pager-with-skill.png', 'amazon-after.png'],
  ['showcase/assets/edward-tufte-charts-baseline.png', 'tufte-baseline.png'],
  ['showcase/assets/edward-tufte-charts-with-skill.png', 'tufte-after.png'],

  // 5 Text, Video & Strategy Diff Cards
  ['showcase/assets/mrbeast-retention-script-diff.png', 'mrbeast-diff.png'],
  ['showcase/assets/pixar-story-spine-diff.png', 'pixar-diff.png'],
  ['showcase/assets/david-ogilvy-copy-diff.png', 'ogilvy-diff.png'],
  ['showcase/assets/april-dunford-positioning-diff.png', 'dunford-diff.png'],
  ['showcase/assets/paul-graham-essay-diff.png', 'pg-diff.png'],
];

const SKILLS = [
  'steve-jobs-keynote',
  'mckinsey-deck',
  'david-ogilvy-copy',
  'april-dunford-positioning',
  'mrbeast-retention-script',
  'pixar-story-spine',
  'amazon-6pager',
  'paul-graham-essay',
  'dieter-rams-ui',
  'edward-tufte-charts',
];

for (const skill of SKILLS) {
  IMAGE_COPIES.push([`skills/${skill}/assets/reference-sheet.png`, `ref-${skill}.png`]);
}

const DEMO_COPIES = [
  ['showcase/experiments/exp1-korean-deck/baseline.html', 'notepulse-baseline.html'],
  ['showcase/experiments/exp1-korean-deck/steve-jobs.html', 'notepulse-jobs.html'],
  ['showcase/experiments/exp1-korean-deck/mckinsey.html', 'notepulse-mckinsey.html'],
  ['showcase/benchmarks/dieter-rams-ui/baseline.html', 'rams-baseline.html'],
  ['showcase/benchmarks/dieter-rams-ui/with-skill.html', 'rams-after.html'],
  ['showcase/experiments/exp3-korean-chart/baseline.html', 'tufte-korean-baseline.html'],
  ['showcase/experiments/exp3-korean-chart/tufte.html', 'tufte-korean-after.html'],
  ['showcase/benchmarks/amazon-6pager/with-skill.html', 'amazon-6pager-after.html'],
];

fs.mkdirSync(SITE_ASSETS, { recursive: true });
fs.mkdirSync(SITE_DEMOS, { recursive: true });

let missing = 0;

function verifyAndCopyBinary(relSrc, destDir, destName) {
  const srcPath = path.join(ROOT, relSrc);
  const destPath = path.join(destDir, destName);
  if (!fs.existsSync(srcPath)) {
    console.error(`[MISSING] ${relSrc}`);
    missing += 1;
    return;
  }
  fs.copyFileSync(srcPath, destPath);
}

function verifyAndCopyDemoHtml(relSrc, destDir, destName) {
  const srcPath = path.join(ROOT, relSrc);
  const destPath = path.join(destDir, destName);
  if (!fs.existsSync(srcPath)) {
    console.error(`[MISSING] ${relSrc}`);
    missing += 1;
    return;
  }
  // Remove local-machine file:// font fallbacks so GitHub Pages browsers never log blocked local resource errors.
  const raw = fs.readFileSync(srcPath, 'utf8');
  const cleaned = raw.replace(/,\s*\n?\s*url\("file:\/\/\/[^"]+"\)\s*format\("[^"]+"\)/g, '');
  fs.writeFileSync(destPath, cleaned, 'utf8');
}

for (const [relSrc, destName] of IMAGE_COPIES) {
  verifyAndCopyBinary(relSrc, SITE_ASSETS, destName);
}

for (const [relSrc, destName] of DEMO_COPIES) {
  verifyAndCopyDemoHtml(relSrc, SITE_DEMOS, destName);
}

if (missing > 0) {
  console.error(`\nFailed to sync site assets: ${missing} source file(s) missing.`);
  process.exit(1);
}

console.log(`Synced ${IMAGE_COPIES.length} image assets into site/assets/`);
console.log(`Synced ${DEMO_COPIES.length} live HTML demos into site/demos/`);
