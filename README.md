# Master Souls

> **Infuse your AI agent with the souls of masters.**  
> Stop prompting *"make it good"*. Work like the masters.

**English** | [한국어](README.ko.md)

`master-souls` is an open-source, multi-domain collection of [`skills.sh`](https://skills.sh) / [Agent Skills](https://agentskills.io) modules. Instead of asking an AI agent to "make a sleek deck" or "write persuasive copy" and getting generic AI slop, you install the documented craft systems, structural workflows, anti-slop filters, scoring rubrics, and runnable HTML/SVG verifiers of ten iconic masters across five domains.

---

## Quick Install

Install the full 10-skill collection with the `skills` CLI (works with Claude Code, Cursor, Codex, Windsurf, Gemini CLI, and other Agent Skills compatible tools):

```bash
npx skills add needsbuilder/master-souls
```

List available skills before installing:

```bash
npx skills add needsbuilder/master-souls --list
```

Install a single master skill:

```bash
npx skills add needsbuilder/master-souls --skill steve-jobs-keynote
npx skills add needsbuilder/master-souls --skill amazon-6pager
npx skills add needsbuilder/master-souls --skill edward-tufte-charts
```

---

## The v1 Roster (5 Domains x 2 Masters = 10 Skills)

| Domain | Skill | Inspired By (Unofficial) | Core Craft | Extras Included |
| :--- | :--- | :--- | :--- | :--- |
| **Presentation & Slides** | [`steve-jobs-keynote`](skills/steve-jobs-keynote/SKILL.md) | Steve Jobs & Apple Keynote | 1 Slide 1 Message, 3-act villain/hero arc, 60:30:10 Bento & cinematic visuals | 16:9 HTML->PDF template + overflow linter |
| **Presentation & Slides** | [`mckinsey-deck`](skills/mckinsey-deck/SKILL.md) | McKinsey & Company | Pyramid Principle, Action Titles, SCQA storyline, MECE exhibits | 16:9 HTML->PDF deck + structure linter |
| **Marketing & Copy** | [`david-ogilvy-copy`](skills/david-ogilvy-copy/SKILL.md) | David Ogilvy | Fact-first research, 80% headline rule, specific proof over adjectives | 12 headline formulas + 3 annotated rewrites |
| **Marketing & Copy** | [`april-dunford-positioning`](skills/april-dunford-positioning/SKILL.md) | April Dunford | 5-component positioning canvas (Alternatives -> Capabilities -> Value -> Fit -> Category) | Positioning canvas + sales narrative guide |
| **Video & Storytelling** | [`mrbeast-retention-script`](skills/mrbeast-retention-script/SKILL.md) | MrBeast (Jimmy Donaldson) | Packaging-first click gap, 5-second payoff contract, 30-second pattern resets | Pacing playbook + 2-column retention scripts |
| **Video & Storytelling** | [`pixar-story-spine`](skills/pixar-story-spine/SKILL.md) | Pixar & Emma Coats' 22 Rules | 8-beat Story Spine, "Therefore / But" causality, setup-payoff emotional arcs | 22-rules filter + launch/founder beat sheets |
| **Planning & Writing** | [`amazon-6pager`](skills/amazon-6pager/SKILL.md) | Amazon Working Backwards | Continuous narrative prose (no bullet soup), PR/FAQ, weasel-word purge | Print-ready monochrome HTML + narrative linter |
| **Planning & Writing** | [`paul-graham-essay`](skills/paul-graham-essay/SKILL.md) | Paul Graham | Counter-intuitive opening, spoken-plain prose, self-interrogating discovery arc | Plain-English swap table + annotated essays |
| **Design & Data** | [`dieter-rams-ui`](skills/dieter-rams-ui/SKILL.md) | Dieter Rams (10 Principles) | Less-but-better UI subtraction, honest affordance, monochrome + 1 signal hue | 10-principle UI scorecard + HTML/CSS diffs |
| **Design & Data** | [`edward-tufte-charts`](skills/edward-tufte-charts/SKILL.md) | Edward Tufte | Max Data-Ink Ratio, zero chartjunk, direct labels, slopegraphs & small multiples | Pure-SVG chart kit + SVG chartjunk linter |

Every skill automatically responds in the user's language (English, Korean, Japanese, etc.) while preserving the underlying structural craft.

---

## Live Video & Animation A/B Demos (Same Model, Same Prompt)

We ran independent Control vs. Treatment video renders using **HyperFrames** (`1920x1080`, `30fps`, `15s`) so you can see the difference in motion.

### 1. 2D Character Animation Short (`Claude Opus 5.5` Control vs. `Claude Opus 5.5` + `pixar-story-spine`)
Same model, same 15-second prompt (*"The Last Spark"* - Milo the lantern-bot crossing a rainy windowsill to save a wilted seedling). Driven by our bundled [`assets/reference-sheet.png`](skills/pixar-story-spine/assets/reference-sheet.png) (4-panel Pixar Color Script + 4-plane atmospheric depth blueprint):
- **Left (Baseline)**: Static egg-bot with blank dot eyes, opening title interruption, sparse flat buildings, and a preachy subtitle (`"A LIGHT WORTH SHARING"`).
- **Right (`pixar-story-spine` + Visual Reference Sheet)**: 3-layer glowing city skyline with bokeh & moonlit rain, warm shelter glow, expressive eyebrows & protective posture -> exhausted storm low point -> opening his hinged glass chest to give his last ember -> deep `#0E0C16` dark corners preserved while a localized golden bloom casts crisp rim highlights on Milo, the clay pot, and wet puddles amid rising fireflies.

![Opus 5.5 Pixar Animation Comparison](showcase/animation-benchmark/preview.gif)

Watch full-resolution side-by-side MP4: [`comparison-side-by-side.mp4`](showcase/animation-benchmark/comparison-side-by-side.mp4) | Sources: [Baseline](showcase/animation-benchmark/baseline/index.html) · [With Skill](showcase/animation-benchmark/with-skill/index.html)

### 2. Product Launch Motion Graphics (Control vs. `mrbeast-retention-script` + `steve-jobs-keynote`)
Same 15-second RelayNote prompt.
- **Left (Baseline)**: Stays on one dark navy card background across all 15 seconds; delays the core payoff until second 11.
- **Right (`mrbeast-retention-script` + `steve-jobs-keynote`)**: Instant Frame-0 `45 MIN -> 3 MIN` hook, alternating Obsidian/Light 3-second pattern resets, animated audio-to-neural-engine SVG pipeline, and blocked-cloud enclave reveal.

![RelayNote Motion Graphics Comparison](showcase/video-benchmark/preview.gif)

Watch full-resolution side-by-side MP4: [`comparison-side-by-side.mp4`](showcase/video-benchmark/comparison-side-by-side.mp4) | Sources: [Baseline](showcase/video-benchmark/baseline/index.html) · [With Skill](showcase/video-benchmark/with-skill/index.html)

---

## Real A/B Benchmark: All 10 Skills (Same Model, Same Prompt)

We tested **all 10 skills** in independent Control (no skill) vs. Treatment (with skill) sessions using identical prompts. Full benchmark methodology, verifier outputs, and all 20 raw deliverables live in **[`showcase/README.md`](showcase/README.md)**.

### Visual & Document Skills (5 / 5 Rendered in Headless Chrome)

#### 1. `steve-jobs-keynote` - **-71% text bloat** (Baseline FAIL: 91.8 avg words/slide -> With-Skill PASS: 26.8 avg words/slide + 65% bespoke enclave diagram)
| Baseline (No Skill) | With `steve-jobs-keynote` |
| :---: | :---: |
| ![Keynote Baseline](showcase/assets/steve-jobs-keynote-baseline.png) | ![Keynote With Skill](showcase/assets/steve-jobs-keynote-with-skill.png) |

#### 2. `mckinsey-deck` - **-47% text bloat** (Baseline FAIL: floating nav overlay + 368w slide -> With-Skill PASS: 133.3 avg words/slide, Partner dual-exhibit grid)
| Baseline (No Skill) | With `mckinsey-deck` |
| :---: | :---: |
| ![McKinsey Baseline](showcase/assets/mckinsey-deck-baseline.png) | ![McKinsey With Skill](showcase/assets/mckinsey-deck-with-skill.png) |

#### 3. `dieter-rams-ui` - Deletes fake sidebar, 4 KPI cards & pill clutter; fits all controls + 5 logs cleanly in one calm sheet
| Baseline (No Skill) | With `dieter-rams-ui` |
| :---: | :---: |
| ![Rams UI Baseline](showcase/assets/dieter-rams-ui-baseline.png) | ![Rams UI With Skill](showcase/assets/dieter-rams-ui-with-skill.png) |

#### 4. `amazon-6pager` - Baseline FAIL (**39.5% bullets**, 1 weasel word) -> With-Skill PASS (**0.0% bullets**, 38 prose paragraphs, 0 weasel words)
| Baseline (No Skill) | With `amazon-6pager` |
| :---: | :---: |
| ![Amazon 6-Pager Baseline](showcase/assets/amazon-6pager-baseline.png) | ![Amazon 6-Pager With Skill](showcase/assets/amazon-6pager-with-skill.png) |

#### 5. `edward-tufte-charts` - Baseline FAIL (**6 SVG/integrity violations**) -> With-Skill PASS (**0 violations** across 11 SVGs, 4-figure Tufte broadsheet with white-cut bars & small multiples)
| Baseline (No Skill) | With `edward-tufte-charts` |
| :---: | :---: |
| ![Tufte Charts Baseline](showcase/assets/edward-tufte-charts-baseline.png) | ![Tufte Charts With Skill](showcase/assets/edward-tufte-charts-with-skill.png) |

### Video, Copy, Strategy & Writing Skills (5 / 5 Automated Verifier Diff Cards)

Every non-HTML skill also ships a zero-dependency Node.js verifier (`npm run benchmark:verify`: **Baseline FAIL 10/10 -> With-Skill PASS 10/10**).

#### 6. `mrbeast-retention-script` - Baseline FAIL (0/5 titles <=50 chars, `"Hey guys"` slop) -> With-Skill PASS (3/3 titles 40-43 chars, 19 beats <=28s gap) - [Before](showcase/benchmarks/mrbeast-retention-script/baseline.md) · [After](showcase/benchmarks/mrbeast-retention-script/with-skill.md)
![MrBeast Retention Script Diff](showcase/assets/mrbeast-retention-script-diff.png)

#### 7. `pixar-story-spine` - Baseline FAIL (0 flaw anchors, 0/6 causal markers) -> With-Skill PASS (5 flaw anchors, 6/6 `Therefore/But` markers) - [Before](showcase/benchmarks/pixar-story-spine/baseline.md) · [After](showcase/benchmarks/pixar-story-spine/with-skill.md)
![Pixar Story Spine Diff](showcase/assets/pixar-story-spine-diff.png)

#### 8. `david-ogilvy-copy` - Baseline FAIL (0 headline candidates explored) -> With-Skill PASS (3 winners from 10 formulas, 9 audited facts, 0 buzzwords) - [Before](showcase/benchmarks/david-ogilvy-copy/baseline.md) · [After](showcase/benchmarks/david-ogilvy-copy/with-skill.md)
![David Ogilvy Copy Diff](showcase/assets/david-ogilvy-copy-diff.png)

#### 9. `april-dunford-positioning` - Baseline FAIL (1990s Mad-Libs formula) -> With-Skill PASS (5/5 strict dependency canvas + 3-style category stress-test) - [Before](showcase/benchmarks/april-dunford-positioning/baseline.md) · [After](showcase/benchmarks/april-dunford-positioning/with-skill.md)
![April Dunford Positioning Diff](showcase/assets/april-dunford-positioning-diff.png)

#### 10. `paul-graham-essay` - Baseline FAIL (5-paragraph scaffolding, 0 questions) -> With-Skill PASS (2 self-interrogations, 18.2% short punches) - [Before](showcase/benchmarks/paul-graham-essay/baseline.md) · [After](showcase/benchmarks/paul-graham-essay/with-skill.md)
![Paul Graham Essay Diff](showcase/assets/paul-graham-essay-diff.png)

-> Full reproduction commands and 10/10 verifier scoreboard in **[`showcase/README.md`](showcase/README.md)**.

---

## Not Another Prompt List: The 4-Part Architecture

Every skill in `skills/<skill-name>/` is engineered to the [Master Souls Skill Specification](docs/skill-spec.md):

```text
skills/<skill-name>/
├── SKILL.md                   # Concise operational guide (progressive disclosure)
│   ├── 1. Core Philosophy     # 3-5 falsifiable domain rules (no vague platitudes)
│   ├── 2. Execution Workflow  # Step-by-step deterministic build pipeline
│   ├── 3. Banned AI Slop      # Named LLM habits paired with exact replacements
│   └── 4. Self-Scoring Rubric # 100-point rubric (pass >= 85 before final output)
├── references/                # Deep playbooks + line-by-line Before/After rewrites
├── assets/                    # Zero-CDN HTML/SVG templates (visual & doc skills)
└── scripts/                   # Zero-dependency Node.js linters (visual & doc skills)
```

### Bundled Verification Scripts (10 / 10 Skills)

Every single skill ships a runnable, zero-dependency Node.js (`>=18`) craft verifier that agents run before delivering final output (`npm run benchmark:verify` verifies all 10 pairs: **Baseline FAIL 10/10 -> With-Skill PASS 10/10**):

- `skills/steve-jobs-keynote/scripts/check-slide-overflow.mjs` - Enforces 1-Slide-1-Message word ceiling, bullet cap, and zero thick-`border-left` slop CSS.
- `skills/mckinsey-deck/scripts/check-deck-structure.mjs` - Class-agnostic check for Action Titles, exhibits, source footers, executive word density, and zero floating nav widgets.
- `skills/david-ogilvy-copy/scripts/check-ogilvy-copy.mjs` - Audits headline exploration, quantified hero proof, zero SaaS buzzwords, zero weak CTAs, and zero leaked meta-rubrics.
- `skills/april-dunford-positioning/scripts/check-positioning-canvas.mjs` - Bans 1990s Mad-Libs templates and enforces all 5 Dunford components in strict dependency order.
- `skills/mrbeast-retention-script/scripts/check-retention-script.mjs` - Audits <=50-char mobile titles, timestamped pacing gaps (<=45s), zero intro slop, and zero outro decay.
- `skills/pixar-story-spine/scripts/check-story-spine.mjs` - Verifies explicit protagonist flaw/tension anchors, `Therefore / But` causal spine markers, and zero preachy clichés.
- `skills/amazon-6pager/scripts/check-narrative-density.mjs` - Flags bullet-to-prose ratio violations (>25%), unquantified weasel words, and core 6-page word-budget drift.
- `skills/paul-graham-essay/scripts/check-pg-essay.mjs` - Rejects 5-paragraph scaffolding (`First/Second/Third`), checks mid-essay self-interrogation, and verifies short-punch spoken rhythm.
- `skills/dieter-rams-ui/scripts/check-ui-restraint.mjs` - Audits fake-app chrome bloat, pill-badge clutter, `tabular-nums`, `:focus-visible`, and restrained signal-color economy.
- `skills/edward-tufte-charts/scripts/check-svg-chartjunk.mjs` - Audits inline SVGs for `viewBox`/accessibility, drop shadows, heavy grids, rainbow palettes, pie charts, and detached legends.

---

## Local Development & Verification

Clone the repository and run the automated quality gates (Node.js >= 18, zero external dependencies):

```bash
# Validate all 10 skills against the skills.sh & Master Souls 4-Part Standard
npm run validate

# Smoke-test all 4 HTML/SVG verification scripts against their bundled golden templates
npm run test:scripts

# Scaffold a new community master skill
npm run scaffold -- <skill-name> <domain> "<Master Name>"
```

---

## Contributing

Want to add a new master soul (e.g., *Richard Feynman Explaining*, *Jony Ive Industrial Critique*, *Don Norman Usability*, *Robert McKee Screenplay*)?

Read [CONTRIBUTING.md](CONTRIBUTING.md) and [docs/skill-spec.md](docs/skill-spec.md), scaffold from `templates/skill-template/`, and make sure `npm run validate` passes with zero errors before opening a PR.

---

## Unofficial Attribution & Legal Notice

All skills in **Master Souls** are **unofficial, independent, community-authored guides** inspired by the publicly documented principles, books, lectures, and craft methodologies of the named masters and institutions.

- This project is **not affiliated with, sponsored by, or endorsed by** Apple Inc., McKinsey & Company, Ogilvy, April Dunford, MrBeast, Pixar Animation Studios, Amazon, Paul Graham, Braun / Dieter Rams, or Edward Tufte.
- No proprietary slide decks, commercial fonts, copyrighted original works, or confidential materials are included. Every template, example, and verifier script in this repository is original and released under the [MIT License](LICENSE).
