# Contributing to Master Souls

Thank you for helping grow **Master Souls**. Our goal is to keep this collection sharp, practical, and free of generic prompt fluff. Every skill here should measurably raise the floor and ceiling of an AI agent's craft.

## What Makes a Great Master Soul?

Before opening a PR, check whether your proposed master fits these four criteria:

1. **Recognizable, Teachable Craft** - The master (or institution) has publicly documented, reproducible principles that change *how* an output is structured, not just its tone.
2. **Falsifiable Rules** - You can tell objectively whether an agent followed the skill or ignored it (for example, "Action Title states a complete claim" or "zero detached legends").
3. **Clear Anti-Slop Contrast** - Applying the skill eliminates specific, recurring generic LLM habits in that domain.
4. **No Proprietary Material** - All guidance, code, templates, and examples are original and derived strictly from publicly known principles.

## Quickstart: Adding a New Skill

1. **Scaffold the skill directory** from the official template:

   ```bash
   npm run scaffold -- <skill-name> <domain> "<Master Name>"
   ```

   Valid domains:
   - `presentation-slides`
   - `marketing-copy`
   - `video-storytelling`
   - `planning-writing`
   - `design-data`

2. **Follow the 4-Part Quality Standard** documented in [docs/skill-spec.md](docs/skill-spec.md):
   - Valid `skills.sh` YAML frontmatter (`name` matching folder, trigger-rich `description` <= 1024 chars, `license: MIT`, `metadata.inspired_by` ending with `(Unofficial)`).
   - Unofficial attribution disclaimer immediately under the H1 heading.
   - `## 1. Core Philosophy` (3 to 5 concrete operational rules).
   - `## 2. Step-by-Step Execution Workflow` (numbered stages + progressive disclosure links to `references/`, `assets/`, `scripts/`).
   - `## 3. Banned AI Slop Patterns` (named LLM habits paired with exact Master-grade replacements).
   - `## 4. Self-Scoring Rubric` (100-point rubric with pass threshold >= 85).

3. **Write Deep References (`references/`)**:
   - Include at least one reference file with annotated **Before (Generic AI Slop)** vs **After (Master Applied)** examples.
   - Explain *why* each change works line by line.

4. **Include Templates and Verifiers for Visual/Document Skills**:
   - If your skill generates slides, documents, UI layouts, or charts, include a self-contained HTML/SVG template in `assets/` and a zero-dependency Node.js verifier in `scripts/`.

5. **Run Automated Validation**:

   ```bash
   npm run validate
   npm run test:scripts
   ```

   Both commands must exit with `0` and zero errors.

## Legal & Attribution Safety Rules

- Always label the skill as **Unofficial / Inspired by [Master]** in both YAML frontmatter (`metadata.inspired_by`) and the `SKILL.md` header disclaimer.
- Never copy proprietary slide decks, paid templates, full copyrighted essays, private company memos, commercial fonts, or trademarked logos.
- Write original illustrative examples that demonstrate the craft principles cleanly.

## Style Hygiene

- Keep `SKILL.md` concise and operational (target 120 to 260 lines); place deep catalogs and worked examples in `references/`.
- Avoid em dashes (Unicode U+2014); use spaced hyphens (` - `), commas, or periods.
- Avoid placeholder strings (`TODO`, `TBD`, `FIXME`).

## Pull Request Checklist

- [ ] Skill scaffolded under `skills/<skill-name>/` with matching frontmatter `name`
- [ ] All 4 required sections completed with concrete, testable rules
- [ ] Annotated Before/After examples added under `references/`
- [ ] Unofficial attribution disclaimer included
- [ ] `npm run validate` passes with 0 errors
- [ ] Updated the catalog table in `README.md` (and `README.ko.md` if applicable)
