# Data-Ink Patterns & SVG Construction Reference

Concrete geometric, typographic, and integrity rules for building pure HTML/SVG Edward Tufte visualizations without external chart libraries.

## 1. Graphical Integrity & The Lie Factor

Every visualization must be audited for proportional honesty:

```text
Effect in Data    = |Value_2 - Value_1| / Value_1
Effect in Graphic = |Visual_Size_2 - Visual_Size_1| / Visual_Size_1
Lie Factor        = Effect in Graphic / Effect in Data
```

- **Acceptable Range**: `0.95 <= Lie Factor <= 1.05`.
- **Mandatory Rules**:
  1. **Bar Length Starts at Zero**: Because human vision reads bar length from its baseline, starting a bar chart at `90` when values move from `95` to `100` makes a `5.3%` gain look like a `100%` doubling (`Lie Factor = 19.0`). Always start bar scales at `0`.
  2. **1D Data = 1D Encoding**: Never scale circle radius or icon height/width simultaneously for a 1D quantity (doubling radius quadruples visual area, producing `Lie Factor = 2.0`).
  3. **Consistent Multi-Panel Scales**: In a Small Multiples Grid, every panel must share the exact same Y-axis domain and pixel height so slopes and heights compare directly across panels.
  4. **Explicit Context**: Every `<figure>` must state (a) what is measured and its unit, (b) exact time window, and (c) source attribution in `<figcaption>`.

## 2. Data-Ink Subtraction Checklist

Run this deletion pass on every SVG before finalizing:

1. **Erase the enclosing rectangle**: Never wrap the plot region in a 4-sided `<rect stroke="...">`.
2. **Erase background fill on the plot area**: Keep the SVG transparent over the white/off-white editorial paper canvas (`#FFFFFF` / `#FAFAF9`).
3. **Erase vertical gridlines**: Time ticks along the bottom axis already anchor X positions.
4. **Minimize or invert horizontal gridlines**: Either omit gridlines when direct endpoint labels suffice, use at most 3-4 whisper-thin rules (`stroke="#E8E8E4"`, `stroke-width="1"`), or cut crisp white hairlines (`stroke="#FFFFFF"`) *across* dark bars (Tufte white grid).
5. **Convert axes to Range-Frames**: Draw the axis line strictly from the minimum data coordinate to the maximum data coordinate (not from `0` to the edge of the SVG canvas when showing line trends), turning the axis itself into a data-encoding range indicator.
6. **Delete the legend**: Move every series title to the right endpoint of its line (or left/right margins in a slopegraph), adjusting label Y coordinates by at least `14px` when endpoints cluster.
7. **Cap colors to Monochrome + 1 Highlight**: Use `#111111` (primary data), `#666666` / `#888888` (context/secondary series), `#D8D8D4` (axes/ticks), and at most **one** muted editorial accent (`#B91C1C` crimson or `#1D4ED8` cobalt) to isolate the single series or point that carries the argument.

## 3. SVG Construction Specifications for 5 Core Tufte Forms

### Form A: Direct-Labeled Multi-Series Line Chart
- **Best for**: 2 to 4 continuous series over time where slope and final divergence matter.
- **Geometry**:
  - `viewBox="0 0 760 300"`, generous right margin (`~180px`) dedicated to direct series labels + final values.
  - Line strokes: `fill="none"`, `stroke-linejoin="round"`, `stroke-linecap="round"`. Focal series `stroke-width="2.2"` (`#B91C1C`), comparison series `stroke-width="1.5"` (`#111111`, `#888888`).
  - Data dots: Omit markers at every single timestamp (redundant ink); place crisp `r="2.8"` dots only at endpoints or 1 annotated inflection point.
  - Range-frame axis: Draw Y-axis `<line>` only between `y(maxVal)` and `y(minVal)` with subtle outward ticks (`4px`).

### Form B: Slopegraph (Before vs After Comparison)
- **Best for**: Comparing 4 to 10 categories across exactly 2 periods (e.g., `2024` vs `2026`, Before vs After rollout).
- **Geometry**:
  - Two vertical reference rails (either invisible or `stroke="#E5E5E0"`, `stroke-width="1"`) separated by `220px` to `280px` horizontally.
  - Direct text on both sides: Left rail uses `text-anchor="end"` (`Label  Value`), Right rail uses `text-anchor="start"` (`Value  Label`).
  - Maintain `>= 16px` vertical separation between adjacent labels; highlight the single strongest mover or anomaly in `#B91C1C`, keeping all others in `#555555` or `#888888`.

### Form C: Minimal Bar / Dot Plot (Zero Baseline)
- **Best for**: Comparing discrete magnitudes across 4 to 12 categories sorted from highest to lowest.
- **Geometry**:
  - Prefer **horizontal bars** so category names sit cleanly left-aligned (`text-anchor="end"`) without rotated diagonal text.
  - Zero baseline at `x = leftMargin` with a single `1px` hairline rule (`#999999`).
  - Place exact values directly at the right tip of each bar (`x = barEnd + 8`, `tabular-nums`) and omit the X-axis tick labels entirely if direct values make them redundant.
  - Optional Tufte White Grid: Draw `1px` white lines (`stroke="#FFFFFF"`) vertically at round interval ticks over the bars to enable magnitude reading with zero added ink outside the bars.
  - Use a **Cleveland Dot Plot** (open hairline track + solid dot) when values cluster tightly far from zero and bar length would obscure subtle differences.

### Form D: Inline Sparkline Table
- **Best for**: High-density operational or financial reporting where 5 to 15 KPIs need 12-to-52-period trend context in a single glance.
- **Geometry**:
  - Embed a word-sized `<svg viewBox="0 0 140 28" width="140" height="28">` inside a clean borderless-column HTML table (`border-bottom: 1px solid #E5E5E0` per row).
  - Include a whisper-light `<rect>` interquartile or target normal band (`fill="#EFEFED"`), a `1.3px` `#111111` polyline, and a single `r="2.4"` `#B91C1C` dot marking the latest observation.
  - Pair each sparkline with right-aligned `tabular-nums` columns: `Latest`, `Period Range (Min - Max)`, and `Delta`.

### Form E: Small Multiples Grid
- **Best for**: Comparing 4 to 12 parallel cohorts, regions, or products where plotting all lines on one chart creates unreadable spaghetti.
- **Geometry**:
  - Arrange compact equal-sized `<svg>` panels in a responsive CSS grid (`repeat(2, 1fr)` or `repeat(4, 1fr)`).
  - Lock **identical Y-domain** and **identical X-domain** across every panel.
  - Optionally draw a single shared benchmark hairline (`stroke-dasharray="2 3"`, `stroke="#B5B5B0"`) or faint background ghost curves of the peer average (`#E0E0DC`) so each panel compares against the whole at a glance.
  - Label each panel directly in the top-left corner with its cohort name and top-right with its latest value.

## 4. Accessibility & Print Hygiene for Inline SVG

Every generated `<svg>` must satisfy:
1. Explicit `viewBox="0 0 W H"` and `role="img"` so the graphic scales cleanly on retina screens and PDF exports.
2. Accessible title via `<title>Descriptive chart title with key takeaway</title>` inside the `<svg>` (or `aria-label` on `<svg>`).
3. Crisp system typography (`font-family: -apple-system, BlinkMacSystemFont, "Helvetica Neue", Arial, sans-serif`) with `font-variant-numeric: tabular-nums` on every numeric label.
4. No external CDN fonts, JavaScript charting bundles, or remote images required to render accurately offline.
