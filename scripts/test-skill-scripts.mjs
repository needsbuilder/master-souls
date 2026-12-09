#!/usr/bin/env node
/**
 * Smoke-test all visual/document skill verification scripts against their bundled golden HTML templates.
 */

import { execFileSync } from 'node:child_process';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const ROOT = path.resolve(__dirname, '..');

const CASES = [
  {
    skill: 'steve-jobs-keynote',
    script: 'skills/steve-jobs-keynote/scripts/check-slide-overflow.mjs',
    target: 'skills/steve-jobs-keynote/assets/keynote-deck-template.html',
  },
  {
    skill: 'mckinsey-deck',
    script: 'skills/mckinsey-deck/scripts/check-deck-structure.mjs',
    target: 'skills/mckinsey-deck/assets/mckinsey-deck-template.html',
  },
  {
    skill: 'amazon-6pager',
    script: 'skills/amazon-6pager/scripts/check-narrative-density.mjs',
    target: 'skills/amazon-6pager/assets/six-pager-template.html',
  },
  {
    skill: 'edward-tufte-charts',
    script: 'skills/edward-tufte-charts/scripts/check-svg-chartjunk.mjs',
    target: 'skills/edward-tufte-charts/assets/tufte-charts-template.html',
  },
];

let failed = 0;
for (const c of CASES) {
  console.log(`\n=== Testing ${c.skill} verifier ===`);
  try {
    const out = execFileSync(process.execPath, [path.join(ROOT, c.script), path.join(ROOT, c.target)], {
      encoding: 'utf8',
    });
    console.log(out.trim());
  } catch (err) {
    failed += 1;
    console.error(`FAILED ${c.skill}:`);
    if (err.stdout) console.error(err.stdout.toString());
    if (err.stderr) console.error(err.stderr.toString());
  }
}

if (failed > 0) {
  console.error(`\n${failed} verifier smoke test(s) failed.`);
  process.exit(1);
}
console.log('\nAll 4 skill verifier scripts passed on their golden HTML templates.');
