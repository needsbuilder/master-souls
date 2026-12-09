# Annotated Before / After Keynote Examples

Study these two full transformations before drafting slides. Every annotation explains the exact structural and visual decision that removes AI slop and restores keynote clarity.

---

## Example 1: Product Launch Metric Slide (Performance Reveal)

### Before: Generic AI Slop Slide (FAIL - 104 words, 6 bullets, cluttered styling)

> **Title:** KEY PERFORMANCE METRICS & TECHNICAL BENCHMARKS
> **Subtitle:** How Our Next-Generation Cloud Sync Engine Delivers Seamless, Revolutionary Speed
>
> - Our proprietary distributed delta-sync engine leverages cutting-edge WebSocket compression to reduce payload overhead across global edge regions by 84.3%.
> - Enterprise teams experience significantly faster cold-start workspace loading times, dropping from an industry average of 4.8 seconds down to 0.3 seconds.
> - Zero-conflict CRDT merging guarantees 99.99% reliability even when multiple teammates edit the same canvas simultaneously offline.
> - Optimized memory allocation reduces browser RAM consumption by 62% on older laptops.
> - End-to-end AES-256 encryption runs natively in WebAssembly with negligible CPU latency.
> - Ready to deploy across iOS, macOS, Windows, and Web with one click.

**Why This Fails (Slop Audit):**
1. **ALL-CAPS Topic Header**: "KEY PERFORMANCE METRICS & TECHNICAL BENCHMARKS" states a category, not a message.
2. **Empty Adjectives**: "Next-Generation", "Seamless", "Revolutionary", and "cutting-edge" burn words without proving anything.
3. **Six Competing Claims**: Sync speed, cold-start time, CRDT reliability, RAM usage, encryption, and cross-platform support all fight for attention on one slide. The audience remembers zero of them.
4. **Raw Tech Specs Without Human Scale**: "84.3% payload overhead reduction" and "0.3 seconds" require mental translation while the speaker is talking.

---

### After: Jobs Keynote Rewrite (PASS - 14 words, Giant Number Stat Archetype)

```text
[Slide Canvas: #F5F6F8 off-white, 75% open breathing room]

Whisper label (14px, #6B7280):   WORKSPACE SYNC
Giant Metric (156px, #0071E3):   16x faster.
Human Anchor (32px, #141518):    Open a 200-page project before you finish blinking.
Subtle Scale Bar (SVG):          Old workflow: 4.8s  [====================]
                                 Sync 2.0:     0.3s  [=]
Footnote (13px, #6B7280):        Median cold-start load across 1,000 real enterprise workspaces.
```

**Line-by-Line Annotations:**
- **`WORKSPACE SYNC`** (2 words, muted gray): Quiet chapter marker; never screams in a colored pill badge.
- **`16x faster.`** (2 words, `156px` accent blue): Converts `4.8s -> 0.3s` into a visceral multiplier the audience grasps in half a second.
- **`Open a 200-page project before you finish blinking.`** (8 words): Translates `0.3 seconds` into physical human reality (a human blink takes ~0.3s).
- **Minimal Comparative Bar (Inline SVG)**: Replaces a 35-word bullet explaining the benchmark with a two-bar visual ratio that proves the 16x gap instantly.
- **What happened to the other 5 bullets?** RAM usage, CRDT reliability, and encryption move to a clean Bento Feature Grid on the next slide, or stay in speaker notes for Q&A. One slide, one knockout punch.

---

## Example 2: Feature Overview Slide (Bento Grid Rewrite)

### Before: Generic AI Slop Slide (FAIL - 88 words, thick left borders, rainbow badges)

> **Title:** Platform Features Overview
>
> `[NEW! Green Pill]` `|thick blue border-left|` **AI-Powered Smart Automation** - Automate your repetitive workflows seamlessly with intelligent routing, custom triggers, and real-time notifications for your whole team.
>
> `[SECURITY! Purple Pill]` `|thick purple border-left|` **Enterprise-Grade Security** - SOC 2 Type II certified with SSO, audit logs, and granular role-based access control built in from day one.
>
> `[FAST! Orange Pill]` `|thick orange border-left|` **Global Edge Infrastructure** - Deployed across 40+ regions worldwide to ensure ultra-low latency and high availability for distributed teams.
>
> `[INTEGRATIONS! Teal Pill]` `|thick teal border-left|` **100+ Native Integrations** - Connect effortlessly with Slack, GitHub, Jira, Linear, and your existing data warehouse.

**Why This Fails (Slop Audit):**
1. **Four Thick `border-left` Bars + Four Rainbow Pills**: Classic LLM card template clutter. Four different neon colors destroy visual hierarchy; nothing feels primary.
2. **Equal Visual Weight Across Every Box**: A stacked 4-row card list forces linear reading just like a bullet list in disguise.
3. **Wordy Generic Descriptions**: Every card contains 18 to 22 words of marketing filler ("seamlessly", "effortlessly", "built in from day one").

---

### After: Jobs Keynote Rewrite (PASS - 36 words, 60:30:10 Bento Grid Archetype)

```text
[Slide Header: 36px, #141518]
Built for teams that ship every day.

[Asymmetric 12-Column Bento Grid on #F5F6F8 canvas]

+-----------------------------------+-----------------------+
| DARK CHARCOAL ANCHOR (#141518)    | PURE WHITE TILE       |
| 7 columns                         | 5 columns             |
|                                   |                       |
| 99.99%                            | 40 edge regions       |
| Zero-downtime global sync         | [Clean inline SVG     |
| [Subtle pulse wave SVG in #0071E3]|  dotted globe arc]    |
+-------------------+---------------+-----------------------+
| PURE WHITE TILE   | ACCENT TILE   | PURE WHITE TILE       |
| 4 columns         | (#0071E3)     | 4 columns             |
|                   | 4 columns     |                       |
| SOC 2 Type II     | 100+          | 1-click triggers      |
| SSO & audit logs  | Native tools  | Zero manual routing   |
+-------------------+---------------+-----------------------+
```

**Line-by-Line Annotations:**
- **Active Headline ("Built for teams that ship every day.")**: Replaces the dead topic label ("Platform Features Overview") with a crisp positioning promise.
- **Single Dark Anchor Tile (`#141518`)**: Gives the eye an immediate entry point on the top-left (`99.99%`) instead of four identical boxes competing for attention.
- **Single Accent Tile (`#0071E3`)**: Holds the 10% color budget strictly to one spotlight stat (`100+ Native tools`), eliminating rainbow pill badges entirely.
- **3-to-5-Word Tile Copy**: Every tile pairs one concrete noun or number with one 3-word caption. Total word count drops from 88 words to 36 words while communicating the exact same four capabilities more memorably.
- **Clean Elevation Over Borders**: Pure white rounded tiles (`border-radius: 20px`) with subtle soft shadows replace thick colored `border-left` strips and 1px black wireframes.
