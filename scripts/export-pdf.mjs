#!/usr/bin/env node
/**
 * Master Souls HTML-to-PDF Exporter & Craft-Gate CLI
 * Zero-dependency Node.js (>= 18) executable.
 *
 * Usage:
 *   node scripts/export-pdf.mjs <input.html> [output.pdf] [--skill <name>] [--skip-verify]
 */

import fs from 'node:fs';
import path from 'node:path';
import { spawnSync } from 'node:child_process';
import { fileURLToPath, pathToFileURL } from 'node:url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const ROOT = path.resolve(__dirname, '..');

const SKILL_VERIFIERS = {
  'steve-jobs-keynote': 'skills/steve-jobs-keynote/scripts/check-slide-overflow.mjs',
  'mckinsey-deck': 'skills/mckinsey-deck/scripts/check-deck-structure.mjs',
  'amazon-6pager': 'skills/amazon-6pager/scripts/check-narrative-density.mjs',
  'edward-tufte-charts': 'skills/edward-tufte-charts/scripts/check-svg-chartjunk.mjs',
  'dieter-rams-ui': 'skills/dieter-rams-ui/scripts/check-ui-restraint.mjs',
};

const SUPPORTED_SKILLS = Object.keys(SKILL_VERIFIERS);

function printUsage() {
  console.log(`Master Souls HTML-to-PDF Exporter & Craft-Gate CLI

Usage:
  node scripts/export-pdf.mjs <input.html> [output.pdf] [options]

Options:
  --skill <name>   Force a specific craft verifier before PDF export
                   (${SUPPORTED_SKILLS.join(', ')})
  --skip-verify    Bypass the pre-export craft verifier quality gate
  -h, --help       Show this help message
`);
}

function parseArgs(argv) {
  const positionals = [];
  let skill = null;
  let skipVerify = false;
  let help = false;

  for (let i = 0; i < argv.length; i += 1) {
    const arg = argv[i];
    if (arg === '-h' || arg === '--help') {
      help = true;
    } else if (arg === '--skip-verify') {
      skipVerify = true;
    } else if (arg === '--skill') {
      const next = argv[i + 1];
      if (!next || next.startsWith('-')) {
        throw new Error('Missing value for --skill');
      }
      skill = next.trim();
      i += 1;
    } else if (arg.startsWith('--skill=')) {
      skill = arg.slice('--skill='.length).trim();
      if (!skill) {
        throw new Error('Missing value for --skill');
      }
    } else if (arg.startsWith('-')) {
      throw new Error(`Unknown option: ${arg}`);
    } else {
      positionals.push(arg);
    }
  }

  return {
    help,
    skill,
    skipVerify,
    input: positionals[0] ?? null,
    output: positionals[1] ?? null,
    extra: positionals.slice(2),
  };
}

function isExecutableFile(filePath) {
  try {
    fs.accessSync(filePath, fs.constants.X_OK);
    return fs.statSync(filePath).isFile();
  } catch {
    return false;
  }
}

function findInPath(binaryNames) {
  const pathDirs = (process.env.PATH || '').split(path.delimiter).filter(Boolean);
  for (const name of binaryNames) {
    for (const dir of pathDirs) {
      const candidate = path.join(dir, name);
      if (isExecutableFile(candidate)) {
        return candidate;
      }
    }
  }
  return null;
}

function detectChromeBinary() {
  const envCandidates = [process.env.CHROME_PATH, process.env.CHROMIUM_PATH].filter(Boolean);
  for (const candidate of envCandidates) {
    if (isExecutableFile(candidate)) {
      return candidate;
    }
  }

  const fixedCandidates = [
    '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
    '/Applications/Chromium.app/Contents/MacOS/Chromium',
    '/Applications/Google Chrome Canary.app/Contents/MacOS/Google Chrome Canary',
    '/Applications/Brave Browser.app/Contents/MacOS/Brave Browser',
    '/usr/bin/google-chrome',
    '/usr/bin/google-chrome-stable',
    '/usr/bin/chromium',
    '/usr/bin/chromium-browser',
  ];

  for (const candidate of fixedCandidates) {
    if (isExecutableFile(candidate)) {
      return candidate;
    }
  }

  return findInPath(['google-chrome', 'google-chrome-stable', 'chromium', 'chromium-browser']);
}

function detectSkill(inputPath, htmlContent) {
  const normalizedPath = inputPath.replace(/\\/g, '/').toLowerCase();

  // 1. Explicit path cues
  if (/(^|[/_-])steve-jobs(-keynote)?([/._-]|$)/.test(normalizedPath)) {
    return { skill: 'steve-jobs-keynote', reason: 'file path cue' };
  }
  if (/(^|[/_-])mckinsey(-deck)?([/._-]|$)/.test(normalizedPath)) {
    return { skill: 'mckinsey-deck', reason: 'file path cue' };
  }
  if (/(^|[/_-])(amazon-)?6-?pager([/._-]|$)/.test(normalizedPath)) {
    return { skill: 'amazon-6pager', reason: 'file path cue' };
  }
  if (/(^|[/_-])(edward-)?tufte(-charts)?([/._-]|$)/.test(normalizedPath)) {
    return { skill: 'edward-tufte-charts', reason: 'file path cue' };
  }
  if (/(^|[/_-])dieter-rams(-ui)?([/._-]|$)/.test(normalizedPath)) {
    return { skill: 'dieter-rams-ui', reason: 'file path cue' };
  }

  // 2. HTML structural cues
  const hasSlides = /<(?:section|div|article)\b[^>]*\bclass\s*=\s*["'][^"']*\bslide\b[^"']*["']/i.test(htmlContent);
  if (hasSlides) {
    const hasMcKinseyCues =
      /\bclass\s*=\s*["'][^"']*\b(?:action-title|slide-source|exhibit|takeaway-strip|dot-dash)\b/i.test(htmlContent) ||
      /McKinsey\s+Consulting\s+Deck/i.test(htmlContent) ||
      (/\bExhibit\s+\d+/i.test(htmlContent) && /\bSource:/i.test(htmlContent));

    if (hasMcKinseyCues) {
      return { skill: 'mckinsey-deck', reason: 'HTML cues (.slide + consulting exhibit/action-title)' };
    }
    return { skill: 'steve-jobs-keynote', reason: 'HTML cues (.slide deck)' };
  }

  const hasAmazonCues =
    /\bPR\s*\/\s*FAQ\b/i.test(htmlContent) ||
    /\b6-?Pager\b/i.test(htmlContent) ||
    /\bDecision\s+Memo\b/i.test(htmlContent) ||
    (/<article\b/i.test(htmlContent) && /\b(?:Working\s+Backwards|Tenets|Appendix)\b/i.test(htmlContent));
  if (hasAmazonCues) {
    return { skill: 'amazon-6pager', reason: 'HTML cues (narrative memo / PR-FAQ)' };
  }

  const svgCount = (htmlContent.match(/<svg\b/gi) || []).length;
  const controlCount = (htmlContent.match(/<(?:input|select|textarea|button)\b/gi) || []).length;

  const hasTufteCues =
    svgCount >= 2 &&
    controlCount <= 2 &&
    (/(?:sparkline|small-multiple|broadsheet|slopegraph|tufte|data-ink)/i.test(htmlContent) ||
      /<svg\b[^>]*viewBox/i.test(htmlContent));
  if (hasTufteCues) {
    return { skill: 'edward-tufte-charts', reason: 'HTML cues (SVG analytical charts)' };
  }

  const hasRamsCues =
    controlCount >= 3 ||
    /role\s*=\s*["']switch["']/i.test(htmlContent) ||
    /tabular-nums/i.test(htmlContent) ||
    /:focus-visible/i.test(htmlContent);
  if (hasRamsCues) {
    return { skill: 'dieter-rams-ui', reason: 'HTML cues (interactive UI controls)' };
  }

  return { skill: null, reason: 'no matching skill cues' };
}

function formatBytes(bytes) {
  if (bytes < 1024) return `${bytes} B`;
  if (bytes < 1024 * 1024) return `${(bytes / 1024).toFixed(1)} KB`;
  return `${(bytes / (1024 * 1024)).toFixed(2)} MB`;
}

function verifyPdfFile(pdfPath) {
  if (!fs.existsSync(pdfPath)) {
    return { ok: false, error: 'Output PDF file was not created.' };
  }
  const stat = fs.statSync(pdfPath);
  if (stat.size === 0) {
    return { ok: false, error: 'Output PDF file is empty (0 bytes).' };
  }
  const fd = fs.openSync(pdfPath, 'r');
  try {
    const header = Buffer.alloc(5);
    fs.readSync(fd, header, 0, 5, 0);
    if (header.toString('ascii') !== '%PDF-') {
      return { ok: false, error: 'Output file does not start with a valid %PDF- header.' };
    }
  } finally {
    fs.closeSync(fd);
  }
  return { ok: true, size: stat.size };
}

function main() {
  let opts;
  try {
    opts = parseArgs(process.argv.slice(2));
  } catch (err) {
    console.error(`Error: ${err.message}\n`);
    printUsage();
    process.exit(1);
  }

  if (opts.help || !opts.input) {
    printUsage();
    process.exit(opts.help ? 0 : 1);
  }

  if (opts.extra.length > 0) {
    console.error(`Error: Unexpected extra arguments: ${opts.extra.join(' ')}\n`);
    printUsage();
    process.exit(1);
  }

  if (opts.skill && !SKILL_VERIFIERS[opts.skill]) {
    console.error(
      `Error: Unknown skill "${opts.skill}". Supported skills: ${SUPPORTED_SKILLS.join(', ')}`
    );
    process.exit(1);
  }

  const inputPath = path.resolve(opts.input);
  if (!fs.existsSync(inputPath) || !fs.statSync(inputPath).isFile()) {
    console.error(`Error: Input HTML file not found: ${inputPath}`);
    process.exit(1);
  }

  const defaultOutPath = path.join(
    path.dirname(inputPath),
    `${path.basename(inputPath, path.extname(inputPath))}.pdf`
  );
  const outputPath = path.resolve(opts.output || defaultOutPath);

  // Step 1: Detect Chrome/Chromium binary
  const chromeBinary = detectChromeBinary();
  if (!chromeBinary) {
    console.error(
      'Error: Could not find Chrome or Chromium. Install Google Chrome or set CHROME_PATH.'
    );
    process.exit(1);
  }

  // Step 2: Craft verifier quality gate
  const htmlContent = fs.readFileSync(inputPath, 'utf8');
  let detectedSkill = opts.skill;
  let detectReason = 'explicit --skill';
  if (!detectedSkill) {
    const detection = detectSkill(inputPath, htmlContent);
    detectedSkill = detection.skill;
    detectReason = detection.reason;
  }

  let verifierStatus = 'SKIPPED (no matching skill detected)';

  if (opts.skipVerify) {
    verifierStatus = detectedSkill
      ? `SKIPPED (--skip-verify bypassed ${detectedSkill})`
      : 'SKIPPED (--skip-verify)';
  } else if (detectedSkill) {
    const verifierRel = SKILL_VERIFIERS[detectedSkill];
    const verifierPath = path.join(ROOT, verifierRel);
    if (!fs.existsSync(verifierPath)) {
      console.error(`Error: Verifier script not found: ${verifierPath}`);
      process.exit(1);
    }

    console.log(`[Craft Gate] Running ${detectedSkill} verifier (${detectReason})...`);
    const verifyRes = spawnSync(process.execPath, [verifierPath, inputPath], {
      encoding: 'utf8',
    });

    if (verifyRes.stdout) {
      process.stdout.write(verifyRes.stdout.trimEnd() + '\n');
    }
    if (verifyRes.stderr) {
      process.stderr.write(verifyRes.stderr.trimEnd() + '\n');
    }

    if (verifyRes.status !== 0) {
      console.error(
        `\n[Craft Gate] FAIL: "${detectedSkill}" verifier rejected ${path.basename(inputPath)}.`
      );
      console.error('PDF export aborted. Fix the reported violations or pass --skip-verify to bypass.');
      process.exit(1);
    }

    verifierStatus = `PASS (${detectedSkill})`;
  } else {
    console.log('[Craft Gate] No matching skill cues detected; proceeding without a verifier.');
  }

  // Step 3: Export PDF via headless Chrome
  fs.mkdirSync(path.dirname(outputPath), { recursive: true });
  if (fs.existsSync(outputPath)) {
    fs.unlinkSync(outputPath);
  }

  const fileUrl = pathToFileURL(inputPath).href;
  const chromeArgs = [
    '--headless=new',
    '--disable-gpu',
    '--no-pdf-header-footer',
    `--print-to-pdf=${outputPath}`,
    fileUrl,
  ];

  const renderRes = spawnSync(chromeBinary, chromeArgs, {
    encoding: 'utf8',
    timeout: 60_000,
  });

  if (renderRes.error) {
    console.error(`Error launching Chrome: ${renderRes.error.message}`);
    process.exit(1);
  }

  if (renderRes.status !== 0) {
    console.error(`Error: Headless Chrome exited with status ${renderRes.status}.`);
    if (renderRes.stderr) {
      console.error(renderRes.stderr.trim());
    }
    process.exit(1);
  }

  const pdfCheck = verifyPdfFile(outputPath);
  if (!pdfCheck.ok) {
    console.error(`Error: ${pdfCheck.error}`);
    process.exit(1);
  }

  // Step 4: Summary report
  console.log('');
  console.log('[PDF Export] Done');
  console.log(`  Output   : ${outputPath}`);
  console.log(`  Size     : ${formatBytes(pdfCheck.size)} (${pdfCheck.size} bytes)`);
  console.log(`  Verifier : ${verifierStatus}`);
  console.log(`  Engine   : ${chromeBinary}`);
  process.exit(0);
}

main();
