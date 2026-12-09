#!/usr/bin/env node
/**
 * Master Souls Skill Linter & Validator
 * Zero-dependency validator for Agent Skills (skills.sh) + Master Souls 4-Part Standard.
 */

import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const ROOT = path.resolve(__dirname, '..');
const SKILLS_DIR = path.join(ROOT, 'skills');

const VALID_DOMAINS = new Set([
  'presentation-slides',
  'marketing-copy',
  'video-storytelling',
  'planning-writing',
  'design-data',
]);

const VISUAL_DOC_SKILLS = new Set([
  'steve-jobs-keynote',
  'mckinsey-deck',
  'amazon-6pager',
  'edward-tufte-charts',
]);

const REQUIRED_SECTIONS = [
  '## 1. Core Philosophy',
  '## 2. Step-by-Step Execution Workflow',
  '## 3. Banned AI Slop Patterns',
  '## 4. Self-Scoring Rubric',
];

const NAME_REGEX = /^[a-z0-9]+(-[a-z0-9]+)*$/;

function parseFrontmatter(content) {
  const match = content.match(/^---\r?\n([\s\S]*?)\r?\n---\r?\n([\s\S]*)$/);
  if (!match) return null;

  const rawYaml = match[1];
  const body = match[2];
  const data = {};
  let currentMapKey = null;

  for (const rawLine of rawYaml.split(/\r?\n/)) {
    if (!rawLine.trim() || rawLine.trim().startsWith('#')) continue;

    const nestedMatch = rawLine.match(/^  ([a-zA-Z0-9_-]+):\s*(.*)$/);
    if (nestedMatch && currentMapKey) {
      const key = nestedMatch[1];
      const val = stripQuotes(nestedMatch[2].trim());
      if (typeof data[currentMapKey] !== 'object' || data[currentMapKey] === null) {
        data[currentMapKey] = {};
      }
      data[currentMapKey][key] = val;
      continue;
    }

    const topMatch = rawLine.match(/^([a-zA-Z0-9_-]+):\s*(.*)$/);
    if (topMatch) {
      const key = topMatch[1];
      const val = topMatch[2].trim();
      if (val === '') {
        data[key] = {};
        currentMapKey = key;
      } else {
        data[key] = stripQuotes(val);
        currentMapKey = null;
      }
    }
  }

  return { data, body };
}

function stripQuotes(val) {
  if (
    (val.startsWith('"') && val.endsWith('"')) ||
    (val.startsWith("'") && val.endsWith("'"))
  ) {
    return val.slice(1, -1);
  }
  return val;
}

function walkFiles(dir, result = []) {
  if (!fs.existsSync(dir)) return result;
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) {
      walkFiles(full, result);
    } else {
      result.push(full);
    }
  }
  return result;
}

function validateSkill(skillDirName) {
  const errors = [];
  const warnings = [];
  const skillPath = path.join(SKILLS_DIR, skillDirName);
  const skillMdPath = path.join(skillPath, 'SKILL.md');

  if (!fs.existsSync(skillMdPath)) {
    errors.push(`Missing SKILL.md`);
    return { errors, warnings };
  }

  const content = fs.readFileSync(skillMdPath, 'utf8');
  const parsed = parseFrontmatter(content);
  if (!parsed) {
    errors.push(`Missing or malformed YAML frontmatter`);
    return { errors, warnings };
  }

  const { data, body } = parsed;

  // 1. Name checks
  if (!data.name) {
    errors.push(`Frontmatter missing required "name"`);
  } else {
    if (data.name !== skillDirName) {
      errors.push(`Frontmatter name "${data.name}" does not match folder "${skillDirName}"`);
    }
    if (!NAME_REGEX.test(data.name) || data.name.length > 64) {
      errors.push(`Invalid skill name "${data.name}" (must be <=64 chars, lowercase kebab-case)`);
    }
  }

  // 2. Description checks
  if (!data.description || typeof data.description !== 'string') {
    errors.push(`Frontmatter missing required "description"`);
  } else {
    if (data.description.length < 40) {
      errors.push(`Description too short (${data.description.length} chars; minimum 40)`);
    }
    if (data.description.length > 1024) {
      errors.push(`Description exceeds 1024-char skills.sh limit (${data.description.length} chars)`);
    }
  }

  // 3. License & metadata checks
  if (!data.license) {
    errors.push(`Frontmatter missing "license"`);
  }

  const meta = data.metadata;
  if (!meta || typeof meta !== 'object') {
    errors.push(`Frontmatter missing "metadata" block`);
  } else {
    if (!meta.domain || !VALID_DOMAINS.has(meta.domain)) {
      errors.push(
        `Invalid metadata.domain "${meta.domain || ''}". Expected one of: ${[...VALID_DOMAINS].join(', ')}`
      );
    }
    if (!meta.inspired_by || !/unofficial/i.test(meta.inspired_by)) {
      errors.push(`metadata.inspired_by must explicitly include "(Unofficial)"`);
    }
    if (!meta.version) {
      errors.push(`metadata.version is required`);
    }
  }

  // 4. Unofficial disclaimer in body
  if (!/unofficial/i.test(body) || !/inspired by/i.test(body)) {
    errors.push(`SKILL.md body must contain an "Unofficial / Inspired by" disclaimer`);
  }

  // 5. Required 4-Part H2 sections in order
  let lastIndex = -1;
  for (const heading of REQUIRED_SECTIONS) {
    const idx = body.indexOf(heading);
    if (idx === -1) {
      errors.push(`Missing required section: "${heading}"`);
    } else if (idx < lastIndex) {
      errors.push(`Section "${heading}" is out of order`);
    } else {
      lastIndex = idx;
    }
  }

  // 6. Check line count (progressive disclosure guideline)
  const lineCount = content.split(/\r?\n/).length;
  if (lineCount < 60) {
    warnings.push(`SKILL.md is quite short (${lineCount} lines) - ensure operational depth`);
  } else if (lineCount > 320) {
    warnings.push(`SKILL.md is long (${lineCount} lines) - consider moving details to references/`);
  }

  // 7. Check references/
  const refsDir = path.join(skillPath, 'references');
  if (!fs.existsSync(refsDir)) {
    errors.push(`Missing required "references/" directory`);
  } else {
    const refFiles = walkFiles(refsDir).filter((f) => f.endsWith('.md'));
    if (refFiles.length === 0) {
      errors.push(`"references/" must contain at least one .md file`);
    } else {
      for (const rf of refFiles) {
        const refContent = fs.readFileSync(rf, 'utf8');
        if (refContent.trim().length < 400) {
          errors.push(`Reference file "${path.relative(skillPath, rf)}" is too thin (<400 chars)`);
        }
      }
    }
  }

  // 8. Check required visual reference sheet and verifier script across ALL skills
  const refSheetPath = path.join(skillPath, 'assets', 'reference-sheet.png');
  if (!fs.existsSync(refSheetPath)) {
    errors.push(`Missing required visual reference plate: "assets/reference-sheet.png"`);
  }
  if (!body.includes('assets/reference-sheet.png')) {
    errors.push(`SKILL.md must explicitly reference "assets/reference-sheet.png"`);
  }
  const scriptsDir = path.join(skillPath, 'scripts');
  const scriptFiles = walkFiles(scriptsDir).filter((f) => f.endsWith('.mjs') || f.endsWith('.js'));
  if (scriptFiles.length === 0) {
    errors.push(`Every skill requires at least one executable verifier script in "scripts/"`);
  }

  // 8b. Check visual/document skill HTML template requirements
  if (VISUAL_DOC_SKILLS.has(skillDirName)) {
    const assetsDir = path.join(skillPath, 'assets');
    const htmlFiles = walkFiles(assetsDir).filter((f) => f.endsWith('.html'));
    if (htmlFiles.length === 0) {
      errors.push(`Visual/document skill requires at least one HTML template in "assets/"`);
    }
  }

  // 9. Verify referenced relative paths inside SKILL.md exist on disk
  const relPathMatches = body.matchAll(/`((?:references|assets|scripts)\/[a-zA-Z0-9._/-]+)`/g);
  for (const m of relPathMatches) {
    const rel = m[1];
    if (rel.includes('<') || rel.includes('*')) continue;
    const abs = path.join(skillPath, rel);
    if (!fs.existsSync(abs)) {
      errors.push(`Referenced file not found: "${rel}"`);
    }
  }

  // 10. Style hygiene across all text files in the skill
  const allSkillFiles = walkFiles(skillPath).filter((f) =>
    /\.(md|html|mjs|js|css|json)$/.test(f)
  );
  for (const file of allSkillFiles) {
    const text = fs.readFileSync(file, 'utf8');
    const rel = path.relative(skillPath, file);
    if (text.includes('—')) {
      errors.push(`Em dash ("—") found in "${rel}" - replace with " - ", comma, or period`);
    }
    if (/\b(TODO|TBD|FIXME)\b/.test(text)) {
      errors.push(`Unfinished placeholder (TODO/TBD/FIXME) found in "${rel}"`);
    }
  }

  return { errors, warnings };
}

function main() {
  if (!fs.existsSync(SKILLS_DIR)) {
    console.error(`ERROR: skills/ directory not found at ${SKILLS_DIR}`);
    process.exit(1);
  }

  const skillDirs = fs
    .readdirSync(SKILLS_DIR, { withFileTypes: true })
    .filter((d) => d.isDirectory() && !d.name.startsWith('.'))
    .map((d) => d.name)
    .sort();

  if (skillDirs.length === 0) {
    console.error('ERROR: No skills found in skills/');
    process.exit(1);
  }

  let totalErrors = 0;
  let totalWarnings = 0;

  console.log(`Validating ${skillDirs.length} skill(s) in master-souls...\n`);

  for (const dir of skillDirs) {
    const { errors, warnings } = validateSkill(dir);
    totalErrors += errors.length;
    totalWarnings += warnings.length;

    if (errors.length === 0) {
      console.log(`PASS  ${dir}${warnings.length ? ` (${warnings.length} warning)` : ''}`);
    } else {
      console.log(`FAIL  ${dir}`);
      for (const err of errors) {
        console.log(`      [error] ${err}`);
      }
    }
    for (const warn of warnings) {
      console.log(`      [warn]  ${warn}`);
    }
  }

  // Check root docs for em dashes too
  for (const rootDoc of ['README.md', 'README.ko.md', 'CONTRIBUTING.md', 'docs/skill-spec.md']) {
    const p = path.join(ROOT, rootDoc);
    if (fs.existsSync(p)) {
      const txt = fs.readFileSync(p, 'utf8');
      if (txt.includes('—')) {
        console.log(`FAIL  ${rootDoc}`);
        console.log(`      [error] Em dash ("—") found in "${rootDoc}"`);
        totalErrors += 1;
      }
    }
  }

  console.log(`\nSummary: ${skillDirs.length} skills checked, ${totalErrors} error(s), ${totalWarnings} warning(s).`);

  if (totalErrors > 0) {
    process.exit(1);
  }
}

main();
