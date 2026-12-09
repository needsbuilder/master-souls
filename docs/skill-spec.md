# Master Souls Skill Specification

Every skill in `master-souls` follows the [Agent Skills (`skills.sh`)](https://agentskills.io) specification plus the **Master Souls 4-Part Quality Standard**.

This standard exists to separate real domain craft from vague prompt wrappers.

## 1. Directory Layout

```text
skills/<skill-name>/
├── SKILL.md                  # Required: YAML frontmatter + 4-part operational guide
├── assets/
│   ├── reference-sheet.png   # Required: 1600x1000 Visual & Structural Reference Sheet
│   └── <template>.html       # Required for visual/document skills: runnable HTML/SVG blueprint
├── references/               # Required: At least 1 deep reference file with annotated examples
│   ├── <domain-guide>.md
│   └── annotated-examples.md
└── scripts/                  # Required: Zero-dependency Node.js craft verifier (`check-*.mjs`)
```

## 2. YAML Frontmatter Contract

```yaml
---
name: <skill-name>
description: <What the skill produces and exact trigger phrases. Max 1024 chars.>
license: MIT
metadata:
  author: needsbuilder
  collection: master-souls
  domain: <presentation-slides | marketing-copy | video-storytelling | planning-writing | design-data>
  inspired_by: "<Master or Institution> (Unofficial)"
  version: "1.0.0"
---
```

Rules enforced by `npm run validate`:
- `name` matches the directory name, uses lowercase letters, digits, and single hyphens only (`^[a-z0-9]+(-[a-z0-9]+)*$`), max 64 chars.
- `description` is non-empty, between 40 and 1024 chars, and states both capability and trigger conditions.
- `license` is `MIT`.
- `metadata.inspired_by` explicitly includes `(Unofficial)`.

## 3. Required Unofficial Disclaimer

Immediately below the H1 heading in `SKILL.md`, include a concise disclaimer blockquote:

```markdown
> **Unofficial / Inspired by ...**: This skill is an independent, community-authored guide distilled from publicly documented principles. It is not affiliated with, endorsed by, or reproducing proprietary assets from ...
```

## 4. The 4-Part Body Structure

Every `SKILL.md` must contain these four H2 sections in order:

1. **`## 1. Core Philosophy`** - 3 to 5 concrete, falsifiable principles. Each principle states an operational rule, not a motivational slogan.
2. **`## 2. Step-by-Step Execution Workflow`** - Deterministic numbered stages from intake to final output. Explicitly links to `references/` (and `assets/` / `scripts/` when present) so agents load detail progressively. Instructs the agent to respond in the user's language.
3. **`## 3. Banned AI Slop Patterns`** - A markdown table or checklist naming specific generic LLM failure modes and the exact Master-grade replacement for each.
4. **`## 4. Self-Scoring Rubric`** - A 100-point rubric broken into 5 weighted criteria with a pass threshold (minimum 85/100) and a mandatory rewrite rule before presenting the final output.

## 5. Reference Quality Bar

Every skill must include at least one file under `references/` containing:
- Real **Before (Generic AI Slop)** vs **After (Master Applied)** comparisons with line-by-line annotations explaining *why* the revision works.
- Reusable structural patterns, checklists, or formulas that stay out of `SKILL.md` until needed (progressive disclosure).

## 6. Visual and Document Skill Requirements

Skills that produce visual or formatted deliverables (`steve-jobs-keynote`, `mckinsey-deck`, `amazon-6pager`, `edward-tufte-charts`, and any future visual/doc skills) must also ship:
- A self-contained, zero-CDN-required HTML/SVG template in `assets/`.
- A zero-dependency Node.js (`>=18`) verification script in `scripts/` that checks structural quality (overflow risk, bullet density, missing action titles, SVG chartjunk, etc.).

## 7. Style Hygiene

- Keep `SKILL.md` focused and scannable (typically 120 to 260 lines); move deep examples and catalogs into `references/`.
- Avoid em dashes (Unicode U+2014); use spaced hyphens (` - `), commas, or periods for clean cross-platform rendering.
- Never include copyrighted original decks, proprietary ads, private memos, or paid fonts/images.
