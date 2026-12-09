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
| 3 | `david-ogilvy-copy` | Marketing | Manual Craft Audit | 10-to-3 headline exploration; fact-packed hero headline ($49/mo vs $38,400 saved); zero fabricated claims | [Prompt](benchmarks/david-ogilvy-copy/prompt.md) · [Before](benchmarks/david-ogilvy-copy/baseline.md) · [After](benchmarks/david-ogilvy-copy/with-skill.md) |
| 4 | `april-dunford-positioning` | Marketing | Manual Craft Audit | Replaces Mad-Libs template with strict 5-component dependency canvas, 3-style category test & 5-beat sales narrative | [Prompt](benchmarks/april-dunford-positioning/prompt.md) · [Before](benchmarks/april-dunford-positioning/baseline.md) · [After](benchmarks/april-dunford-positioning/with-skill.md) |
| 5 | `mrbeast-retention-script` | Video | Manual Craft Audit | Cuts title from 67 -> 44 chars; locks 0:00-0:15 Click-to-Payoff, <=30s pattern resets, 48.6% twist, live climax + binge bridge | [Prompt](benchmarks/mrbeast-retention-script/prompt.md) · [Before](benchmarks/mrbeast-retention-script/baseline.md) · [After](benchmarks/mrbeast-retention-script/with-skill.md) |
| 6 | `pixar-story-spine` | Video | Manual Craft Audit | Replaces flat chronological VO with flawed protagonist, Rule #12 cliché purge, 8-beat `THEREFORE/BUT` spine & physical setup/payoff | [Prompt](benchmarks/pixar-story-spine/prompt.md) · [Before](benchmarks/pixar-story-spine/baseline.md) · [After](benchmarks/pixar-story-spine/with-skill.md) |
| 7 | `amazon-6pager` | Planning | **FAIL (39.5% bullets, 1 weasel)** -> **PASS (0% bullets, 0 weasel)** | 17 bullets eliminated -> 38 continuous prose paragraphs, monograph masthead + Single-Threaded Owners | [Prompt](benchmarks/amazon-6pager/prompt.md) · [Before](benchmarks/amazon-6pager/baseline.html) · [After](benchmarks/amazon-6pager/with-skill.html) |
| 8 | `paul-graham-essay` | Writing | Manual Craft Audit | Replaces 5-paragraph school structure ("First... Second... Third...") with spoken discovery arc, mid-essay self-interrogation & footnotes | [Prompt](benchmarks/paul-graham-essay/prompt.md) · [Before](benchmarks/paul-graham-essay/baseline.md) · [After](benchmarks/paul-graham-essay/with-skill.md) |
| 9 | `dieter-rams-ui` | Design | Visual & Subtraction Audit | Deletes fake sidebar, 4 unrequested KPI cards, nested boxes & pill badges; fits all controls + 5 logs cleanly in one flat sheet | [Prompt](benchmarks/dieter-rams-ui/prompt.md) · [Before](benchmarks/dieter-rams-ui/baseline.html) · [After](benchmarks/dieter-rams-ui/with-skill.html) |
| 10 | `edward-tufte-charts` | Data Viz | **FAIL (6 violations)** -> **PASS (0 violations)** | 11/11 accessible SVGs, <=1 focal hue, 4-figure Tufte broadsheet (range-frame line, white-cut bars, sparklines, small multiples) | [Prompt](benchmarks/edward-tufte-charts/prompt.md) · [Before](benchmarks/edward-tufte-charts/baseline.html) · [After](benchmarks/edward-tufte-charts/with-skill.html) |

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

## Text & Strategy A/B Comparisons (5 Markdown Skills)

### 6. `david-ogilvy-copy` (ColdVault Pharmacy Sensor Landing Page)

| Dimension | Baseline (No Skill) | With `david-ogilvy-copy` |
| :--- | :--- | :--- |
| **Hero Headline** | *"Protect Your Pharmacy's Biologics Before a Silent Freezer Failure Costs You $38,400."* | *"The $49/Month Cellular Sensor That Caught 19 Pharmacy Freezer Failures in 2026, Saving an Average of $38,400 Per Incident"* |
| **Craft Discipline** | Single-shot draft with generic filler (*"ColdVault eliminates that blind spot."*) | Fact-Mining Audit first; explores 10 headlines across 7 formulas and picks top 3; explicitly flags unverified claims with `[INSERT VERIFIED ...]` |

### 7. `april-dunford-positioning` (SQLGuard Positioning & Sales Pitch)

| Dimension | Baseline (No Skill) | With `april-dunford-positioning` |
| :--- | :--- | :--- |
| **Structure** | Opens with a 1990s Mad-Libs Positioning Statement (*"For ... who ... SQLGuard is ... Unlike ..."*) | Enforces strict 5-component dependency order (`Alternatives -> Capabilities -> Value -> Fit -> Category`) + 3-style Category Stress-Test |
| **Evidence Hygiene** | Blends assumptions into firmographic bullets | Separates confirmed deal reality from `[VALIDATE WITH BEST-FIT CUSTOMERS]` gaps with 5 switching-trigger interview questions + 5-beat sales narrative |

### 8. `mrbeast-retention-script` (48-Hour $500 Micro-SaaS YouTube Package)

| Dimension | Baseline (No Skill) | With `mrbeast-retention-script` |
| :--- | :--- | :--- |
| **Primary Title** | *"I Tried to Make $500 With a Micro-SaaS in 48 Hours ($0 Ads, 0 Followers)"* (67 chars - truncated on mobile) | *"Build a $500 SaaS in 48 Hours or Lose $1,000"* (44 chars; 3-element thumbnail with zero repeated words) |
| **Retention Engineering** | Standard 0:00-0:30 intro and linear build recap | Locks 0:00-0:15 Click-to-Payoff contract, nested Macro/Meso/Micro loops, <=30s pattern resets, 48.6% twist, exact 913-word / 152.2 WPM 2-column script, and live $1,000 charity climax ($490 at 00:00:00) |

### 9. `pixar-story-spine` (Harbor 90-Second Launch Film)

| Dimension | Baseline (No Skill) | With `pixar-story-spine` |
| :--- | :--- | :--- |
| **Opening & Narrative Spine** | Warm chronological documentary VO (*"When my dad's health changed, our whole family showed up..."*) | Anchors on one flawed human protagonist (Claire's martyr-control belief), discards obvious clichés (Rule #12), compresses cast (Rule #14), and runs an explicit 8-beat `THEREFORE / BUT` causal spine |
| **Product Integration** | Feature-walkthrough transition mid-film | Harbor enters strictly as the earned catalyst after her low point (~8 seconds of total UI), tied back via physical `[SETUP]` / `[PAYOFF]` objects |

### 10. `paul-graham-essay` (Why Bolted-On AI Features Fail)

| Dimension | Baseline (No Skill) | With `paul-graham-essay` |
| :--- | :--- | :--- |
| **Opening & Architecture** | 5-paragraph school essay (*"Legacy software fails at AI productivity for three structural reasons: ... First ... Second ... Third ..."*) | Opens on a concrete reflex (*"Before they type a word, their mouse drifts to the corner and clicks the tiny X to close the new AI assistant."*) and follows a discovery arc in plain spoken prose |
| **Self-Interrogation & Ending** | One-sided argument ending in a neat summary | Pauses mid-essay to challenge its own thesis (*"Wait - does that mean every big software company is doomed... Not quite."* + concedes code autocomplete), adds 2 PG-style footnotes, and closes with: *"Small tools win not because they have smarter models, but because they have nothing old to defend."* |

---

## Reproducing the Benchmark

```bash
# Re-run all 4 automated HTML/SVG verifiers against both baseline and with-skill outputs
for pair in \
  "steve-jobs-keynote|skills/steve-jobs-keynote/scripts/check-slide-overflow.mjs" \
  "mckinsey-deck|skills/mckinsey-deck/scripts/check-deck-structure.mjs" \
  "amazon-6pager|skills/amazon-6pager/scripts/check-narrative-density.mjs" \
  "edward-tufte-charts|skills/edward-tufte-charts/scripts/check-svg-chartjunk.mjs"; do
  skill="${pair%%|*}"
  script="${pair##*|}"
  echo "=== $skill ==="
  node "$script" "showcase/benchmarks/$skill/baseline.html" || true
  node "$script" "showcase/benchmarks/$skill/with-skill.html"
done

# Re-capture rendered PNGs with Playwright + Chrome
python3 scripts/capture-benchmark-screenshots.py
```
