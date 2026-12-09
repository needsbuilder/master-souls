# Master Souls A/B Benchmark Showcase (All 10 Skills)

Every skill in **Master Souls** was tested in a controlled, independent A/B benchmark:

- **Control (`baseline`)**: A fresh, isolated AI agent session given the exact user prompt with **zero access** to `skills/`, `docs/`, or `templates/`, asked to do its normal best work.
- **Treatment (`with-skill`)**: A fresh, isolated AI agent session using the **same model and identical user prompt**, instructed to load and follow `skills/<skill-name>/SKILL.md` along with its `references/`, `assets/`, and `scripts/`.

All 10 identical prompts live in [`benchmarks/prompts.json`](benchmarks/prompts.json), and all 20 raw deliverables (`baseline` + `with-skill`) are committed under `showcase/benchmarks/<skill-name>/` for full transparency.

---

## Executive Scorecard (10 / 10 Skills)

| # | Skill | Domain | Objective Verifier (Baseline -> With Skill) | Measured Difference | Raw A/B Files |
| :-: | :--- | :--- | :--- | :--- | :--- |
| 1 | `steve-jobs-keynote` | Presentation | **FAIL (5 errors)** -> **PASS (0 errors)** | Avg words/slide cut **-71%** (91.8 -> 26.8); 65%+ bespoke Local-Device Enclave SVG + Light/Dark stage | [Prompt](benchmarks/steve-jobs-keynote/prompt.md) · [Before](benchmarks/steve-jobs-keynote/baseline.html) · [After](benchmarks/steve-jobs-keynote/with-skill.html) |
| 2 | `mckinsey-deck` | Presentation | **FAIL (5 errors, 2 warns)** -> **PASS (0 errors)** | Avg words/slide cut **-47%** (252 -> 133.3); eliminates floating UI overlay & 368-word slide bloat; Partner dual-exhibit grid | [Prompt](benchmarks/mckinsey-deck/prompt.md) · [Before](benchmarks/mckinsey-deck/baseline.html) · [After](benchmarks/mckinsey-deck/with-skill.html) |
| 3 | `david-ogilvy-copy` | Marketing | **FAIL (1 violation)** -> **PASS (0 violations)** | 0 -> 3 formula headline candidates; 9 distinct audited facts (29 mentions), 0 buzzwords, 0 weak CTAs | [Prompt](benchmarks/david-ogilvy-copy/prompt.md) · [Before](benchmarks/david-ogilvy-copy/baseline.md) · [After](benchmarks/david-ogilvy-copy/with-skill.md) |
| 4 | `april-dunford-positioning` | Marketing | **FAIL (4 violations)** -> **PASS (0 violations)** | Replaces 1990s Mad-Libs statement with strict 5/5 Dunford canvas, 3-style category test & 5-beat narrative | [Prompt](benchmarks/april-dunford-positioning/prompt.md) · [Before](benchmarks/april-dunford-positioning/baseline.md) · [After](benchmarks/april-dunford-positioning/with-skill.md) |
| 5 | `mrbeast-retention-script` | Video | **FAIL (3 violations)** -> **PASS (0 violations)** | Titles <=50 chars: 0/5 -> 3/3 (40-43 chars); 19 beats (max gap 28s); 0 intro slop, 0 outro decay, 0 buzzwords | [Prompt](benchmarks/mrbeast-retention-script/prompt.md) · [Before](benchmarks/mrbeast-retention-script/baseline.md) · [After](benchmarks/mrbeast-retention-script/with-skill.md) |
| 6 | `pixar-story-spine` | Video | **FAIL (2 violations)** -> **PASS (0 violations)** | Protagonist flaw anchors: 0 -> 5; causal spine markers (`Therefore/But`): 0/6 -> 6/6; 57 crisp shoot-ready lines | [Prompt](benchmarks/pixar-story-spine/prompt.md) · [Before](benchmarks/pixar-story-spine/baseline.md) · [After](benchmarks/pixar-story-spine/with-skill.md) |
| 7 | `amazon-6pager` | Planning | **FAIL (39.5% bullets, 1 weasel)** -> **PASS (0% bullets, 0 weasel)** | 17 bullets eliminated -> 38 continuous prose paragraphs, monograph masthead + Single-Threaded Owners | [Prompt](benchmarks/amazon-6pager/prompt.md) · [Before](benchmarks/amazon-6pager/baseline.html) · [After](benchmarks/amazon-6pager/with-skill.html) |
| 8 | `paul-graham-essay` | Writing | **FAIL (4 violations)** -> **PASS (0 violations)** | Eliminates 5-paragraph scaffolding & `First/Second/Third`; adds 2 mid-essay self-interrogations + 18.2% short punches | [Prompt](benchmarks/paul-graham-essay/prompt.md) · [Before](benchmarks/paul-graham-essay/baseline.md) · [After](benchmarks/paul-graham-essay/with-skill.md) |
| 9 | `dieter-rams-ui` | Design | **FAIL (4 violations, 1 warn)** -> **PASS (0 violations)** | Deletes fake sidebar, 4 KPI cards, 6 pill badges & 25px shadow; single `#D9480F` signal hue + `tabular-nums` | [Prompt](benchmarks/dieter-rams-ui/prompt.md) · [Before](benchmarks/dieter-rams-ui/baseline.html) · [After](benchmarks/dieter-rams-ui/with-skill.html) |
| 10 | `edward-tufte-charts` | Data Viz | **FAIL (6 violations)** -> **PASS (0 violations)** | 11/11 accessible SVGs, <=1 focal hue, 4-figure Tufte broadsheet (range-frame line, white-cut bars, sparklines, small multiples) | [Prompt](benchmarks/edward-tufte-charts/prompt.md) · [Before](benchmarks/edward-tufte-charts/baseline.html) · [After](benchmarks/edward-tufte-charts/with-skill.html) |

---

## Live Video & Character Animation A/B Renders (HyperFrames 1080p 30fps)

### 2D Character Animation (`Claude Opus 5.5` Control vs `Claude Opus 5.5` + `pixar-story-spine`)
![Opus 5.5 Pixar Animation Comparison](animation-benchmark/preview.gif)
- Side-by-side MP4: [`animation-benchmark/comparison-side-by-side.mp4`](animation-benchmark/comparison-side-by-side.mp4)
- Keyframes: [4.8s Trying](animation-benchmark/frame-02.png) · [8.0s Low Point](animation-benchmark/frame-03.png) · [11.2s Choice](animation-benchmark/frame-04.png) · [14.0s Resolution](animation-benchmark/frame-05.png)
- HyperFrames Sources: [Baseline](animation-benchmark/baseline/index.html) · [With Skill](animation-benchmark/with-skill/index.html)

### Product Launch Motion Graphics (Control vs `mrbeast-retention-script` + `steve-jobs-keynote`)
![RelayNote Motion Graphics Comparison](video-benchmark/preview.gif)
- Side-by-side MP4: [`video-benchmark/comparison-side-by-side.mp4`](video-benchmark/comparison-side-by-side.mp4)
- HyperFrames Sources: [Baseline](video-benchmark/baseline/index.html) · [With Skill](video-benchmark/with-skill/index.html)

---

## Visual A/B Comparisons (5 HTML/SVG Skills Rendered in Headless Chrome)

### 1. `steve-jobs-keynote` (RelayNote 5-Slide Product Launch)

- **Verifier (`check-slide-overflow.mjs`)**: Baseline **FAIL** (5/5 slides broke the 65-word ceiling; 89 to 111 words/slide, avg 91.8) vs. With-Skill **PASS** (15 to 39 words/slide, avg 26.8, 0 bullets, **-71% text bloat** + 65%+ bespoke Local-Device Enclave SVG diagram).

| Baseline (No Skill) | With `steve-jobs-keynote` |
| :---: | :---: |
| ![Keynote Baseline](assets/steve-jobs-keynote-baseline.png) | ![Keynote With Skill](assets/steve-jobs-keynote-with-skill.png) |

---

### 2. `mckinsey-deck` ($3.6M SaaS NDR Recovery Executive Deck)

- **Verifier (`check-deck-structure.mjs`, class-agnostic)**: Baseline **FAIL** (5 errors, 2 warnings: floating Prev/Next/Present overlay overlapping footer + 243-word and 368-word slides) vs. With-Skill **PASS** (0 errors, 133.3 avg words/slide, **-47% bloat**, Partner dual-exhibit grid with anchored `62%` / `78%` hero stats & 3-column So-What strip).

| Baseline (No Skill) | With `mckinsey-deck` |
| :---: | :---: |
| ![McKinsey Baseline](assets/mckinsey-deck-baseline.png) | ![McKinsey With Skill](assets/mckinsey-deck-with-skill.png) |

---

### 3. `dieter-rams-ui` (Webhook Delivery & Retry Settings Control Panel)

- **Design Subtraction**: Baseline invents an unrequested left navigation sidebar, 4 KPI cards, nested rounded containers, green status pills, and a blue `Recommended` badge, pushing Signing Secret, Delivery Logs, and Save Changes completely below the fold. With-Skill removes every decorative container into one calm `#FFFFFF` sheet on `#F7F7F5` paper, exposing every requested control and all 5 tabular delivery logs at a glance with a single `#D9480F` functional signal color reserved solely for `Save changes`.

| Baseline (No Skill) | With `dieter-rams-ui` |
| :---: | :---: |
| ![Rams UI Baseline](assets/dieter-rams-ui-baseline.png) | ![Rams UI With Skill](assets/dieter-rams-ui-with-skill.png) |

---

### 4. `amazon-6pager` (Support Stack Consolidation Memo + PR/FAQ)

- **Verifier (`check-narrative-density.mjs`)**: Baseline **FAIL** (39.5% bullet ratio across 17 bullet points, 1 unquantified weasel word `"quickly"`, wrapped KPI values before dropping into bullet soup) vs. With-Skill **PASS** (0.0% bullet ratio across 38 narrative paragraphs, 0 weasel words, crisp monograph Decision Ask + non-wrapping 4-column headline strip + Single-Threaded Owners).

| Baseline (No Skill) | With `amazon-6pager` |
| :---: | :---: |
| ![Amazon 6-Pager Baseline](assets/amazon-6pager-baseline.png) | ![Amazon 6-Pager With Skill](assets/amazon-6pager-with-skill.png) |

---

### 5. `edward-tufte-charts` (Cloud Region Reliability & Latency Report)

- **Verifier (`check-svg-chartjunk.mjs`)**: Baseline **FAIL** (6 violations: 5 SVGs missing accessible `<title>`/`aria-label`, missing `<figcaption>` / source attribution, 2 saturated hues per chart) vs. With-Skill **PASS** (0 violations across 11 SVGs, <=1 focal hue isolating SA-East, 4-figure archival broadsheet combining range-frame line chart, white-grid-cut downtime bars, sparkline scorecard, and 4-panel small multiples in one view).

| Baseline (No Skill) | With `edward-tufte-charts` |
| :---: | :---: |
| ![Tufte Charts Baseline](assets/edward-tufte-charts-baseline.png) | ![Tufte Charts With Skill](assets/edward-tufte-charts-with-skill.png) |

---

## Text, Video & Strategy A/B Comparisons (5 Automated Verifier Diff Cards)

### 6. `mrbeast-retention-script` (48-Hour $500 Micro-SaaS YouTube Package)
- **Verifier (`check-retention-script.mjs`)**: Baseline **FAIL** (0/5 titles <= 50 chars, `"Hey guys"` intro slop, `"unlock"` buzzword) vs. With-Skill **PASS** (3/3 titles 40-43 chars, 19 beats with max gap 28s, 0 slop).

![MrBeast Retention Script Diff](assets/mrbeast-retention-script-diff.png)

### 7. `pixar-story-spine` (Harbor 90-Second Launch Film & Beat Sheet)
- **Verifier (`check-story-spine.mjs`)**: Baseline **FAIL** (0 protagonist flaw anchors, 0/6 causal spine markers) vs. With-Skill **PASS** (5 protagonist tension anchors, 6/6 `Therefore/But` causal markers, 57 shoot-ready lines).

![Pixar Story Spine Diff](assets/pixar-story-spine-diff.png)

### 8. `david-ogilvy-copy` (ColdVault Pharmacy Sensor Landing Page)
- **Verifier (`check-ogilvy-copy.mjs`)**: Baseline **FAIL** (0 explored headline candidates, generic filler) vs. With-Skill **PASS** (3 headline winners from 10 formulas, 9 audited numeric facts / 29 proof mentions, 0 buzzwords).

![David Ogilvy Copy Diff](assets/david-ogilvy-copy-diff.png)

### 9. `april-dunford-positioning` (SQLGuard Positioning & Sales Narrative)
- **Verifier (`check-positioning-canvas.mjs`)**: Baseline **FAIL** (banned 1990s Mad-Libs formula + 3 missing/out-of-order components) vs. With-Skill **PASS** (0 Mad-Libs, 5/5 strict dependency order, 3-style category stress-test & 5-beat sales narrative).

![April Dunford Positioning Diff](assets/april-dunford-positioning-diff.png)

### 10. `paul-graham-essay` (Why Bolted-On AI Features Fail)
- **Verifier (`check-pg-essay.mjs`)**: Baseline **FAIL** (5-paragraph scaffolding, `First/Second/Third`, 0 body questions, 11.5% short punches) vs. With-Skill **PASS** (0 scaffolding/jargon, 2 mid-essay self-interrogations, 18.2% short punches).

![Paul Graham Essay Diff](assets/paul-graham-essay-diff.png)

---

## Reproducing the Benchmark

```bash
# Run all 10 automated verifiers across all 10 Baseline vs With-Skill pairs
npm run benchmark:verify

# Re-capture HTML screenshots and editorial diff cards with Playwright + Chrome
python3 scripts/capture-benchmark-screenshots.py
python3 scripts/render-text-diff-cards.py
```
