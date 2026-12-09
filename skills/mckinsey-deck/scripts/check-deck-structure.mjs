#!/usr/bin/env node
/**
 * McKinsey Consulting Deck Structure Verifier (Zero-Dependency, Node.js >= 18)
 *
 * Checks:
 *  1. Every content slide (data-slide-type="content") has an .action-title that reads
 *     as a complete claim (>= 5 words, not a generic 1-3 word topic label).
 *  2. Every data/exhibit slide (contains .exhibit or data-has-exhibit="true") includes
 *     a non-empty .slide-source footer.
 *  3. Prints the full Dot-Dash Storyline (all Action Titles in sequence) for executive audit.
 *  4. Checks word density per slide and banned AI slop CSS patterns (thick border-left bars).
 *
 * Usage:
 *  node scripts/check-deck-structure.mjs <path-to-deck.html>
 */

import fs from 'node:fs';
import path from 'node:path';

const MIN_ACTION_TITLE_WORDS = 5;
const MAX_SLIDE_WORDS_WARN = 170;
const MAX_SLIDE_WORDS_FAIL = 240;

const BANNED_TOPIC_LABELS = new Set([
  'agenda',
  'overview',
  'market overview',
  'executive summary',
  'summary',
  'introduction',
  'background',
  'financials',
  'financial overview',
  'roadmap',
  'next steps',
  'appendix',
  'key takeaways',
  'initiatives',
  'growth initiatives',
  'strategy overview',
  'business review',
  'conclusion',
]);

function extractSlides(html) {
  const slides = [];
  const openRegex = /<(section|div|article)\b([^>]*\bclass\s*=\s*["'][^"']*\bslide\b[^"']*["'][^>]*)>/gi;
  let match;

  while ((match = openRegex.exec(html)) !== null) {
    const tagName = match[1].toLowerCase();
    const attrs = match[2];
    const startIdx = match.index;
    const contentStart = openRegex.lastIndex;

    const tokenRegex = new RegExp(`<(\\/)?${tagName}\\b[^>]*>`, 'gi');
    tokenRegex.lastIndex = contentStart;
    let depth = 1;
    let endIdx = html.length;
    let token;

    while ((token = tokenRegex.exec(html)) !== null) {
      if (token[1] === '/') {
        depth -= 1;
        if (depth === 0) {
          endIdx = token.index + token[0].length;
          break;
        }
      } else if (!token[0].endsWith('/>')) {
        depth += 1;
      }
    }

    slides.push({
      attrs,
      html: html.slice(startIdx, endIdx),
    });
    openRegex.lastIndex = endIdx;
  }

  return slides;
}

function stripTagsToText(fragment) {
  return fragment
    .replace(/<!--[\s\S]*?-->/g, ' ')
    .replace(/<style\b[\s\S]*?<\/style>/gi, ' ')
    .replace(/<script\b[\s\S]*?<\/script>/gi, ' ')
    .replace(/<svg\b[\s\S]*?<\/svg>/gi, ' ')
    .replace(/<[^>]+>/g, ' ')
    .replace(/&nbsp;/gi, ' ')
    .replace(/&amp;/gi, '&')
    .replace(/&lt;/gi, '<')
    .replace(/&gt;/gi, '>')
    .replace(/&quot;/gi, '"')
    .replace(/&#39;/gi, "'")
    .replace(/\s+/g, ' ')
    .trim();
}

function countWords(text) {
  if (!text) return 0;
  return text.split(/\s+/).filter((token) => /[A-Za-z0-9\uAC00-\uD7A3\u4E00-\u9FFF]/.test(token)).length;
}

function extractByClass(slideHtml, className) {
  const regex = new RegExp(
    `<([a-z0-9]+)\\b[^>]*\\bclass\\s*=\\s*["'][^"']*\\b${className}\\b[^"']*["'][^>]*>([\\s\\S]*?)<\\/\\1>`,
    'i'
  );
  const match = slideHtml.match(regex);
  if (!match) return null;
  return stripTagsToText(match[2]);
}

function detectSlopCss(html) {
  const issues = [];
  const thickBorderLeft = html.match(/border-left(?:-width)?\s*:\s*([3-9]|\d{2,})px/gi);
  if (thickBorderLeft && thickBorderLeft.length > 0) {
    issues.push(`Thick border-left accent bar detected (${thickBorderLeft.join(', ')})`);
  }
  const inlineSolidLeft = html.match(/border-left\s*:\s*[^;]*(?:[3-9]|\d{2,})px\s+solid/gi);
  if (inlineSolidLeft && inlineSolidLeft.length > 0) {
    issues.push(`Solid thick border-left slop detected (${inlineSolidLeft.length} occurrence(s))`);
  }
  return [...new Set(issues)];
}

function main() {
  const targetArg = process.argv[2];
  if (!targetArg) {
    console.error('Usage: node scripts/check-deck-structure.mjs <path-to-deck.html>');
    process.exit(1);
  }

  const targetPath = path.resolve(targetArg);
  if (!fs.existsSync(targetPath)) {
    console.error(`ERROR: File not found: ${targetPath}`);
    process.exit(1);
  }

  const html = fs.readFileSync(targetPath, 'utf8');
  const slides = extractSlides(html);

  if (slides.length === 0) {
    console.error('FAIL: No elements with class="slide" found.');
    process.exit(1);
  }

  let failures = 0;
  let warnings = 0;
  const storyline = [];

  console.log(`Checking Consulting Deck: ${path.basename(targetPath)} (${slides.length} slide(s))\n`);

  const cssSlopIssues = detectSlopCss(html);
  for (const issue of cssSlopIssues) {
    console.log(`[FAIL] CSS Slop: ${issue}`);
    failures += 1;
  }

  slides.forEach((slide, idx) => {
    const num = idx + 1;
    const isContentSlide =
      /data-slide-type\s*=\s*["']content["']/i.test(slide.attrs) ||
      !/data-slide-type\s*=\s*["'](cover|divider|title)["']/i.test(slide.attrs);
    const hasExhibit =
      /data-has-exhibit\s*=\s*["']true["']/i.test(slide.attrs) ||
      /\bclass\s*=\s*["'][^"']*\bexhibit\b[^"']*["']/i.test(slide.html);

    const actionTitle = extractByClass(slide.html, 'action-title');
    const sourceText = extractByClass(slide.html, 'slide-source');
    const bodyWords = countWords(stripTagsToText(slide.html));

    const slideErrors = [];
    const slideWarnings = [];

    if (isContentSlide) {
      if (!actionTitle) {
        slideErrors.push('missing .action-title on content slide');
      } else {
        const titleWords = countWords(actionTitle);
        const normalizedTitle = actionTitle.toLowerCase().replace(/[^a-z0-9\s]/g, '').trim();
        if (BANNED_TOPIC_LABELS.has(normalizedTitle)) {
          slideErrors.push(`Action Title "${actionTitle}" is a banned generic topic label`);
        } else if (titleWords < MIN_ACTION_TITLE_WORDS) {
          slideErrors.push(
            `Action Title "${actionTitle}" has only ${titleWords} word(s) (minimum ${MIN_ACTION_TITLE_WORDS} for a complete claim)`
          );
        }
        storyline.push({ num, title: actionTitle });
      }
    }

    if (hasExhibit) {
      if (!sourceText || sourceText.length < 6) {
        slideErrors.push('exhibit slide missing non-empty .slide-source footer');
      }
    }

    if (bodyWords > MAX_SLIDE_WORDS_FAIL) {
      slideErrors.push(`word density ${bodyWords} exceeds ${MAX_SLIDE_WORDS_FAIL}-word ceiling`);
    } else if (bodyWords > MAX_SLIDE_WORDS_WARN) {
      slideWarnings.push(`word density ${bodyWords} is high (target <= ${MAX_SLIDE_WORDS_WARN} words)`);
    }

    const status = slideErrors.length > 0 ? 'FAIL' : slideWarnings.length > 0 ? 'WARN' : 'PASS';
    console.log(
      `Slide ${String(num).padStart(2, '0')} [${status}] | words: ${String(bodyWords).padStart(3, ' ')} | exhibit: ${hasExhibit ? 'yes' : 'no '} | source: ${sourceText ? 'yes' : 'no '}`
    );

    for (const err of slideErrors) {
      console.log(`         - ERROR: ${err}`);
      failures += 1;
    }
    for (const warn of slideWarnings) {
      console.log(`         - WARN:  ${warn}`);
      warnings += 1;
    }
  });

  console.log('\nDot-Dash Storyline Audit (Action Titles in Sequence):');
  if (storyline.length === 0) {
    console.log('  (none found)');
  } else {
    for (const item of storyline) {
      console.log(`  ${String(item.num).padStart(2, '0')}. ${item.title}`);
    }
  }

  console.log(`\nResult: ${failures === 0 ? 'PASS' : 'FAIL'} (${slides.length} slides, ${failures} error(s), ${warnings} warning(s))`);
  process.exit(failures > 0 ? 1 : 0);
}

main();
