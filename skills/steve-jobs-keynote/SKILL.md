---
name: steve-jobs-keynote
description: Craft high-impact product launch keynotes, pitch decks, and visual HTML presentations inspired by Steve Jobs and Apple keynote storytelling. Use when asked to create a keynote deck, product reveal slides, investor pitch presentation, bento-grid slides, or rewrite a cluttered bullet-heavy deck into a visual-first narrative.
license: MIT
metadata:
  author: needsbuilder
  collection: master-souls
  domain: presentation-slides
  inspired_by: "Steve Jobs & Apple Keynote (Unofficial)"
  version: "1.0.0"
---

# Steve Jobs Keynote Presentation Craft

> **Unofficial / Inspired by Steve Jobs & Apple Keynote**: This skill is an independent, community-authored guide distilled from publicly documented presentation principles and visual design craft. It is not affiliated with, endorsed by, or reproducing proprietary assets from Apple Inc. or the Estate of Steve Jobs.

Transform product announcements, pitch decks, and technical demos into clear, visual-first keynote presentations where every slide carries one unforgettable idea and the presenter remains the story.

## 1. Core Philosophy

1. **One Slide, One Message (Hard Word Ceiling)**: A slide is a visual billboard, never a teleprompter. Keep every slide under 65 words total (target 8 to 25 words on hero and reveal slides) and zero walls of prose. If a slide holds two distinct claims, split it into two slides.
2. **Three-Act Villain-to-Hero Arc**: Never open with a feature checklist or company history. Establish a concrete, relatable antagonist first (the broken status quo, latency, friction, or wasted hours), introduce the hero breakthrough with a single crisp positioning sentence, prove it through three focused pillars and a concrete reveal, and close with one resonant takeaway (or a genuine "One More Thing" climax).
3. **Visual-First Big / Medium / Small Hierarchy**: Dedicate at least 70% of the slide canvas to a single dominant visual anchor (a giant metric, a clean inline SVG diagram, a product frame, or a Bento composition). Enforce strict typographic scale contrast: Giant Hero (`72px` to `144px`), Medium Anchor (`28px` to `44px`), and Small Whisper caption (`14px` to `18px`, max one line).
4. **Rule of Three and Human-Scale Numbers**: Human working memory holds three items effortlessly and forgets seven immediately. Group features, chapters, and proof points into sets of three. Never leave raw abstract numbers unexplained; translate metrics into lived human reality ("1,000 songs in your pocket", not "5 GB solid-state storage").
5. **Bento Grid and 60:30:10 Color Discipline**: Replace flat bullet lists with structured Bento tiles that separate ideas spatially. Hold a strict 60:30:10 visual budget: 60% calm off-white canvas (`#F5F6F8`), 30% clean pure-white surface tiles (`#FFFFFF`) paired with one high-contrast dark charcoal anchor tile (`#141518`), and 10% or less of a single restrained signature accent color (`#0071E3` or one brand hue) with soft elevation shadows.

## 2. Step-by-Step Execution Workflow

Match the user's language in every slide, speaker note, and summary. When authoring Korean decks, always apply `word-break: keep-all` and balanced line breaks so Korean words never split awkwardly mid-syllable.

### Step 1: Extract the One-Line Headline and Antagonist
Before drafting slides, establish four inputs from the user's brief (infer responsibly from provided context or ask concise clarifying questions if critical facts are missing):
- **Audience and stakes**: Who is in the room, and what decision or belief should change?
- **The Villain**: What specific pain, inefficiency, or outdated workaround are we defeating?
- **The Twitter-Length Positioning Line**: One sentence under 140 characters defining the breakthrough.
- **The Three Proof Pillars + Hero Number**: Exactly three memorable pillars and one anchor metric translated into human scale.

### Step 2: Storyboard with Keynote Archetypes
Load `references/slide-archetypes.md` and map each beat of the story to one of the 8 proven slide archetypes (Title Reveal, Villain Tension, Giant Number Stat, Three-Pillar Comparison, Bento Feature Grid, Dramatic Contrast, Live Demo / Product Hero, One More Thing Climax).
- Write a sequential slide list first: `[Slide #] [Archetype] - [Single Takeaway] - [Visual Anchor]`.
- Ensure alternating visual rhythm: never place two text-heavy or identical grid slides back to back. Pair a dense Bento overview with a stark Giant Number or Dark Contrast breath slide.

### Step 3: Draft Copy and Contrast Against Master Examples
Review `references/annotated-examples.md` before writing final copy. Strip corporate jargon, passive verbs, and multi-clause sentences.
- Headline budget: 3 to 7 words max per slide headline.
- Caption budget: 1 concise line per tile or metric.
- Separate spoken narrative into presenter notes; never dump speaker script onto the slide canvas.

### Step 4: Build the Self-Contained 16:9 HTML Deck
Start from `assets/keynote-deck-template.html` as the structural and typographic baseline.
- Lock each slide to an explicit 16:9 canvas (`1280px x 720px`) with `@page { size: 1280px 720px; margin: 0; }` and `break-after: page` for crisp PDF export.
- Use zero external CDNs so the file renders deterministically offline. Use a crisp system sans-serif stack with optional local `Paperlogy` font-face fallback for Korean typography.
- Build custom diagrams, device frames, and visual accents with clean inline SVG rather than generic stock clipart or text-only placeholders.
- Keep `overflow: hidden` on `.slide` only after confirming content fits comfortably with generous breathing room (at least `48px` outer padding).

### Step 5: Verify Structure, Word Density, and Overflow
Run the bundled zero-dependency verifier before delivering or exporting to PDF:

```bash
node scripts/check-slide-overflow.mjs <path-to-deck.html>
```

If a headless Chromium or Playwright environment is available, also inspect live DOM bounds (`slide.scrollHeight <= slide.clientHeight`) and visually inspect rendered PNG/PDF pages to verify zero clipping, crisp contrast, and balanced whitespace.

### Step 6: Self-Score and Polish
Score the finished deck against Section 4 below. If the total score is under 85/100, revise the weakest slides and re-run `scripts/check-slide-overflow.mjs` before presenting the final deck.

## 3. Banned AI Slop Patterns

| Banned AI Slop Pattern | Why It Fails | Master Keynote Replacement |
| :--- | :--- | :--- |
| **Bullet Walls (5+ bullets per slide)** | Forces the audience to read instead of listen; destroys visual memory. | Max 3 items, expressed as visual tiles, comparison columns, or split across separate slides. |
| **Thick Colored `border-left` Accent Bars** | Classic auto-generated template fingerprint that clutters cards and adds zero meaning. | Clean white rounded tiles (`#FFFFFF`) on an off-white canvas (`#F5F6F8`) separated by soft elevation shadows and whitespace. |
| **1px Black Wireframe Boxes Everywhere** | Feels like an engineering spec or tax form rather than an executive keynote. | Borderless soft-shadow surfaces or ultra-subtle `1px solid rgba(17, 24, 39, 0.08)` hairlines only where needed. |
| **Rainbow Pill Badges and Numbered Circles** | Visually noisy, breaks color restraint, and makes every item scream for equal attention. | One restrained accent color (`10%` budget), plain typographic hierarchy, and at most one subtle monochrome pill per slide. |
| **ALL-CAPS Kicker Clutter Above Every Card** | Adds visual fatigue and steals attention from the actual message. | Let size, weight, and spacing carry hierarchy; reserve micro-labels strictly for slide chapter markers. |
| **Raw Abstract Numbers Without Context** | "4.2ms p99" or "128GB" means nothing emotionally to decision-makers. | Pair the giant number with a 1-line human translation ("Faster than a human blink", "30 days of 4K footage"). |
| **Generic Purple/Neon Mesh Gradients** | Instantly signals low-effort AI output and lowers legibility. | Crisp 60:30:10 neutral palette (off-white `#F5F6F8`, pure white `#FFFFFF`, charcoal `#141518`) plus one intentional accent hue. |

## 4. Self-Scoring Rubric

Evaluate every completed deck out of 100 points before finalizing. **Pass threshold: 85/100.** Any score below 85 requires targeted revision and re-verification.

| Criterion | Weight | Scoring Benchmark |
| :--- | :---: | :--- |
| **1. One-Slide-One-Message Clarity** | 25 pts | Every slide communicates a single unmistakable takeaway in under 3 seconds; all slides stay within word and bullet limits (`check-slide-overflow.mjs` passes with 0 failures). |
| **2. Narrative Arc & Villain-to-Hero Tension** | 20 pts | Clear 3-act progression (antagonist status quo -> crisp positioning reveal -> 3-pillar proof -> memorable closing/climax); alternating pacing across slides. |
| **3. Visual Hierarchy & 60:30:10 Craft** | 20 pts | At least 70% visual/whitespace area; sharp Big/Medium/Small scale contrast; Bento or focal layouts with zero banned slop patterns (no thick `border-left`, no rainbow badges). |
| **4. Concrete Numbers & Rule of Three** | 20 pts | Key claims backed by human-translated metrics and crisp groupings of three; zero vague adjectives ("revolutionary", "seamless", "synergistic") without proof. |
| **5. Print/PDF & Typography Readiness** | 15 pts | Self-contained 16:9 HTML (`1280x720`), zero CDN dependencies, zero text overflow, `word-break: keep-all` for Korean text, and clean `@page` PDF rendering. |

**Mandatory Rewrite Rule**: If any single slide exceeds 65 words, contains more than 4 list items, uses banned CSS slop, or triggers a visual overflow, fix that slide immediately before delivering the presentation.
