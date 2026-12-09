# Master Souls

> **Stop prompting *"make it good"*. Ship craft-verified slides, UIs, charts, memos, and copy.**

**English** | [한국어](README.ko.md) | **[Live Interactive Demo (Drag Before/After + Real HTML Previews)](https://needsbuilder.github.io/master-souls/)**

![One Identical Prompt - Three Completely Different Worlds](docs/hero-3way.png)

**Master Souls** is not another list of vague persona prompts. Every skill in this [`skills.sh`](https://skills.sh) / [Agent Skills](https://agentskills.io) collection pairs **four concrete engineering artifacts** to kill AI slop deterministically:

1. **1600x1000 Visual & Structural Reference Plate** (`assets/reference-sheet.png`) - multimodal agents open and match exact grid proportions, color ratios, typography scales, and hierarchy.
2. **Zero-CDN Golden HTML/SVG Blueprints** (`assets/*.html`) - production-ready templates for decks, charts, UIs, and printable monographs.
3. **Executable Automated Craft Verifiers** (`scripts/check-*.mjs`) - 10 zero-dependency Node.js linters (`npm run benchmark:verify`: **Baseline FAIL 10/10 -> With-Skill PASS 10/10**).
4. **Quality-Gated PDF Exporter CLI** (`npm run export:pdf`) - runs the matching craft verifier as a blocking gate before exporting print-ready PDFs via headless Chrome.

---

## Quick Install

Works out of the box with Claude Code, Cursor, Codex, Windsurf, Gemini CLI, and any Agent Skills compatible tool:

```bash
# Install all 10 skills
npx skills add needsbuilder/master-souls

# Or install a single flagship skill
npx skills add needsbuilder/master-souls --skill dieter-rams-ui
npx skills add needsbuilder/master-souls --skill steve-jobs-keynote
npx skills add needsbuilder/master-souls --skill mckinsey-deck
npx skills add needsbuilder/master-souls --skill edward-tufte-charts
```

---

## Try the Live Interactive Showcase

Don't trust static claims - drag the Before/After split curtain and inspect the **actual generated HTML files** directly in your browser:

-> **[https://needsbuilder.github.io/master-souls/](https://needsbuilder.github.io/master-souls/)**

- Interactive Before/After drag sliders for UI, Keynote, McKinsey, Tufte Charts, and Amazon 6-Pager
- Live clickable HTML previews (browse full 5-slide decks and interactive control panels)
- All 10 Visual Reference Plates (`1600x1000`) + 1-click install copy per skill

---

## Flagship Visual & Output Craft Engines (5 Core Skills)

Tested in independent Control (no skill) vs. Treatment (with skill) sessions on identical prompts.

### 1. `dieter-rams-ui` - Braun Single-Sheet Minimalism vs. AI SaaS Clutter
- **Verifier (`check-ui-restraint.mjs`)**: Baseline **FAIL** (fake sidebar + 4 unrequested KPI cards + 6 pill badges + 25px shadows pushing core settings below the fold) -> With-Skill **PASS** (single `#FFFFFF` sheet on `#F7F7F5` paper, 0 KPI cards, 0 pills, single `#D9480F` functional signal color).

| Baseline (No Skill) | With `dieter-rams-ui` |
| :---: | :---: |
| ![Rams UI Baseline](showcase/assets/dieter-rams-ui-baseline.png) | ![Rams UI With Skill](showcase/assets/dieter-rams-ui-with-skill.png) |

### 2. `edward-tufte-charts` - Archival Broadsheet vs. Dual-Axis Clutter (1-Line Korean Prompt)
- **Verifier (`check-svg-chartjunk.mjs`)**: Eliminates dual-axis distortion via a unified `Jan = 100` index, pairs it with zero-baseline Tufte white-grid-cut bars (`Lie Factor = 1.00`) and an inline sparkline scorecard with IQR bands - **7/7 SVGs PASS (0 violations)**.

| Baseline (No Skill) | With `edward-tufte-charts` |
| :---: | :---: |
| ![Korean Chart Baseline](showcase/experiments/exp3-korean-chart/baseline.png) | ![Korean Chart Tufte](showcase/experiments/exp3-korean-chart/tufte.png) |

### 3. `steve-jobs-keynote` & `mckinsey-deck` - One 1-Line Prompt, Two Master Lenses
Given the exact same 1-sentence Korean pitch deck prompt (`"Build a 5-slide HTML investor pitch deck for NotePulse"`):
- **Default AI**: Purple gradient cards, pink `1, 2, 3` badges, thick red `border-left` quotes, 175 words of body copy (**7 verifier fails**).
- **`steve-jobs-keynote`**: 35-word stage slide with a 60%+ obsidian workflow bezel (`42 min -> 3 sec`) (**0 errors**).
- **`mckinsey-deck`**: Executive Action Title, anchored `3.4%` / `-4.6h` Navy hero callouts, competitive WER bar chart, MECE waterfall bridge, 3-column So-What strip, and source footer (**0 errors**).
- Full 10-skill visual comparisons (including English `RelayNote` Keynote, SaaS NDR McKinsey Deck, and `amazon-6pager`) live in **[`showcase/README.md`](showcase/README.md)** and the **[Live Demo](https://needsbuilder.github.io/master-souls/)**.

### 4. `amazon-6pager` - Continuous Narrative Monograph vs. Bullet Soup
- **Verifier (`check-narrative-density.mjs`)**: Baseline **FAIL** (`39.5%` bullet ratio across 17 bullets, unquantified weasel word `"quickly"`) -> With-Skill **PASS** (`0.0%` bullets across 38 narrative paragraphs, `0` weasel words, non-wrapping headline metrics strip, Single-Threaded Owners).

| Baseline (No Skill) | With `amazon-6pager` |
| :---: | :---: |
| ![Amazon 6-Pager Baseline](showcase/assets/amazon-6pager-baseline.png) | ![Amazon 6-Pager With Skill](showcase/assets/amazon-6pager-with-skill.png) |

---

## Complete v1 Roster (5 Domains x 2 Masters = 10 Skills)

Every skill automatically responds in the user's language (English, Korean, Japanese, etc.), bundles a `1600x1000` Visual Reference Plate (`assets/reference-sheet.png`), and ships a zero-dependency Node.js verifier.

| Domain | Skill | Inspired By (Unofficial) | Reference Plate | Automated Verifier (`Baseline -> Skill`) |
| :--- | :--- | :--- | :---: | :--- |
| **Design & Data** | [`dieter-rams-ui`](skills/dieter-rams-ui/SKILL.md) | Dieter Rams (10 Principles) | [Plate](skills/dieter-rams-ui/assets/reference-sheet.png) | `check-ui-restraint.mjs` (`FAIL -> PASS`) |
| **Design & Data** | [`edward-tufte-charts`](skills/edward-tufte-charts/SKILL.md) | Edward Tufte | [Plate](skills/edward-tufte-charts/assets/reference-sheet.png) | `check-svg-chartjunk.mjs` (`FAIL -> PASS`) |
| **Presentation** | [`steve-jobs-keynote`](skills/steve-jobs-keynote/SKILL.md) | Steve Jobs & Apple Keynote | [Plate](skills/steve-jobs-keynote/assets/reference-sheet.png) | `check-slide-overflow.mjs` (`FAIL -> PASS`) |
| **Presentation** | [`mckinsey-deck`](skills/mckinsey-deck/SKILL.md) | McKinsey & Company | [Plate](skills/mckinsey-deck/assets/reference-sheet.png) | `check-deck-structure.mjs` (`FAIL -> PASS`) |
| **Planning & Writing** | [`amazon-6pager`](skills/amazon-6pager/SKILL.md) | Amazon Working Backwards | [Plate](skills/amazon-6pager/assets/reference-sheet.png) | `check-narrative-density.mjs` (`FAIL -> PASS`) |
| **Planning & Writing** | [`paul-graham-essay`](skills/paul-graham-essay/SKILL.md) | Paul Graham | [Plate](skills/paul-graham-essay/assets/reference-sheet.png) | `check-pg-essay.mjs` (`FAIL -> PASS`) |
| **Marketing & Copy** | [`david-ogilvy-copy`](skills/david-ogilvy-copy/SKILL.md) | David Ogilvy | [Plate](skills/david-ogilvy-copy/assets/reference-sheet.png) | `check-ogilvy-copy.mjs` (`FAIL -> PASS`) |
| **Marketing & Copy** | [`april-dunford-positioning`](skills/april-dunford-positioning/SKILL.md) | April Dunford | [Plate](skills/april-dunford-positioning/assets/reference-sheet.png) | `check-positioning-canvas.mjs` (`FAIL -> PASS`) |
| **Video & Story** | [`mrbeast-retention-script`](skills/mrbeast-retention-script/SKILL.md) | MrBeast (Jimmy Donaldson) | [Plate](skills/mrbeast-retention-script/assets/reference-sheet.png) | `check-retention-script.mjs` (`FAIL -> PASS`) |
| **Video & Story** | [`pixar-story-spine`](skills/pixar-story-spine/SKILL.md) | Pixar & 22 Rules | [Plate](skills/pixar-story-spine/assets/reference-sheet.png) | `check-story-spine.mjs` (`FAIL -> PASS`) |

---

## Copy, Positioning, Video & Essay Benchmark Cards (5 / 5 Verified)

<details>
<summary>Expand all 5 automated A/B diff cards (<code>david-ogilvy-copy</code>, <code>april-dunford-positioning</code>, <code>paul-graham-essay</code>, <code>mrbeast-retention-script</code>, <code>pixar-story-spine</code>)</summary>

#### `david-ogilvy-copy` - [Before](showcase/benchmarks/david-ogilvy-copy/baseline.md) · [After](showcase/benchmarks/david-ogilvy-copy/with-skill.md)
![David Ogilvy Copy Diff](showcase/assets/david-ogilvy-copy-diff.png)

#### `april-dunford-positioning` - [Before](showcase/benchmarks/april-dunford-positioning/baseline.md) · [After](showcase/benchmarks/april-dunford-positioning/with-skill.md)
![April Dunford Positioning Diff](showcase/assets/april-dunford-positioning-diff.png)

#### `paul-graham-essay` - [Before](showcase/benchmarks/paul-graham-essay/baseline.md) · [After](showcase/benchmarks/paul-graham-essay/with-skill.md)
![Paul Graham Essay Diff](showcase/assets/paul-graham-essay-diff.png)

#### `mrbeast-retention-script` - [Before](showcase/benchmarks/mrbeast-retention-script/baseline.md) · [After](showcase/benchmarks/mrbeast-retention-script/with-skill.md)
![MrBeast Retention Script Diff](showcase/assets/mrbeast-retention-script-diff.png)

#### `pixar-story-spine` - [Before](showcase/benchmarks/pixar-story-spine/baseline.md) · [After](showcase/benchmarks/pixar-story-spine/with-skill.md)
![Pixar Story Spine Diff](showcase/assets/pixar-story-spine-diff.png)

</details>

---

## Real Engineering Tooling (Zero Dependencies, Node >= 18)

```bash
# 1. Validate all 10 skills (frontmatter, 4-part structure, reference-sheet.png, verifiers)
npm run validate

# 2. Smoke-test bundled golden HTML/SVG templates against their craft verifiers
npm run test:scripts

# 3. Reproduce the full 10/10 A/B benchmark scoreboard (Baseline FAIL 10/10 -> Skill PASS 10/10)
npm run benchmark:verify

# 4. Run the quality-gated HTML-to-PDF exporter (blocks export if craft verifier fails!)
npm run export:pdf -- showcase/experiments/exp1-korean-deck/steve-jobs.html out.pdf

# 5. Scaffold a new community master skill
npm run scaffold -- <skill-name> <domain> "<Master Name>"
```

```text
=== Master Souls 10-Skill Automated A/B Verification ===

Skill                        | Baseline   | With Skill
-----------------------------+------------+-----------
steve-jobs-keynote           | FAIL       | PASS
mckinsey-deck                | FAIL       | PASS
david-ogilvy-copy            | FAIL       | PASS
april-dunford-positioning    | FAIL       | PASS
mrbeast-retention-script     | FAIL       | PASS
pixar-story-spine            | FAIL       | PASS
amazon-6pager                | FAIL       | PASS
paul-graham-essay            | FAIL       | PASS
dieter-rams-ui               | FAIL       | PASS
edward-tufte-charts          | FAIL       | PASS

Summary: Baseline FAIL = 10/10 | With-Skill PASS = 10/10
```

---

## Contributing

Want to contribute a new craft engine (e.g., *Richard Feynman Explaining*, *Josef Muller-Brockmann Grid*, *Don Norman Usability*, *Stripe API Docs*)?

Read [CONTRIBUTING.md](CONTRIBUTING.md) and [docs/skill-spec.md](docs/skill-spec.md), scaffold with `npm run scaffold`, include an `assets/reference-sheet.png` plate and a `scripts/check-*.mjs` verifier, and make sure `npm run validate` passes before opening a PR.

---

## Unofficial Attribution & Legal Notice

All skills in **Master Souls** are **unofficial, independent, community-authored guides** inspired by the publicly documented principles, books, lectures, and craft methodologies of the named masters and institutions.

- Not affiliated with, sponsored by, or endorsed by Apple Inc., McKinsey & Company, Ogilvy, April Dunford, MrBeast, Pixar Animation Studios, Amazon, Paul Graham, Braun / Dieter Rams, or Edward Tufte.
- No proprietary slide decks, commercial fonts, copyrighted original works, or confidential materials are included. All code, reference plates, templates, and verifiers are original works under the [MIT License](LICENSE).
