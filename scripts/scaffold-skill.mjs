#!/usr/bin/env node
/**
 * Scaffold a new Master Souls skill from templates/skill-template.
 * Usage: npm run scaffold -- <skill-name> <domain> "<Master Name>"
 */

import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const ROOT = path.resolve(__dirname, '..');

const VALID_DOMAINS = [
  'presentation-slides',
  'marketing-copy',
  'video-storytelling',
  'planning-writing',
  'design-data',
];

const [, , skillName, domain, masterName = 'Master Name'] = process.argv;

if (!skillName || !domain) {
  console.error('Usage: npm run scaffold -- <skill-name> <domain> "[Master Name]"');
  console.error(`Valid domains: ${VALID_DOMAINS.join(', ')}`);
  process.exit(1);
}

if (!/^[a-z0-9]+(-[a-z0-9]+)*$/.test(skillName) || skillName.length > 64) {
  console.error(`Invalid skill name "${skillName}". Use lowercase kebab-case (max 64 chars).`);
  process.exit(1);
}

if (!VALID_DOMAINS.includes(domain)) {
  console.error(`Invalid domain "${domain}". Choose one of: ${VALID_DOMAINS.join(', ')}`);
  process.exit(1);
}

const targetDir = path.join(ROOT, 'skills', skillName);
if (fs.existsSync(targetDir)) {
  console.error(`Skill already exists: ${targetDir}`);
  process.exit(1);
}

const templateDir = path.join(ROOT, 'templates', 'skill-template');
fs.mkdirSync(path.join(targetDir, 'references'), { recursive: true });

const titleCase = skillName
  .split('-')
  .map((s) => s.charAt(0).toUpperCase() + s.slice(1))
  .join(' ');

const skillTemplate = fs
  .readFileSync(path.join(templateDir, 'SKILL.md'), 'utf8')
  .replaceAll('example-master-skill', skillName)
  .replaceAll('Example Master Skill', titleCase)
  .replaceAll('domain: planning-writing', `domain: ${domain}`)
  .replaceAll('Master Name', masterName);

fs.writeFileSync(path.join(targetDir, 'SKILL.md'), skillTemplate, 'utf8');
fs.copyFileSync(
  path.join(templateDir, 'references', 'examples.md'),
  path.join(targetDir, 'references', 'examples.md')
);

console.log(`Created skill scaffold at skills/${skillName}/`);
console.log('Next steps:');
console.log(`  1. Edit skills/${skillName}/SKILL.md`);
console.log(`  2. Add real annotated Before/After examples in skills/${skillName}/references/`);
console.log('  3. Run: npm run validate');
