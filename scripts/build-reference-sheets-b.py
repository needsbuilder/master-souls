#!/usr/bin/env python3
"""
Build 5 bespoke 1600x1000 editorial Visual & Structural Reference Sheet PNGs
for master-souls skills (Batch B):
  1. skills/edward-tufte-charts/assets/reference-sheet.png
  2. skills/amazon-6pager/assets/reference-sheet.png
  3. skills/david-ogilvy-copy/assets/reference-sheet.png
  4. skills/april-dunford-positioning/assets/reference-sheet.png
  5. skills/paul-graham-essay/assets/reference-sheet.png

Zero external CDN calls (wait_until="load"), zero em dashes (U+2014).
"""

from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
CHROME_PATH = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
VIEWPORT = {"width": 1600, "height": 1000}

COMMON_RESET = """
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body {
  width: 1600px;
  height: 1000px;
  overflow: hidden;
  -webkit-font-smoothing: antialiased;
  text-rendering: geometricPrecision;
}
.tabular { font-variant-numeric: tabular-nums; }
.nowrap { white-space: nowrap; }
"""


# ---------------------------------------------------------------------------
# PLATE 1: EDWARD TUFTE CHARTS
# ---------------------------------------------------------------------------
def build_tufte_html() -> str:
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    s_edge = [224, 216, 204, 191, 178, 166, 152, 139, 129, 118, 131, 142]
    s_origin = [234, 231, 226, 221, 217, 214, 211, 208, 204, 202, 200, 198]
    s_legacy = [246, 244, 242, 239, 241, 238, 236, 237, 234, 233, 232, 231]

    y_min, y_max = 118, 246
    x0, x1 = 68, 598
    y_top, y_bot = 36, 256

    def sx(i: int) -> float:
        return x0 + (x1 - x0) * (i / (len(months) - 1))

    def sy(v: float) -> float:
        return y_bot - (y_bot - y_top) * ((v - y_min) / (y_max - y_min))

    def poly(vals) -> str:
        return " ".join(f"{sx(i):.1f},{sy(v):.1f}" for i, v in enumerate(vals))

    x_ticks_svg = []
    for i, m in enumerate(months):
        x = sx(i)
        if i in (0, 2, 5, 8, 11):
            x_ticks_svg.append(
                f'<line x1="{x:.1f}" y1="{y_bot + 10}" x2="{x:.1f}" y2="{y_bot + 15}" stroke="#57534E" stroke-width="1"/>'
                f'<text x="{x:.1f}" y="{y_bot + 29}" text-anchor="middle" font-size="10.5" fill="#57534E" font-family="Helvetica Neue, sans-serif">{m}</text>'
            )

    y_ticks_vals = [118, 150, 198, 246]
    y_ticks_svg = []
    for v in y_ticks_vals:
        y = sy(v)
        y_ticks_svg.append(
            f'<line x1="{x0 - 16}" y1="{y:.1f}" x2="{x0 - 11}" y2="{y:.1f}" stroke="#57534E" stroke-width="1"/>'
            f'<text x="{x0 - 20}" y="{y + 3.5:.1f}" text-anchor="end" font-size="10.5" fill="#57534E" font-family="SF Mono, Menlo, monospace">{v}</text>'
        )

    trough_x = sx(9)
    trough_y = sy(118)

    line_chart_svg = f"""
    <svg viewBox="0 0 806 306" width="100%" height="100%" role="img" aria-label="Direct-Labeled Range-Frame Line Chart">
      <title>Direct-Labeled Range-Frame Line Chart</title>
      <!-- Whisper-light min/max reference hairlines -->
      <line x1="{x0}" y1="{sy(246):.1f}" x2="{x1}" y2="{sy(246):.1f}" stroke="#ECEAE4" stroke-width="1"/>
      <line x1="{x0}" y1="{sy(118):.1f}" x2="{x1}" y2="{sy(118):.1f}" stroke="#ECEAE4" stroke-width="1"/>
      <!-- Tufte Range-Frame Y-Axis strictly bounded to data [118, 246] -->
      <line x1="{x0 - 11}" y1="{sy(246):.1f}" x2="{x0 - 11}" y2="{sy(118):.1f}" stroke="#111111" stroke-width="1.2"/>
      <!-- Tufte Range-Frame X-Axis strictly bounded to Jan..Dec -->
      <line x1="{x0}" y1="{y_bot + 10}" x2="{x1}" y2="{y_bot + 10}" stroke="#111111" stroke-width="1.2"/>
      {''.join(y_ticks_svg)}
      {''.join(x_ticks_svg)}

      <!-- Data curves -->
      <polyline points="{poly(s_legacy)}" fill="none" stroke="#78716C" stroke-width="1.4" stroke-dasharray="4 3"/>
      <polyline points="{poly(s_origin)}" fill="none" stroke="#111111" stroke-width="1.7"/>
      <polyline points="{poly(s_edge)}" fill="none" stroke="#B91C1C" stroke-width="2.4"/>

      <!-- Endpoint dots -->
      <circle cx="{sx(11):.1f}" cy="{sy(s_legacy[-1]):.1f}" r="2.6" fill="#78716C"/>
      <circle cx="{sx(11):.1f}" cy="{sy(s_origin[-1]):.1f}" r="3" fill="#111111"/>
      <circle cx="{sx(11):.1f}" cy="{sy(s_edge[-1]):.1f}" r="3.8" fill="#B91C1C"/>
      <!-- Min trough marker -->
      <circle cx="{trough_x:.1f}" cy="{trough_y:.1f}" r="3.2" fill="#FFFFFF" stroke="#B91C1C" stroke-width="1.7"/>

      <!-- Direct Endpoint Labels (Zero Detached Legend) -->
      <text x="{x1 + 10}" y="{sy(s_legacy[-1]) + 3.5:.1f}" font-size="11.5" fill="#78716C" font-family="Helvetica Neue, sans-serif">Legacy Pool <tspan font-family="SF Mono, Menlo, monospace" font-weight="600">231 ms</tspan></text>
      <text x="{x1 + 10}" y="{sy(s_origin[-1]) + 3.5:.1f}" font-size="11.5" fill="#111111" font-family="Helvetica Neue, sans-serif">Origin API <tspan font-family="SF Mono, Menlo, monospace" font-weight="600">198 ms</tspan></text>
      <text x="{x1 + 10}" y="{sy(s_edge[-1]) + 3.5:.1f}" font-size="12" font-weight="700" fill="#B91C1C" font-family="Helvetica Neue, sans-serif">Edge Cache <tspan font-family="SF Mono, Menlo, monospace">142 ms (-37%)</tspan></text>

      <!-- Architectural craft callouts (positioned in clean open whitespace) -->
      <line x1="{x0 - 11}" y1="{sy(166):.1f}" x2="{x0 + 26}" y2="{sy(166):.1f}" stroke="#B91C1C" stroke-width="0.9" stroke-dasharray="2 2"/>
      <text x="{x0 + 30}" y="{sy(166) - 3:.1f}" font-size="10" font-weight="700" fill="#B91C1C" font-family="Helvetica Neue, sans-serif">RANGE-FRAME Y-AXIS</text>
      <text x="{x0 + 30}" y="{sy(166) + 10:.1f}" font-size="9.5" fill="#57534E" font-family="Helvetica Neue, sans-serif">Strictly bounded to [118..246 ms]</text>

      <!-- Clean trough callout placed strictly above the trough in open space -->
      <line x1="{trough_x:.1f}" y1="{trough_y - 5:.1f}" x2="{trough_x:.1f}" y2="{trough_y - 44:.1f}" stroke="#78716C" stroke-width="0.9"/>
      <text x="{trough_x:.1f}" y="{trough_y - 49:.1f}" text-anchor="middle" font-size="10" font-weight="600" fill="#57534E" font-family="Helvetica Neue, sans-serif">Oct trough: 118 ms (cache warm)</text>

      <rect x="{x1 + 8}" y="8" width="186" height="32" fill="#FAF9F6" stroke="#E5E3DC" stroke-width="1"/>
      <text x="{x1 + 16}" y="22" font-size="9.5" font-weight="700" fill="#111111" font-family="Helvetica Neue, sans-serif">DIRECT ENDPOINT LABELS</text>
      <text x="{x1 + 16}" y="34" font-size="9" fill="#57534E" font-family="Helvetica Neue, sans-serif">Zero detached legend / zero eye tennis</text>

      <text x="{x0 - 16}" y="18" text-anchor="end" font-size="9.5" fill="#78716C" font-family="Helvetica Neue, sans-serif">p95 (ms)</text>
    </svg>
    """

    # Horizontal Bar Chart with Tufte White Grid Cuts + Zero Baseline + SLA Hairline at 190ms
    # All non-exception labels clear the 190ms SLA hairline cleanly!
    bars = [
        ("Legacy Auth", 231, "#B91C1C", True),
        ("Search Index", 156, "#111111", False),
        ("Billing Core", 142, "#111111", False),
        ("Checkout API", 128, "#111111", False),
        ("Edge Cache", 112, "#57534E", False),
    ]
    bx0, bx1 = 104, 496
    max_val = 250.0
    bar_h = 24
    bar_gap = 20

    def bsx(v: float) -> float:
        return bx0 + (bx1 - bx0) * (v / max_val)

    bar_rects_svg = []
    bar_labels_svg = []
    for idx, (label, val, col, over_sla) in enumerate(bars):
        y = 56 + idx * (bar_h + bar_gap)
        w = bsx(val) - bx0
        bar_rects_svg.append(
            f'<rect x="{bx0}" y="{y}" width="{w:.1f}" height="{bar_h}" fill="{col}"/>'
        )
        bar_labels_svg.append(
            f'<text x="{bx0 - 10}" y="{y + 16}" text-anchor="end" font-size="11.5" font-weight="{"700" if over_sla else "500"}" fill="{"#B91C1C" if over_sla else "#111111"}" font-family="Helvetica Neue, sans-serif">{label}</text>'
            f'<text x="{bx0 + w + 8:.1f}" y="{y + 16}" font-size="11.5" font-weight="{"700" if over_sla else "600"}" fill="{"#B91C1C" if over_sla else "#111111"}" font-family="SF Mono, Menlo, monospace">{val} ms</text>'
        )

    cuts_svg = []
    for tick in (50, 100, 150, 200):
        tx = bsx(tick)
        cuts_svg.append(
            f'<line x1="{tx:.1f}" y1="48" x2="{tx:.1f}" y2="268" stroke="#FFFFFF" stroke-width="1.6"/>'
            f'<text x="{tx:.1f}" y="284" text-anchor="middle" font-size="10" fill="#78716C" font-family="SF Mono, Menlo, monospace">{tick}</text>'
        )

    sla_x = bsx(195)
    bar_chart_svg = f"""
    <svg viewBox="0 0 568 306" width="100%" height="100%" role="img" aria-label="Zero-Baseline Horizontal Bar Chart with White Grid Cuts">
      <title>Zero-Baseline Horizontal Bar Chart with White Grid Cuts</title>
      <!-- Zero baseline -->
      <line x1="{bx0}" y1="48" x2="{bx0}" y2="268" stroke="#111111" stroke-width="1.3"/>
      <text x="{bx0}" y="284" text-anchor="middle" font-size="10" font-weight="700" fill="#111111" font-family="SF Mono, Menlo, monospace">0</text>
      <text x="{bsx(250):.1f}" y="284" text-anchor="middle" font-size="10" fill="#78716C" font-family="SF Mono, Menlo, monospace">250</text>

      {''.join(bar_rects_svg)}
      {''.join(cuts_svg)}
      {''.join(bar_labels_svg)}

      <!-- Dashed SLA Hairline cleanly in whitespace between 156ms label and 231ms bar -->
      <line x1="{sla_x:.1f}" y1="36" x2="{sla_x:.1f}" y2="270" stroke="#B91C1C" stroke-width="1.2" stroke-dasharray="4 3"/>
      <text x="{sla_x:.1f}" y="27" text-anchor="middle" font-size="10" font-weight="700" fill="#B91C1C" font-family="Helvetica Neue, sans-serif">SLA 195 ms</text>

      <text x="{bx0}" y="22" font-size="9.5" font-weight="700" fill="#111111" font-family="Helvetica Neue, sans-serif">ZERO BASELINE (LIE FACTOR = 1.00)</text>
      <text x="{bsx(125):.1f}" y="300" text-anchor="middle" font-size="9.5" fill="#57534E" font-family="Helvetica Neue, sans-serif">Tufte white grid cuts replace external grey grid boxes</text>
    </svg>
    """

    def sparkline(vals, accent_end=False):
        mn, mx = min(vals), max(vals)
        q1 = mn + (mx - mn) * 0.25
        q3 = mn + (mx - mn) * 0.75
        mean = sum(vals) / len(vals)
        w, h = 128, 24
        pad = 3

        def px(i):
            return pad + (w - 2 * pad) * (i / (len(vals) - 1))

        def py(v):
            return h - pad - (h - 2 * pad) * ((v - mn) / max(mx - mn, 1))

        pts = " ".join(f"{px(i):.1f},{py(v):.1f}" for i, v in enumerate(vals))
        dot_col = "#B91C1C" if accent_end else "#111111"
        return f"""
        <svg viewBox="0 0 {w} {h}" width="128" height="24" style="display:block;">
          <rect x="{pad}" y="{py(q3):.1f}" width="{w - 2*pad}" height="{py(q1) - py(q3):.1f}" fill="#EAE7E1"/>
          <line x1="{pad}" y1="{py(mean):.1f}" x2="{w - pad}" y2="{py(mean):.1f}" stroke="#A8A29E" stroke-width="0.8" stroke-dasharray="2 2"/>
          <polyline points="{pts}" fill="none" stroke="#111111" stroke-width="1.35"/>
          <circle cx="{px(len(vals)-1):.1f}" cy="{py(vals[-1]):.1f}" r="2.6" fill="{dot_col}"/>
        </svg>
        """

    spark_rows = [
        ("Edge Cache p95", [224, 212, 201, 188, 176, 165, 154, 141, 129, 118, 131, 142], "142 ms", "118 / 224", "-36.6%", True),
        ("Checkout API p95", [164, 160, 155, 152, 149, 151, 147, 143, 140, 139, 132, 128], "128 ms", "128 / 164", "-22.0%", False),
        ("Search Index p95", [152, 158, 155, 161, 157, 154, 159, 156, 153, 155, 157, 156], "156 ms", "152 / 161", "+2.6%", False),
        ("Legacy Auth p95", [214, 218, 222, 219, 225, 224, 228, 227, 229, 230, 232, 231], "231 ms", "214 / 232", "+7.9%", True),
    ]
    spark_tr = []
    for name, vals, cur, rng, delta, is_focal in spark_rows:
        d_col = "#B91C1C" if is_focal else "#57534E"
        spark_tr.append(f"""
        <tr>
          <td style="font-weight:600; color:#111111;">{name}</td>
          <td>{sparkline(vals, is_focal)}</td>
          <td class="tabular" style="text-align:right; font-weight:700; color:#111111;">{cur}</td>
          <td class="tabular" style="text-align:right; color:#78716C;">{rng}</td>
          <td class="tabular" style="text-align:right; font-weight:700; color:{d_col};">{delta}</td>
        </tr>
        """)

    sm_panels = [
        ("US-East", [185, 174, 162, 148, 136, 128], "#111111"),
        ("EU-West", [204, 198, 188, 175, 164, 156], "#111111"),
        ("AP-East", [238, 245, 252, 248, 261, 268], "#B91C1C"),
        ("SA-East", [192, 190, 186, 184, 181, 179], "#111111"),
    ]
    ghost_mean = [205, 202, 197, 189, 185, 183]
    sm_html = []
    for title, vals, stroke in sm_panels:
        pw, ph = 186, 76
        pts = " ".join(f"{18 + i * 31:.1f},{62 - (v / 300.0) * 50:.1f}" for i, v in enumerate(vals))
        gpts = " ".join(f"{18 + i * 31:.1f},{62 - (v / 300.0) * 50:.1f}" for i, v in enumerate(ghost_mean))
        last_y = 62 - (vals[-1] / 300.0) * 50
        sm_html.append(f"""
        <div style="border:1px solid #E5E3DC; background:#FAF9F6; padding:7px 9px;">
          <div style="display:flex; justify-content:space-between; font-size:10.5px; margin-bottom:3px;">
            <span style="font-weight:700; color:{stroke};">{title}</span>
            <span class="tabular" style="font-family:'SF Mono',Menlo,monospace; color:{stroke}; font-weight:700;">{vals[-1]} ms</span>
          </div>
          <svg viewBox="0 0 {pw} {ph}" width="100%" height="62" style="display:block;">
            <line x1="18" y1="12" x2="18" y2="62" stroke="#D6D3CD" stroke-width="1"/>
            <line x1="18" y1="62" x2="174" y2="62" stroke="#D6D3CD" stroke-width="1"/>
            <text x="14" y="15" text-anchor="end" font-size="8" fill="#78716C" font-family="SF Mono, Menlo, monospace">300</text>
            <text x="14" y="64" text-anchor="end" font-size="8" fill="#78716C" font-family="SF Mono, Menlo, monospace">0</text>
            <polyline points="{gpts}" fill="none" stroke="#C7C3BA" stroke-width="1.1" stroke-dasharray="2 2"/>
            <polyline points="{pts}" fill="none" stroke="{stroke}" stroke-width="1.8"/>
            <circle cx="173" cy="{last_y:.1f}" r="2.6" fill="{stroke}"/>
          </svg>
        </div>
        """)

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<style>
{COMMON_RESET}
body {{
  background: #FAF9F6;
  color: #111111;
  font-family: "Helvetica Neue", -apple-system, BlinkMacSystemFont, sans-serif;
  padding: 20px 28px;
  display: flex;
  flex-direction: column;
  gap: 12px;
}}
.plate-bar {{
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  border-bottom: 1.5px solid #111111;
  padding-bottom: 8px;
}}
.plate-kicker {{
  font-size: 10.5px;
  letter-spacing: 0.12em;
  font-weight: 700;
  color: #57534E;
}}
.plate-title {{
  font-family: "Iowan Old Style", "Charter", Georgia, serif;
  font-size: 23px;
  font-weight: 700;
  letter-spacing: -0.01em;
  color: #111111;
}}
.plate-meta {{
  font-family: "SF Mono", Menlo, monospace;
  font-size: 10.5px;
  color: #57534E;
}}
.dim-bar {{
  display: flex;
  align-items: center;
  gap: 10px;
  font-family: "SF Mono", Menlo, monospace;
  font-size: 10px;
  color: #78716C;
}}
.dim-line {{
  flex: 1;
  height: 1px;
  background: #D6D3CD;
}}
.sheet {{
  background: #FFFFFF;
  border: 1px solid #E5E3DC;
  padding: 18px 22px 16px;
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 14px;
  min-height: 0;
}}
.masthead {{
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
  border-bottom: 1px solid #111111;
  padding-bottom: 12px;
  gap: 24px;
}}
.masthead-title {{
  font-family: "Iowan Old Style", "Charter", Georgia, serif;
  font-size: 21px;
  font-weight: 700;
  color: #111111;
  line-height: 1.15;
}}
.masthead-sub {{
  font-size: 11.5px;
  color: #57534E;
  margin-top: 4px;
}}
.stat-strip {{
  display: flex;
  align-items: stretch;
  gap: 0;
  border-left: 1px solid #E5E3DC;
}}
.stat-item {{
  padding: 2px 18px;
  border-right: 1px solid #E5E3DC;
}}
.stat-item:last-child {{ border-right: none; padding-right: 0; }}
.stat-label {{
  font-size: 9.5px;
  letter-spacing: 0.06em;
  color: #78716C;
  font-weight: 600;
  text-transform: uppercase;
}}
.stat-val {{
  font-family: "SF Mono", Menlo, monospace;
  font-size: 19px;
  font-weight: 700;
  color: #111111;
  margin-top: 2px;
}}
.stat-note {{
  font-size: 10px;
  color: #57534E;
}}
.middle-split {{
  display: grid;
  grid-template-columns: 58fr 42fr;
  gap: 20px;
  border-bottom: 1px solid #E5E3DC;
  padding-bottom: 12px;
  height: 364px;
}}
.panel-head {{
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  margin-bottom: 6px;
  gap: 8px;
}}
.panel-title {{
  font-family: "Iowan Old Style", "Charter", Georgia, serif;
  font-size: 14.5px;
  font-weight: 700;
  color: #111111;
}}
.panel-tag {{
  font-family: "SF Mono", Menlo, monospace;
  font-size: 9.5px;
  color: #78716C;
  white-space: nowrap;
}}
.bottom-split {{
  display: grid;
  grid-template-columns: 47fr 31fr 22fr;
  gap: 18px;
  flex: 1;
  min-height: 0;
}}
table.spark-tbl {{
  width: 100%;
  border-collapse: collapse;
  font-size: 11.5px;
}}
table.spark-tbl th {{
  text-align: left;
  font-size: 9.5px;
  letter-spacing: 0.05em;
  text-transform: uppercase;
  color: #78716C;
  border-bottom: 1px solid #111111;
  padding: 5px 6px 7px 0;
  font-weight: 700;
}}
table.spark-tbl td {{
  padding: 12px 6px 12px 0;
  border-bottom: 1px solid #ECEAE4;
  vertical-align: middle;
}}
table.spark-tbl tr:last-child td {{ border-bottom: none; }}
.sm-grid {{
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 10px;
}}
.swatch-col {{
  border-left: 1px solid #E5E3DC;
  padding-left: 16px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}}
.swatch-row {{
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 10.5px;
  margin-bottom: 7px;
}}
.swatch-box {{
  width: 18px;
  height: 14px;
  border: 1px solid #D6D3CD;
  flex-shrink: 0;
}}
.ban-box {{
  background: #FAF9F6;
  border: 1px solid #E5E3DC;
  padding: 10px 12px;
  font-size: 10.5px;
  line-height: 1.55;
  color: #57534E;
}}
</style>
</head>
<body>
  <div class="plate-bar">
    <div>
      <span class="plate-kicker">PLATE 01 / EDWARD-TUFTE-CHARTS</span>
      <span style="margin:0 10px; color:#D6D3CD;">|</span>
      <span class="plate-title">1180px Single-Spread Tufte Broadsheet Reference</span>
    </div>
    <div class="plate-meta">ARCHIVAL #FAF9F6 | DATA-INK RATIO MAX | LIE FACTOR = 1.00 | &lt;=1 FOCAL INK</div>
  </div>

  <div class="dim-bar">
    <span>|&lt;</span><div class="dim-line"></div>
    <span>SINGLE-SPREAD BROADSHEET CANVAS (max-width: 1180px, 1280px desktop one-sweep comparison, zero vertical card bloat)</span>
    <div class="dim-line"></div><span>&gt;|</span>
  </div>

  <div class="sheet">
    <!-- TOP: COMPACT MASTHEAD + INLINE 3-STAT STRIP (ZERO CARDS) -->
    <div class="masthead">
      <div>
        <div class="panel-tag" style="margin-bottom:3px; color:#B91C1C; font-weight:700;">TOP BAND: COMPACT MASTHEAD + INLINE 3-STAT STRIP (ZERO ROUNDED KPI CARDS)</div>
        <div class="masthead-title">Production API Latency &amp; Regional Throughput, FY 2026</div>
        <div class="masthead-sub">Units: p95 response time in milliseconds (ms) across 1.4B monthly requests. Source: Core Telemetry Ledger, Jan-Dec 2026.</div>
      </div>
      <div class="stat-strip">
        <div class="stat-item">
          <div class="stat-label">Edge Cache p95</div>
          <div class="stat-val tabular" style="color:#B91C1C;">142 ms</div>
          <div class="stat-note">-36.6% vs Jan baseline</div>
        </div>
        <div class="stat-item">
          <div class="stat-label">Peak Throughput</div>
          <div class="stat-val tabular">18.4k/s</div>
          <div class="stat-note">+24.0% YoY volume</div>
        </div>
        <div class="stat-item">
          <div class="stat-label">Within 195ms SLA</div>
          <div class="stat-val tabular">4 / 5</div>
          <div class="stat-note">Legacy Auth exceeds</div>
        </div>
      </div>
    </div>

    <!-- MIDDLE: 58/42 SPLIT -->
    <div class="middle-split">
      <div style="display:flex; flex-direction:column; min-width:0;">
        <div class="panel-head">
          <span class="panel-title">A. Direct-Labeled Range-Frame Line Chart (58% Width)</span>
          <span class="panel-tag">Y-AXIS = [MIN, MAX] | ZERO LEGEND</span>
        </div>
        <div style="flex:1; min-height:0;">{line_chart_svg}</div>
      </div>
      <div style="display:flex; flex-direction:column; border-left:1px solid #E5E3DC; padding-left:18px; min-width:0;">
        <div class="panel-head">
          <span class="panel-title">B. Zero-Baseline Bar + White Grid Cuts (42%)</span>
          <span class="panel-tag">LIE FACTOR = 1.00 | SLA</span>
        </div>
        <div style="flex:1; min-height:0;">{bar_chart_svg}</div>
      </div>
    </div>

    <!-- BOTTOM: INLINE SPARKLINE TABLE + 4-PANEL SMALL MULTIPLES + SWATCH BAR -->
    <div class="bottom-split">
      <div style="min-width:0;">
        <div class="panel-head">
          <span class="panel-title">C. Inline Sparkline Table (Word-Sized Graphics)</span>
          <span class="panel-tag">IQR BAND + MEAN GHOST + TABULAR-NUMS</span>
        </div>
        <table class="spark-tbl">
          <thead>
            <tr>
              <th>Service Tier</th>
              <th>12-Mo Trend (IQR + Mean)</th>
              <th style="text-align:right;">Current</th>
              <th style="text-align:right;">Min / Max</th>
              <th style="text-align:right;">12-Mo</th>
            </tr>
          </thead>
          <tbody>
            {''.join(spark_tr)}
          </tbody>
        </table>
      </div>

      <div style="border-left:1px solid #E5E3DC; padding-left:16px; min-width:0;">
        <div class="panel-head">
          <span class="panel-title">D. 4-Panel Small Multiples</span>
          <span class="panel-tag">IDENTICAL 0-300 SCALE</span>
        </div>
        <div class="sm-grid">
          {''.join(sm_html)}
        </div>
        <div style="font-size:10px; color:#78716C; margin-top:8px;">
          Shared Y-scale [0..300 ms] + faint dashed fleet mean curve invite instant cross-region comparison.
        </div>
      </div>

      <div class="swatch-col" style="min-width:0;">
        <div>
          <div class="panel-head">
            <span class="panel-title">E. Ink &amp; Swatch Spec</span>
          </div>
          <div class="swatch-row"><span class="swatch-box" style="background:#FAF9F6;"></span><span class="tabular" style="font-family:'SF Mono',Menlo,monospace;">#FAF9F6</span><span style="color:#78716C;">Archival Paper</span></div>
          <div class="swatch-row"><span class="swatch-box" style="background:#111111;"></span><span class="tabular" style="font-family:'SF Mono',Menlo,monospace;">#111111</span><span style="color:#78716C;">Primary Ink</span></div>
          <div class="swatch-row"><span class="swatch-box" style="background:#57534E;"></span><span class="tabular" style="font-family:'SF Mono',Menlo,monospace;">#57534E</span><span style="color:#78716C;">Body Annotation</span></div>
          <div class="swatch-row"><span class="swatch-box" style="background:#78716C;"></span><span class="tabular" style="font-family:'SF Mono',Menlo,monospace;">#78716C</span><span style="color:#78716C;">Secondary Series</span></div>
          <div class="swatch-row"><span class="swatch-box" style="background:#E5E3DC;"></span><span class="tabular" style="font-family:'SF Mono',Menlo,monospace;">#E5E3DC</span><span style="color:#78716C;">Hairline Divider</span></div>
          <div class="swatch-row" style="margin-bottom:0;"><span class="swatch-box" style="background:#B91C1C; border-color:#B91C1C;"></span><span class="tabular" style="font-family:'SF Mono',Menlo,monospace; color:#B91C1C; font-weight:700;">#B91C1C</span><span style="color:#B91C1C; font-weight:600;">&lt;=1 Focal Ink</span></div>
        </div>
        <div class="ban-box">
          <div style="font-weight:700; color:#111111; margin-bottom:3px;">BANNED CHARTJUNK</div>
          <div>x Pie / donut / 3D extrusion</div>
          <div>x Drop shadows &amp; rainbow fills</div>
          <div>x Truncated bar baseline</div>
          <div>x Detached legend boxes</div>
        </div>
      </div>
    </div>
  </div>
</body>
</html>
"""


# ---------------------------------------------------------------------------
# PLATE 2: AMAZON 6-PAGER & PR/FAQ
# ---------------------------------------------------------------------------
def build_amazon_html() -> str:
    prfaq_steps = [
        ("01", "Heading & Subhead", "Plain customer outcome in 1 line"),
        ("02", "Dateline & Summary", "Who, what launches, key relief"),
        ("03", "Customer Problem", "Quantified pain, cost, & delay"),
        ("04", "Solution Mechanism", "Plain speech, zero tech jargon"),
        ("05", "Executive Quote", "Why the company commits now"),
        ("06", "How to Get Started", "Minutes to first value, not days"),
        ("07", "Customer Quote", "Concrete before/after relief"),
        ("08", "Ext + Hard Int FAQs", "Pricing, unit econ, pre-mortem"),
    ]
    nodes_svg = []
    cw, ch = 174, 68
    gx, gy = 20, 26
    ox, oy = 10, 14
    for idx, (num, title, sub) in enumerate(prfaq_steps):
        row = idx // 4
        col = idx % 4 if row == 0 else 3 - (idx % 4)
        x = ox + col * (cw + gx)
        y = oy + row * (ch + gy)
        is_last = idx == 7
        fill = "#111111" if is_last else "#FFFFFF"
        stroke = "#111111" if is_last else "#D4D4D8"
        t_col = "#FFFFFF" if is_last else "#111111"
        s_col = "#D4D4D8" if is_last else "#555555"
        n_col = "#A1A1AA" if is_last else "#71717A"
        nodes_svg.append(f"""
        <rect x="{x}" y="{y}" width="{cw}" height="{ch}" fill="{fill}" stroke="{stroke}" stroke-width="1"/>
        <text x="{x + 10}" y="{y + 18}" font-size="9.5" font-weight="700" fill="{n_col}" font-family="SF Mono, Menlo, monospace">STEP {num}</text>
        <text x="{x + 10}" y="{y + 37}" font-size="12" font-weight="700" fill="{t_col}" font-family="Helvetica Neue, sans-serif">{title}</text>
        <text x="{x + 10}" y="{y + 54}" font-size="9.5" fill="{s_col}" font-family="Helvetica Neue, sans-serif">{sub}</text>
        """)
        if idx in (0, 1, 2):
            ax1 = x + cw
            ay = y + ch / 2
            ax2 = ax1 + gx
            nodes_svg.append(
                f'<line x1="{ax1}" y1="{ay}" x2="{ax2 - 4}" y2="{ay}" stroke="#111111" stroke-width="1.2"/>'
                f'<polygon points="{ax2},{ay} {ax2 - 6},{ay - 3.5} {ax2 - 6},{ay + 3.5}" fill="#111111"/>'
            )
        elif idx == 3:
            ax = x + cw / 2
            ay1 = y + ch
            ay2 = ay1 + gy
            nodes_svg.append(
                f'<line x1="{ax}" y1="{ay1}" x2="{ax}" y2="{ay2 - 4}" stroke="#111111" stroke-width="1.2"/>'
                f'<polygon points="{ax},{ay2} {ax - 3.5},{ay2 - 6} {ax + 3.5},{ay2 - 6}" fill="#111111"/>'
            )
        elif idx in (4, 5, 6):
            ax1 = x
            ay = y + ch / 2
            ax2 = x - gx
            nodes_svg.append(
                f'<line x1="{ax1}" y1="{ay}" x2="{ax2 + 4}" y2="{ay}" stroke="#111111" stroke-width="1.2"/>'
                f'<polygon points="{ax2},{ay} {ax2 + 6},{ay - 3.5} {ax2 + 6},{ay + 3.5}" fill="#111111"/>'
            )

    prfaq_svg = f"""
    <svg viewBox="0 0 776 190" width="100%" height="100%" role="img" aria-label="Working Backwards PR/FAQ 8-Part Sequence">
      <title>Working Backwards PR/FAQ 8-Part Sequence</title>
      {''.join(nodes_svg)}
    </svg>
    """

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<style>
{COMMON_RESET}
body {{
  background: #FFFFFF;
  color: #111111;
  font-family: "Helvetica Neue", -apple-system, BlinkMacSystemFont, sans-serif;
  padding: 20px 28px;
  display: flex;
  flex-direction: column;
  gap: 14px;
}}
.plate-bar {{
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  border-bottom: 1.5px solid #111111;
  padding-bottom: 8px;
}}
.plate-kicker {{
  font-size: 10.5px;
  letter-spacing: 0.12em;
  font-weight: 700;
  color: #555555;
}}
.plate-title {{
  font-size: 22px;
  font-weight: 700;
  letter-spacing: -0.02em;
  color: #111111;
}}
.plate-meta {{
  font-family: "SF Mono", Menlo, monospace;
  font-size: 10.5px;
  color: #555555;
}}
.upper-grid {{
  display: grid;
  grid-template-columns: 58fr 42fr;
  gap: 18px;
  height: 588px;
}}
.monograph-frame {{
  border: 1px solid #D4D4D8;
  background: #FFFFFF;
  padding: 18px 22px;
  display: flex;
  flex-direction: column;
  gap: 12px;
  min-width: 0;
}}
.zone-tag {{
  font-family: "SF Mono", Menlo, monospace;
  font-size: 9.5px;
  letter-spacing: 0.06em;
  color: #555555;
  text-transform: uppercase;
  font-weight: 700;
}}
.doc-title {{
  font-size: 21px;
  font-weight: 700;
  letter-spacing: -0.02em;
  color: #111111;
}}
.meta-grid {{
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  border-top: 1px solid #111111;
  border-bottom: 1px solid #D4D4D8;
  padding: 7px 0;
  gap: 12px;
}}
.meta-cell-k {{
  font-size: 9px;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  color: #71717A;
  font-weight: 700;
}}
.meta-cell-v {{
  font-size: 11.5px;
  color: #111111;
  font-weight: 600;
  margin-top: 2px;
}}
.ask-box {{
  background: #F8F8F7;
  border: 1px solid #D4D4D8;
  padding: 11px 14px;
}}
.ask-head {{
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 5px;
}}
.ask-prose {{
  font-family: "Charter", Georgia, serif;
  font-size: 13.5px;
  line-height: 1.55;
  color: #111111;
}}
.metric-strip {{
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  border-top: 1px solid #D4D4D8;
  border-bottom: 1px solid #D4D4D8;
}}
.metric-cell {{
  padding: 8px 10px;
  border-right: 1px solid #D4D4D8;
}}
.metric-cell:last-child {{ border-right: none; }}
.metric-k {{
  font-size: 9.5px;
  color: #555555;
  font-weight: 600;
}}
.metric-v {{
  font-family: "SF Mono", Menlo, monospace;
  font-size: 13px;
  font-weight: 700;
  color: #111111;
  margin-top: 3px;
  white-space: nowrap;
}}
.prose-zone {{
  flex: 1;
  display: grid;
  grid-template-columns: 1fr 172px;
  gap: 16px;
  padding-top: 4px;
}}
.serif-body {{
  font-family: "Charter", Georgia, serif;
  font-size: 14.5px;
  line-height: 1.62;
  color: #111111;
}}
.serif-body p {{ margin-bottom: 9px; }}
.serif-body p:last-child {{ margin-bottom: 0; }}
.prose-spec {{
  border-left: 1px solid #D4D4D8;
  padding-left: 13px;
  font-size: 10.5px;
  color: #555555;
  display: flex;
  flex-direction: column;
  gap: 10px;
}}
.spec-item strong {{
  display: block;
  color: #111111;
  font-size: 10.5px;
  font-family: "SF Mono", Menlo, monospace;
  margin-bottom: 1px;
}}
.right-stack {{
  display: flex;
  flex-direction: column;
  gap: 14px;
  min-width: 0;
}}
.card-box {{
  border: 1px solid #D4D4D8;
  padding: 13px 16px;
  background: #FFFFFF;
  min-width: 0;
}}
.box-header {{
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  border-bottom: 1px solid #111111;
  padding-bottom: 6px;
  margin-bottom: 8px;
  gap: 8px;
}}
.box-title {{
  font-size: 13.5px;
  font-weight: 700;
  color: #111111;
}}
table.clean-tbl {{
  width: 100%;
  border-collapse: collapse;
  font-size: 11px;
}}
table.clean-tbl th {{
  text-align: left;
  font-size: 9.5px;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: #555555;
  border-bottom: 1px solid #D4D4D8;
  padding: 4px 6px 6px 0;
}}
table.clean-tbl td {{
  padding: 7px 6px 7px 0;
  border-bottom: 1px solid #EFEFEF;
  vertical-align: top;
}}
table.clean-tbl tr:last-child td {{ border-bottom: none; }}
.pill-in {{
  font-family: "SF Mono", Menlo, monospace;
  font-size: 9.5px;
  font-weight: 700;
  color: #111111;
  background: #F4F4F5;
  border: 1px solid #D4D4D8;
  padding: 1px 5px;
}}
.pill-out {{
  font-family: "SF Mono", Menlo, monospace;
  font-size: 9.5px;
  color: #555555;
  border: 1px solid #D4D4D8;
  padding: 1px 5px;
}}
.lower-grid {{
  display: grid;
  grid-template-columns: 48fr 52fr;
  gap: 18px;
  flex: 1;
  min-height: 0;
}}
.weasel-bad {{
  color: #991B1B;
  text-decoration: line-through;
  font-weight: 600;
  font-family: "SF Mono", Menlo, monospace;
  font-size: 11px;
}}
.weasel-good {{
  color: #111111;
  font-size: 11px;
  line-height: 1.4;
}}
</style>
</head>
<body>
  <div class="plate-bar">
    <div>
      <span class="plate-kicker">PLATE 02 / AMAZON-6PAGER</span>
      <span style="margin:0 10px; color:#D4D4D8;">|</span>
      <span class="plate-title">Stripe Press / Seattle Monograph 6-Pager &amp; PR/FAQ Blueprint</span>
    </div>
    <div class="plate-meta">#FFFFFF SHEET | 15PX / 1.65 SERIF | 0% BULLETS | 3,000-3,600 CORE WORDS</div>
  </div>

  <!-- UPPER TIER -->
  <div class="upper-grid">
    <!-- LEFT: PAGE 1 MONOGRAPH ANATOMY -->
    <div class="monograph-frame">
      <div style="display:flex; justify-content:space-between; align-items:center;">
        <span class="zone-tag">PAGE 1 EXECUTIVE READING MASTHEAD (NO WALL-OF-TEXT OPEN)</span>
        <span class="zone-tag">MONOCHROME 1PX HAIRLINES ONLY</span>
      </div>
      <div class="doc-title">Automated Cold-Chain Settlement &amp; Audit Pipeline</div>

      <div class="meta-grid">
        <div><div class="meta-cell-k">Author</div><div class="meta-cell-v">M. Chen (Principal PM)</div></div>
        <div><div class="meta-cell-k">Review Date</div><div class="meta-cell-v tabular">2026-10-14</div></div>
        <div><div class="meta-cell-k">Decision Owners</div><div class="meta-cell-v">VP Ops, CFO</div></div>
        <div><div class="meta-cell-k">Status</div><div class="meta-cell-v">Final Approval</div></div>
      </div>

      <div class="ask-box">
        <div class="ask-head">
          <span class="zone-tag" style="color:#111111;">DECISION ASK BOX (#F8F8F7, UNIFORM 1PX BORDER, ZERO THICK LEFT BAR)</span>
          <span class="zone-tag">EXACTLY 2 COMPLETE SENTENCES</span>
        </div>
        <div class="ask-prose">
          We request approval for $480K in engineering budget and 3 dedicated engineers through Q1 2027 to replace manual cold-chain invoice reconciliation with deterministic telemetry settlement. Single-threaded owner D. Park will deliver GA cutover on February 19, 2027, reducing annual audit overhead by $310K.
        </div>
      </div>

      <div>
        <div class="zone-tag" style="margin-bottom:4px;">NON-WRAPPING 4-COLUMN BEFORE -&gt; TARGET STRIP (WHITE-SPACE: NOWRAP; TABULAR-NUMS)</div>
        <div class="metric-strip">
          <div class="metric-cell">
            <div class="metric-k">Annual Audit Cost</div>
            <div class="metric-v tabular nowrap">$420K -&gt; $110K</div>
          </div>
          <div class="metric-cell">
            <div class="metric-k">Claim Resolution</div>
            <div class="metric-v tabular nowrap">6h 18m -&gt; &lt; 45m</div>
          </div>
          <div class="metric-cell">
            <div class="metric-k">Exception Rate</div>
            <div class="metric-v tabular nowrap">19.3% -&gt; &lt; 3.5%</div>
          </div>
          <div class="metric-cell">
            <div class="metric-k">Capital Payback</div>
            <div class="metric-v tabular nowrap">N/A -&gt; 7.4 mos</div>
          </div>
        </div>
      </div>

      <div class="prose-zone">
        <div>
          <div class="zone-tag" style="margin-bottom:6px; color:#111111;">SECTION 1. NARRATIVE PROSE DENSITY ZONE (0% BULLETS)</div>
          <div class="serif-body">
            <p>Across 480 hospital pharmacy accounts in Q2 2026, 312 sites experienced at least two settlement holds because temperature logs arrived as scanned PDFs rather than signed JSON payloads. Each hold consumed 6 hours and 18 minutes of senior analyst review, costing $420K annually in manual reconciliation while delaying vendor payouts by 9.4 business days.</p>
            <p>Rather than adding six contract auditors to absorb 28% projected order growth, we propose ingesting signed logger frames directly at dock receipt. This two-way door architecture isolates legacy ERP posting behind a replayable ledger, allowing rollback within 15 minutes if exception rates exceed 3.5% during pilot.</p>
          </div>
        </div>
        <div class="prose-spec">
          <div class="spec-item"><strong>15px / 1.65 SERIF</strong>Dignified monograph prose; continuous cause-to-effect sentences.</div>
          <div class="spec-item"><strong>0% BULLETS</strong>Zero bullet soup in narrative sections; tables only for dense figures.</div>
          <div class="spec-item"><strong>3,000-3,600 WORDS</strong>Strict &lt;= 6 pages for 20-min silent reading; park depth in Appendix.</div>
          <div class="spec-item"><strong>HONEST TENETS</strong>3-5 ranked tie-breakers whose opposites a smart person could defend.</div>
        </div>
      </div>
    </div>

    <!-- RIGHT: INPUT VS OUTPUT METRICS + APPENDIX C ASSUMPTIONS -->
    <div class="right-stack">
      <div class="card-box" style="flex: 1.05;">
        <div class="box-header">
          <span class="box-title">Controllable Input vs. Output Metrics</span>
          <span class="zone-tag">SINGLE-THREADED OWNERS</span>
        </div>
        <table class="clean-tbl">
          <thead>
            <tr>
              <th>Metric</th>
              <th>Class</th>
              <th>Baseline -&gt; Target</th>
              <th>Owner (1 Person)</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>Signed JSON Dock Ingest</strong></td>
              <td><span class="pill-in">INPUT</span></td>
              <td class="tabular nowrap">14.0% -&gt; 92.0%</td>
              <td>D. Park</td>
            </tr>
            <tr>
              <td><strong>Schema Validation p95</strong></td>
              <td><span class="pill-in">INPUT</span></td>
              <td class="tabular nowrap">840 ms -&gt; 210 ms</td>
              <td>R. Silva</td>
            </tr>
            <tr>
              <td><strong>Auto-Clear Claim Rate</strong></td>
              <td><span class="pill-in">INPUT</span></td>
              <td class="tabular nowrap">0.0% -&gt; 86.0%</td>
              <td>D. Park</td>
            </tr>
            <tr>
              <td><strong>Exception Hold Rate</strong></td>
              <td><span class="pill-out">OUTPUT</span></td>
              <td class="tabular nowrap">19.3% -&gt; &lt; 3.5%</td>
              <td>K. Patel</td>
            </tr>
            <tr>
              <td><strong>Annual Audit Overhead</strong></td>
              <td><span class="pill-out">OUTPUT</span></td>
              <td class="tabular nowrap">$420K -&gt; $110K</td>
              <td>M. Chen</td>
            </tr>
          </tbody>
        </table>
      </div>

      <div class="card-box" style="flex: 0.95; background:#F8F8F7;">
        <div class="box-header">
          <span class="box-title">Appendix C. Assumptions Register</span>
          <span class="zone-tag">UNLIMITED APPENDIX BELOW PAGE 6</span>
        </div>
        <table class="clean-tbl">
          <thead>
            <tr>
              <th>ID</th>
              <th>Modeling Assumption</th>
              <th>Anchor Basis</th>
              <th>Downside Case</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td class="tabular"><strong>A1</strong></td>
              <td>Analyst fully-loaded rate</td>
              <td class="tabular">$68/hr (FY26 HR)</td>
              <td>$58/hr (+1.1m payback)</td>
            </tr>
            <tr>
              <td class="tabular"><strong>A2</strong></td>
              <td>Monthly shipment volume</td>
              <td class="tabular">118k pallets/mo</td>
              <td>85k (-28% volume)</td>
            </tr>
            <tr>
              <td class="tabular"><strong>A3</strong></td>
              <td>Carrier JSON adoption</td>
              <td class="tabular">Top 12 = 84% vol</td>
              <td>65% by Q1 (-$62K save)</td>
            </tr>
            <tr>
              <td class="tabular"><strong>A4</strong></td>
              <td>One-way vs Two-way door</td>
              <td>Two-way ledger</td>
              <td>15-min ERP rollback</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>

  <!-- LOWER TIER: WEASEL-WORD PURGE + WORKING BACKWARDS PR/FAQ -->
  <div class="lower-grid">
    <div class="card-box">
      <div class="box-header">
        <span class="box-title">Weasel-Word Purge Chart (Zero Unquantified Qualifiers)</span>
        <span class="zone-tag">BASELINE + TARGET + DATE + OWNER</span>
      </div>
      <table class="clean-tbl">
        <thead>
          <tr>
            <th style="width:28%;">Banned Weasel Word</th>
            <th style="width:72%;">Required High-Precision Replacement</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><span class="weasel-bad">"significantly faster"</span></td>
            <td class="weasel-good">Cut p95 validation from <strong>840 ms to 210 ms</strong> across 1.4M daily frames by <strong>Q3 2026</strong> (Owner: R. Silva).</td>
          </tr>
          <tr>
            <td><span class="weasel-bad">"quickly onboarded"</span></td>
            <td class="weasel-good">Reduced median carrier activation from <strong>11.4 days to 38 mins</strong> (n=420) by <strong>Nov 15, 2026</strong> (Owner: D. Park).</td>
          </tr>
          <tr>
            <td><span class="weasel-bad">"many customers"</span></td>
            <td class="weasel-good"><strong>312 of 480 enterprise sites (65.0%)</strong> triggered &gt;= 2 audit holds in Q2 2026 (Denominator required).</td>
          </tr>
          <tr>
            <td><span class="weasel-bad">"soon / best-in-class"</span></td>
            <td class="weasel-good">GA launch locked for <strong>Feb 19, 2027</strong> at <strong>99.95%</strong> verified SLA over 90-day soak (Owner: M. Chen).</td>
          </tr>
        </tbody>
      </table>
    </div>

    <div class="card-box" style="display:flex; flex-direction:column;">
      <div class="box-header">
        <span class="box-title">Working Backwards PR/FAQ 8-Part Sequence</span>
        <span class="zone-tag">CUSTOMER RELIEF FIRST -&gt; ENGINEERING SECOND</span>
      </div>
      <div style="flex:1; min-height:0; display:flex; align-items:center;">
        {prfaq_svg}
      </div>
    </div>
  </div>
</body>
</html>
"""


# ---------------------------------------------------------------------------
# PLATE 3: DAVID OGILVY COPY
# ---------------------------------------------------------------------------
def build_ogilvy_html() -> str:
    hero_proof_svg = """
    <svg viewBox="0 0 680 124" width="100%" height="100%" role="img" aria-label="ColdVault 45-Second Alert Schematic">
      <title>ColdVault 45-Second Alert Proof Visual</title>
      <rect x="1" y="1" width="678" height="122" fill="#FAF8F4" stroke="#D6D3CD" stroke-width="1"/>
      <!-- Left: Fridge Sensor Module (widened LCD so text fits with crisp margin) -->
      <rect x="18" y="18" width="128" height="88" fill="#FFFFFF" stroke="#111111" stroke-width="1.3"/>
      <line x1="18" y1="40" x2="146" y2="40" stroke="#111111" stroke-width="1"/>
      <text x="82" y="33" text-anchor="middle" font-size="9.5" font-weight="700" fill="#111111" font-family="Helvetica Neue, sans-serif">BIOLOGICS FRIDGE</text>
      <rect x="28" y="50" width="108" height="42" fill="#111111"/>
      <text x="82" y="69" text-anchor="middle" font-size="10.5" font-weight="700" fill="#FFFFFF" font-family="SF Mono, Menlo, monospace">4.1 C -&gt; 8.3 C</text>
      <text x="82" y="83" text-anchor="middle" font-size="8.5" fill="#D6D3CD" font-family="Helvetica Neue, sans-serif">LTE + 72h Battery</text>

      <!-- Timeline Arrow -->
      <line x1="154" y1="62" x2="516" y2="62" stroke="#111111" stroke-width="1.3"/>
      <polygon points="522,62 514,58 514,66" fill="#111111"/>

      <!-- 3 Proof Nodes on Timeline -->
      <circle cx="218" cy="62" r="5" fill="#FFFFFF" stroke="#111111" stroke-width="1.6"/>
      <text x="218" y="42" text-anchor="middle" font-size="10.5" font-weight="700" fill="#111111" font-family="SF Mono, Menlo, monospace">00:00</text>
      <text x="218" y="84" text-anchor="middle" font-size="9.5" fill="#44403C" font-family="Helvetica Neue, sans-serif">Compressor stall</text>
      <text x="218" y="96" text-anchor="middle" font-size="9" fill="#78716C" font-family="Helvetica Neue, sans-serif">Wi-Fi router dead</text>

      <circle cx="348" cy="62" r="5" fill="#FFFFFF" stroke="#9B1C1C" stroke-width="1.8"/>
      <text x="348" y="42" text-anchor="middle" font-size="10.5" font-weight="700" fill="#9B1C1C" font-family="SF Mono, Menlo, monospace">00:18</text>
      <text x="348" y="84" text-anchor="middle" font-size="9.5" fill="#111111" font-family="Helvetica Neue, sans-serif">LTE heartbeat bypass</text>
      <text x="348" y="96" text-anchor="middle" font-size="9" fill="#78716C" font-family="Helvetica Neue, sans-serif">Dual-carrier failover</text>

      <circle cx="468" cy="62" r="6" fill="#9B1C1C"/>
      <text x="468" y="42" text-anchor="middle" font-size="11" font-weight="700" fill="#9B1C1C" font-family="SF Mono, Menlo, monospace">00:45</text>
      <text x="468" y="84" text-anchor="middle" font-size="9.5" font-weight="700" fill="#9B1C1C" font-family="Helvetica Neue, sans-serif">Voice + SMS Escalation</text>
      <text x="468" y="96" text-anchor="middle" font-size="9" fill="#78716C" font-family="Helvetica Neue, sans-serif">Calls 3 on-call phones</text>

      <!-- Right: Outcome Box -->
      <rect x="530" y="22" width="132" height="80" fill="#FFFFFF" stroke="#9B1C1C" stroke-width="1.3"/>
      <text x="596" y="44" text-anchor="middle" font-size="9" font-weight="700" fill="#9B1C1C" font-family="Helvetica Neue, sans-serif">PROTECTED INVENTORY</text>
      <text x="596" y="72" text-anchor="middle" font-size="20" font-weight="700" fill="#111111" font-family="SF Mono, Menlo, monospace">$38,400</text>
      <text x="596" y="90" text-anchor="middle" font-size="9" fill="#57534E" font-family="Helvetica Neue, sans-serif">Zero IT wiring / 6-min install</text>
    </svg>
    """

    funnel_svg = """
    <svg viewBox="0 0 644 268" width="100%" height="100%" role="img" aria-label="10-to-3 Headline Exploration Funnel">
      <title>10-to-3 Headline Exploration Funnel</title>
      <!-- Stage 1: 10 Candidates -->
      <polygon points="10,8 634,8 594,86 50,86" fill="#FAF8F4" stroke="#111111" stroke-width="1.2"/>
      <text x="322" y="29" text-anchor="middle" font-size="11.5" font-weight="700" fill="#111111" font-family="Helvetica Neue, sans-serif">STAGE 1: GENERATE 10 DISTINCT CANDIDATES (&gt;= 5 FORMULAS)</text>
      <text x="322" y="49" text-anchor="middle" font-size="10" fill="#44403C" font-family="SF Mono, Menlo, monospace">News Announcement | Specific Quantified Benefit | How-To + Proof</text>
      <text x="322" y="67" text-anchor="middle" font-size="10" fill="#44403C" font-family="SF Mono, Menlo, monospace">Direct Buyer Callout | Problem-Agitate-Fact | Flagship Testimonial</text>

      <!-- Stage 2: 4 Stress Filters -->
      <polygon points="56,96 588,96 534,174 110,174" fill="#FFFFFF" stroke="#57534E" stroke-width="1.2"/>
      <text x="322" y="117" text-anchor="middle" font-size="11" font-weight="700" fill="#9B1C1C" font-family="Helvetica Neue, sans-serif">STAGE 2: 4 STRESS FILTERS (ELIMINATE BOTTOM 7)</text>
      <text x="322" y="137" text-anchor="middle" font-size="10" fill="#111111" font-family="Helvetica Neue, sans-serif">1. Standalone clarity without subhead?   2. Hard number, fact, or buyer callout?</text>
      <text x="322" y="155" text-anchor="middle" font-size="10" fill="#111111" font-family="Helvetica Neue, sans-serif">3. Busy buyer grasps offer in &lt; 2 sec?   4. Zero puns, metaphors, or SaaS fluff?</text>

      <!-- Stage 3: Top 3 Winners -> 1 Primary -->
      <polygon points="118,184 526,184 484,258 160,258" fill="#111111"/>
      <text x="322" y="207" text-anchor="middle" font-size="11.5" font-weight="700" fill="#FFFFFF" font-family="Helvetica Neue, sans-serif">STAGE 3: PRESENT TOP 3 WINNERS (NAMED BY FORMULA)</text>
      <text x="322" y="227" text-anchor="middle" font-size="10" fill="#E7E5E4" font-family="Helvetica Neue, sans-serif">1-sentence rationale per winner -&gt; Lock 1 Primary Headline for Draft</text>
      <text x="322" y="246" text-anchor="middle" font-size="9.5" font-weight="700" fill="#FCA5A5" font-family="SF Mono, Menlo, monospace">NEVER SHIP A 1-SHOT HEADLINE GUESS</text>
    </svg>
    """

    gauge_svg = """
    <svg viewBox="0 0 644 68" width="100%" height="68" role="img" aria-label="Fact-to-Adjective Ratio Gauge">
      <title>Fact-to-Adjective Ratio Gauge</title>
      <!-- Left Meter: Audited Numbers -->
      <text x="2" y="15" font-size="10" font-weight="700" fill="#111111" font-family="Helvetica Neue, sans-serif">AUDITED NUMBERS</text>
      <text x="304" y="15" text-anchor="end" font-size="10" font-weight="700" fill="#111111" font-family="SF Mono, Menlo, monospace">&gt;= 6 REQ (TARGET 8-12)</text>
      <rect x="2" y="23" width="302" height="16" fill="#ECEAE4"/>
      <rect x="2" y="23" width="236" height="16" fill="#111111"/>
      <line x1="154" y1="19" x2="154" y2="43" stroke="#9B1C1C" stroke-width="1.8"/>
      <text x="154" y="57" text-anchor="middle" font-size="9.5" font-weight="700" fill="#9B1C1C" font-family="SF Mono, Menlo, monospace">MIN PASS: 6</text>
      <text x="242" y="57" text-anchor="middle" font-size="9.5" font-weight="700" fill="#111111" font-family="SF Mono, Menlo, monospace">MASTER: 9+</text>

      <!-- Right Meter: Banned SaaS Buzzwords -->
      <text x="338" y="15" font-size="10" font-weight="700" fill="#9B1C1C" font-family="Helvetica Neue, sans-serif">SAAS BUZZWORDS</text>
      <text x="642" y="15" text-anchor="end" font-size="10" font-weight="700" fill="#9B1C1C" font-family="SF Mono, Menlo, monospace">STRICTLY 0 ALLOWED</text>
      <rect x="338" y="23" width="304" height="16" fill="#FAF8F4" stroke="#9B1C1C" stroke-width="1.2"/>
      <text x="490" y="35" text-anchor="middle" font-size="9.5" font-weight="700" fill="#9B1C1C" font-family="SF Mono, Menlo, monospace">0 HITS (ZERO TOLERANCE)</text>
      <text x="338" y="57" font-size="9.5" fill="#78716C" font-family="Helvetica Neue, sans-serif" text-decoration="line-through">unlock, elevate, supercharge, seamless, game-changer</text>
    </svg>
    """

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<style>
{COMMON_RESET}
body {{
  background: #FAF8F4;
  color: #111111;
  font-family: "Helvetica Neue", -apple-system, BlinkMacSystemFont, sans-serif;
  padding: 20px 28px;
  display: flex;
  flex-direction: column;
  gap: 14px;
}}
.plate-bar {{
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  border-bottom: 1.5px solid #111111;
  padding-bottom: 8px;
}}
.plate-kicker {{
  font-size: 10.5px;
  letter-spacing: 0.12em;
  font-weight: 700;
  color: #57534E;
}}
.plate-title {{
  font-family: "Baskerville", Georgia, serif;
  font-size: 24px;
  font-weight: 700;
  color: #111111;
}}
.plate-meta {{
  font-family: "SF Mono", Menlo, monospace;
  font-size: 10.5px;
  color: #57534E;
}}
.main-split {{
  display: grid;
  grid-template-columns: 55fr 45fr;
  gap: 20px;
  flex: 1;
  min-height: 0;
}}
.ad-plate {{
  background: #FFFFFF;
  border: 1px solid #D6D3CD;
  padding: 18px 22px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  min-width: 0;
}}
.zone-row {{
  display: grid;
  grid-template-columns: 118px 1fr;
  gap: 14px;
  align-items: start;
}}
.callout-tag {{
  border-top: 1.5px solid #9B1C1C;
  padding-top: 4px;
  font-size: 9.5px;
  line-height: 1.38;
  color: #57534E;
}}
.callout-tag strong {{
  display: block;
  color: #9B1C1C;
  font-family: "SF Mono", Menlo, monospace;
  font-size: 9.5px;
  margin-bottom: 2px;
}}
.ogilvy-headline {{
  font-family: "Baskerville", Georgia, serif;
  font-size: 24.5px;
  line-height: 1.18;
  font-weight: 700;
  color: #111111;
  letter-spacing: -0.01em;
}}
.caption-line {{
  font-family: "Baskerville", Georgia, serif;
  font-style: italic;
  font-size: 11.5px;
  color: #44403C;
  margin-top: 5px;
  line-height: 1.38;
}}
.ogilvy-subhead {{
  font-family: "Baskerville", Georgia, serif;
  font-size: 15px;
  font-weight: 700;
  color: #111111;
  margin-bottom: 7px;
  border-bottom: 1px solid #E7E5E4;
  padding-bottom: 4px;
}}
.body-cols {{
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 16px;
  font-family: "Baskerville", Georgia, serif;
  font-size: 12.8px;
  line-height: 1.5;
  color: #1C1917;
}}
.drop-cap {{
  float: left;
  font-family: "Baskerville", Georgia, serif;
  font-size: 40px;
  line-height: 0.82;
  padding: 3px 6px 0 0;
  font-weight: 700;
  color: #111111;
}}
.quote-strip {{
  background: #FAF8F4;
  border-top: 1px solid #D6D3CD;
  border-bottom: 1px solid #D6D3CD;
  padding: 8px 12px;
  font-family: "Baskerville", Georgia, serif;
  font-size: 12px;
  line-height: 1.42;
  color: #1C1917;
  margin-top: 8px;
}}
table.econ-tbl {{
  width: 100%;
  border-collapse: collapse;
  font-size: 11.2px;
}}
table.econ-tbl th {{
  text-align: left;
  font-size: 9.5px;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: #57534E;
  border-top: 1px solid #111111;
  border-bottom: 1px solid #111111;
  padding: 6px 6px;
}}
table.econ-tbl td {{
  padding: 7px 6px;
  border-bottom: 1px solid #E7E5E4;
}}
.cta-bar {{
  display: flex;
  align-items: center;
  justify-content: space-between;
  background: #111111;
  color: #FFFFFF;
  padding: 12px 16px;
  gap: 12px;
}}
.cta-main {{
  font-size: 12.5px;
  font-weight: 700;
}}
.cta-sub {{
  font-family: "SF Mono", Menlo, monospace;
  font-size: 9.5px;
  color: #D6D3CD;
  white-space: nowrap;
}}
.right-col {{
  display: flex;
  flex-direction: column;
  gap: 14px;
  min-width: 0;
}}
.mod-box {{
  background: #FFFFFF;
  border: 1px solid #D6D3CD;
  padding: 14px 18px;
}}
.mod-head {{
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  border-bottom: 1px solid #111111;
  padding-bottom: 6px;
  margin-bottom: 10px;
  gap: 8px;
}}
.mod-title {{
  font-family: "Baskerville", Georgia, serif;
  font-size: 16px;
  font-weight: 700;
  color: #111111;
}}
.mod-kicker {{
  font-family: "SF Mono", Menlo, monospace;
  font-size: 9.5px;
  color: #57534E;
  white-space: nowrap;
}}
.verb-swap-bar {{
  background: #FAF8F4;
  border: 1px solid #D6D3CD;
  padding: 9px 12px;
  margin-top: 8px;
  font-size: 11px;
  line-height: 1.5;
  color: #111111;
}}
.token-slot {{
  font-family: "SF Mono", Menlo, monospace;
  font-size: 12px;
  font-weight: 700;
  background: #FAF8F4;
  border: 1.5px dashed #9B1C1C;
  color: #9B1C1C;
  padding: 10px 12px;
  margin: 10px 0 12px;
  text-align: center;
}}
.rule-list {{
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 12px;
  font-size: 11px;
  line-height: 1.48;
  color: #44403C;
}}
.rule-list strong {{
  display: block;
  color: #111111;
  margin-bottom: 2px;
}}
</style>
</head>
<body>
  <div class="plate-bar">
    <div>
      <span class="plate-kicker">PLATE 03 / DAVID-OGILVY-COPY</span>
      <span style="margin:0 10px; color:#D6D3CD;">|</span>
      <span class="plate-title">1958 Editorial Print-Ad &amp; Modern Direct-Response Anatomy</span>
    </div>
    <div class="plate-meta">HEADLINE = 80% VALUE | ONE BIG IDEA | &gt;= 6 AUDITED FACTS | 0 BUZZWORDS</div>
  </div>

  <div class="main-split">
    <!-- LEFT (55%): OGILVY PAGE ARCHITECTURE BLUEPRINT -->
    <div class="ad-plate">
      <div style="display:flex; justify-content:space-between; border-bottom:1px solid #E7E5E4; padding-bottom:6px;">
        <span style="font-family:'SF Mono',Menlo,monospace; font-size:10px; font-weight:700; color:#111111;">OGILVY PAGE ARCHITECTURE BLUEPRINT (LEFT 55%)</span>
        <span style="font-family:'SF Mono',Menlo,monospace; font-size:10px; color:#78716C;">TOP-TO-BOTTOM CONVERSION HIERARCHY</span>
      </div>

      <!-- 1. HEADLINE -->
      <div class="zone-row">
        <div class="callout-tag">
          <strong>01. HEADLINE</strong>
          80% of dollar value. Flags exact buyer + concrete fact. Zero puns.
        </div>
        <div class="ogilvy-headline">
          At 2:14 AM, a silent freezer stall costs the average pharmacy $38,400. ColdVault calls your phone in 45 seconds.
        </div>
      </div>

      <!-- 2. HERO PROOF VISUAL + CAPTION -->
      <div class="zone-row">
        <div class="callout-tag">
          <strong>02. PROOF VISUAL</strong>
          Mechanism diagram + editorial caption (read 2x more than body).
        </div>
        <div>
          <div style="height:122px;">{hero_proof_svg}</div>
          <div class="caption-line">Fig 1. ColdVault LTE-4 installs inside a 4 C biologics fridge in 6 minutes with zero IT wiring and alerts three phones even when building power and Wi-Fi fail.</div>
        </div>
      </div>

      <!-- 3. DROP-CAP SUBHEAD + SHORT 3-LINE PARAGRAPHS -->
      <div class="zone-row">
        <div class="callout-tag">
          <strong>03. BODY COPY</strong>
          Fact-dense subhead + Drop Cap + crisp &lt;= 3-line paragraphs.
        </div>
        <div>
          <div class="ogilvy-subhead">Why Wi-Fi temperature loggers miss 31% of overnight pharmacy losses</div>
          <div class="body-cols">
            <div>
              <span class="drop-cap">W</span>hen a storm trips the breaker at 2:00 AM, your fridge and your Wi-Fi router die together. By 8:00 AM, $38,400 of insulin and biologics is uninsurable waste.
            </div>
            <div>
              ColdVault runs on dual-carrier cellular with a 72-hour internal cell. If temperature drifts past 8.0 C for 30 seconds, our bridge rings your on-call pharmacist directly.
            </div>
          </div>
          <div class="quote-strip">
            <em>"ColdVault woke me at 3:12 AM when a relay fused. Moving 14 vials to backup took nine minutes and saved $41,200."</em> - <strong>Dr. Hannah Morales, PharmD (18-store regional group)</strong>
          </div>
        </div>
      </div>

      <!-- 4. UNIT-ECONOMICS PROOF TABLE -->
      <div class="zone-row">
        <div class="callout-tag">
          <strong>04. PROOF TABLE</strong>
          Unit-economics delta buyers can forward to a CFO.
        </div>
        <table class="econ-tbl">
          <thead>
            <tr>
              <th>Audited Factor</th>
              <th>Legacy Wi-Fi Logger</th>
              <th>ColdVault LTE-4</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>Power-Outage Alert</strong></td>
              <td style="color:#78716C;">None (router offline)</td>
              <td class="tabular"><strong>45 sec via dual LTE</strong></td>
            </tr>
            <tr>
              <td><strong>Install Time / IT Need</strong></td>
              <td class="tabular" style="color:#78716C;">2.5 hrs + firewall ticket</td>
              <td class="tabular"><strong>6 mins, zero IT</strong></td>
            </tr>
            <tr>
              <td><strong>FDA 21 CFR Part 11 Log</strong></td>
              <td style="color:#78716C;">Manual CSV export</td>
              <td class="tabular"><strong>Signed auto-audit PDF</strong></td>
            </tr>
            <tr>
              <td><strong>Annual Cost vs Risk</strong></td>
              <td class="tabular" style="color:#78716C;">$340/yr (1 loss = $38.4K)</td>
              <td class="tabular"><strong>$468/yr (82x coverage)</strong></td>
            </tr>
          </tbody>
        </table>
      </div>

      <!-- 5. CONCRETE RISK-REVERSAL CTA -->
      <div class="zone-row">
        <div class="callout-tag">
          <strong>05. CONCRETE CTA</strong>
          Exact deliverable + time + risk reversal. Ban "Learn More".
        </div>
        <div>
          <div class="cta-bar">
            <div class="cta-main">Ship a 14-Day Live Fridge Test Kit -&gt;</div>
            <div class="cta-sub">$0 UPFRONT | PREPAID RETURN LABEL | 6-MIN SETUP</div>
          </div>
          <div style="font-size:10px; color:#78716C; margin-top:4px;">
            Banned weak CTAs: <span style="text-decoration:line-through; color:#9B1C1C;">Learn More</span>, <span style="text-decoration:line-through; color:#9B1C1C;">Get Started</span>, <span style="text-decoration:line-through; color:#9B1C1C;">Submit</span>, <span style="text-decoration:line-through; color:#9B1C1C;">Click Here</span>.
          </div>
        </div>
      </div>
    </div>

    <!-- RIGHT (45%): FUNNEL + RATIO GAUGE + ZERO-FABRICATION RULE -->
    <div class="right-col">
      <div class="mod-box" style="flex: 1.1; display:flex; flex-direction:column;">
        <div class="mod-head">
          <span class="mod-title">10-to-3 Headline Exploration Funnel</span>
          <span class="mod-kicker">NEVER SHIP A 1-SHOT HEADLINE</span>
        </div>
        <div style="flex:1; min-height:0;">{funnel_svg}</div>
      </div>

      <div class="mod-box">
        <div class="mod-head">
          <span class="mod-title">Fact-to-Adjective Ratio &amp; Slop Purge</span>
          <span class="mod-kicker">SELL WITH SPECIFICS, NOT ADJECTIVES</span>
        </div>
        <div>{gauge_svg}</div>
        <div class="verb-swap-bar">
          <strong>PLAIN VERB RULE:</strong>
          <span style="color:#9B1C1C; text-decoration:line-through;">"improves efficiency"</span> -&gt; <strong>"cuts monthly close from 9d to 2.5d"</strong><br/>
          <span style="margin-left:108px; color:#9B1C1C; text-decoration:line-through;">"world-class support"</span> -&gt; <strong>"4-minute median reply from a senior engineer"</strong>
        </div>
      </div>

      <div class="mod-box" style="flex: 0.9;">
        <div class="mod-head">
          <span class="mod-title">Zero-Fabrication Guardrail &amp; Audit Hygiene</span>
          <span class="mod-kicker">NO INVENTED METRICS</span>
        </div>
        <div style="font-size:11.5px; color:#44403C; line-height:1.45;">
          When the brief omits a verifiable proof point, never hallucinate a benchmark, customer count, or SLA. Mark every unverified slot verbatim so zero fake claims ship:
        </div>
        <div class="token-slot">[INSERT VERIFIED METRIC: e.g., median setup time in minutes]</div>
        <div class="rule-list">
          <div><strong>One Big Idea Discipline</strong>Every subhead, visual caption, and proof row reinforces one single selling proposition.</div>
          <div><strong>Keep Self-Scoring Internal</strong>Score &gt;= 85/100 privately and run check-ogilvy-copy.mjs. Never leak /100 rubrics into user copy.</div>
        </div>
      </div>
    </div>
  </div>
</body>
</html>
"""


# ---------------------------------------------------------------------------
# PLATE 4: APRIL DUNFORD POSITIONING
# ---------------------------------------------------------------------------
def build_dunford_html() -> str:
    beats = [
        ("BEAT 1", "Setup", "Undeniable market shift felt by best-fit buyer"),
        ("BEAT 2", "Insight", "Why old habits & tools break under new load"),
        ("BEAT 3", "Alternatives", "Fairly name gaps of Excel + rivals"),
        ("BEAT 4", "Perfect World", "Ideal buying criteria (zero logo pitch)"),
        ("BEAT 5", "Value Proof", "Introduce product in Category + demo proof"),
    ]
    arc_parts = []
    for i, (bnum, bname, bdesc) in enumerate(beats):
        y = 4 + i * 56
        x = 2 + i * 10
        w = 466 - i * 10
        is_last = i == 4
        bg = "#0F172A" if is_last else ("#EFF6FF" if i == 3 else "#FFFFFF")
        bd = "#0F172A" if is_last else ("#1D4ED8" if i == 3 else "#CBD5E1")
        tc = "#FFFFFF" if is_last else "#0F172A"
        sc = "#CBD5E1" if is_last else "#475569"
        kc = "#93C5FD" if is_last else "#1D4ED8"
        arc_parts.append(f"""
        <rect x="{x}" y="{y}" width="{w}" height="46" fill="{bg}" stroke="{bd}" stroke-width="1.2"/>
        <text x="{x + 12}" y="{y + 19}" font-size="9.5" font-weight="700" fill="{kc}" font-family="SF Mono, Menlo, monospace">{bnum}</text>
        <text x="{x + 68}" y="{y + 19}" font-size="12.5" font-weight="700" fill="{tc}" font-family="Helvetica Neue, sans-serif">{bname}</text>
        <text x="{x + 12}" y="{y + 36}" font-size="10.5" fill="{sc}" font-family="Helvetica Neue, sans-serif">{bdesc}</text>
        """)
        if i < 4:
            ax = x + 28
            arc_parts.append(
                f'<line x1="{ax}" y1="{y + 46}" x2="{ax}" y2="{y + 56}" stroke="#1D4ED8" stroke-width="1.3"/>'
                f'<polygon points="{ax},{y + 56} {ax - 3.5},{y + 50} {ax + 3.5},{y + 50}" fill="#1D4ED8"/>'
            )

    sales_arc_svg = f"""
    <svg viewBox="0 0 472 280" width="100%" height="100%" role="img" aria-label="5-Beat Sales Narrative Arc">
      <title>5-Beat Sales Narrative Arc</title>
      {''.join(arc_parts)}
    </svg>
    """

    dep_banner_svg = """
    <svg viewBox="0 0 1520 56" width="100%" height="56" role="img" aria-label="Strict 1 to 5 Dependency Chain">
      <title>Strict 1 to 5 Dependency Chain</title>
      <path d="M 140 44 C 360 -2, 1160 -2, 1380 44" fill="none" stroke="#B91C1C" stroke-width="1.3" stroke-dasharray="5 4"/>
      <rect x="488" y="4" width="544" height="22" fill="#FEF2F2" stroke="#B91C1C" stroke-width="1"/>
      <text x="760" y="19" text-anchor="middle" font-size="10.5" font-weight="700" fill="#B91C1C" font-family="SF Mono, Menlo, monospace">X  NEVER SKIP AHEAD TO SLOGANS OR CATEGORY BEFORE 1-&gt;4 LOCK</text>
      <line x1="140" y1="46" x2="1380" y2="46" stroke="#1D4ED8" stroke-width="1.8"/>
      <circle cx="140" cy="46" r="4" fill="#1D4ED8"/>
      <circle cx="450" cy="46" r="4" fill="#1D4ED8"/>
      <circle cx="760" cy="46" r="4" fill="#1D4ED8"/>
      <circle cx="1070" cy="46" r="4" fill="#1D4ED8"/>
      <circle cx="1380" cy="46" r="5" fill="#0F172A"/>
      <polygon points="300,46 291,41 291,51" fill="#1D4ED8"/>
      <polygon points="610,46 601,41 601,51" fill="#1D4ED8"/>
      <polygon points="920,46 911,41 911,51" fill="#1D4ED8"/>
      <polygon points="1230,46 1221,41 1221,51" fill="#1D4ED8"/>
    </svg>
    """

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<style>
{COMMON_RESET}
body {{
  background: #F7F8FA;
  color: #0F172A;
  font-family: "Helvetica Neue", "Avenir Next", -apple-system, sans-serif;
  padding: 20px 28px;
  display: flex;
  flex-direction: column;
  gap: 14px;
}}
.plate-bar {{
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  border-bottom: 1.5px solid #0F172A;
  padding-bottom: 8px;
}}
.plate-kicker {{
  font-size: 10.5px;
  letter-spacing: 0.12em;
  font-weight: 700;
  color: #475569;
}}
.plate-title {{
  font-size: 22px;
  font-weight: 700;
  letter-spacing: -0.02em;
  color: #0F172A;
}}
.plate-meta {{
  font-family: "SF Mono", Menlo, monospace;
  font-size: 10.5px;
  color: #1D4ED8;
  font-weight: 700;
}}
.top-band {{
  background: #FFFFFF;
  border: 1px solid #CBD5E1;
  padding: 14px 18px 16px;
  height: 500px;
  display: flex;
  flex-direction: column;
}}
.band-head {{
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  margin-bottom: 4px;
}}
.band-title {{
  font-size: 15px;
  font-weight: 700;
  color: #0F172A;
}}
.band-sub {{
  font-family: "SF Mono", Menlo, monospace;
  font-size: 10px;
  color: #475569;
}}
.chain-grid {{
  display: grid;
  grid-template-columns: repeat(5, 1fr);
  gap: 14px;
  flex: 1;
  margin-top: 6px;
}}
.node-card {{
  border: 1px solid #CBD5E1;
  background: #FFFFFF;
  padding: 13px 14px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  min-width: 0;
}}
.node-card.anchor {{
  border: 1.5px solid #1D4ED8;
  background: #F8FAFC;
}}
.node-num {{
  font-family: "SF Mono", Menlo, monospace;
  font-size: 10.5px;
  font-weight: 700;
  color: #1D4ED8;
  margin-bottom: 4px;
}}
.node-title {{
  font-size: 14.5px;
  font-weight: 700;
  color: #0F172A;
  line-height: 1.25;
  margin-bottom: 8px;
  border-bottom: 1px solid #E2E8F0;
  padding-bottom: 7px;
}}
.node-body {{
  font-size: 11.5px;
  line-height: 1.46;
  color: #334155;
}}
.node-body p {{ margin-bottom: 7px; }}
.node-ex {{
  font-size: 10.5px;
  line-height: 1.38;
  color: #475569;
  border-top: 1px dashed #CBD5E1;
  padding-top: 7px;
  margin-top: 4px;
}}
.node-ex strong {{
  font-family: "SF Mono", Menlo, monospace;
  font-size: 9px;
  color: #0F172A;
  display: block;
  margin-bottom: 2px;
}}
.node-rule {{
  background: #F1F5F9;
  border: 1px solid #E2E8F0;
  padding: 7px 9px;
  font-size: 10.5px;
  line-height: 1.38;
  color: #0F172A;
}}
.node-rule strong {{
  display: block;
  font-family: "SF Mono", Menlo, monospace;
  font-size: 9.5px;
  color: #1D4ED8;
  margin-bottom: 2px;
}}
.bottom-band {{
  display: grid;
  grid-template-columns: 44fr 34fr 22fr;
  gap: 16px;
  flex: 1;
  min-height: 0;
}}
.panel {{
  background: #FFFFFF;
  border: 1px solid #CBD5E1;
  padding: 14px 16px;
  display: flex;
  flex-direction: column;
  min-width: 0;
}}
.panel-head {{
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  border-bottom: 1px solid #0F172A;
  padding-bottom: 6px;
  margin-bottom: 10px;
  gap: 8px;
}}
.panel-title {{
  font-size: 14px;
  font-weight: 700;
  color: #0F172A;
}}
table.matrix {{
  width: 100%;
  border-collapse: collapse;
  font-size: 11px;
  flex: 1;
}}
table.matrix th {{
  text-align: left;
  font-size: 9.5px;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: #475569;
  border-bottom: 1px solid #CBD5E1;
  padding: 4px 6px 6px 0;
}}
table.matrix td {{
  padding: 9px 6px 9px 0;
  border-bottom: 1px solid #E2E8F0;
  vertical-align: top;
  line-height: 1.4;
}}
table.matrix tr:last-child td {{ border-bottom: none; }}
.row-rec {{
  background: #EFF6FF;
}}
.badge-rec {{
  display: inline-block;
  font-family: "SF Mono", Menlo, monospace;
  font-size: 9px;
  font-weight: 700;
  background: #1D4ED8;
  color: #FFFFFF;
  padding: 2px 5px;
  margin-top: 4px;
}}
.badge-warn {{
  display: inline-block;
  font-family: "SF Mono", Menlo, monospace;
  font-size: 9px;
  font-weight: 700;
  color: #475569;
  border: 1px solid #CBD5E1;
  padding: 1px 5px;
  margin-top: 4px;
}}
.badge-no {{
  display: inline-block;
  font-family: "SF Mono", Menlo, monospace;
  font-size: 9px;
  font-weight: 700;
  color: #B91C1C;
  border: 1px solid #FECACA;
  background: #FEF2F2;
  padding: 1px 5px;
  margin-top: 4px;
}}
.madlibs-box {{
  background: #FEF2F2;
  border: 1.5px solid #B91C1C;
  padding: 14px 15px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  min-width: 0;
}}
.madlibs-quote {{
  position: relative;
  background: #FFFFFF;
  border: 1px dashed #B91C1C;
  padding: 14px 12px;
  font-family: "Charter", Georgia, serif;
  font-size: 12px;
  line-height: 1.5;
  color: #7F1D1D;
  overflow: hidden;
}}
</style>
</head>
<body>
  <div class="plate-bar">
    <div>
      <span class="plate-kicker">PLATE 04 / APRIL-DUNFORD-POSITIONING</span>
      <span style="margin:0 10px; color:#CBD5E1;">|</span>
      <span class="plate-title">B2B Product Positioning Architecture &amp; Sales Narrative Board</span>
    </div>
    <div class="plate-meta">POSITIONING = CONTEXT SETTING UPSTREAM OF COPY | STRICT 1 -&gt; 2 -&gt; 3 -&gt; 4 -&gt; 5</div>
  </div>

  <!-- TOP (54%): STRICT 5-COMPONENT DEPENDENCY CHAIN -->
  <div class="top-band">
    <div class="band-head">
      <span class="band-title">Strict 5-Component Dependency Chain (Each Step Constrains the Next)</span>
      <span class="band-sub">FIXING AN EARLY COMPONENT REQUIRES RE-VERIFYING EVERY DOWNSTREAM COMPONENT</span>
    </div>
    {dep_banner_svg}
    <div class="chain-grid">
      <div class="node-card">
        <div>
          <div class="node-num">COMPONENT 01</div>
          <div class="node-title">Competitive Alternatives</div>
          <div class="node-body">
            <p>What best-fit buyers would actually do if your product vanished tomorrow.</p>
            <p><strong>Always list status quo first:</strong> Excel spreadsheets, manual ops, interns, scripts, or "do nothing" + 1-3 real shortlisted vendors.</p>
          </div>
          <div class="node-ex">
            <strong>LIVE CHAIN EXAMPLE</strong>
            Shared Google Sheets + 2 ops analysts + legacy ERP export.
          </div>
        </div>
        <div class="node-rule">
          <strong>DEAL-REALITY FILTER</strong>
          Drop phantom marquee rivals that buyers never shortlist.
        </div>
      </div>

      <div class="node-card">
        <div>
          <div class="node-num">COMPONENT 02</div>
          <div class="node-title">Differentiated Capabilities</div>
          <div class="node-body">
            <p>Only capabilities you deliver that the exact Component 1 alternatives cannot match.</p>
            <p><strong>Ruthlessly strip table stakes:</strong> SOC 2, cloud-based, SSO, or "clean UI" do not differentiate.</p>
          </div>
          <div class="node-ex">
            <strong>LIVE CHAIN EXAMPLE</strong>
            Sub-minute ERP variance check + cryptographic audit trail.
          </div>
        </div>
        <div class="node-rule">
          <strong>CAPABILITY FILTER</strong>
          If Alternative A also has it, cut it from Component 2.
        </div>
      </div>

      <div class="node-card">
        <div>
          <div class="node-num">COMPONENT 03</div>
          <div class="node-title">Provable Customer Value</div>
          <div class="node-body">
            <p>Cluster unique capabilities into <strong>2 to 4 crisp Value Themes</strong>.</p>
            <p>Map strictly: <em>[Capability] -&gt; [Buyer Outcome] -&gt; [Verifiable Proof]</em>.</p>
          </div>
          <div class="node-ex">
            <strong>LIVE CHAIN EXAMPLE</strong>
            Cut month-end close from 9 days to 2.5 days across 14 entities.
          </div>
        </div>
        <div class="node-rule">
          <strong>CFO-DEFENSIBLE PROOF</strong>
          Zero fluff ("seamless", "all-in-one", "next-gen").
        </div>
      </div>

      <div class="node-card">
        <div>
          <div class="node-num">COMPONENT 04</div>
          <div class="node-title">Best-Fit Buyer Traits &amp; Trigger</div>
          <div class="node-body">
            <p>Observable structural traits, scale thresholds, and urgent triggers making buyers care deeply about Component 3.</p>
            <p>Target accounts that close fastest and churn least.</p>
          </div>
          <div class="node-ex">
            <strong>LIVE CHAIN EXAMPLE</strong>
            Multi-entity controllers (&gt;= 5 subsidiaries) prepping first audit.
          </div>
        </div>
        <div class="node-rule">
          <strong>BAN FIRMOGRAPHIC FOG</strong>
          Never write "SMBs and enterprises" or "modern teams".
        </div>
      </div>

      <div class="node-card anchor">
        <div>
          <div class="node-num">COMPONENT 05</div>
          <div class="node-title">Market Category &amp; Trend</div>
          <div class="node-body">
            <p>Frame of reference triggering automatic buyer assumptions about who you replace and which budget pays for you.</p>
            <p>Layer a <strong>Trend</strong> only if buyers already feel its urgency.</p>
          </div>
          <div class="node-ex">
            <strong>LIVE CHAIN EXAMPLE</strong>
            Automated Close Software for Multi-Entity Mid-Market Finance.
          </div>
        </div>
        <div class="node-rule">
          <strong>VALUE OBVIOUSNESS TEST</strong>
          Category serves Value Themes, never vanity buzzwords.
        </div>
      </div>
    </div>
  </div>

  <!-- BOTTOM (46%): 3-STYLE MATRIX + 5-BEAT SALES NARRATIVE + MAD-LIBS WARNING -->
  <div class="bottom-band">
    <div class="panel">
      <div class="panel-head">
        <span class="panel-title">3-Style Market Category Decision Matrix</span>
        <span class="band-sub">PRESSURE-TEST COMPONENT 05</span>
      </div>
      <table class="matrix">
        <thead>
          <tr>
            <th style="width:28%;">Category Style</th>
            <th style="width:38%;">Strategic Mechanism</th>
            <th style="width:34%;">When Valid / Budget Line</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>Head-to-Head</strong><br/><span class="badge-warn">HIGH BAR</span></td>
            <td>Compete directly to win an existing broad category leader's turf.</td>
            <td>Only when you beat incumbent on buyers' existing purchase criteria.</td>
          </tr>
          <tr class="row-rec">
            <td style="padding-left:6px;"><strong style="color:#1D4ED8;">Big Fish in a Small Pond</strong><br/><span class="badge-rec">RECOMMENDED DEFAULT</span></td>
            <td>Sub-segment an existing category around one urgent best-fit niche first, then expand.</td>
            <td>Highest-leverage B2B play; unlocks existing search intent &amp; budget immediately.</td>
          </tr>
          <tr>
            <td><strong>Category Creation</strong><br/><span class="badge-no">REJECT BY DEFAULT</span></td>
            <td>Invent a brand-new market label buyers have never searched or budgeted for.</td>
            <td>Reject unless multi-year runway + massive evangelism budget exist.</td>
          </tr>
        </tbody>
      </table>
    </div>

    <div class="panel">
      <div class="panel-head">
        <span class="panel-title">5-Beat Sales Narrative Arc</span>
        <span class="band-sub">CANVAS -&gt; LIVE PITCH</span>
      </div>
      <div style="flex:1; min-height:0; display:flex; align-items:center;">{sales_arc_svg}</div>
    </div>

    <div class="madlibs-box">
      <div>
        <div style="font-family:'SF Mono',Menlo,monospace; font-size:10px; font-weight:700; color:#B91C1C; letter-spacing:0.06em; margin-bottom:4px;">BANNED ANTI-PATTERN</div>
        <div style="font-size:15px; font-weight:700; color:#7F1D1D; margin-bottom:10px;">1990s Mad-Libs Statement</div>
        <div class="madlibs-quote">
          <svg viewBox="0 0 280 120" preserveAspectRatio="none" style="position:absolute; inset:0; width:100%; height:100%; pointer-events:none;">
            <line x1="2" y1="2" x2="278" y2="118" stroke="#B91C1C" stroke-width="2.4" opacity="0.82"/>
            <line x1="278" y1="2" x2="2" y2="118" stroke="#B91C1C" stroke-width="2.4" opacity="0.82"/>
          </svg>
          "For [target customer] who [need], [Product] is a [market category] that [key benefit]. Unlike [competitor], our product [differentiator]."
        </div>
      </div>
      <div style="font-size:11px; line-height:1.45; color:#7F1D1D; margin-top:10px;">
        <strong>Why it fails:</strong> Locks a guessed category before testing real alternatives, hides spreadsheet status quo, and gives sales zero discovery narrative. Always ship the <strong>5-Component Canvas + 5-Beat Pitch</strong> instead.
      </div>
    </div>
  </div>
</body>
</html>
"""


# ---------------------------------------------------------------------------
# PLATE 5: PAUL GRAHAM ESSAY
# ---------------------------------------------------------------------------
def build_pg_html() -> str:
    arc_svg = """
    <svg viewBox="0 0 1516 146" width="100%" height="146" role="img" aria-label="5-Beat Discovery Arc Curve">
      <title>5-Beat Discovery Arc Curve</title>
      <line x1="40" y1="120" x2="1476" y2="120" stroke="#E5E5E0" stroke-width="1"/>
      <text x="40" y="136" font-size="9.5" fill="#78716C" font-family="SF Mono, Menlo, monospace">SURFACE OBSERVATION</text>
      <text x="758" y="136" text-anchor="middle" font-size="9.5" fill="#9A3412" font-weight="700" font-family="SF Mono, Menlo, monospace">INFLECTION: HONEST SELF-INTERROGATION ("WAIT - ... NOT QUITE.")</text>
      <text x="1476" y="136" text-anchor="end" font-size="9.5" fill="#111111" font-weight="700" font-family="SF Mono, Menlo, monospace">DURABLE MENTAL MODEL</text>

      <path d="M 152,98 C 280,98 340,114 455,108 C 570,102 640,42 758,42 C 876,42 948,82 1062,64 C 1180,46 1260,26 1364,26"
            fill="none" stroke="#111111" stroke-width="2.2"/>
      <path d="M 948,68 C 990,78 1024,72 1062,64" fill="none" stroke="#9A3412" stroke-width="3"/>

      <circle cx="152" cy="98" r="6" fill="#FFFFFF" stroke="#111111" stroke-width="2"/>
      <text x="152" y="80" text-anchor="middle" font-size="10.5" font-weight="700" fill="#111111" font-family="SF Mono, Menlo, monospace">BEAT 1</text>

      <circle cx="455" cy="108" r="6" fill="#FFFFFF" stroke="#111111" stroke-width="2"/>
      <text x="455" y="90" text-anchor="middle" font-size="10.5" font-weight="700" fill="#111111" font-family="SF Mono, Menlo, monospace">BEAT 2</text>

      <circle cx="758" cy="42" r="6" fill="#FFFFFF" stroke="#111111" stroke-width="2"/>
      <text x="758" y="24" text-anchor="middle" font-size="10.5" font-weight="700" fill="#111111" font-family="SF Mono, Menlo, monospace">BEAT 3</text>

      <circle cx="1062" cy="64" r="8" fill="#9A3412"/>
      <text x="1062" y="45" text-anchor="middle" font-size="10.5" font-weight="700" fill="#9A3412" font-family="SF Mono, Menlo, monospace">BEAT 4 (PIVOT)</text>

      <circle cx="1364" cy="26" r="6.5" fill="#111111"/>
      <text x="1364" y="13" text-anchor="middle" font-size="10.5" font-weight="700" fill="#111111" font-family="SF Mono, Menlo, monospace">BEAT 5</text>

      <text x="268" y="34" font-size="10" fill="#9A3412" font-family="Georgia, serif" font-style="italic">Never announce a 3-point thesis in paragraph one.</text>
      <text x="268" y="48" font-size="10" fill="#57534E" font-family="Georgia, serif" font-style="italic">Let each paragraph's answer provoke the next question.</text>
    </svg>
    """

    # Spoken Sentence Rhythm Waveform SVG:
    # Put count labels INSIDE the bars (clean white text) so ZERO digits ever collide with dashed thresholds!
    lengths = [6, 17, 15, 5, 18, 16, 7, 19, 14, 16, 4, 18, 15, 7, 16, 6]
    bar_parts = []
    bw = 26
    gap = 10
    x_start = 42
    base_y = 148
    max_w = 22.0
    chart_h = 128.0

    def wy(val):
        return base_y - (val / max_w) * chart_h

    punch_y = wy(8)
    ceil_y = wy(20)
    right_edge = x_start + len(lengths) * (bw + gap)

    # Shaded punch zone <= 8 words
    bar_parts.append(f'<rect x="{x_start - 4}" y="{punch_y:.1f}" width="{right_edge - x_start + 2}" height="{base_y - punch_y:.1f}" fill="#FFF7ED"/>')

    # Threshold hairlines
    bar_parts.append(
        f'<line x1="{x_start - 4}" y1="{ceil_y:.1f}" x2="{right_edge}" y2="{ceil_y:.1f}" stroke="#111111" stroke-width="1" stroke-dasharray="4 3"/>'
        f'<text x="{right_edge + 6}" y="{ceil_y + 3:.1f}" font-size="9.5" font-weight="700" fill="#111111" font-family="SF Mono, Menlo, monospace">20w MAX AVG</text>'
    )
    bar_parts.append(
        f'<line x1="{x_start - 4}" y1="{punch_y:.1f}" x2="{right_edge}" y2="{punch_y:.1f}" stroke="#9A3412" stroke-width="1" stroke-dasharray="3 2"/>'
        f'<text x="{right_edge + 6}" y="{punch_y + 3:.1f}" font-size="9.5" font-weight="700" fill="#9A3412" font-family="SF Mono, Menlo, monospace">&lt;=8w PUNCH</text>'
    )

    for i, ln in enumerate(lengths):
        x = x_start + i * (bw + gap)
        y = wy(ln)
        h = base_y - y
        is_punch = ln <= 8
        col = "#9A3412" if is_punch else "#292524"
        label_y = y + 14 if h >= 22 else y + h / 2 + 3.5
        bar_parts.append(
            f'<rect x="{x}" y="{y:.1f}" width="{bw}" height="{h:.1f}" fill="{col}"/>'
            f'<text x="{x + bw/2:.1f}" y="{label_y:.1f}" text-anchor="middle" font-size="9" font-weight="700" fill="#FFFFFF" font-family="SF Mono, Menlo, monospace">{ln}</text>'
            f'<text x="{x + bw/2:.1f}" y="{base_y + 14}" text-anchor="middle" font-size="8.5" fill="#78716C" font-family="SF Mono, Menlo, monospace">S{i+1}</text>'
        )

    rhythm_svg = f"""
    <svg viewBox="0 0 704 170" width="100%" height="100%" role="img" aria-label="Spoken Sentence Rhythm Waveform">
      <title>Spoken Sentence Rhythm Waveform</title>
      <line x1="{x_start - 4}" y1="{base_y}" x2="{right_edge}" y2="{base_y}" stroke="#111111" stroke-width="1.2"/>
      <text x="{x_start - 10}" y="{ceil_y + 3:.1f}" text-anchor="end" font-size="9" fill="#57534E" font-family="SF Mono, Menlo, monospace">20w</text>
      <text x="{x_start - 10}" y="{punch_y + 3:.1f}" text-anchor="end" font-size="9" fill="#9A3412" font-family="SF Mono, Menlo, monospace">8w</text>
      <text x="{x_start - 10}" y="{base_y + 3}" text-anchor="end" font-size="9" fill="#57534E" font-family="SF Mono, Menlo, monospace">0</text>
      {''.join(bar_parts)}
    </svg>
    """

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<style>
{COMMON_RESET}
body {{
  background: #FFFEFB;
  color: #111111;
  font-family: "Helvetica Neue", -apple-system, BlinkMacSystemFont, sans-serif;
  padding: 20px 28px;
  display: flex;
  flex-direction: column;
  gap: 14px;
}}
.plate-bar {{
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  border-bottom: 1.5px solid #111111;
  padding-bottom: 8px;
}}
.plate-kicker {{
  font-size: 10.5px;
  letter-spacing: 0.12em;
  font-weight: 700;
  color: #57534E;
}}
.plate-title {{
  font-family: Georgia, "Charter", serif;
  font-size: 23px;
  font-weight: 700;
  color: #111111;
}}
.plate-meta {{
  font-family: "SF Mono", Menlo, monospace;
  font-size: 10.5px;
  color: #57534E;
}}
.top-band {{
  background: #FFFFFF;
  border: 1px solid #E5E5E0;
  padding: 14px 18px 16px;
  height: 492px;
  display: flex;
  flex-direction: column;
}}
.band-head {{
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  border-bottom: 1px solid #E5E5E0;
  padding-bottom: 6px;
  margin-bottom: 6px;
}}
.band-title {{
  font-family: Georgia, "Charter", serif;
  font-size: 16px;
  font-weight: 700;
  color: #111111;
}}
.band-sub {{
  font-family: "SF Mono", Menlo, monospace;
  font-size: 10px;
  color: #78716C;
}}
.beats-grid {{
  display: grid;
  grid-template-columns: repeat(5, 1fr);
  gap: 14px;
  flex: 1;
  margin-top: 8px;
}}
.beat-card {{
  border: 1px solid #E5E5E0;
  background: #FFFEFB;
  padding: 12px 13px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  min-width: 0;
}}
.beat-card.pivot {{
  border: 1.5px solid #9A3412;
  background: #FFF7ED;
}}
.beat-kicker {{
  font-family: "SF Mono", Menlo, monospace;
  font-size: 10px;
  font-weight: 700;
  color: #78716C;
  margin-bottom: 4px;
}}
.beat-card.pivot .beat-kicker {{ color: #9A3412; }}
.beat-title {{
  font-family: Georgia, "Charter", serif;
  font-size: 14px;
  font-weight: 700;
  color: #111111;
  line-height: 1.25;
  margin-bottom: 8px;
  border-bottom: 1px solid #E5E5E0;
  padding-bottom: 6px;
}}
.beat-desc {{
  font-size: 11.5px;
  line-height: 1.48;
  color: #44403C;
}}
.beat-quote {{
  font-family: Georgia, "Charter", serif;
  font-style: italic;
  font-size: 11.2px;
  line-height: 1.42;
  color: #111111;
  background: #FFFFFF;
  border: 1px solid #E5E5E0;
  padding: 8px 9px;
  margin-top: 8px;
}}
.beat-card.pivot .beat-quote {{
  border-color: #FDBA74;
  color: #7C2D12;
}}
.bottom-band {{
  display: grid;
  grid-template-columns: 45fr 35fr 20fr;
  gap: 16px;
  flex: 1;
  min-height: 0;
}}
.panel {{
  background: #FFFFFF;
  border: 1px solid #E5E5E0;
  padding: 14px 16px;
  display: flex;
  flex-direction: column;
  min-width: 0;
}}
.panel-head {{
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  border-bottom: 1px solid #111111;
  padding-bottom: 6px;
  margin-bottom: 8px;
  gap: 8px;
}}
.panel-title {{
  font-family: Georgia, "Charter", serif;
  font-size: 14.5px;
  font-weight: 700;
  color: #111111;
}}
.rhythm-sample {{
  background: #FFFEFB;
  border: 1px solid #E5E5E0;
  padding: 10px 12px;
  font-family: Georgia, "Charter", serif;
  font-size: 12px;
  line-height: 1.5;
  color: #111111;
  margin-top: 8px;
}}
.punch-span {{
  color: #9A3412;
  font-weight: 700;
}}
table.swap-tbl {{
  width: 100%;
  border-collapse: collapse;
  font-size: 11px;
}}
table.swap-tbl th {{
  text-align: left;
  font-size: 9.5px;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: #78716C;
  border-bottom: 1px solid #E5E5E0;
  padding: 3px 6px 6px 0;
}}
table.swap-tbl td {{
  padding: 8px 6px 8px 0;
  border-bottom: 1px solid #F2F2ED;
  vertical-align: top;
  line-height: 1.38;
}}
table.swap-tbl tr:last-child td {{ border-bottom: none; }}
.bad-word {{
  color: #9A3412;
  text-decoration: line-through;
  font-family: "SF Mono", Menlo, monospace;
  font-size: 10.5px;
  font-weight: 700;
}}
.fn-box {{
  background: #FFFEFB;
  border: 1px solid #E5E5E0;
  padding: 10px 11px;
  font-family: Georgia, "Charter", serif;
  font-size: 11px;
  line-height: 1.48;
  color: #44403C;
}}
.fn-num {{
  font-family: "SF Mono", Menlo, monospace;
  font-weight: 700;
  color: #9A3412;
}}
.check-mini {{
  margin-top: auto;
  padding-top: 10px;
  font-size: 10.5px;
  line-height: 1.58;
  color: #44403C;
}}
.check-mini strong {{ color: #111111; }}
</style>
</head>
<body>
  <div class="plate-bar">
    <div>
      <span class="plate-kicker">PLATE 05 / PAUL-GRAHAM-ESSAY</span>
      <span style="margin:0 10px; color:#E5E5E0;">|</span>
      <span class="plate-title">paulgraham.com Editorial Discovery Essay Architecture</span>
    </div>
    <div class="plate-meta">PLAIN SPOKEN PROSE | &gt;=15% &lt;=8W PUNCHES | AVG &lt;=20W | ~20% COMPRESSION</div>
  </div>

  <!-- TOP (54%): 5-BEAT DISCOVERY ARC -->
  <div class="top-band">
    <div class="band-head">
      <span class="band-title">5-Beat Discovery Arc (Write to Find Out What Is True, Not to Defend a Podium)</span>
      <span class="band-sub">NO 5-PARAGRAPH SCAFFOLDING | NO MECHANICAL TEXTBOOK HEADERS</span>
    </div>
    {arc_svg}
    <div class="beats-grid">
      <div class="beat-card">
        <div>
          <div class="beat-kicker">01 / OPENING</div>
          <div class="beat-title">Concrete Surprising Reflex or Observation</div>
          <div class="beat-desc">Open straight on an overlooked habit, small anomaly, or concrete puzzle that genuinely surprises you. Zero throat-clearing.</div>
        </div>
        <div class="beat-quote">"Why do the most dangerous competitors almost always look like toys at first?"</div>
      </div>

      <div class="beat-card">
        <div>
          <div class="beat-kicker">02 / TENSION</div>
          <div class="beat-title">Apparent Contradiction</div>
          <div class="beat-desc">Show exactly where the standard explanation breaks down when you inspect how smart people actually behave in practice.</div>
        </div>
        <div class="beat-quote">"If incumbents have ten times the engineers, why do they keep getting blindsided by two people in an apartment?"</div>
      </div>

      <div class="beat-card">
        <div>
          <div class="beat-kicker">03 / CORE</div>
          <div class="beat-title">Deeper Mechanism + Historical Analogy</div>
          <div class="beat-desc">Uncover the hidden incentive or constraint driving the behavior. Never stack two abstract paragraphs; anchor in history, painting, or code.</div>
        </div>
        <div class="beat-quote">"Oil painters in Florence ran into the same trap: committees commission safe copies, never new pigments."</div>
      </div>

      <div class="beat-card pivot">
        <div>
          <div class="beat-kicker">04 / SELF-INTERROGATION</div>
          <div class="beat-title">Honest Mid-Essay Concession</div>
          <div class="beat-desc">Pause mid-thought to test the strongest objection against your own thesis. Admit where the rule breaks so the boundary gets sharper.</div>
        </div>
        <div class="beat-quote">"Wait - does looking like a toy mean an idea is good? Not quite. Most toys really are just toys."</div>
      </div>

      <div class="beat-card">
        <div>
          <div class="beat-kicker">05 / CLOSING</div>
          <div class="beat-title">Quiet Resonant Closing Line</div>
          <div class="beat-desc">Zoom out one level to a durable mental model that sticks after closing the tab. Never summarize the essay in a stiff recap.</div>
        </div>
        <div class="beat-quote">"The trick is not to chase what looks impressive today, but to notice what smart people quietly refuse to stop using."</div>
      </div>
    </div>
  </div>

  <!-- BOTTOM (46%): RHYTHM WAVEFORM + PLAIN-ENGLISH SWAP + FOOTNOTE DISCIPLINE -->
  <div class="bottom-band">
    <div class="panel">
      <div class="panel-head">
        <span class="panel-title">Spoken Sentence Rhythm Waveform</span>
        <span class="band-sub">SAMPLE: AVG 13.1W (&lt;=20W) | 37.5% &lt;=8W</span>
      </div>
      <div style="flex:1; min-height:0; display:flex; align-items:center;">{rhythm_svg}</div>
      <div class="rhythm-sample">
        <span class="punch-span">Most smart people miss this. [5w]</span>
        They stare at the polished features of a new tool instead of watching what its earliest users actually build with it. [21w]
        <span class="punch-span">That is the trap. [4w]</span>
      </div>
    </div>

    <div class="panel">
      <div class="panel-head">
        <span class="panel-title">Plain-English Swap &amp; Anti-Slop Box</span>
        <span class="band-sub">ANGLO-SAXON OVER LATINATE</span>
      </div>
      <table class="swap-tbl">
        <thead>
          <tr>
            <th style="width:43%;">Cross Out (Banned)</th>
            <th style="width:57%;">Plain Spoken Replacement</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><span class="bad-word">First / Second / Third</span></td>
            <td>Delete scaffolding; pull each paragraph from the last question.</td>
          </tr>
          <tr>
            <td><span class="bad-word">paradigm / ecosystem</span></td>
            <td><strong>way of working / group of builders</strong></td>
          </tr>
          <tr>
            <td><span class="bad-word">In conclusion / Furthermore</span></td>
            <td>Cut completely; close on a quiet implication.</td>
          </tr>
          <tr>
            <td><span class="bad-word">it is important to note</span></td>
            <td>Delete throat-clearing; state the claim directly.</td>
          </tr>
          <tr>
            <td><span class="bad-word">1-line LinkedIn bro-etry</span></td>
            <td>Natural <strong>3-to-6 sentence</strong> paragraphs with real depth.</td>
          </tr>
        </tbody>
      </table>
    </div>

    <div class="panel">
      <div class="panel-head">
        <span class="panel-title">Footnote Discipline</span>
        <span class="band-sub">[1] [2] ASIDES</span>
      </div>
      <div class="fn-box">
        <div><span class="fn-num">[1]</span> Park useful edge cases, qualifications, or historical asides in numbered footnotes <em>only</em> when keeping them inline would slow the main thread.</div>
        <div style="margin-top:7px;"><span class="fn-num">[2]</span> Never hide core evidence in a footnote; if the argument needs it, put it in plain prose.</div>
      </div>
      <div class="check-mini">
        <div><strong>~20% Cut Pass:</strong> Trim every sentence that does not advance discovery.</div>
        <div><strong>Coffee Test:</strong> Read aloud; rewrite anything pompous.</div>
        <div><strong>Internal Rubric:</strong> Never leak /100 scores into the essay.</div>
      </div>
    </div>
  </div>
</body>
</html>
"""


PLATES = [
    ("edward-tufte-charts", build_tufte_html),
    ("amazon-6pager", build_amazon_html),
    ("david-ogilvy-copy", build_ogilvy_html),
    ("april-dunford-positioning", build_dunford_html),
    ("paul-graham-essay", build_pg_html),
]


def main() -> None:
    with sync_playwright() as p:
        browser = p.chromium.launch(
            executable_path=CHROME_PATH,
            headless=True,
            args=["--no-sandbox", "--disable-gpu"],
        )
        context = browser.new_context(viewport=VIEWPORT, device_scale_factor=1)
        page = context.new_page()

        for skill_name, builder in PLATES:
            html_str = builder()
            assert "\u2014" not in html_str, f"Em dash found in {skill_name}"
            assert "http://" not in html_str and "https://" not in html_str, (
                f"External URL found in {skill_name}"
            )

            out_dir = ROOT / "skills" / skill_name / "assets"
            out_dir.mkdir(parents=True, exist_ok=True)
            out_path = out_dir / "reference-sheet.png"

            page.set_content(html_str, wait_until="load")
            metrics = page.evaluate(
                """() => ({
                    scrollW: document.documentElement.scrollWidth,
                    scrollH: document.documentElement.scrollHeight,
                    bodyW: document.body.scrollWidth,
                    bodyH: document.body.scrollHeight,
                })"""
            )
            assert metrics["scrollW"] == 1600 and metrics["scrollH"] == 1000, (
                f"Document overflow in {skill_name}: {metrics}"
            )
            assert metrics["bodyW"] == 1600 and metrics["bodyH"] == 1000, (
                f"Body overflow in {skill_name}: {metrics}"
            )

            page.screenshot(path=str(out_path), full_page=False)
            print(
                f"[OK] {out_path.relative_to(ROOT)} "
                f"(scroll={metrics['scrollW']}x{metrics['scrollH']}, "
                f"body={metrics['bodyW']}x{metrics['bodyH']})"
            )

        browser.close()


if __name__ == "__main__":
    main()
