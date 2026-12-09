---
name: mckinsey-deck
description: Build rigorous, executive-ready consulting decks and strategy presentations inspired by McKinsey & Company frameworks. Use when asked to create a strategy deck, board presentation, executive summary slides, SCQA storyline, MECE breakdown, waterfall bridge exhibit, or rewrite a vague corporate presentation with Action Titles and data-backed proof.
license: MIT
metadata:
  author: needsbuilder
  collection: master-souls
  domain: presentation-slides
  inspired_by: "McKinsey & Company Consulting Decks (Unofficial)"
  version: "1.0.0"
---

# McKinsey-Style Consulting Deck Craft

> **Unofficial / Inspired by McKinsey & Company Consulting Decks**: This skill is an independent, community-authored guide distilled from publicly documented management consulting communication methods (Pyramid Principle, SCQA, MECE, and exhibit-led slide design). It is not affiliated with, endorsed by, or reproducing proprietary assets from McKinsey & Company.

Turn messy research, financial data, and strategic options into board-ready presentations where an executive can read only the slide titles in 90 seconds and grasp the full recommendation, proof, and execution plan.

## 1. Core Philosophy

1. **Pyramid Principle and Answer-First**: Never make an executive wait until slide 12 to learn the recommendation. State the governing conclusion and quantified impact on Slide 1, then unfold the supporting arguments underneath in logical layers.
2. **Action Titles Carry the Full Takeaway**: Every content slide header must be a complete, falsifiable claim with a verb and a concrete implication (typically 8 to 18 words), never a static topic label like "Market Overview" or "Financials". Reading only the Action Titles in sequence (the dot-dash test) must tell the entire story coherently.
3. **SCQA Storyline Architecture**: Structure the executive narrative around four disciplined beats: **Situation** (uncontroversial shared baseline), **Complication** (the change, threat, or gap creating urgency), **Question** (the exact decision the executive must make), and **Answer** (the recommended strategy and quantified upside).
4. **MECE Decomposition**: Every categorization, value tree, root-cause diagnosis, and action plan must be **Mutually Exclusive** (zero overlap between buckets) and **Collectively Exhaustive** (zero blind spots or missing drivers). Never mix dimensions like "Enterprise", "North America", and "Marketing" in the same row.
5. **Exhibit-Driven Proof with Source and Unit Discipline**: Claims earn credibility through structured visual exhibits (bridges, bars, decomposition tables, 2x2 matrices), not decorative icons or unsubstantiated assertions. Every exhibit states explicit units (`$M`, `%`, `bps`), highlights the single key insight in consulting navy (`#0B3D91`) against muted gray context, and carries a `.slide-source` footer.

## 2. Step-by-Step Execution Workflow

Match the user's language across all Action Titles, exhibits, takeaways, and footnotes. For Korean decks, always include `word-break: keep-all` and crisp tabular numbers (`font-variant-numeric: tabular-nums`) so tables and titles align cleanly.

### Step 1: Synthesize the SCQA Spine and Governing Answer
Before designing a single slide, read `references/scqa-and-mece.md` and lock down:
- **Governing Answer**: One crisp sentence combining the recommendation, quantified target, and time horizon (e.g., "Consolidating three regional warehouses and repricing low-margin SKUs unlocks $14.2M in EBITDA within 12 months").
- **SCQA Frame**: Confirm Situation, Complication, Question, and Answer with zero fluff.
- **MECE Logic Tree**: Break the Governing Answer into 2 to 4 mutually exclusive, collectively exhaustive supporting arguments.

### Step 2: Write the Dot-Dash Storyboard
Draft the full deck as a numbered list of Action Titles alone before writing body text:
1. Read only the Action Titles from Slide 1 to the last slide.
2. Confirm each title builds logically on the previous one using "therefore" or "because" connectors.
3. Eliminate or rewrite any title that merely names a topic without stating a conclusion.

### Step 3: Match Every Claim to the Right Exhibit
Load `references/chart-selection-guide.md` and choose the exact visual form for each slide's analytical message:
- **Bridge / Waterfall**: Explaining how a baseline transforms into a target (`Starting EBITDA -> +Price -> +Cost Cuts -> Target EBITDA`).
- **Ranked Horizontal Bar**: Comparing magnitude across segments, products, or competitors.
- **Stacked Composition / Marimekko**: Showing share of total across categories.
- **Structured MECE Table**: Comparing levers across impact, effort, owner, and timeline.
- **2x2 Prioritization Matrix or Phased Gantt Roadmap**: Sequencing execution decisions.

### Step 4: Build the Self-Contained 16:9 HTML Deck
Start from `assets/mckinsey-deck-template.html` as the layout and typographic baseline:
- Fixed 16:9 consulting canvas (`1280px x 720px`) with `@page { size: 1280px 720px; margin: 0; }` for crisp print-to-PDF delivery.
- Crisp monochrome white background (`#FFFFFF`), deep ink (`#111827`), neutral grays (`#4B5563`, `#E5E7EB`), thin `1px` hairlines, and a single restrained consulting navy accent (`#0B3D91`).
- Mandatory semantic slide regions on every content slide (`data-slide-type="content"`):
  - `<h2 class="action-title">`: Full takeaway claim.
  - `<div class="exhibit">`: Clean inline SVG chart, structured MECE table, or phased roadmap.
  - Key Takeaway / Synthesis strip summarizing the "so what" in 1 to 2 crisp bullets.
  - `<footer class="slide-source">`: Exact data source, scope, and measurement units.
- Zero external CDNs; render all charts and diagrams as crisp, directly labeled inline SVG.

### Step 5: Verify Deck Structure and Dot-Dash Flow
Run the bundled zero-dependency verifier before exporting to PDF or delivering:

```bash
node scripts/check-deck-structure.mjs <path-to-deck.html>
```

Inspect the printed Dot-Dash Storyline output to confirm the Action Titles read as a complete executive argument on their own.

### Step 6: Self-Score and Refine
Grade the deck against Section 4 below. If the score is under 85/100, tighten weak Action Titles, fix non-MECE buckets, add missing sources/units, and re-run `scripts/check-deck-structure.mjs`.

## 3. Banned AI Slop Patterns

| Banned AI Slop Pattern | Why It Fails Executive Scrutiny | Master Consulting Replacement |
| :--- | :--- | :--- |
| **Topic-Label Titles ("Market Overview", "Agenda", "Next Steps")** | Wastes the highest-attention real estate on the slide and forces the reader to hunt for the point. | Complete Action Title with verb and quantified takeaway ("Enterprise churn rose 420 bps as mid-market onboarding stalled"). |
| **Non-MECE Overlapping Buckets** | Mixes causes with symptoms or regions with products, undermining analytical rigor. | Strict MECE tree on a single dimension per level (e.g., Price vs. Volume vs. Mix, or Acquire vs. Retain vs. Expand). |
| **Decorative Icon Cards Instead of Exhibits** | Three generic rocket/gear icons with vague blurbs prove nothing to a CFO or board. | Data-backed inline SVG chart, bridge, or structured MECE table with explicit numbers and units. |
| **Missing Sources, Units, and Timeframes** | Unattributed numbers trigger immediate pushback and stall executive decisions. | Explicit units in every header/axis (`$M`, `%`, `FY25-FY26`) plus a `.slide-source` footer on every exhibit slide. |
| **Thick Colored `border-left` Bars & Rainbow Badges** | Generic LLM styling that cheapens board materials and breaks visual hierarchy. | Crisp `1px` horizontal hairlines, clean white space, muted gray baseline, and one navy accent (`#0B3D91`) strictly for the focal data point. |
| **Unsubstantiated Recommendations ("Optimize Operations")** | Vague verbs without owner, quantified impact, or timeline cannot be executed. | Specific lever, dollar/percentage impact, accountable owner, and quarter-by-quarter milestone. |

## 4. Self-Scoring Rubric

Score the completed presentation out of 100 points before delivery. **Pass threshold: 85/100.** Revise any failing dimension before presenting.

| Criterion | Weight | Scoring Benchmark |
| :--- | :---: | :--- |
| **1. Answer-First & Dot-Dash Storyline** | 25 pts | Slide 1 gives the complete SCQA answer; reading every `.action-title` in sequence tells a complete, logical, falsifiable executive argument (`check-deck-structure.mjs` passes). |
| **2. MECE Rigor & Analytical Depth** | 20 pts | Every breakdown, lever table, and issue tree is mutually exclusive and collectively exhaustive with clear root causes and no overlapping buckets. |
| **3. Exhibit Craft & Direct Data Labeling** | 20 pts | Every analytical claim is backed by the right chart/table type, directly labeled values, navy-vs-gray focus contrast, and zero decorative filler. |
| **4. Source, Unit & Actionability Discipline** | 20 pts | Every exhibit slide includes `.slide-source`, explicit units/timeframes, and concrete recommendations tied to impact, owner, and timeline. |
| **5. Executive Monochrome Design & PDF Hygiene** | 15 pts | Self-contained 16:9 HTML (`1280x720`), zero CDN, zero thick `border-left` slop or rainbow pills, clean 1px hairlines, `word-break: keep-all`, and zero overflow. |

**Mandatory Rewrite Rule**: If any content slide uses a generic topic label as its title, omits `.slide-source` on an exhibit, or contains non-MECE overlapping categories, rewrite that slide and re-run `scripts/check-deck-structure.mjs` before finalizing.
