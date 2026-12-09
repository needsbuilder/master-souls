#!/usr/bin/env node
/**
 * Run all 10 Master Souls automated verifiers against every A/B benchmark pair
 * (baseline vs with-skill) and print a unified 10/10 scorecard.
 */

import { spawnSync } from 'node:child_process';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const ROOT = path.resolve(__dirname, '..');

const SUITE = [
  { skill: 'steve-jobs-keynote', script: 'skills/steve-jobs-keynote/scripts/check-slide-overflow.mjs', ext: 'html' },
  { skill: 'mckinsey-deck', script: 'skills/mckinsey-deck/scripts/check-deck-structure.mjs', ext: 'html' },
  { skill: 'david-ogilvy-copy', script: 'skills/david-ogilvy-copy/scripts/check-ogilvy-copy.mjs', ext: 'md' },
  { skill: 'april-dunford-positioning', script: 'skills/april-dunford-positioning/scripts/check-positioning-canvas.mjs', ext: 'md' },
  { skill: 'mrbeast-retention-script', script: 'skills/mrbeast-retention-script/scripts/check-retention-script.mjs', ext: 'md' },
  { skill: 'pixar-story-spine', script: 'skills/pixar-story-spine/scripts/check-story-spine.mjs', ext: 'md' },
  { skill: 'amazon-6pager', script: 'skills/amazon-6pager/scripts/check-narrative-density.mjs', ext: 'html' },
  { skill: 'paul-graham-essay', script: 'skills/paul-graham-essay/scripts/check-pg-essay.mjs', ext: 'md' },
  { skill: 'dieter-rams-ui', script: 'skills/dieter-rams-ui/scripts/check-ui-restraint.mjs', ext: 'html' },
  { skill: 'edward-tufte-charts', script: 'skills/edward-tufte-charts/scripts/check-svg-chartjunk.mjs', ext: 'html' },
];

let treatmentFailures = 0;
let baselineFails = 0;

console.log('=== Master Souls 10-Skill Automated A/B Verification ===\n');
console.log(`${'Skill'.padEnd(28)} | ${'Baseline'.padEnd(10)} | ${'With Skill'.padEnd(10)}`);
console.log(`${'-'.repeat(28)}-+-${'-'.repeat(10)}-+-${'-'.repeat(10)}`);

for (const item of SUITE) {
  const scriptPath = path.join(ROOT, item.script);
  const basePath = path.join(ROOT, 'showcase/benchmarks', item.skill, `baseline.${item.ext}`);
  const treatPath = path.join(ROOT, 'showcase/benchmarks', item.skill, `with-skill.${item.ext}`);

  const baseRes = spawnSync(process.execPath, [scriptPath, basePath], { encoding: 'utf8' });
  const treatRes = spawnSync(process.execPath, [scriptPath, treatPath], { encoding: 'utf8' });

  const baseStatus = baseRes.status === 0 ? 'PASS' : 'FAIL';
  const treatStatus = treatRes.status === 0 ? 'PASS' : 'FAIL';

  if (baseRes.status !== 0) baselineFails += 1;
  if (treatRes.status !== 0) {
    treatmentFailures += 1;
    console.error(`\n[ERROR] With-skill failed for ${item.skill}:\n${treatRes.stdout}\n${treatRes.stderr}`);
  }

  console.log(`${item.skill.padEnd(28)} | ${baseStatus.padEnd(10)} | ${treatStatus.padEnd(10)}`);
}

console.log(`\nSummary: Baseline FAIL = ${baselineFails}/10 | With-Skill PASS = ${10 - treatmentFailures}/10`);
if (treatmentFailures > 0) {
  process.exit(1);
}
