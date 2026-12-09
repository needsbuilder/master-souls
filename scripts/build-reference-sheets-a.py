#!/usr/bin/env python3
"""
Build 5 bespoke, museum-grade 1600x1000 Visual & Structural Reference Sheet PNGs
for master-souls skills (Part A):
  1. skills/pixar-story-spine/assets/reference-sheet.png
  2. skills/mrbeast-retention-script/assets/reference-sheet.png
  3. skills/steve-jobs-keynote/assets/reference-sheet.png
  4. skills/mckinsey-deck/assets/reference-sheet.png
  5. skills/dieter-rams-ui/assets/reference-sheet.png

Zero external CDNs, zero em dashes (U+2014), instant Playwright rendering via wait_until="load".
"""

from __future__ import annotations

import os
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
CHROME_PATH = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

FONT_SANS = '-apple-system, BlinkMacSystemFont, "SF Pro Display", "SF Pro Text", "Helvetica Neue", Arial, sans-serif'
FONT_MONO = '"SF Mono", ui-monospace, Menlo, Monaco, Consolas, monospace'

BASE_RESET = f"""
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{
  width: 1600px;
  height: 1000px;
  overflow: hidden;
  font-family: {FONT_SANS};
  -webkit-font-smoothing: antialiased;
  text-rendering: geometricPrecision;
}}
.mono {{ font-family: {FONT_MONO}; font-variant-numeric: tabular-nums; }}
.tnum {{ font-variant-numeric: tabular-nums; }}
"""


# ---------------------------------------------------------------------------
# 1. PIXAR STORY SPINE REFERENCE SHEET (THE STAR PLATE)
# ---------------------------------------------------------------------------
def build_pixar_html() -> str:
    # Reusable city skyline helper for the 4 color-script panels
    def skyline_windows(windows: list[tuple[int, int, int, int, str, float]]) -> str:
        return "".join(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="1" fill="{c}" opacity="{op}"/>'
            for x, y, w, h, c, op in windows
        )

    p1_wins = skyline_windows([
        (26, 138, 6, 8, "#FFB84D", 0.72), (38, 152, 6, 8, "#FFD685", 0.55),
        (78, 118, 7, 9, "#FFB84D", 0.85), (92, 134, 6, 8, "#FFB84D", 0.45),
        (148, 108, 7, 9, "#FFD98E", 0.78), (164, 126, 6, 8, "#FFB84D", 0.62),
        (220, 122, 7, 8, "#FFB84D", 0.70), (235, 144, 6, 8, "#FFE2A8", 0.52),
        (292, 114, 7, 9, "#FFB84D", 0.82), (312, 132, 6, 8, "#FFB84D", 0.58),
    ])

    p2_wins = skyline_windows([
        (26, 142, 6, 7, "#8FB8E8", 0.35), (82, 120, 6, 8, "#FFB84D", 0.42),
        (152, 114, 6, 8, "#9AC2EC", 0.30), (226, 128, 6, 8, "#FFB84D", 0.36),
        (296, 118, 6, 8, "#8FB8E8", 0.32),
    ])

    p3_wins = skyline_windows([
        (80, 124, 5, 7, "#475B7A", 0.22), (228, 134, 5, 7, "#475B7A", 0.18),
    ])

    p4_wins = skyline_windows([
        (26, 140, 6, 8, "#FFB84D", 0.48), (82, 120, 6, 8, "#FFD670", 0.58),
        (150, 112, 6, 8, "#FFB84D", 0.44), (224, 126, 6, 8, "#FFD670", 0.62),
        (298, 116, 6, 8, "#FFB84D", 0.50),
    ])

    # Diagonal rain streaks for Panel 2
    p2_rain = "".join(
        f'<line x1="{x}" y1="{y}" x2="{x - 24}" y2="{y + 68}" stroke="#B8DAFF" '
        f'stroke-width="{sw}" stroke-linecap="round" opacity="{op}"/>'
        for x, y, sw, op in [
            (46, 18, 1.4, 0.55), (88, 42, 1.8, 0.72), (126, 12, 1.2, 0.45),
            (164, 54, 1.7, 0.68), (204, 24, 1.5, 0.60), (242, 62, 2.0, 0.78),
            (282, 16, 1.4, 0.54), (324, 48, 1.8, 0.72), (350, 88, 1.3, 0.50),
            (72, 118, 1.5, 0.55), (144, 138, 1.7, 0.65), (218, 124, 1.5, 0.58),
            (296, 146, 1.8, 0.68), (112, 178, 1.3, 0.48), (258, 184, 1.6, 0.62),
            (186, 162, 1.4, 0.52), (336, 172, 1.5, 0.56),
        ]
    )

    # Light rain streaks for Panel 1
    p1_rain = "".join(
        f'<line x1="{x}" y1="{y}" x2="{x - 5}" y2="{y + 42}" stroke="#8EB3DC" '
        f'stroke-width="1" stroke-linecap="round" opacity="{op}"/>'
        for x, y, op in [
            (62, 24, 0.25), (128, 52, 0.22), (196, 30, 0.28),
            (268, 66, 0.22), (318, 22, 0.24), (154, 122, 0.20), (284, 134, 0.22),
        ]
    )

    # Fireflies for Panel 4
    p4_fireflies = "".join(
        f'<circle cx="{cx}" cy="{cy}" r="{r*2.8}" fill="#FFE58F" opacity="0.24"/>'
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#FFFBE6" opacity="{op}"/>'
        for cx, cy, r, op in [
            (136, 172, 2.2, 0.95), (158, 146, 1.8, 0.88), (192, 134, 2.4, 0.98),
            (230, 152, 2.0, 0.92), (254, 180, 1.7, 0.85), (174, 188, 1.5, 0.80),
            (214, 118, 1.6, 0.78), (124, 198, 1.4, 0.72), (242, 128, 1.9, 0.88),
            (272, 158, 1.5, 0.76), (168, 114, 1.4, 0.70), (206, 168, 2.1, 0.95),
        ]
    )

    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<style>
{BASE_RESET}
body {{
  background: #080B12;
  color: #EDF2FA;
  padding: 20px 24px 18px 24px;
  display: flex;
  flex-direction: column;
  gap: 14px;
}}
.topbar {{
  height: 46px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  border-bottom: 1px solid rgba(255,255,255,0.12);
  padding-bottom: 10px;
}}
.topbar-title {{
  font-size: 18px;
  font-weight: 800;
  letter-spacing: 0.04em;
  color: #F8FAFC;
}}
.topbar-title span {{
  color: #FFB84D;
}}
.topbar-meta {{
  display: flex;
  gap: 12px;
  align-items: center;
  font-size: 11.5px;
  color: #94A3B8;
}}
.pill-tag {{
  padding: 4px 10px;
  border-radius: 4px;
  background: rgba(255, 184, 77, 0.12);
  border: 1px solid rgba(255, 184, 77, 0.32);
  color: #FFD670;
  font-weight: 600;
}}
.section-kicker {{
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 0.08em;
  color: #94A3B8;
  text-transform: uppercase;
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 8px;
}}
.section-kicker em {{
  font-style: normal;
  color: #FFD670;
  font-weight: 600;
}}
.color-script-wrap {{
  height: 526px;
  display: flex;
  flex-direction: column;
}}
.panels {{
  flex: 1;
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 14px;
}}
.panel-card {{
  background: #0F1420;
  border: 1px solid rgba(255,255,255,0.11);
  border-radius: 10px;
  overflow: hidden;
  display: flex;
  flex-direction: column;
}}
.panel-card.climax {{
  border-color: rgba(255, 214, 112, 0.45);
  box-shadow: 0 0 24px rgba(255, 158, 44, 0.12);
}}
.art-frame {{
  width: 100%;
  height: 368px;
  position: relative;
  background: #050812;
}}
.art-frame svg {{
  width: 100%;
  height: 100%;
  display: block;
}}
.panel-meta {{
  flex: 1;
  padding: 11px 13px 10px 13px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  background: #101624;
  border-top: 1px solid rgba(255,255,255,0.08);
}}
.panel-head {{
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  margin-bottom: 4px;
}}
.panel-act {{
  font-size: 13px;
  font-weight: 800;
  color: #F8FAFC;
  letter-spacing: 0.02em;
}}
.panel-beat {{
  font-size: 10.5px;
  color: #94A3B8;
}}
.panel-desc {{
  font-size: 11.2px;
  line-height: 1.38;
  color: #CBD5E1;
  margin-bottom: 8px;
}}
.swatches {{
  display: flex;
  gap: 6px;
  align-items: center;
}}
.swatch {{
  display: inline-flex;
  align-items: center;
  gap: 4px;
  font-size: 10px;
  color: #CBD5E1;
  background: rgba(255,255,255,0.04);
  border: 1px solid rgba(255,255,255,0.08);
  border-radius: 4px;
  padding: 2px 6px;
}}
.dot {{
  width: 9px;
  height: 9px;
  border-radius: 2px;
  display: inline-block;
  border: 1px solid rgba(255,255,255,0.22);
}}
.bottom-grid {{
  flex: 1;
  display: grid;
  grid-template-columns: 1.06fr 0.94fr;
  gap: 14px;
  min-height: 0;
}}
.card {{
  background: #0F1420;
  border: 1px solid rgba(255,255,255,0.10);
  border-radius: 10px;
  padding: 13px 16px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}}
.card-title {{
  font-size: 12px;
  font-weight: 800;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  color: #F1F5F9;
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 8px;
}}
.card-title span {{
  font-size: 10.5px;
  color: #94A3B8;
  font-weight: 500;
  text-transform: none;
  letter-spacing: 0;
}}
.spine-grid {{
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 7px;
}}
.beat-box {{
  background: #141C2D;
  border: 1px solid rgba(255,255,255,0.08);
  border-radius: 6px;
  padding: 7px 8px;
}}
.beat-box.low {{
  border-color: rgba(232, 93, 42, 0.55);
  background: rgba(232, 93, 42, 0.08);
}}
.beat-box.climax {{
  border-color: rgba(255, 214, 112, 0.55);
  background: rgba(255, 184, 77, 0.09);
}}
.beat-num {{
  font-size: 9.5px;
  font-weight: 700;
  color: #FFB84D;
  display: flex;
  justify-content: space-between;
  margin-bottom: 2px;
}}
.beat-tag {{
  font-size: 8.8px;
  padding: 1px 4px;
  border-radius: 3px;
  background: rgba(148,163,184,0.14);
  color: #E2E8F0;
}}
.beat-tag.tb {{
  background: rgba(56, 189, 248, 0.18);
  color: #7DD3FC;
}}
.beat-tag.pay {{
  background: rgba(255, 214, 112, 0.22);
  color: #FFE58F;
}}
.beat-head {{
  font-size: 11px;
  font-weight: 700;
  color: #F8FAFC;
  margin-bottom: 2px;
}}
.beat-sub {{
  font-size: 9.8px;
  color: #94A3B8;
  line-height: 1.28;
}}
.acting-bar {{
  margin-top: 8px;
  padding-top: 8px;
  border-top: 1px solid rgba(255,255,255,0.08);
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
}}
.rule-pills {{
  display: flex;
  gap: 8px;
  margin-top: 7px;
  flex-wrap: wrap;
}}
.rule-chip {{
  font-size: 10.2px;
  padding: 3px 8px;
  border-radius: 4px;
  background: rgba(255,255,255,0.05);
  border: 1px solid rgba(255,255,255,0.10);
  color: #E2E8F0;
}}
.rule-chip.ban {{
  background: rgba(239, 68, 68, 0.12);
  border-color: rgba(239, 68, 68, 0.35);
  color: #FCA5A5;
}}
</style>
</head>
<body>
  <div class="topbar">
    <div class="topbar-title">PIXAR VISUAL STORYTELLING &amp; COLOR SCRIPT REFERENCE SHEET <span>(UNOFFICIAL)</span></div>
    <div class="topbar-meta mono">
      <span>MASTER-SOULS / PIXAR-STORY-SPINE</span>
      <span class="pill-tag">4-PLANE DEPTH + VALUE CONTRAST</span>
    </div>
  </div>

  <div class="color-script-wrap">
    <div class="section-kicker">
      <span>4-PANEL PIXAR COLOR SCRIPT STRIP - EMOTIONAL LIGHTING PROGRESSION</span>
      <em>RULE: PRESERVE DEEP DARK CORNERS (#0E0C16) IN CLIMAX - ZERO MUDDY FULL-FRAME YELLOW WASHOUT</em>
    </div>

    <div class="panels">
      <!-- PANEL 1: ACT 1 SETUP -->
      <div class="panel-card">
        <div class="art-frame">
          <svg viewBox="0 0 360 368" xmlns="http://www.w3.org/2000/svg">
            <defs>
              <linearGradient id="p1-sky" x1="0" y1="0" x2="0" y2="1">
                <stop offset="0%" stop-color="#070D1C"/>
                <stop offset="55%" stop-color="#0F1C35"/>
                <stop offset="100%" stop-color="#14223E"/>
              </linearGradient>
              <radialGradient id="p1-shelter-glow" cx="18%" cy="74%" r="48%">
                <stop offset="0%" stop-color="#FFE082" stop-opacity="0.92"/>
                <stop offset="32%" stop-color="#FFB84D" stop-opacity="0.48"/>
                <stop offset="70%" stop-color="#C86A22" stop-opacity="0.14"/>
                <stop offset="100%" stop-color="#070D1C" stop-opacity="0"/>
              </radialGradient>
              <linearGradient id="p1-sill" x1="0" y1="0" x2="0" y2="1">
                <stop offset="0%" stop-color="#273854"/>
                <stop offset="100%" stop-color="#111A2B"/>
              </linearGradient>
              <radialGradient id="p1-vig" cx="50%" cy="48%" r="65%">
                <stop offset="45%" stop-color="#000000" stop-opacity="0"/>
                <stop offset="100%" stop-color="#04070F" stop-opacity="0.62"/>
              </radialGradient>
              <filter id="p1-blur" x="-30%" y="-30%" width="160%" height="160%">
                <feGaussianBlur stdDeviation="5"/>
              </filter>
            </defs>
            <!-- Plane 1: Night Sky & City Skyline -->
            <rect width="360" height="368" fill="url(#p1-sky)"/>
            <circle cx="290" cy="64" r="24" fill="#9AC4F8" opacity="0.16" filter="url(#p1-blur)"/>
            <circle cx="290" cy="64" r="10" fill="#D8EAFF" opacity="0.55"/>
            <!-- Soft Bokeh -->
            <circle cx="84" cy="186" r="11" fill="#FFB84D" opacity="0.14" filter="url(#p1-blur)"/>
            <circle cx="242" cy="176" r="14" fill="#87B6EB" opacity="0.12" filter="url(#p1-blur)"/>
            <!-- Far Skyline Layer -->
            <path d="M0 240 L0 124 L48 124 L48 148 L70 148 L70 102 L114 102 L114 152 L140 152 L140 94 L182 94 L182 146 L210 146 L210 112 L256 112 L256 156 L284 156 L284 98 L334 98 L334 142 L360 142 L360 240 Z" fill="#0A1326" opacity="0.88"/>
            <path d="M0 248 L0 162 L64 162 L64 182 L124 182 L124 144 L196 144 L196 176 L264 176 L264 152 L360 152 L360 248 Z" fill="#0D182E"/>
            {p1_wins}
            <!-- Plane 2: Glass Mullions + Subtle Rain -->
            {p1_rain}
            <rect x="176" y="0" width="9" height="264" fill="#0B1324" opacity="0.72"/>
            <line x1="176" y1="0" x2="176" y2="264" stroke="#4D6E9E" stroke-width="1" opacity="0.45"/>
            <rect x="0" y="168" width="360" height="7" fill="#0B1324" opacity="0.58"/>
            <!-- Cozy Corner Shelter Glow -->
            <rect width="360" height="368" fill="url(#p1-shelter-glow)"/>
            <!-- Plane 3: Reflective Wet Sill & Shelter Corner -->
            <rect x="0" y="264" width="360" height="28" fill="url(#p1-sill)"/>
            <line x1="0" y1="264" x2="360" y2="264" stroke="#5372A1" stroke-width="1.2" opacity="0.65"/>
            <rect x="0" y="292" width="360" height="76" fill="#0A101C"/>
            <!-- Shelter Canopy + Warm Corner Lamp -->
            <path d="M0 198 L108 214 L108 264 L0 264 Z" fill="#131926" opacity="0.92"/>
            <path d="M0 198 L112 214" stroke="#FFB84D" stroke-width="2" opacity="0.55"/>
            <circle cx="52" cy="242" r="14" fill="#FFE28A" opacity="0.85" filter="url(#p1-blur)"/>
            <circle cx="52" cy="242" r="6" fill="#FFF9DE"/>
            <!-- Wet Puddle Reflection -->
            <ellipse cx="222" cy="278" rx="64" ry="7" fill="#0D1729" opacity="0.88"/>
            <ellipse cx="194" cy="278" rx="28" ry="3.5" fill="#FFB84D" opacity="0.22"/>
            <ellipse cx="242" cy="278" rx="22" ry="3" fill="#89B4E8" opacity="0.22"/>
            <!-- Plane 4: Worried Character Silhouette Looking Across Glass -->
            <ellipse cx="132" cy="274" rx="28" ry="6" fill="#03060C" opacity="0.82"/>
            <!-- Character Body (Articulated Worried Posture) -->
            <path d="M114 272 C110 244 116 220 132 218 C148 220 153 244 148 272 Z" fill="#1C273B"/>
            <path d="M114 272 C111 246 116 224 128 220" stroke="#FFB84D" stroke-width="2.2" fill="none" opacity="0.85"/>
            <path d="M148 272 C152 246 147 224 137 220" stroke="#85B3E8" stroke-width="1.4" fill="none" opacity="0.65"/>
            <!-- Head tilted toward rain glass -->
            <ellipse cx="136" cy="204" rx="18" ry="15" transform="rotate(-10 136 204)" fill="#223047"/>
            <path d="M120 207 C118 197 125 190 135 189" stroke="#FFD670" stroke-width="2.4" fill="none" opacity="0.9"/>
            <!-- Expressive Worried Eyes -->
            <circle cx="143" cy="202" r="3.2" fill="#E8F1FF"/>
            <circle cx="144.3" cy="202" r="1.5" fill="#0A1220"/>
            <line x1="138" y1="196" x2="147" y2="198" stroke="#9AB8E0" stroke-width="1.3" stroke-linecap="round"/>
            <!-- Small hand resting on sill -->
            <path d="M145 242 Q160 254 166 268" stroke="#283852" stroke-width="5.5" stroke-linecap="round" fill="none"/>
            <rect width="360" height="368" fill="url(#p1-vig)"/>
            <rect x="10" y="10" width="96" height="22" rx="4" fill="rgba(7,13,28,0.78)" stroke="rgba(255,184,77,0.4)"/>
            <text x="58" y="25" text-anchor="middle" fill="#FFD670" font-size="10.5" font-weight="700" font-family="{FONT_MONO}">ACT 1: SETUP</text>
          </svg>
        </div>
        <div class="panel-meta">
          <div>
            <div class="panel-head">
              <div class="panel-act">1. Cozy Shelter vs Cold World</div>
              <div class="panel-beat mono">Beats 1-2</div>
            </div>
            <div class="panel-desc">Deep slate-navy sky + distant warm apartment windows. Single amber shelter pool locks eye on protagonist's worry.</div>
          </div>
          <div class="swatches mono">
            <span class="swatch"><i class="dot" style="background:#070D1C"></i>#070D1C</span>
            <span class="swatch"><i class="dot" style="background:#14223E"></i>#14223E</span>
            <span class="swatch"><i class="dot" style="background:#FFB84D"></i>#FFB84D</span>
          </div>
        </div>
      </div>

      <!-- PANEL 2: ACT 2 TRYING & FRICTION -->
      <div class="panel-card">
        <div class="art-frame">
          <svg viewBox="0 0 360 368" xmlns="http://www.w3.org/2000/svg">
            <defs>
              <linearGradient id="p2-sky" x1="0" y1="0" x2="0.4" y2="1">
                <stop offset="0%" stop-color="#050C1C"/>
                <stop offset="52%" stop-color="#0A1529"/>
                <stop offset="100%" stop-color="#17304F"/>
              </linearGradient>
              <linearGradient id="p2-sill" x1="0" y1="0" x2="0" y2="1">
                <stop offset="0%" stop-color="#27405F"/>
                <stop offset="100%" stop-color="#0D192B"/>
              </linearGradient>
              <radialGradient id="p2-moon" cx="76%" cy="22%" r="45%">
                <stop offset="0%" stop-color="#A8D4FF" stop-opacity="0.34"/>
                <stop offset="55%" stop-color="#3C6B9E" stop-opacity="0.10"/>
                <stop offset="100%" stop-color="#0A1529" stop-opacity="0"/>
              </radialGradient>
              <radialGradient id="p2-vig" cx="50%" cy="50%" r="68%">
                <stop offset="48%" stop-color="#000" stop-opacity="0"/>
                <stop offset="100%" stop-color="#040812" stop-opacity="0.62"/>
              </radialGradient>
            </defs>
            <rect width="360" height="368" fill="url(#p2-sky)"/>
            <rect width="360" height="368" fill="url(#p2-moon)"/>
            <!-- Stormy Skyline -->
            <path d="M0 245 L0 132 L54 132 L54 152 L78 152 L78 106 L124 106 L124 156 L154 156 L154 98 L194 98 L194 148 L226 148 L226 116 L272 116 L272 154 L302 154 L302 104 L360 104 L360 245 Z" fill="#071122" opacity="0.92"/>
            {p2_wins}
            <!-- Plane 2: Heavy Diagonal Moonlight Rain -->
            {p2_rain}
            <rect x="176" y="0" width="8" height="264" fill="#091323" opacity="0.65"/>
            <line x1="184" y1="0" x2="184" y2="264" stroke="#85C1FF" stroke-width="1.2" opacity="0.5"/>
            <!-- Plane 3: Wet Reflective Sill + Rippling Puddle -->
            <rect x="0" y="264" width="360" height="28" fill="url(#p2-sill)"/>
            <line x1="0" y1="264" x2="360" y2="264" stroke="#82B8F0" stroke-width="1.5" opacity="0.72"/>
            <rect x="0" y="292" width="360" height="76" fill="#07101E"/>
            <ellipse cx="205" cy="278" rx="92" ry="8" fill="#091628"/>
            <ellipse cx="212" cy="278" rx="68" ry="4" fill="#7AB8F5" opacity="0.34"/>
            <ellipse cx="182" cy="278" rx="18" ry="2.2" fill="#E0F0FF" opacity="0.45"/>
            <!-- Splash rings on puddle -->
            <ellipse cx="256" cy="276" rx="12" ry="2.5" fill="none" stroke="#B7DCFF" stroke-width="1" opacity="0.6"/>
            <ellipse cx="132" cy="280" rx="9" ry="2" fill="none" stroke="#B7DCFF" stroke-width="1" opacity="0.48"/>
            <!-- Plane 4: Dynamic Tilted Character Bracing Against Wind -->
            <ellipse cx="168" cy="274" rx="34" ry="6" fill="#030710" opacity="0.88"/>
            <g transform="translate(166 246) rotate(17)">
              <!-- Bracing Torso leaning hard into wind -->
              <path d="M-20 26 C-22 -2 -14 -28 2 -28 C18 -28 22 -2 18 26 Z" fill="#192940"/>
              <!-- Crisp Cool Moonlight Rim on Windward Edge -->
              <path d="M6 -28 C19 -24 23 -2 18 26" stroke="#B8E0FF" stroke-width="2.6" fill="none" opacity="0.92"/>
              <!-- Head pushed forward with determined squint -->
              <ellipse cx="7" cy="-42" rx="17" ry="14" fill="#213654"/>
              <path d="M5 -56 C18 -54 24 -44 21 -34" stroke="#D8EEFF" stroke-width="2.5" fill="none" opacity="0.95"/>
              <line x1="12" y1="-44" x2="20" y2="-42" stroke="#E6F4FF" stroke-width="2.2" stroke-linecap="round"/>
              <!-- Arm shielding tiny spark / leaning forward -->
              <path d="M12 -14 Q34 -18 42 -4" stroke="#263D5E" stroke-width="6" stroke-linecap="round" fill="none"/>
              <path d="M14 -16 Q34 -20 42 -6" stroke="#A6D4FF" stroke-width="1.5" stroke-linecap="round" fill="none"/>
              <!-- Small amber spark shielded in palm -->
              <circle cx="44" cy="2" r="8" fill="#FFB84D" opacity="0.45"/>
              <circle cx="44" cy="2" r="3" fill="#FFF2B8"/>
            </g>
            <rect width="360" height="368" fill="url(#p2-vig)"/>
            <rect x="10" y="10" width="128" height="22" rx="4" fill="rgba(5,12,28,0.82)" stroke="rgba(130,184,240,0.45)"/>
            <text x="74" y="25" text-anchor="middle" fill="#9DD0FF" font-size="10.5" font-weight="700" font-family="{FONT_MONO}">ACT 2: FRICTION</text>
          </svg>
        </div>
        <div class="panel-meta">
          <div>
            <div class="panel-head">
              <div class="panel-act">2. Trying Under Escalating Storm</div>
              <div class="panel-beat mono">Beats 3-5</div>
            </div>
            <div class="panel-desc">Diagonal bright moonlight rain + tilted bracing silhouette + shimmering puddle reflection in cool teal-navy contrast.</div>
          </div>
          <div class="swatches mono">
            <span class="swatch"><i class="dot" style="background:#0A1529"></i>#0A1529</span>
            <span class="swatch"><i class="dot" style="background:#17304F"></i>#17304F</span>
            <span class="swatch"><i class="dot" style="background:#9DD0FF"></i>#9DD0FF</span>
          </div>
        </div>
      </div>

      <!-- PANEL 3: ACT 3 ALL-IS-LOST LOW POINT -->
      <div class="panel-card">
        <div class="art-frame">
          <svg viewBox="0 0 360 368" xmlns="http://www.w3.org/2000/svg">
            <defs>
              <linearGradient id="p3-sky" x1="0" y1="0" x2="0" y2="1">
                <stop offset="0%" stop-color="#03050C"/>
                <stop offset="60%" stop-color="#050812"/>
                <stop offset="100%" stop-color="#0C1120"/>
              </linearGradient>
              <radialGradient id="p3-ember" cx="50%" cy="50%" r="50%">
                <stop offset="0%" stop-color="#FF9B6A" stop-opacity="0.95"/>
                <stop offset="28%" stop-color="#E85D2A" stop-opacity="0.62"/>
                <stop offset="70%" stop-color="#8C280D" stop-opacity="0.18"/>
                <stop offset="100%" stop-color="#050812" stop-opacity="0"/>
              </radialGradient>
              <radialGradient id="p3-vig" cx="50%" cy="58%" r="58%">
                <stop offset="28%" stop-color="#000" stop-opacity="0"/>
                <stop offset="100%" stop-color="#020308" stop-opacity="0.82"/>
              </radialGradient>
            </defs>
            <rect width="360" height="368" fill="url(#p3-sky)"/>
            <!-- Cold, dim desaturated skyline -->
            <path d="M0 248 L0 144 L62 144 L62 162 L92 162 L92 124 L148 124 L148 164 L208 164 L208 134 L276 134 L276 158 L360 158 L360 248 Z" fill="#070B16"/>
            {p3_wins}
            <!-- Heavy Mullion Shadow -->
            <rect x="176" y="0" width="9" height="264" fill="#04060D" opacity="0.85"/>
            <!-- Wet Dark Sill -->
            <rect x="0" y="264" width="360" height="28" fill="#101524"/>
            <line x1="0" y1="264" x2="360" y2="264" stroke="#28344D" stroke-width="1" opacity="0.6"/>
            <rect x="0" y="292" width="360" height="76" fill="#04060D"/>
            <!-- Dark Puddle + Lonely Ember Reflection -->
            <ellipse cx="212" cy="278" rx="68" ry="6" fill="#060912"/>
            <ellipse cx="214" cy="278" rx="14" ry="2.2" fill="#E85D2A" opacity="0.34"/>
            <!-- Slumped, Compressed Low-Point Character (Maximum Isolation) -->
            <ellipse cx="144" cy="274" rx="34" ry="6" fill="#010205" opacity="0.92"/>
            <!-- Hunched Back & Dropped Shoulders -->
            <path d="M116 272 C114 250 126 236 144 238 C160 240 168 254 166 272 Z" fill="#121826"/>
            <!-- Bowed Head tucked low -->
            <ellipse cx="164" cy="252" rx="14" ry="12" transform="rotate(28 164 252)" fill="#161E30"/>
            <!-- Faint cold top rim + faint dying orange rim on face -->
            <path d="M122 246 C132 238 148 238 158 244" stroke="#3B4D6B" stroke-width="1.3" fill="none" opacity="0.6"/>
            <path d="M174 247 C178 252 176 259 170 262" stroke="#E85D2A" stroke-width="1.8" fill="none" opacity="0.82"/>
            <!-- Single Tiny Dying Orange Ember in Deep Shadow -->
            <circle cx="214" cy="266" r="34" fill="url(#p3-ember)"/>
            <circle cx="214" cy="266" r="4.2" fill="#E85D2A"/>
            <circle cx="214" cy="266" r="1.8" fill="#FFD1A8"/>
            <rect width="360" height="368" fill="url(#p3-vig)"/>
            <rect x="10" y="10" width="136" height="22" rx="4" fill="rgba(5,8,18,0.86)" stroke="rgba(232,93,42,0.52)"/>
            <text x="78" y="25" text-anchor="middle" fill="#F2916D" font-size="10.5" font-weight="700" font-family="{FONT_MONO}">ACT 3: LOW POINT</text>
          </svg>
        </div>
        <div class="panel-meta">
          <div>
            <div class="panel-head">
              <div class="panel-act">3. All-Is-Lost Isolation</div>
              <div class="panel-beat mono">Beat 6</div>
            </div>
            <div class="panel-desc">Coldest desaturated indigo (#050812), slumped silhouette, and one tiny dying orange ember (#E85D2A) in deep shadow.</div>
          </div>
          <div class="swatches mono">
            <span class="swatch"><i class="dot" style="background:#050812"></i>#050812</span>
            <span class="swatch"><i class="dot" style="background:#161E30"></i>#161E30</span>
            <span class="swatch"><i class="dot" style="background:#E85D2A"></i>#E85D2A</span>
          </div>
        </div>
      </div>

      <!-- PANEL 4: ACT 4 EARNED CLIMAX (JEWEL KEY LIGHT + DARK CORNERS) -->
      <div class="panel-card climax">
        <div class="art-frame">
          <svg viewBox="0 0 360 368" xmlns="http://www.w3.org/2000/svg">
            <defs>
              <!-- Deep Plum-Navy Corners Preserved! -->
              <linearGradient id="p4-sky" x1="0" y1="0" x2="0" y2="1">
                <stop offset="0%" stop-color="#0B0913"/>
                <stop offset="55%" stop-color="#0E0C16"/>
                <stop offset="100%" stop-color="#191626"/>
              </linearGradient>
              <!-- Localized Jewel-Like Golden Key Light (Stops BEFORE corners!) -->
              <radialGradient id="p4-jewel" cx="58%" cy="62%" r="44%">
                <stop offset="0%" stop-color="#FFFBE0" stop-opacity="0.96"/>
                <stop offset="18%" stop-color="#FFE58F" stop-opacity="0.82"/>
                <stop offset="44%" stop-color="#FF9E2C" stop-opacity="0.38"/>
                <stop offset="72%" stop-color="#9A3F14" stop-opacity="0.12"/>
                <stop offset="100%" stop-color="#0E0C16" stop-opacity="0"/>
              </radialGradient>
              <linearGradient id="p4-sill" x1="0" y1="0" x2="0" y2="1">
                <stop offset="0%" stop-color="#2F2638"/>
                <stop offset="100%" stop-color="#110E1A"/>
              </linearGradient>
              <radialGradient id="p4-corner-lock" cx="56%" cy="58%" r="60%">
                <stop offset="38%" stop-color="#0E0C16" stop-opacity="0"/>
                <stop offset="82%" stop-color="#0E0C16" stop-opacity="0.58"/>
                <stop offset="100%" stop-color="#08060E" stop-opacity="0.92"/>
              </radialGradient>
              <filter id="p4-glow" x="-40%" y="-40%" width="180%" height="180%">
                <feGaussianBlur stdDeviation="6"/>
              </filter>
            </defs>
            <rect width="360" height="368" fill="url(#p4-sky)"/>
            <!-- Deep Shadow Skyline -->
            <path d="M0 248 L0 128 L52 128 L52 150 L80 150 L80 106 L124 106 L124 152 L152 152 L152 98 L194 98 L194 148 L226 148 L226 116 L272 116 L272 152 L306 152 L306 102 L360 102 L360 248 Z" fill="#100D1A"/>
            {p4_wins}
            <!-- Mullion in Dark Edge -->
            <rect x="176" y="0" width="8" height="264" fill="#0B0912" opacity="0.62"/>
            <!-- Localized Golden Key Bloom -->
            <rect width="360" height="368" fill="url(#p4-jewel)"/>
            <!-- Wet Sill with Golden Puddle Mirror -->
            <rect x="0" y="264" width="360" height="28" fill="url(#p4-sill)"/>
            <line x1="0" y1="264" x2="360" y2="264" stroke="#FFBE55" stroke-width="1.4" opacity="0.72"/>
            <rect x="0" y="292" width="360" height="76" fill="#0B0912"/>
            <ellipse cx="210" cy="278" rx="88" ry="8" fill="#17111F"/>
            <ellipse cx="212" cy="278" rx="56" ry="4.5" fill="#FF9E2C" opacity="0.55"/>
            <ellipse cx="212" cy="278" rx="28" ry="2.6" fill="#FFE58F" opacity="0.92"/>
            <!-- Focal Radiant Lantern / Blooming Light Core -->
            <circle cx="212" cy="236" r="24" fill="#FFE58F" opacity="0.65" filter="url(#p4-glow)"/>
            <circle cx="212" cy="236" r="10" fill="#FFFDF2"/>
            <!-- Small clay pot / bloom stem -->
            <path d="M202 268 L206 250 L218 250 L222 268 Z" fill="#7D3B26"/>
            <path d="M212 250 Q210 242 212 236" stroke="#FFE58F" stroke-width="2" fill="none"/>
            <!-- Uplifted Character Silhouette with Crisp Warm Specular Rim -->
            <ellipse cx="144" cy="274" rx="30" ry="6" fill="#050309" opacity="0.88"/>
            <path d="M124 272 C122 242 128 214 146 212 C162 214 166 242 162 272 Z" fill="#1D182A"/>
            <!-- Crisp Golden Rim Highlight on Right (Key-Facing) Edge -->
            <path d="M148 212 C162 216 166 242 162 272" stroke="#FFE58F" stroke-width="3.2" fill="none" stroke-linecap="round"/>
            <path d="M148 212 C160 218 164 242 160 270" stroke="#FF9E2C" stroke-width="6" fill="none" opacity="0.28"/>
            <!-- Uplifted Joyful Head -->
            <ellipse cx="149" cy="197" rx="17" ry="15" transform="rotate(10 149 197)" fill="#241D34"/>
            <path d="M150 182 C164 184 169 198 161 209" stroke="#FFF4C2" stroke-width="3" fill="none" stroke-linecap="round"/>
            <!-- Warm catchlight eye -->
            <circle cx="157" cy="195" r="3.2" fill="#FFF8DC"/>
            <circle cx="158.2" cy="194.5" r="1.4" fill="#1A1224"/>
            <!-- Reaching hand catching firefly glow -->
            <path d="M161 236 Q180 232 192 236" stroke="#261F36" stroke-width="5.5" stroke-linecap="round" fill="none"/>
            <path d="M162 234 Q180 230 192 234" stroke="#FFE58F" stroke-width="2" stroke-linecap="round" fill="none"/>
            <!-- Floating Fireflies -->
            {p4_fireflies}
            <!-- Dark Corner Preservation Vignette -->
            <rect width="360" height="368" fill="url(#p4-corner-lock)"/>
            <rect x="10" y="10" width="146" height="22" rx="4" fill="rgba(14,12,22,0.88)" stroke="rgba(255,229,143,0.62)"/>
            <text x="83" y="25" text-anchor="middle" fill="#FFE58F" font-size="10.5" font-weight="700" font-family="{FONT_MONO}">ACT 4: EARNED CLIMAX</text>
            <!-- Callout verifying dark corner preservation -->
            <rect x="12" y="334" width="212" height="22" rx="4" fill="rgba(14,12,22,0.88)" stroke="rgba(255,229,143,0.4)"/>
            <text x="118" y="349" text-anchor="middle" fill="#FFE58F" font-size="9.5" font-weight="700" font-family="{FONT_MONO}">DARK CORNERS PRESERVED (#0E0C16)</text>
          </svg>
        </div>
        <div class="panel-meta">
          <div>
            <div class="panel-head">
              <div class="panel-act">4. Localized Jewel Key Light</div>
              <div class="panel-beat mono">Beats 7-8</div>
            </div>
            <div class="panel-desc">Deep dark corners (#0E0C16) preserved so localized golden bloom, crisp rim highlights, puddle mirror &amp; fireflies glow.</div>
          </div>
          <div class="swatches mono">
            <span class="swatch"><i class="dot" style="background:#0E0C16"></i>#0E0C16</span>
            <span class="swatch"><i class="dot" style="background:#FFE58F"></i>#FFE58F</span>
            <span class="swatch"><i class="dot" style="background:#FF9E2C"></i>#FF9E2C</span>
          </div>
        </div>
      </div>
    </div>
  </div>

  <!-- BOTTOM 42%: 2 COLUMNS -->
  <div class="bottom-grid">
    <!-- LEFT: 4-PLANE ATMOSPHERIC DEPTH DIAGRAM -->
    <div class="card">
      <div class="card-title">
        4-PLANE ATMOSPHERIC DEPTH ARCHITECTURE
        <span class="mono">NEVER FLAT EMPTY BACKGROUNDS</span>
      </div>
      <svg viewBox="0 0 770 250" width="100%" height="250" xmlns="http://www.w3.org/2000/svg">
        <defs>
          <linearGradient id="d-p1" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stop-color="#070D1C"/>
            <stop offset="100%" stop-color="#14223E"/>
          </linearGradient>
          <linearGradient id="d-p2" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0%" stop-color="#1F3454" stop-opacity="0.82"/>
            <stop offset="100%" stop-color="#101D33" stop-opacity="0.72"/>
          </linearGradient>
          <linearGradient id="d-p3" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stop-color="#273954"/>
            <stop offset="100%" stop-color="#111A2B"/>
          </linearGradient>
          <radialGradient id="d-rim" cx="72%" cy="55%" r="55%">
            <stop offset="0%" stop-color="#FFE58F" stop-opacity="0.75"/>
            <stop offset="60%" stop-color="#FF9E2C" stop-opacity="0.18"/>
            <stop offset="100%" stop-color="#0E0C16" stop-opacity="0"/>
          </radialGradient>
        </defs>

        <!-- Isometric / Parallax Stacked 4 Planes on Left -->
        <!-- Plane 1 (Back) -->
        <g transform="translate(18, 12)">
          <polygon points="0,24 148,0 148,158 0,182" fill="url(#d-p1)" stroke="#3B557E" stroke-width="1.2"/>
          <path d="M8 148 L8 76 L34 76 L34 94 L58 94 L58 58 L92 58 L92 98 L120 98 L120 66 L142 66 L142 132 Z" fill="#0B152A"/>
          <rect x="20" y="96" width="5" height="6" fill="#FFB84D" opacity="0.85"/>
          <rect x="68" y="76" width="5" height="6" fill="#FFB84D" opacity="0.8"/>
          <rect x="126" y="84" width="5" height="6" fill="#FFE58F" opacity="0.7"/>
          <circle cx="110" cy="40" r="8" fill="#FFB84D" opacity="0.24"/>
          <text x="12" y="198" fill="#7DD3FC" font-size="10.5" font-weight="700" font-family="{FONT_MONO}">P1 FAR</text>
        </g>

        <!-- Plane 2 (Glass & Rain) -->
        <g transform="translate(88, 22)">
          <polygon points="0,24 148,0 148,158 0,182" fill="url(#d-p2)" stroke="#608BC2" stroke-width="1.2"/>
          <line x1="74" y1="12" x2="74" y2="170" stroke="#9CC4F2" stroke-width="2" opacity="0.7"/>
          <line x1="0" y1="102" x2="148" y2="78" stroke="#9CC4F2" stroke-width="1.6" opacity="0.55"/>
          <line x1="34" y1="30" x2="22" y2="72" stroke="#C6E2FF" stroke-width="1.4" opacity="0.75"/>
          <line x1="94" y1="24" x2="80" y2="74" stroke="#C6E2FF" stroke-width="1.4" opacity="0.75"/>
          <line x1="126" y1="48" x2="112" y2="96" stroke="#C6E2FF" stroke-width="1.4" opacity="0.75"/>
          <line x1="56" y1="98" x2="44" y2="142" stroke="#C6E2FF" stroke-width="1.3" opacity="0.65"/>
          <text x="12" y="198" fill="#93C5FD" font-size="10.5" font-weight="700" font-family="{FONT_MONO}">P2 GLASS</text>
        </g>

        <!-- Plane 3 (Midground Sill & Puddle) -->
        <g transform="translate(158, 32)">
          <polygon points="0,24 148,0 148,158 0,182" fill="#121A2B" fill-opacity="0.88" stroke="#5372A1" stroke-width="1.2"/>
          <polygon points="4,132 144,108 144,148 4,172" fill="url(#d-p3)"/>
          <ellipse cx="82" cy="136" rx="40" ry="7" fill="#09101E" stroke="#608BC2" stroke-width="0.8"/>
          <ellipse cx="86" cy="136" rx="18" ry="3" fill="#FFB84D" opacity="0.62"/>
          <ellipse cx="48" cy="148" rx="16" ry="4" fill="#03050A" opacity="0.85"/>
          <text x="12" y="198" fill="#CBD5E1" font-size="10.5" font-weight="700" font-family="{FONT_MONO}">P3 STAGE</text>
        </g>

        <!-- Plane 4 (Character & Dual Rim Light) -->
        <g transform="translate(228, 42)">
          <polygon points="0,24 148,0 148,158 0,182" fill="#0E0C16" fill-opacity="0.90" stroke="#FFE58F" stroke-width="1.4"/>
          <polygon points="0,24 148,0 148,158 0,182" fill="url(#d-rim)"/>
          <ellipse cx="64" cy="144" rx="24" ry="5" fill="#020307" opacity="0.9"/>
          <path d="M48 142 C46 116 52 94 65 92 C78 94 82 116 78 142 Z" fill="#1F293F"/>
          <path d="M48 142 C46 118 52 96 63 93" stroke="#7CC0FF" stroke-width="2.2" fill="none"/>
          <path d="M68 93 C79 97 82 118 78 142" stroke="#FFE58F" stroke-width="2.8" fill="none"/>
          <ellipse cx="67" cy="79" rx="14" ry="12" fill="#273552"/>
          <path d="M68 67 C79 69 83 78 78 88" stroke="#FFF4C2" stroke-width="2.4" fill="none"/>
          <circle cx="108" cy="112" r="7" fill="#FFE58F"/>
          <text x="12" y="198" fill="#FFE58F" font-size="10.5" font-weight="700" font-family="{FONT_MONO}">P4 ACTOR</text>
        </g>

        <!-- Leader Lines & Structured Plane Specs on Right -->
        <g transform="translate(402, 12)">
          <!-- Row 1 -->
          <rect x="0" y="0" width="364" height="50" rx="6" fill="#141C2D" stroke="rgba(125,211,252,0.28)"/>
          <text x="12" y="19" fill="#7DD3FC" font-size="11.5" font-weight="800" font-family="{FONT_MONO}">PLANE 1 - FAR WORLD &amp; BOKEH</text>
          <text x="12" y="38" fill="#CBD5E1" font-size="11">Layered skyline + mist + warm windows + bokeh</text>
          <rect x="292" y="10" width="16" height="14" rx="2" fill="#070D1C" stroke="rgba(255,255,255,0.25)"/>
          <rect x="313" y="10" width="16" height="14" rx="2" fill="#14223E" stroke="rgba(255,255,255,0.25)"/>
          <rect x="334" y="10" width="16" height="14" rx="2" fill="#FFB84D" stroke="rgba(255,255,255,0.25)"/>

          <!-- Row 2 -->
          <rect x="0" y="60" width="364" height="50" rx="6" fill="#141C2D" stroke="rgba(147,197,253,0.28)"/>
          <text x="12" y="79" fill="#93C5FD" font-size="11.5" font-weight="800" font-family="{FONT_MONO}">PLANE 2 - GLASS &amp; WEATHER PARALLAX</text>
          <text x="12" y="98" fill="#CBD5E1" font-size="11">Window mullions + specular edge + diagonal rain</text>
          <rect x="313" y="70" width="16" height="14" rx="2" fill="#1F3454" stroke="rgba(255,255,255,0.25)"/>
          <rect x="334" y="70" width="16" height="14" rx="2" fill="#9DD0FF" stroke="rgba(255,255,255,0.25)"/>

          <!-- Row 3 -->
          <rect x="0" y="120" width="364" height="50" rx="6" fill="#141C2D" stroke="rgba(203,213,225,0.24)"/>
          <text x="12" y="139" fill="#E2E8F0" font-size="11.5" font-weight="800" font-family="{FONT_MONO}">PLANE 3 - MIDGROUND REFLECTIVE STAGE</text>
          <text x="12" y="158" fill="#CBD5E1" font-size="11">Wet sill bevel + puddle mirror + contact shadow</text>
          <rect x="313" y="130" width="16" height="14" rx="2" fill="#273954" stroke="rgba(255,255,255,0.25)"/>
          <rect x="334" y="130" width="16" height="14" rx="2" fill="#09101E" stroke="rgba(255,255,255,0.25)"/>

          <!-- Row 4 -->
          <rect x="0" y="180" width="364" height="52" rx="6" fill="rgba(255,229,143,0.08)" stroke="rgba(255,229,143,0.45)"/>
          <text x="12" y="199" fill="#FFE58F" font-size="11.5" font-weight="800" font-family="{FONT_MONO}">PLANE 4 - ARTICULATED RIG &amp; DUAL RIM</text>
          <text x="12" y="218" fill="#E2E8F0" font-size="11">Cool moon rim + warm key rim + dark vignette lock</text>
          <rect x="292" y="190" width="16" height="14" rx="2" fill="#0E0C16" stroke="rgba(255,255,255,0.3)"/>
          <rect x="313" y="190" width="16" height="14" rx="2" fill="#FFE58F" stroke="rgba(255,255,255,0.3)"/>
          <rect x="334" y="190" width="16" height="14" rx="2" fill="#E85D2A" stroke="rgba(255,255,255,0.3)"/>
        </g>
      </svg>
    </div>

    <!-- RIGHT: 8-BEAT STORY SPINE + ACTING RULES -->
    <div class="card">
      <div>
        <div class="card-title">
          8-BEAT STORY SPINE &amp; CAUSAL CHAIN
          <span class="mono">THEREFORE / BUT ONLY</span>
        </div>
        <div class="spine-grid">
          <div class="beat-box">
            <div class="beat-num mono"><span>01</span><span class="beat-tag">SETUP</span></div>
            <div class="beat-head">Once upon a time</div>
            <div class="beat-sub">World baseline &amp; human lead</div>
          </div>
          <div class="beat-box">
            <div class="beat-num mono"><span>02</span><span class="beat-tag">FLAW</span></div>
            <div class="beat-head">Every day...</div>
            <div class="beat-sub">Routine + false belief planted</div>
          </div>
          <div class="beat-box">
            <div class="beat-num mono"><span>03</span><span class="beat-tag tb">BUT</span></div>
            <div class="beat-head">Until one day...</div>
            <div class="beat-sub">Inciting break starts clock</div>
          </div>
          <div class="beat-box">
            <div class="beat-num mono"><span>04</span><span class="beat-tag tb">THEREFORE</span></div>
            <div class="beat-head">Because of that</div>
            <div class="beat-sub">Active try + first friction</div>
          </div>
          <div class="beat-box">
            <div class="beat-num mono"><span>05</span><span class="beat-tag tb">BUT</span></div>
            <div class="beat-head">Because of that</div>
            <div class="beat-sub">Stakes rise; comfort stripped</div>
          </div>
          <div class="beat-box low">
            <div class="beat-num mono"><span>06</span><span class="beat-tag" style="background:rgba(232,93,42,0.28);color:#FDBA74">CRISIS</span></div>
            <div class="beat-head">All Is Lost</div>
            <div class="beat-sub">Old belief visibly fails cold</div>
          </div>
          <div class="beat-box climax">
            <div class="beat-num mono"><span>07</span><span class="beat-tag pay">PAYOFF</span></div>
            <div class="beat-head">Until finally...</div>
            <div class="beat-sub">Internal shift earns climax</div>
          </div>
          <div class="beat-box climax">
            <div class="beat-num mono"><span>08</span><span class="beat-tag pay">NEW NORMAL</span></div>
            <div class="beat-head">Ever since then</div>
            <div class="beat-sub">Behavior proves growth</div>
          </div>
        </div>
      </div>

      <!-- 4-Stage Acting Take Visual Strip -->
      <div class="acting-bar">
        <svg viewBox="0 0 676 86" width="100%" height="86" xmlns="http://www.w3.org/2000/svg">
          <text x="0" y="13" fill="#94A3B8" font-size="10.5" font-weight="700" font-family="{FONT_MONO}">4-STAGE ACTING TAKE (SILENT SILHOUETTE READABILITY)</text>

          <!-- Stage 1: Anticipation -->
          <g transform="translate(0, 22)">
            <rect width="154" height="60" rx="6" fill="#141C2D" stroke="rgba(255,255,255,0.09)"/>
            <ellipse cx="32" cy="48" rx="14" ry="3" fill="#050810"/>
            <path d="M24 47 C22 36 24 27 31 27 C38 27 39 36 37 47 Z" fill="#3B557E" transform="rotate(-12 31 47)"/>
            <circle cx="27" cy="20" r="7" fill="#5B7EB3"/>
            <text x="58" y="25" fill="#F8FAFC" font-size="11.5" font-weight="700">1. Anticipation</text>
            <text x="58" y="42" fill="#94A3B8" font-size="10">Recoil &amp; eye-lead</text>
          </g>
          <path d="M158 52 L168 52" stroke="#FFB84D" stroke-width="1.8" marker-end="none"/>
          <polygon points="167,48 173,52 167,56" fill="#FFB84D"/>

          <!-- Stage 2: Squash -->
          <g transform="translate(174, 22)">
            <rect width="154" height="60" rx="6" fill="#141C2D" stroke="rgba(255,255,255,0.09)"/>
            <ellipse cx="32" cy="49" rx="18" ry="3" fill="#050810"/>
            <ellipse cx="32" cy="40" rx="13" ry="9" fill="#3B557E"/>
            <ellipse cx="33" cy="28" rx="9" ry="6.5" fill="#5B7EB3"/>
            <text x="58" y="25" fill="#F8FAFC" font-size="11.5" font-weight="700">2. Squash</text>
            <text x="58" y="42" fill="#94A3B8" font-size="10">Compress weight</text>
          </g>
          <polygon points="341,48 347,52 341,56" fill="#FFB84D"/>

          <!-- Stage 3: Expression -->
          <g transform="translate(348, 22)">
            <rect width="154" height="60" rx="6" fill="#141C2D" stroke="rgba(255,214,112,0.38)"/>
            <ellipse cx="32" cy="49" rx="13" ry="3" fill="#050810"/>
            <path d="M25 48 C23 32 25 22 32 21 C39 22 40 32 38 48 Z" fill="#4A6B9C"/>
            <circle cx="33" cy="14" r="7.5" fill="#FFE58F"/>
            <text x="58" y="25" fill="#FFE58F" font-size="11.5" font-weight="700">3. Expression</text>
            <text x="58" y="42" fill="#CBD5E1" font-size="10">Peak beat + brow</text>
          </g>
          <polygon points="515,48 521,52 515,56" fill="#FFB84D"/>

          <!-- Stage 4: Settle -->
          <g transform="translate(522, 22)">
            <rect width="154" height="60" rx="6" fill="#141C2D" stroke="rgba(255,255,255,0.09)"/>
            <ellipse cx="32" cy="49" rx="15" ry="3" fill="#050810"/>
            <path d="M24 48 C23 34 25 24 32 24 C39 24 40 34 39 48 Z" fill="#3B557E"/>
            <circle cx="32" cy="17" r="7" fill="#7DA4D9"/>
            <text x="58" y="25" fill="#F8FAFC" font-size="11.5" font-weight="700">4. Settle</text>
            <text x="58" y="42" fill="#94A3B8" font-size="10">Hold breath 0.4s</text>
          </g>
        </svg>
      </div>

      <div class="rule-pills mono">
        <span class="rule-chip">EXTERNAL GOAL vs INTERNAL NEED</span>
        <span class="rule-chip">COINCIDENCE INTO TROUBLE ONLY</span>
        <span class="rule-chip ban">X "AND THEN" DRIFT</span>
        <span class="rule-chip ban">X PREACHY SUBTITLES</span>
      </div>
    </div>
  </div>
</body>
</html>"""


# ---------------------------------------------------------------------------
# 2. MRBEAST RETENTION SCRIPT REFERENCE SHEET
# ---------------------------------------------------------------------------
def build_mrbeast_html() -> str:
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<style>
{BASE_RESET}
body {{
  background: #F4F5F7;
  color: #111318;
  padding: 20px 24px 18px 24px;
  display: flex;
  flex-direction: column;
  gap: 14px;
}}
.topbar {{
  height: 46px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  border-bottom: 2px solid #111318;
  padding-bottom: 10px;
}}
.topbar-title {{
  font-size: 18px;
  font-weight: 900;
  letter-spacing: 0.03em;
  color: #111318;
}}
.topbar-title span {{ color: #DC2626; }}
.topbar-meta {{
  display: flex;
  gap: 10px;
  align-items: center;
  font-size: 11.5px;
  color: #4B5563;
}}
.badge-blk {{
  background: #111318;
  color: #FFD400;
  padding: 4px 10px;
  border-radius: 4px;
  font-weight: 700;
}}
.top-showcase {{
  height: 528px;
  display: grid;
  grid-template-columns: 0.88fr 1.12fr;
  gap: 16px;
}}
.panel {{
  background: #FFFFFF;
  border: 1px solid #D8DCE3;
  border-radius: 10px;
  padding: 15px 18px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}}
.panel-head {{
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 10px;
}}
.panel-title {{
  font-size: 12.5px;
  font-weight: 800;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  color: #111318;
}}
.panel-sub {{
  font-size: 11px;
  color: #6B7280;
}}
.mobile-bar {{
  background: #F8FAFC;
  border: 1px solid #D8DCE3;
  border-radius: 8px;
  padding: 11px 14px;
  margin-top: 10px;
}}
.mobile-head {{
  display: flex;
  justify-content: space-between;
  font-size: 10.5px;
  color: #4B5563;
  margin-bottom: 6px;
  font-weight: 700;
}}
.title-meter {{
  position: relative;
  background: #FFFFFF;
  border: 1px solid #CBD5E1;
  border-radius: 5px;
  padding: 8px 10px;
  font-size: 14px;
  font-weight: 800;
  color: #111318;
  display: flex;
  justify-content: space-between;
  align-items: center;
}}
.title-cut {{
  color: #DC2626;
  font-size: 11px;
  font-weight: 700;
  background: #FEF2F2;
  border: 1px dashed #DC2626;
  padding: 2px 7px;
  border-radius: 4px;
}}
.bottom-row {{
  flex: 1;
  display: grid;
  grid-template-columns: 0.92fr 1.16fr 0.92fr;
  gap: 16px;
  min-height: 0;
}}
.spec-grid {{
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 8px;
  margin-bottom: 10px;
}}
.metric-box {{
  background: #F8FAFC;
  border: 1px solid #E2E8F0;
  border-radius: 7px;
  padding: 9px 11px;
}}
.metric-val {{
  font-size: 21px;
  font-weight: 900;
  color: #111318;
  letter-spacing: -0.02em;
}}
.metric-val.red {{ color: #DC2626; }}
.metric-lbl {{
  font-size: 10.5px;
  color: #4B5563;
  margin-top: 2px;
  line-height: 1.25;
}}
.two-col-mini {{
  background: #111318;
  color: #F8FAFC;
  border-radius: 7px;
  padding: 10px 12px;
}}
.two-col-head {{
  font-size: 10px;
  font-weight: 700;
  color: #FFD400;
  letter-spacing: 0.06em;
  margin-bottom: 6px;
}}
.two-col-row {{
  display: grid;
  grid-template-columns: 0.95fr 1.05fr;
  gap: 10px;
  font-size: 10.5px;
  line-height: 1.35;
  color: #E2E8F0;
}}
.ban-list {{
  display: flex;
  flex-direction: column;
  gap: 7px;
}}
.ban-item {{
  display: flex;
  align-items: flex-start;
  gap: 8px;
  background: #FEF2F2;
  border: 1px solid #FECACA;
  border-radius: 6px;
  padding: 7px 9px;
  font-size: 11px;
  color: #7F1D1D;
  line-height: 1.3;
}}
.ban-x {{
  width: 16px;
  height: 16px;
  min-width: 16px;
  border-radius: 3px;
  background: #DC2626;
  color: #FFFFFF;
  font-size: 10px;
  font-weight: 900;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-top: 1px;
}}
</style>
</head>
<body>
  <div class="topbar">
    <div class="topbar-title">MRBEAST RETENTION SCRIPT &amp; PACKAGING REFERENCE SHEET <span>(UNOFFICIAL)</span></div>
    <div class="topbar-meta mono">
      <span>MASTER-SOULS / MRBEAST-RETENTION-SCRIPT</span>
      <span class="badge-blk">PACKAGING FIRST · 30S RESETS</span>
    </div>
  </div>

  <!-- TOP SHOWCASE -->
  <div class="top-showcase">
    <!-- LEFT: 3-ELEMENT THUMBNAIL BLUEPRINT WIREFRAME -->
    <div class="panel">
      <div class="panel-head">
        <div class="panel-title">3-ELEMENT THUMBNAIL BLUEPRINT</div>
        <div class="panel-sub mono">0 REPEATED TITLE WORDS</div>
      </div>

      <svg viewBox="0 0 640 360" width="100%" height="346" xmlns="http://www.w3.org/2000/svg">
        <defs>
          <linearGradient id="mb-bg" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0%" stop-color="#131926"/>
            <stop offset="55%" stop-color="#1B2436"/>
            <stop offset="100%" stop-color="#0D121C"/>
          </linearGradient>
          <radialGradient id="mb-rim" cx="76%" cy="46%" r="44%">
            <stop offset="0%" stop-color="#38BDF8" stop-opacity="0.34"/>
            <stop offset="100%" stop-color="#0D121C" stop-opacity="0"/>
          </radialGradient>
        </defs>
        <rect width="640" height="360" rx="10" fill="url(#mb-bg)"/>
        <rect width="640" height="360" rx="10" fill="url(#mb-rim)"/>

        <!-- Rule-of-Thirds Wireframe Guides -->
        <line x1="213" y1="0" x2="213" y2="360" stroke="#FFFFFF" stroke-dasharray="4 4" opacity="0.16"/>
        <line x1="426" y1="0" x2="426" y2="360" stroke="#FFFFFF" stroke-dasharray="4 4" opacity="0.16"/>
        <line x1="0" y1="120" x2="640" y2="120" stroke="#FFFFFF" stroke-dasharray="4 4" opacity="0.16"/>
        <line x1="0" y1="240" x2="640" y2="240" stroke="#FFFFFF" stroke-dasharray="4 4" opacity="0.16"/>

        <!-- ELEMENT 2: VISUAL CONTRAST PROOF (LEFT HALF) -->
        <g transform="translate(26, 56)">
          <!-- Tilted Laptop / Revenue Dashboard showing $0.00 -->
          <rect x="0" y="18" width="236" height="148" rx="10" fill="#090D16" stroke="#475569" stroke-width="3"/>
          <rect x="12" y="30" width="212" height="124" rx="4" fill="#111827"/>
          <text x="26" y="54" fill="#94A3B8" font-size="11" font-weight="700" font-family="{FONT_MONO}">STRIPE LIVE REVENUE</text>
          <text x="26" y="102" fill="#EF4444" font-size="46" font-weight="900" font-family="{FONT_MONO}">$0.00</text>
          <line x1="26" y1="118" x2="206" y2="118" stroke="#EF4444" stroke-width="3"/>
          <text x="26" y="138" fill="#FCA5A5" font-size="11" font-weight="700" font-family="{FONT_MONO}">47:59 LEFT</text>

          <!-- High-Contrast Stake Check overlapping corner -->
          <g transform="translate(114, 136) rotate(-5)">
            <rect width="194" height="92" rx="6" fill="#FEFCE8" stroke="#111318" stroke-width="2.5"/>
            <text x="14" y="24" fill="#475569" font-size="10" font-weight="800" font-family="{FONT_MONO}">CHARITY PENALTY CHECK</text>
            <text x="14" y="64" fill="#111318" font-size="36" font-weight="900" font-family="{FONT_MONO}">$1,000</text>
            <line x1="14" y1="78" x2="178" y2="78" stroke="#16A34A" stroke-width="3"/>
          </g>
        </g>

        <!-- ELEMENT 1: SUBJECT FACE CLOSE-UP (RIGHT THIRD) -->
        <g transform="translate(384, 34)">
          <!-- Shoulders -->
          <path d="M18 326 C24 252 68 230 124 230 C180 230 220 252 228 326 Z" fill="#1E293B" stroke="#38BDF8" stroke-width="2.5"/>
          <!-- Head Silhouette with High-Contrast Studio Rim -->
          <ellipse cx="124" cy="148" rx="74" ry="86" fill="#F2C6A0" stroke="#FFFBEB" stroke-width="3"/>
          <!-- Hair -->
          <path d="M52 132 C48 72 92 48 134 52 C178 56 202 88 196 132 C178 98 148 92 118 96 C88 100 66 106 52 132 Z" fill="#1E1B18"/>
          <!-- Wide Expressive Eyes (Instant Emotion at Mobile Size) -->
          <ellipse cx="96" cy="138" rx="14" ry="15" fill="#FFFFFF" stroke="#111318" stroke-width="2.5"/>
          <circle cx="94" cy="139" r="6.5" fill="#111318"/>
          <circle cx="91" cy="135" r="2.2" fill="#FFFFFF"/>
          <ellipse cx="152" cy="138" rx="14" ry="15" fill="#FFFFFF" stroke="#111318" stroke-width="2.5"/>
          <circle cx="150" cy="139" r="6.5" fill="#111318"/>
          <circle cx="147" cy="135" r="2.2" fill="#FFFFFF"/>
          <!-- Raised Tension Brows -->
          <path d="M78 114 Q96 104 112 114" stroke="#1E1B18" stroke-width="4.5" stroke-linecap="round" fill="none"/>
          <path d="M136 114 Q152 104 170 114" stroke="#1E1B18" stroke-width="4.5" stroke-linecap="round" fill="none"/>
          <!-- Open Expressive Mouth -->
          <ellipse cx="124" cy="190" rx="22" ry="16" fill="#7F1D1D" stroke="#111318" stroke-width="2.5"/>
          <path d="M106 184 L142 184" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round"/>
        </g>

        <!-- ELEMENT 3: <= 2-WORD YELLOW MICRO-TEXT STAMP -->
        <g transform="translate(26, 266) rotate(-3)">
          <rect x="0" y="0" width="234" height="54" rx="6" fill="#FFD400" stroke="#111318" stroke-width="3.5"/>
          <text x="117" y="37" text-anchor="middle" fill="#111318" font-size="27" font-weight="900" letter-spacing="0.02em">0 FOLLOWERS</text>
        </g>

        <!-- Numbered Blueprint Callout Badges -->
        <g>
          <rect x="412" y="14" width="212" height="28" rx="5" fill="#111318" stroke="#38BDF8" stroke-width="1.5"/>
          <text x="518" y="32" text-anchor="middle" fill="#7DD3FC" font-size="11.5" font-weight="800" font-family="{FONT_MONO}">1. EXPRESSIVE FACE CLOSE-UP</text>

          <rect x="26" y="14" width="234" height="28" rx="5" fill="#111318" stroke="#EF4444" stroke-width="1.5"/>
          <text x="143" y="32" text-anchor="middle" fill="#FCA5A5" font-size="11.5" font-weight="800" font-family="{FONT_MONO}">2. VISUAL CONTRAST PROOF</text>

          <rect x="272" y="306" width="218" height="26" rx="5" fill="#111318" stroke="#FFD400" stroke-width="1.5"/>
          <text x="381" y="323" text-anchor="middle" fill="#FFD400" font-size="11" font-weight="800" font-family="{FONT_MONO}">3. &lt;= 2-WORD YELLOW TEXT</text>
        </g>
      </svg>

      <!-- Mobile Title Bar -->
      <div class="mobile-bar">
        <div class="mobile-head mono">
          <span>MOBILE FEED TITLE BAR (TARGET &lt;= 45 CHARS / HARD CAP 50)</span>
          <span style="color:#16A34A">43 CHARS - PASS</span>
        </div>
        <div class="title-meter">
          <span>$0 to $500 SaaS in 48 Hours or I Pay $1,000</span>
          <span class="title-cut mono">CUTOFF @ 45-50c</span>
        </div>
      </div>
    </div>

    <!-- RIGHT: MINUTE-BY-MINUTE RETENTION CURVE SVG -->
    <div class="panel">
      <div class="panel-head">
        <div class="panel-title">MINUTE-BY-MINUTE AUDIENCE RETENTION CURVE (6:00 VIDEO)</div>
        <div class="panel-sub mono">GREEN/BLACK: MASTER SKILL · RED DASHED: BASELINE SLOP</div>
      </div>

      <svg viewBox="0 0 820 456" width="100%" height="456" xmlns="http://www.w3.org/2000/svg">
        <defs>
          <linearGradient id="mb-area" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stop-color="#16A34A" stop-opacity="0.22"/>
            <stop offset="100%" stop-color="#16A34A" stop-opacity="0.01"/>
          </linearGradient>
        </defs>

        <!-- Chart Plot Area: x=64..796 (732px), y=46..396 (350px) -->
        <!-- Horizontal Gridlines (100%, 80%, 60%, 40%, 20%, 0%) -->
        <line x1="64" y1="46" x2="796" y2="46" stroke="#E5E7EB" stroke-width="1"/>
        <line x1="64" y1="116" x2="796" y2="116" stroke="#E5E7EB" stroke-width="1"/>
        <line x1="64" y1="186" x2="796" y2="186" stroke="#E5E7EB" stroke-width="1"/>
        <line x1="64" y1="256" x2="796" y2="256" stroke="#E5E7EB" stroke-width="1"/>
        <line x1="64" y1="326" x2="796" y2="326" stroke="#E5E7EB" stroke-width="1"/>
        <line x1="64" y1="396" x2="796" y2="396" stroke="#111318" stroke-width="1.6"/>
        <line x1="64" y1="46" x2="64" y2="396" stroke="#111318" stroke-width="1.6"/>

        <!-- Y-Axis Labels -->
        <g font-family="{FONT_MONO}" font-size="11.5" fill="#4B5563" text-anchor="end">
          <text x="54" y="50">100%</text>
          <text x="54" y="120">80%</text>
          <text x="54" y="190">60%</text>
          <text x="54" y="260">40%</text>
          <text x="54" y="330">20%</text>
          <text x="54" y="400">0%</text>
        </g>

        <!-- Vertical 30-second Pattern Reset Ticks (Every 30s = 61px) -->
        <g stroke="#CBD5E1" stroke-dasharray="3 4" stroke-width="1">
          <line x1="125" y1="46" x2="125" y2="396"/>
          <line x1="186" y1="46" x2="186" y2="396"/>
          <line x1="247" y1="46" x2="247" y2="396"/>
          <line x1="308" y1="46" x2="308" y2="396"/>
          <line x1="369" y1="46" x2="369" y2="396"/>
          <line x1="430" y1="46" x2="430" y2="396"/>
          <line x1="491" y1="46" x2="491" y2="396"/>
          <line x1="552" y1="46" x2="552" y2="396"/>
          <line x1="613" y1="46" x2="613" y2="396"/>
          <line x1="674" y1="46" x2="674" y2="396"/>
          <line x1="735" y1="46" x2="735" y2="396"/>
        </g>

        <!-- Shaded Zone: 0:00-0:05 Click-to-Payoff Lock -->
        <rect x="64" y="46" width="24" height="350" fill="#FFD400" opacity="0.22"/>
        <!-- Shaded Zone: 48% Mid-Video Twist Spike -->
        <rect x="394" y="46" width="54" height="350" fill="#16A34A" opacity="0.10"/>
        <!-- Shaded Zone: Final Abrupt Climax Cut -->
        <rect x="756" y="46" width="40" height="350" fill="#111318" opacity="0.06"/>

        <!-- Baseline AI Script Curve (Red Dashed) -->
        <path d="M64 46 C78 142 96 206 135 232 C205 264 310 294 420 318 C520 334 620 344 688 352 C718 356 742 384 796 392"
              fill="none" stroke="#DC2626" stroke-width="2.6" stroke-dasharray="7 5"/>

        <!-- Master Retention Area & Curve -->
        <path d="M64 46 L76 90 C102 104 148 118 210 128 C278 136 338 144 396 150 C414 150 424 126 438 122 C464 126 520 144 590 152 C660 158 728 156 768 144 L796 154 L796 396 L64 396 Z"
              fill="url(#mb-area)"/>
        <path d="M64 46 L76 90 C102 104 148 118 210 128 C278 136 338 144 396 150 C414 150 424 126 438 122 C464 126 520 144 590 152 C660 158 728 156 768 144 L796 154"
              fill="none" stroke="#111318" stroke-width="3.6" stroke-linecap="round"/>

        <!-- Pattern Reset Dots on Master Curve -->
        <circle cx="125" cy="110" r="4.5" fill="#FFD400" stroke="#111318" stroke-width="2"/>
        <circle cx="186" cy="124" r="4.5" fill="#FFD400" stroke="#111318" stroke-width="2"/>
        <circle cx="247" cy="132" r="4.5" fill="#FFD400" stroke="#111318" stroke-width="2"/>
        <circle cx="308" cy="140" r="4.5" fill="#FFD400" stroke="#111318" stroke-width="2"/>
        <circle cx="369" cy="147" r="4.5" fill="#FFD400" stroke="#111318" stroke-width="2"/>
        <circle cx="438" cy="122" r="7" fill="#16A34A" stroke="#111318" stroke-width="2.5"/>
        <circle cx="491" cy="136" r="4.5" fill="#FFD400" stroke="#111318" stroke-width="2"/>
        <circle cx="552" cy="148" r="4.5" fill="#FFD400" stroke="#111318" stroke-width="2"/>
        <circle cx="613" cy="154" r="4.5" fill="#FFD400" stroke="#111318" stroke-width="2"/>
        <circle cx="674" cy="157" r="4.5" fill="#FFD400" stroke="#111318" stroke-width="2"/>
        <circle cx="768" cy="144" r="7" fill="#111318" stroke="#FFD400" stroke-width="2.5"/>

        <!-- Callout 1: 0:00-0:05 Click-to-Payoff Lock -->
        <line x1="76" y1="90" x2="104" y2="56" stroke="#111318" stroke-width="1.4"/>
        <rect x="104" y="34" width="232" height="44" rx="6" fill="#111318"/>
        <text x="116" y="52" fill="#FFD400" font-size="10.8" font-weight="800" font-family="{FONT_MONO}">0:00-0:05 CLICK-TO-PAYOFF LOCK</text>
        <text x="116" y="69" fill="#E2E8F0" font-size="10.5">Frame 1 mirrors thumb (87% hold)</text>

        <!-- Callout 2: <= 30s Pattern Resets -->
        <rect x="150" y="168" width="198" height="38" rx="6" fill="#FFFBEB" stroke="#D97706" stroke-width="1.4"/>
        <text x="162" y="184" fill="#92400E" font-size="10.8" font-weight="800" font-family="{FONT_MONO}">&lt;= 30s PATTERN RESETS</text>
        <text x="162" y="199" fill="#78350F" font-size="10.2">Angle / proof / stake shift</text>

        <!-- Callout 3: 48% Mid-Video Twist Spike -->
        <line x1="438" y1="115" x2="438" y2="82" stroke="#16A34A" stroke-width="1.6"/>
        <rect x="352" y="34" width="216" height="44" rx="6" fill="#16A34A"/>
        <text x="364" y="52" fill="#FFFFFF" font-size="11" font-weight="800" font-family="{FONT_MONO}">48% MID-VIDEO TWIST SPIKE</text>
        <text x="364" y="69" fill="#DCFCE7" font-size="10.5">Plan breaks -> stakes invert</text>

        <!-- Callout 4: Abrupt Climax Cut -->
        <line x1="768" y1="136" x2="736" y2="96" stroke="#111318" stroke-width="1.5"/>
        <rect x="594" y="52" width="200" height="44" rx="6" fill="#111318"/>
        <text x="606" y="70" fill="#FFD400" font-size="11" font-weight="800" font-family="{FONT_MONO}">ABRUPT CLIMAX CUT (69%)</text>
        <text x="606" y="87" fill="#E2E8F0" font-size="10.5">3-8s cut / binge bridge; 0 outro</text>

        <!-- Baseline Failure Annotations -->
        <rect x="116" y="264" width="218" height="36" rx="5" fill="#FEF2F2" stroke="#FCA5A5"/>
        <text x="126" y="280" fill="#B91C1C" font-size="10.5" font-weight="800" font-family="{FONT_MONO}">BASELINE DROP: "HEY GUYS..."</text>
        <text x="126" y="294" fill="#991B1B" font-size="10">-48% lost before premise starts</text>

        <rect x="530" y="344" width="218" height="36" rx="5" fill="#FEF2F2" stroke="#FCA5A5"/>
        <text x="540" y="360" fill="#B91C1C" font-size="10.5" font-weight="800" font-family="{FONT_MONO}">OUTRO DECAY CLIFF</text>
        <text x="540" y="374" fill="#991B1B" font-size="10">"In conclusion / subscribe" drop</text>

        <!-- X-Axis Timestamps -->
        <g font-family="{FONT_MONO}" font-size="11.5" fill="#374151" text-anchor="middle">
          <text x="64" y="418">0:00</text>
          <text x="186" y="418">1:00</text>
          <text x="308" y="418">2:00</text>
          <text x="430" y="418">3:00</text>
          <text x="552" y="418">4:00</text>
          <text x="674" y="418">5:00</text>
          <text x="796" y="418">6:00</text>
        </g>
        <text x="430" y="444" text-anchor="middle" fill="#6B7280" font-size="11" font-family="{FONT_MONO}">VIDEO RUNTIME (EVERY VERTICAL TICK = 30-SECOND PATTERN RESET WINDOW)</text>
      </svg>
    </div>
  </div>

  <!-- BOTTOM ROW: PACING SPECS | NESTED OPEN-LOOP DIAGRAM | BANNED LIST -->
  <div class="bottom-row">
    <!-- COL 1: PACING SPECS -->
    <div class="panel">
      <div>
        <div class="panel-head">
          <div class="panel-title">PACING &amp; FORMAT SPECS</div>
          <div class="panel-sub mono">VERIFIER TARGETS</div>
        </div>
        <div class="spec-grid">
          <div class="metric-box">
            <div class="metric-val mono">150-165</div>
            <div class="metric-lbl">Spoken WPM (zero dead air)</div>
          </div>
          <div class="metric-box">
            <div class="metric-val mono">&lt;= 30s</div>
            <div class="metric-lbl">Pattern reset cadence (cap 45s)</div>
          </div>
          <div class="metric-box">
            <div class="metric-val mono">0:00-0:05</div>
            <div class="metric-lbl">Click-to-Payoff match window</div>
          </div>
          <div class="metric-box">
            <div class="metric-val mono red">3-8s</div>
            <div class="metric-lbl">Abrupt cut after climax payoff</div>
          </div>
        </div>
      </div>

      <div class="two-col-mini">
        <div class="two-col-head mono">TWO-COLUMN SCRIPT FORMAT (REQUIRED)</div>
        <div class="two-col-row">
          <div>
            <strong style="color:#FFFFFF">COL 1: VISUAL / SFX</strong><br/>
            <span class="mono" style="color:#94A3B8">[0:00]</span> Frame 1 thumb match + live $1,000 check slam
          </div>
          <div>
            <strong style="color:#FFFFFF">COL 2: SPOKEN / ENERGY</strong><br/>
            "48 hours, $0 ads. Miss $500 and I sign this." <span class="mono" style="color:#FFD400">[HIGH]</span>
          </div>
        </div>
      </div>
    </div>

    <!-- COL 2: NESTED MACRO / MESO / MICRO OPEN-LOOP DIAGRAM -->
    <div class="panel">
      <div class="panel-head">
        <div class="panel-title">NESTED OPEN-LOOP ARCHITECTURE</div>
        <div class="panel-sub mono">OPEN NEXT LOOP BEFORE CLOSING</div>
      </div>
      <svg viewBox="0 0 546 286" width="100%" height="286" xmlns="http://www.w3.org/2000/svg">
        <!-- Timeline Spine -->
        <line x1="12" y1="24" x2="534" y2="24" stroke="#CBD5E1" stroke-width="1.5"/>
        <g font-family="{FONT_MONO}" font-size="10" fill="#6B7280">
          <text x="12" y="16">0:05</text>
          <text x="144" y="16">1:30</text>
          <text x="272" y="16">3:00 (TWIST)</text>
          <text x="410" y="16">4:45</text>
          <text x="506" y="16">5:55</text>
        </g>

        <!-- MACRO LOOP -->
        <text x="12" y="54" fill="#111318" font-size="11" font-weight="800" font-family="{FONT_MONO}">MACRO LOOP (ENTIRE VIDEO STAKE)</text>
        <rect x="12" y="64" width="522" height="36" rx="6" fill="#111318"/>
        <text x="26" y="86" fill="#FFD400" font-size="12" font-weight="800">[OPEN] Hit $500 in 48h or pay $1,000?</text>
        <rect x="444" y="70" width="82" height="24" rx="4" fill="#16A34A"/>
        <text x="485" y="86" text-anchor="middle" fill="#FFFFFF" font-size="10.5" font-weight="800" font-family="{FONT_MONO}">[PAYOFF]</text>

        <!-- MESO LOOPS -->
        <text x="12" y="122" fill="#111318" font-size="11" font-weight="800" font-family="{FONT_MONO}">MESO LOOPS (ACT ESCALATIONS &amp; REVERSAL)</text>
        <rect x="12" y="130" width="166" height="28" rx="5" fill="#E0F2FE" stroke="#0284C7" stroke-width="1.4"/>
        <text x="22" y="148" fill="#0369A1" font-size="10.8" font-weight="700">Act 1: Can MVP ship?</text>

        <rect x="352" y="130" width="182" height="28" rx="5" fill="#DCFCE7" stroke="#16A34A" stroke-width="1.4"/>
        <text x="362" y="148" fill="#166534" font-size="10.8" font-weight="700">Act 3: Final 6h sprint</text>

        <rect x="158" y="164" width="212" height="28" rx="5" fill="#FEF3C7" stroke="#D97706" stroke-width="1.4"/>
        <text x="168" y="182" fill="#92400E" font-size="10.8" font-weight="700">Act 2: Launch flops -> Twist</text>

        <!-- MICRO LOOPS -->
        <text x="12" y="212" fill="#111318" font-size="11" font-weight="800" font-family="{FONT_MONO}">MICRO LOOPS (20-30s OVERLAPPING BEAT HOOKS)</text>
        <rect x="12" y="220" width="102" height="22" rx="4" fill="#F1F5F9" stroke="#64748B"/>
        <text x="63" y="235" text-anchor="middle" fill="#1E293B" font-size="9.8" font-weight="700">Proof #1</text>

        <rect x="200" y="220" width="112" height="22" rx="4" fill="#F1F5F9" stroke="#64748B"/>
        <text x="256" y="235" text-anchor="middle" fill="#1E293B" font-size="9.8" font-weight="700">First $19 sale</text>

        <rect x="410" y="220" width="124" height="22" rx="4" fill="#111318"/>
        <text x="472" y="235" text-anchor="middle" fill="#FFD400" font-size="9.8" font-weight="800">Final Stripe count</text>

        <rect x="98" y="246" width="112" height="22" rx="4" fill="#F1F5F9" stroke="#64748B"/>
        <text x="154" y="261" text-anchor="middle" fill="#1E293B" font-size="9.8" font-weight="700">Server crash</text>

        <rect x="302" y="246" width="118" height="22" rx="4" fill="#FEF2F2" stroke="#DC2626"/>
        <text x="361" y="261" text-anchor="middle" fill="#991B1B" font-size="9.8" font-weight="700">Refund setback</text>

        <text x="12" y="282" fill="#4B5563" font-size="10" font-family="{FONT_MONO}">OVERLAP RULE: NEVER CLOSE ALL LOOPS AT ONCE UNTIL CLIMAX</text>
      </svg>
    </div>

    <!-- COL 3: BANNED INTRO / OUTRO RED LIST -->
    <div class="panel">
      <div class="panel-head">
        <div class="panel-title" style="color:#B91C1C">BANNED INTRO / OUTRO LIST</div>
        <div class="panel-sub mono">INSTANT DROP TRIGGERS</div>
      </div>
      <div class="ban-list">
        <div class="ban-item">
          <div class="ban-x">X</div>
          <div><strong>"Hey guys, welcome back..."</strong> burns the highest-drop 0:00-0:05 window.</div>
        </div>
        <div class="ban-item">
          <div class="ban-x">X</div>
          <div><strong>Logo stings &amp; 30s backstory</strong> delay click-to-payoff confirmation.</div>
        </div>
        <div class="ban-item">
          <div class="ban-x">X</div>
          <div><strong>Redundant screen narration</strong> ("As you can see, I am clicking...").</div>
        </div>
        <div class="ban-item">
          <div class="ban-x">X</div>
          <div><strong>Flat checklists</strong> ("First... Second... Third...") with zero escalation.</div>
        </div>
        <div class="ban-item">
          <div class="ban-x">X</div>
          <div><strong>"So in conclusion / thanks for watching / hit the bell"</strong> triggers cliff exit.</div>
        </div>
        <div class="ban-item">
          <div class="ban-x">X</div>
          <div><strong>Repeating title words</strong> verbatim inside thumbnail micro-text.</div>
        </div>
      </div>
    </div>
  </div>
</body>
</html>"""


# ---------------------------------------------------------------------------
# 3. STEVE JOBS KEYNOTE REFERENCE SHEET
# ---------------------------------------------------------------------------
def build_jobs_html() -> str:
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<style>
{BASE_RESET}
body {{
  background: #F5F6F8;
  color: #141518;
  padding: 20px 24px 18px 24px;
  display: flex;
  flex-direction: column;
  gap: 15px;
}}
.topbar {{
  height: 46px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  border-bottom: 1px solid rgba(20,21,24,0.12);
  padding-bottom: 10px;
}}
.topbar-title {{
  font-size: 18px;
  font-weight: 800;
  letter-spacing: -0.01em;
  color: #141518;
}}
.topbar-title span {{ color: #0071E3; }}
.topbar-meta {{
  display: flex;
  gap: 10px;
  align-items: center;
  font-size: 11.5px;
  color: #525866;
}}
.pill-blue {{
  background: rgba(0,113,227,0.10);
  color: #0071E3;
  border: 1px solid rgba(0,113,227,0.28);
  padding: 4px 10px;
  border-radius: 999px;
  font-weight: 700;
}}
.stage-section {{
  height: 492px;
  background: #FFFFFF;
  border: 1px solid rgba(20,21,24,0.08);
  border-radius: 14px;
  padding: 16px 18px 14px 18px;
  box-shadow: 0 8px 24px rgba(15,23,42,0.05);
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}}
.sec-head {{
  display: flex;
  justify-content: space-between;
  align-items: center;
}}
.sec-title {{
  font-size: 12.5px;
  font-weight: 800;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  color: #141518;
}}
.sec-sub {{
  font-size: 11px;
  color: #64748B;
}}
.slides-strip {{
  display: grid;
  grid-template-columns: repeat(5, 1fr);
  gap: 14px;
  align-items: start;
}}
.slide-col {{
  display: flex;
  flex-direction: column;
  gap: 9px;
}}
.slide-frame {{
  width: 100%;
  aspect-ratio: 16 / 9;
  border-radius: 9px;
  overflow: hidden;
  border: 1px solid rgba(20,21,24,0.14);
  box-shadow: 0 10px 22px rgba(11,12,16,0.12);
}}
.slide-frame svg {{
  width: 100%;
  height: 100%;
  display: block;
}}
.slide-caption {{
  background: #F8FAFC;
  border: 1px solid rgba(20,21,24,0.08);
  border-radius: 8px;
  padding: 10px 11px;
  min-height: 112px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}}
.stage-tag {{
  display: inline-block;
  font-size: 9.8px;
  font-weight: 700;
  padding: 2px 7px;
  border-radius: 4px;
  margin-bottom: 5px;
}}
.stage-tag.dark {{ background: #0B0C10; color: #F8FAFC; }}
.stage-tag.light {{ background: #E9ECEF; color: #141518; }}
.slide-arch {{
  font-size: 12.5px;
  font-weight: 800;
  color: #141518;
  margin-bottom: 3px;
}}
.slide-note {{
  font-size: 11px;
  color: #525866;
  line-height: 1.35;
}}
.slide-wc {{
  margin-top: 6px;
  font-size: 10px;
  color: #0071E3;
  font-weight: 700;
}}
.rhythm-bar {{
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 10px 14px;
  border-radius: 8px;
  background: #F5F6F8;
  font-size: 11.2px;
  color: #334155;
}}
.bottom-grid {{
  flex: 1;
  display: grid;
  grid-template-columns: 1.02fr 0.96fr 1.02fr;
  gap: 15px;
  min-height: 0;
}}
.card {{
  background: #FFFFFF;
  border: 1px solid rgba(20,21,24,0.08);
  border-radius: 14px;
  padding: 16px 18px;
  box-shadow: 0 8px 24px rgba(15,23,42,0.04);
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}}
.type-row {{
  display: flex;
  align-items: baseline;
  justify-content: space-between;
  padding: 7px 0;
  border-bottom: 1px solid #EEF0F4;
}}
.type-row:last-child {{ border-bottom: none; }}
.ratio-bar {{
  height: 44px;
  border-radius: 9px;
  overflow: hidden;
  display: flex;
  border: 1px solid rgba(20,21,24,0.12);
  margin: 10px 0 12px 0;
}}
.r-60 {{
  width: 60%;
  background: #F5F6F8;
  color: #141518;
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: 800;
  font-size: 13px;
  border-right: 1px solid rgba(20,21,24,0.12);
}}
.r-30 {{
  width: 30%;
  background: linear-gradient(90deg, #FFFFFF 50%, #141518 50%);
  color: #FFFFFF;
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: 800;
  font-size: 12px;
  position: relative;
}}
.r-10 {{
  width: 10%;
  background: #0071E3;
  color: #FFFFFF;
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: 800;
  font-size: 12px;
}}
.swatch-list {{
  display: flex;
  flex-direction: column;
  gap: 8px;
}}
.sw-row {{
  display: flex;
  align-items: center;
  justify-content: space-between;
  font-size: 11.5px;
  padding: 7px 10px;
  border-radius: 7px;
  background: #F8FAFC;
  border: 1px solid #EBEEF2;
}}
.sw-left {{
  display: flex;
  align-items: center;
  gap: 9px;
  font-weight: 700;
  color: #141518;
}}
.sw-chip {{
  width: 18px;
  height: 18px;
  border-radius: 4px;
  border: 1px solid rgba(20,21,24,0.16);
}}
</style>
</head>
<body>
  <div class="topbar">
    <div class="topbar-title">STEVE JOBS KEYNOTE &amp; STAGE LIGHTING REFERENCE SHEET <span>(UNOFFICIAL)</span></div>
    <div class="topbar-meta mono">
      <span>MASTER-SOULS / STEVE-JOBS-KEYNOTE</span>
      <span class="pill-blue">1 SLIDE = 1 MESSAGE · 55%+ SVG CENTERPIECE</span>
    </div>
  </div>

  <!-- TOP SHOWCASE: 5-SLIDE ALTERNATING STAGE LIGHTING STRIP -->
  <div class="stage-section">
    <div class="sec-head">
      <div class="sec-title">5-SLIDE ALTERNATING STAGE LIGHTING STRIP (16:9 VECTOR DECK ARC)</div>
      <div class="sec-sub mono">DARK OBSIDIAN #0B0C10 &lt;-&gt; LIGHT EDITORIAL #F5F6F8 · ZERO CONSECUTIVE FLAT SLIDES</div>
    </div>

    <div class="slides-strip">
      <!-- SLIDE 1: DARK OBSIDIAN -->
      <div class="slide-col">
        <div class="slide-frame">
          <svg viewBox="0 0 320 180" xmlns="http://www.w3.org/2000/svg">
            <defs>
              <radialGradient id="j-spot1" cx="50%" cy="46%" r="54%">
                <stop offset="0%" stop-color="#1E293B" stop-opacity="0.72"/>
                <stop offset="100%" stop-color="#0B0C10" stop-opacity="1"/>
              </radialGradient>
            </defs>
            <rect width="320" height="180" fill="url(#j-spot1)"/>
            <rect x="136" y="48" width="48" height="3" rx="1.5" fill="#0071E3"/>
            <text x="160" y="96" text-anchor="middle" fill="#FFFFFF" font-size="30" font-weight="800" letter-spacing="-0.03em">One Device.</text>
            <text x="160" y="122" text-anchor="middle" fill="#94A3B8" font-size="10.5">Three breakthroughs in your pocket.</text>
            <text x="160" y="160" text-anchor="middle" fill="#475569" font-size="8" font-family="{FONT_MONO}">01 / OPENING REVEAL</text>
          </svg>
        </div>
        <div class="slide-caption">
          <div>
            <span class="stage-tag dark mono">DARK #0B0C10</span>
            <div class="slide-arch">1. Title Reveal</div>
            <div class="slide-note">Radial spotlight, stark centered claim, zero feature lists.</div>
          </div>
          <div class="slide-wc mono">Budget: 8-15 words</div>
        </div>
      </div>

      <!-- SLIDE 2: LIGHT EDITORIAL -->
      <div class="slide-col">
        <div class="slide-frame">
          <svg viewBox="0 0 320 180" xmlns="http://www.w3.org/2000/svg">
            <rect width="320" height="180" fill="#F5F6F8"/>
            <text x="18" y="30" fill="#141518" font-size="14" font-weight="800" letter-spacing="-0.02em">Status quo wastes 14s per query.</text>
            <!-- 60% Proportional Bar Visual -->
            <rect x="18" y="46" width="284" height="106" rx="8" fill="#FFFFFF" stroke="rgba(20,21,24,0.08)"/>
            <text x="30" y="68" fill="#64748B" font-size="8.5" font-weight="700">LEGACY CLOUD</text>
            <rect x="30" y="75" width="224" height="18" rx="4" fill="#CBD5E1"/>
            <text x="260" y="88" fill="#475569" font-size="9" font-weight="800" font-family="{FONT_MONO}">14.2s</text>

            <text x="30" y="114" fill="#0071E3" font-size="8.5" font-weight="800">LOCAL ENGINE</text>
            <rect x="30" y="121" width="14" height="18" rx="4" fill="#0071E3"/>
            <text x="50" y="134" fill="#0071E3" font-size="10" font-weight="800" font-family="{FONT_MONO}">0.3s</text>

            <line x1="126" y1="60" x2="126" y2="144" stroke="#0071E3" stroke-dasharray="3 2" stroke-width="1"/>
            <text x="132" y="136" fill="#0071E3" font-size="7.5" font-weight="700" font-family="{FONT_MONO}">HUMAN BLINK (0.4s)</text>
            <text x="18" y="168" fill="#64748B" font-size="8.5">Antagonist framed before introducing the product.</text>
          </svg>
        </div>
        <div class="slide-caption">
          <div>
            <span class="stage-tag light mono">LIGHT #F5F6F8</span>
            <div class="slide-arch">2. Villain Tension</div>
            <div class="slide-note">Proportional SVG contrast bar exposes the broken status quo.</div>
          </div>
          <div class="slide-wc mono">Budget: 20-35 words</div>
        </div>
      </div>

      <!-- SLIDE 3: DARK OBSIDIAN COLOSSAL STAT -->
      <div class="slide-col">
        <div class="slide-frame">
          <svg viewBox="0 0 320 180" xmlns="http://www.w3.org/2000/svg">
            <defs>
              <radialGradient id="j-spot3" cx="50%" cy="50%" r="50%">
                <stop offset="0%" stop-color="#0071E3" stop-opacity="0.28"/>
                <stop offset="60%" stop-color="#0B0C10" stop-opacity="0.96"/>
                <stop offset="100%" stop-color="#0B0C10" stop-opacity="1"/>
              </radialGradient>
            </defs>
            <rect width="320" height="180" fill="url(#j-spot3)"/>
            <text x="160" y="106" text-anchor="middle" fill="#FFFFFF" font-size="62" font-weight="900" letter-spacing="-0.04em" font-family="{FONT_SANS}">0.3s</text>
            <text x="160" y="134" text-anchor="middle" fill="#93C5FD" font-size="11" font-weight="600">Faster than a human blink.</text>
            <text x="160" y="160" text-anchor="middle" fill="#475569" font-size="8" font-family="{FONT_MONO}">HUMAN-SCALE TRANSLATION</text>
          </svg>
        </div>
        <div class="slide-caption">
          <div>
            <span class="stage-tag dark mono">DARK #0B0C10</span>
            <div class="slide-arch">3. Colossal Metric</div>
            <div class="slide-note">Giant 120px hero stat translated into lived human reality.</div>
          </div>
          <div class="slide-wc mono">Budget: 10-18 words</div>
        </div>
      </div>

      <!-- SLIDE 4: LIGHT BENTO ARCHITECTURE (65% SVG CENTERPIECE) -->
      <div class="slide-col">
        <div class="slide-frame">
          <svg viewBox="0 0 320 180" xmlns="http://www.w3.org/2000/svg">
            <rect width="320" height="180" fill="#F5F6F8"/>
            <text x="14" y="24" fill="#141518" font-size="12.5" font-weight="800">Zero-cloud private pipeline.</text>
            <!-- Left 65% Bespoke SVG Architecture Tile -->
            <rect x="14" y="34" width="194" height="134" rx="8" fill="#FFFFFF" stroke="rgba(20,21,24,0.08)"/>
            <text x="24" y="50" fill="#64748B" font-size="7.5" font-weight="700" font-family="{FONT_MONO}">65% BESPOKE SVG CENTERPIECE</text>
            <!-- Pipeline nodes -->
            <rect x="24" y="64" width="44" height="44" rx="6" fill="#F5F6F8" stroke="#CBD5E1"/>
            <path d="M32 86 L38 78 L44 92 L50 80 L58 86" stroke="#0071E3" stroke-width="2" fill="none"/>
            <line x1="68" y1="86" x2="86" y2="86" stroke="#0071E3" stroke-width="2"/>
            <rect x="86" y="64" width="48" height="44" rx="6" fill="#0B0C10"/>
            <text x="110" y="89" text-anchor="middle" fill="#FFFFFF" font-size="8.5" font-weight="700" font-family="{FONT_MONO}">NPU</text>
            <line x1="134" y1="86" x2="152" y2="86" stroke="#0071E3" stroke-width="2"/>
            <rect x="152" y="64" width="46" height="44" rx="6" fill="#EFF6FF" stroke="#0071E3"/>
            <text x="175" y="89" text-anchor="middle" fill="#0071E3" font-size="8.5" font-weight="800">DOC</text>
            <!-- Boundary line -->
            <line x1="24" y1="126" x2="198" y2="126" stroke="#0071E3" stroke-dasharray="3 2"/>
            <text x="110" y="142" text-anchor="middle" fill="#475569" font-size="7.5" font-family="{FONT_MONO}">ON-DEVICE SECURITY BOUNDARY</text>

            <!-- Right 35% Stacked: Dark Anchor Tile + White Proof Tile -->
            <rect x="216" y="34" width="90" height="64" rx="8" fill="#0B0C10"/>
            <text x="226" y="66" fill="#FFFFFF" font-size="22" font-weight="900">100%</text>
            <text x="226" y="84" fill="#94A3B8" font-size="8">Offline local</text>

            <rect x="216" y="104" width="90" height="64" rx="8" fill="#FFFFFF" stroke="rgba(20,21,24,0.08)"/>
            <text x="226" y="132" fill="#0071E3" font-size="18" font-weight="900">0 B</text>
            <text x="226" y="150" fill="#525866" font-size="8">Cloud egress</text>
          </svg>
        </div>
        <div class="slide-caption">
          <div>
            <span class="stage-tag light mono">LIGHT BENTO</span>
            <div class="slide-arch">4. Bento Architecture</div>
            <div class="slide-note">65% SVG diagram + 1 dark anchor stat tile + 1 crisp proof tile.</div>
          </div>
          <div class="slide-wc mono">Budget: 30-50 words</div>
        </div>
      </div>

      <!-- SLIDE 5: DARK CLOSING -->
      <div class="slide-col">
        <div class="slide-frame">
          <svg viewBox="0 0 320 180" xmlns="http://www.w3.org/2000/svg">
            <defs>
              <radialGradient id="j-spot5" cx="50%" cy="44%" r="52%">
                <stop offset="0%" stop-color="#1E293B" stop-opacity="0.65"/>
                <stop offset="100%" stop-color="#0B0C10" stop-opacity="1"/>
              </radialGradient>
            </defs>
            <rect width="320" height="180" fill="url(#j-spot5)"/>
            <circle cx="160" cy="64" r="18" fill="none" stroke="#0071E3" stroke-width="2.5"/>
            <circle cx="160" cy="64" r="6" fill="#FFFFFF"/>
            <text x="160" y="116" text-anchor="middle" fill="#FFFFFF" font-size="22" font-weight="800" letter-spacing="-0.02em">Available Today.</text>
            <text x="160" y="138" text-anchor="middle" fill="#94A3B8" font-size="9.5">One unforgettable takeaway.</text>
          </svg>
        </div>
        <div class="slide-caption">
          <div>
            <span class="stage-tag dark mono">DARK #0B0C10</span>
            <div class="slide-arch">5. Closing / Climax</div>
            <div class="slide-note">Dramatic stage exit or "One More Thing" reveal with zero clutter.</div>
          </div>
          <div class="slide-wc mono">Budget: 8-16 words</div>
        </div>
      </div>
    </div>

    <div class="rhythm-bar mono">
      <span><strong>THREE-ACT ARC:</strong> 1. HOOK (DARK) -> 2. VILLAIN (LIGHT) -> 3. HERO METRIC (DARK) -> 4. SYSTEM PROOF (LIGHT) -> 5. CLOSING (DARK)</span>
      <span style="color:#0071E3;font-weight:700">1280x720 @page PDF · &gt;= 48px PADDING</span>
    </div>
  </div>

  <!-- BOTTOM 3 COLUMNS -->
  <div class="bottom-grid">
    <!-- COL 1: TYPOGRAPHIC SCALE + WORD BUDGET -->
    <div class="card">
      <div>
        <div class="sec-head" style="margin-bottom:8px">
          <div class="sec-title">TYPOGRAPHIC SCALE &amp; WORD BUDGET</div>
          <div class="sec-sub mono">BIG / MED / SMALL</div>
        </div>
        <div class="type-row">
          <div>
            <div style="font-size:36px;font-weight:900;letter-spacing:-0.04em;line-height:1">120px</div>
            <div style="font-size:10.5px;color:#64748B">Giant Hero Stat</div>
          </div>
          <div class="mono" style="font-size:11.5px;color:#0071E3;font-weight:700">88-140px · 900</div>
        </div>
        <div class="type-row">
          <div>
            <div style="font-size:21px;font-weight:800;letter-spacing:-0.02em;line-height:1.1">Slide Title</div>
            <div style="font-size:10.5px;color:#64748B">3 to 7 words max</div>
          </div>
          <div class="mono" style="font-size:11.5px;color:#141518;font-weight:700">48-64px · 700</div>
        </div>
        <div class="type-row">
          <div>
            <div style="font-size:13.5px;font-weight:500;color:#475569">Whisper Caption (1 line max)</div>
          </div>
          <div class="mono" style="font-size:11.5px;color:#64748B;font-weight:700">&lt;= 20px · 400</div>
        </div>
      </div>

      <!-- Word Budget Meter -->
      <div style="background:#F8FAFC;border:1px solid #E2E8F0;border-radius:9px;padding:10px 12px">
        <div style="display:flex;justify-content:space-between;font-size:10.5px;font-weight:700;margin-bottom:6px" class="mono">
          <span>SLIDE WORD BUDGET</span>
          <span style="color:#DC2626">HARD CAP: 65w · &lt;= 4 BULLETS</span>
        </div>
        <svg viewBox="0 0 440 34" width="100%" height="34" xmlns="http://www.w3.org/2000/svg">
          <rect x="0" y="6" width="440" height="14" rx="7" fill="#E2E8F0"/>
          <rect x="52" y="6" width="234" height="14" rx="7" fill="#0071E3"/>
          <rect x="336" y="6" width="104" height="14" rx="7" fill="#FECACA"/>
          <line x1="336" y1="0" x2="336" y2="26" stroke="#DC2626" stroke-width="2.2"/>
          <text x="168" y="16.5" text-anchor="middle" fill="#FFFFFF" font-size="9.5" font-weight="800" font-family="{FONT_MONO}">TARGET: 15-55 WORDS</text>
          <text x="388" y="16.5" text-anchor="middle" fill="#991B1B" font-size="9" font-weight="800" font-family="{FONT_MONO}">FAIL &gt; 65w</text>
        </svg>
      </div>
    </div>

    <!-- COL 2: 60:30:10 COLOR RATIO BAR -->
    <div class="card">
      <div>
        <div class="sec-head">
          <div class="sec-title">60 : 30 : 10 COLOR RATIO</div>
          <div class="sec-sub mono">SINGLE ACCENT RULE</div>
        </div>
        <div class="ratio-bar mono">
          <div class="r-60">60% CANVAS</div>
          <div class="r-30"><span style="background:rgba(11,12,16,0.75);padding:2px 6px;border-radius:4px">30%</span></div>
          <div class="r-10">10%</div>
        </div>
        <div class="swatch-list">
          <div class="sw-row">
            <div class="sw-left"><span class="sw-chip" style="background:#F5F6F8"></span>60% Stage Canvas</div>
            <span class="mono" style="color:#475569">#F5F6F8 / #0B0C10</span>
          </div>
          <div class="sw-row">
            <div class="sw-left"><span class="sw-chip" style="background:#FFFFFF"></span>30% Surfaces &amp; Dark Anchor</div>
            <span class="mono" style="color:#475569">#FFFFFF + #141518</span>
          </div>
          <div class="sw-row" style="border-color:rgba(0,113,227,0.35);background:#EFF6FF">
            <div class="sw-left" style="color:#0071E3"><span class="sw-chip" style="background:#0071E3"></span>&lt;= 10% Focal Signal</div>
            <span class="mono" style="color:#0071E3;font-weight:700">#0071E3 ONLY</span>
          </div>
        </div>
      </div>
      <div class="mono" style="font-size:9.8px;color:#475569;padding-top:8px;border-top:1px solid #EEF0F4">
        RULE OF THREE: GROUP PILLARS IN 3s · ZERO RAINBOW PILLS · ZERO NEON MESH
      </div>
    </div>

    <!-- COL 3: BANNED TINY-ICON FILLER VS BESPOKE CENTERPIECE -->
    <div class="card">
      <div class="sec-head" style="margin-bottom:8px">
        <div class="sec-title">ANTI-SLOP VISUAL COMPARISON</div>
        <div class="sec-sub mono">55%+ FOCAL RULE</div>
      </div>
      <svg viewBox="0 0 468 264" width="100%" height="264" xmlns="http://www.w3.org/2000/svg">
        <!-- LEFT: BANNED TINY-ICON FILLER -->
        <rect x="0" y="0" width="222" height="262" rx="10" fill="#FEF2F2" stroke="#FCA5A5" stroke-width="1.5"/>
        <rect x="12" y="12" width="198" height="24" rx="5" fill="#DC2626"/>
        <text x="111" y="28" text-anchor="middle" fill="#FFFFFF" font-size="10.5" font-weight="800" font-family="{FONT_MONO}">X BANNED: TINY-ICON FILLER</text>

        <!-- 3 Hollow Bento Cards with border-left slop -->
        <g transform="translate(14, 48)">
          <rect x="0" y="0" width="194" height="48" rx="6" fill="#FFFFFF" stroke="#E5E7EB"/>
          <rect x="0" y="0" width="5" height="48" rx="2" fill="#8B5CF6"/>
          <circle cx="24" cy="24" r="10" fill="#EDE9FE"/>
          <text x="44" y="22" fill="#1F2937" font-size="11" font-weight="700">Fast Speed</text>
          <text x="44" y="36" fill="#9CA3AF" font-size="9">Generic 2-word filler</text>

          <rect x="0" y="58" width="194" height="48" rx="6" fill="#FFFFFF" stroke="#E5E7EB"/>
          <rect x="0" y="58" width="5" height="48" rx="2" fill="#10B981"/>
          <circle cx="24" cy="82" r="10" fill="#D1FAE5"/>
          <text x="44" y="80" fill="#1F2937" font-size="11" font-weight="700">Very Secure</text>
          <text x="44" y="94" fill="#9CA3AF" font-size="9">Tiny 24px icon waste</text>

          <rect x="0" y="116" width="194" height="48" rx="6" fill="#FFFFFF" stroke="#E5E7EB"/>
          <rect x="0" y="116" width="5" height="48" rx="2" fill="#F59E0B"/>
          <circle cx="24" cy="140" r="10" fill="#FEF3C7"/>
          <text x="44" y="138" fill="#1F2937" font-size="11" font-weight="700">Easy Scale</text>
          <text x="44" y="152" fill="#9CA3AF" font-size="9">Thick border-left slop</text>
        </g>
        <text x="111" y="234" text-anchor="middle" fill="#991B1B" font-size="10.5" font-weight="700">Hollow canvas, zero visual proof,</text>
        <text x="111" y="249" text-anchor="middle" fill="#991B1B" font-size="10.5" font-weight="700">competing rainbow accents.</text>

        <!-- RIGHT: MASTER 65% BESPOKE CENTERPIECE -->
        <rect x="242" y="0" width="226" height="262" rx="10" fill="#F8FAFC" stroke="#0071E3" stroke-width="1.6"/>
        <rect x="254" y="12" width="202" height="24" rx="5" fill="#0071E3"/>
        <text x="355" y="28" text-anchor="middle" fill="#FFFFFF" font-size="10.5" font-weight="800" font-family="{FONT_MONO}">PASS: 65% SVG CENTERPIECE</text>

        <g transform="translate(256, 48)">
          <!-- Large Bespoke Diagram Surface -->
          <rect x="0" y="0" width="130" height="164" rx="7" fill="#FFFFFF" stroke="rgba(20,21,24,0.12)"/>
          <text x="10" y="18" fill="#0071E3" font-size="8.5" font-weight="800" font-family="{FONT_MONO}">SYSTEM FLOW</text>
          <rect x="14" y="30" width="102" height="28" rx="5" fill="#F5F6F8" stroke="#CBD5E1"/>
          <text x="65" y="48" text-anchor="middle" fill="#141518" font-size="9.5" font-weight="700">Raw Signal</text>
          <line x1="65" y1="58" x2="65" y2="74" stroke="#0071E3" stroke-width="2"/>
          <rect x="14" y="74" width="102" height="32" rx="5" fill="#0B0C10"/>
          <text x="65" y="94" text-anchor="middle" fill="#FFFFFF" font-size="9.5" font-weight="700">Local Engine</text>
          <line x1="65" y1="106" x2="65" y2="122" stroke="#0071E3" stroke-width="2"/>
          <rect x="14" y="122" width="102" height="28" rx="5" fill="#EFF6FF" stroke="#0071E3"/>
          <text x="65" y="140" text-anchor="middle" fill="#0071E3" font-size="9.5" font-weight="800">0.3s Output</text>

          <!-- Right Anchor + Proof -->
          <rect x="138" y="0" width="60" height="84" rx="7" fill="#0B0C10"/>
          <text x="168" y="44" text-anchor="middle" fill="#FFFFFF" font-size="18" font-weight="900">65%</text>
          <text x="168" y="62" text-anchor="middle" fill="#94A3B8" font-size="8">Canvas</text>

          <rect x="138" y="92" width="60" height="72" rx="7" fill="#FFFFFF" stroke="rgba(20,21,24,0.12)"/>
          <text x="168" y="128" text-anchor="middle" fill="#0071E3" font-size="16" font-weight="900">1</text>
          <text x="168" y="146" text-anchor="middle" fill="#525866" font-size="8">Accent</text>
        </g>
        <text x="355" y="234" text-anchor="middle" fill="#141518" font-size="10.5" font-weight="700">Single bespoke diagram proves</text>
        <text x="355" y="249" text-anchor="middle" fill="#141518" font-size="10.5" font-weight="700">the claim in under 3 seconds.</text>
      </svg>
    </div>
  </div>
</body>
</html>"""


# ---------------------------------------------------------------------------
# 4. MCKINSEY DECK REFERENCE SHEET
# ---------------------------------------------------------------------------
def build_mckinsey_html() -> str:
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<style>
{BASE_RESET}
body {{
  background: #F3F4F6;
  color: #111827;
  padding: 20px 24px 18px 24px;
  display: flex;
  flex-direction: column;
  gap: 14px;
}}
.topbar {{
  height: 46px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  border-bottom: 2px solid #0B3D91;
  padding-bottom: 10px;
}}
.topbar-title {{
  font-size: 18px;
  font-weight: 800;
  letter-spacing: 0.02em;
  color: #111827;
}}
.topbar-title span {{ color: #0B3D91; }}
.topbar-meta {{
  display: flex;
  gap: 10px;
  align-items: center;
  font-size: 11.5px;
  color: #4B5563;
}}
.navy-tag {{
  background: #0B3D91;
  color: #FFFFFF;
  padding: 4px 10px;
  border-radius: 3px;
  font-weight: 700;
}}
.blueprint-wrap {{
  height: 544px;
  background: #FFFFFF;
  border: 1px solid #D1D5DB;
  border-radius: 6px;
  padding: 14px 18px;
  display: grid;
  grid-template-columns: 1fr 292px;
  gap: 18px;
}}
.slide-blueprint {{
  border: 1.5px solid #111827;
  background: #FFFFFF;
  display: flex;
  flex-direction: column;
  height: 100%;
  position: relative;
}}
/* Exact Proportional Zones inside the 16:9 Exhibit Blueprint */
.z-title {{
  height: 14%;
  padding: 10px 18px 8px 18px;
  border-bottom: 1.5px solid #111827;
  display: flex;
  flex-direction: column;
  justify-content: center;
  background: #FFFFFF;
}}
.z-title-txt {{
  font-size: 15.5px;
  font-weight: 800;
  color: #111827;
  line-height: 1.24;
  letter-spacing: -0.01em;
}}
.z-hero {{
  height: 10%;
  padding: 0 18px;
  display: grid;
  grid-template-columns: 1.08fr 0.92fr;
  gap: 18px;
  align-items: center;
  border-bottom: 1px solid #E5E7EB;
  background: #F9FAFB;
}}
.hero-item {{
  display: flex;
  align-items: baseline;
  gap: 10px;
}}
.hero-num {{
  font-size: 24px;
  font-weight: 900;
  color: #0B3D91;
  letter-spacing: -0.02em;
}}
.hero-cap {{
  font-size: 11px;
  color: #374151;
  font-weight: 600;
}}
.z-exhibits {{
  height: 56%;
  padding: 10px 18px 6px 18px;
  display: grid;
  grid-template-columns: 1.08fr 0.92fr;
  gap: 18px;
  min-height: 0;
}}
.ex-box {{
  display: flex;
  flex-direction: column;
}}
.ex-head {{
  font-size: 11px;
  font-weight: 800;
  color: #111827;
  margin-bottom: 4px;
  display: flex;
  justify-content: space-between;
}}
.ex-head span {{ color: #6B7280; font-weight: 500; }}
.z-sowhat {{
  height: 12%;
  padding: 6px 18px;
  border-top: 1px solid #D1D5DB;
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  background: #FFFFFF;
}}
.sw-col {{
  padding: 2px 12px;
  border-right: 1px solid #E5E7EB;
  display: flex;
  flex-direction: column;
  justify-content: center;
}}
.sw-col:first-child {{ padding-left: 0; }}
.sw-col:last-child {{ border-right: none; padding-right: 0; }}
.sw-h {{
  font-size: 10.5px;
  font-weight: 800;
  color: #0B3D91;
  margin-bottom: 2px;
}}
.sw-p {{
  font-size: 10.2px;
  color: #374151;
  line-height: 1.25;
}}
.z-footer {{
  height: 8%;
  padding: 0 18px;
  border-top: 1px solid #E5E7EB;
  display: flex;
  align-items: center;
  justify-content: space-between;
  font-size: 9.8px;
  color: #6B7280;
  background: #F9FAFB;
}}
/* Right Proportional Ruler Panel */
.ruler-panel {{
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  height: 100%;
}}
.ruler-head {{
  font-size: 11.5px;
  font-weight: 800;
  letter-spacing: 0.05em;
  color: #0B3D91;
  margin-bottom: 6px;
}}
.zone-rows {{
  flex: 1;
  display: flex;
  flex-direction: column;
  height: 100%;
}}
.z-annot {{
  border-left: 2px solid #0B3D91;
  padding-left: 10px;
  display: flex;
  flex-direction: column;
  justify-content: center;
  border-bottom: 1px dashed #E5E7EB;
}}
.z-annot:last-child {{ border-bottom: none; }}
.z-pct {{
  font-size: 12px;
  font-weight: 900;
  color: #0B3D91;
}}
.z-name {{
  font-size: 11.5px;
  font-weight: 700;
  color: #111827;
}}
.z-desc {{
  font-size: 10.2px;
  color: #4B5563;
  line-height: 1.25;
}}
.bottom-grid {{
  flex: 1;
  display: grid;
  grid-template-columns: 1.04fr 1.06fr 0.90fr;
  gap: 14px;
  min-height: 0;
}}
.card {{
  background: #FFFFFF;
  border: 1px solid #D1D5DB;
  border-radius: 6px;
  padding: 13px 16px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}}
.card-head {{
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding-bottom: 7px;
  border-bottom: 1px solid #E5E7EB;
  margin-bottom: 8px;
}}
.card-title {{
  font-size: 12px;
  font-weight: 800;
  letter-spacing: 0.05em;
  text-transform: uppercase;
  color: #111827;
}}
.card-sub {{
  font-size: 10.5px;
  color: #0B3D91;
  font-weight: 700;
}}
</style>
</head>
<body>
  <div class="topbar">
    <div class="topbar-title">MCKINSEY CONSULTING DECK &amp; EXHIBIT GRID REFERENCE SHEET <span>(UNOFFICIAL)</span></div>
    <div class="topbar-meta mono">
      <span>MASTER-SOULS / MCKINSEY-DECK</span>
      <span class="navy-tag">PARTNER 16:9 GRID · ANSWER-FIRST</span>
    </div>
  </div>

  <!-- TOP SHOWCASE: PARTNER 16:9 EXHIBIT GRID BLUEPRINT -->
  <div class="blueprint-wrap">
    <!-- Left: Full 16:9 Partner Slide Blueprint -->
    <div class="slide-blueprint">
      <!-- 14% Action Title -->
      <div class="z-title">
        <div class="z-title-txt">Consolidating 3 regional depots and repricing Tier-C SKUs lifts EBITDA +540 bps to $18.4M by FY26</div>
      </div>

      <!-- 10% Anchored Hero Callouts -->
      <div class="z-hero">
        <div class="hero-item">
          <span class="hero-num mono">62%</span>
          <span class="hero-cap">of EBITDA lift unlocked by depot consolidation (+$2.9M)</span>
        </div>
        <div class="hero-item">
          <span class="hero-num mono">78%</span>
          <span class="hero-cap">total margin recovery concentrated in top 2 MECE levers</span>
        </div>
      </div>

      <!-- 56% Dual MECE SVG Exhibits -->
      <div class="z-exhibits">
        <!-- Exhibit A: Waterfall Bridge -->
        <div class="ex-box">
          <div class="ex-head">
            <span>EXHIBIT A: EBITDA BRIDGE (FY25 -> FY26 TARGET)</span>
            <span class="mono">USD $M</span>
          </div>
          <svg viewBox="0 0 600 248" width="100%" height="248" xmlns="http://www.w3.org/2000/svg">
            <!-- Baseline Axis -->
            <line x1="20" y1="216" x2="582" y2="216" stroke="#111827" stroke-width="1.4"/>

            <!-- Bar 1: FY25 Base 13.8 -->
            <rect x="38" y="98" width="76" height="118" fill="#9CA3AF"/>
            <text x="76" y="89" text-anchor="middle" fill="#374151" font-size="13.5" font-weight="800" font-family="{FONT_MONO}">13.8</text>
            <text x="76" y="235" text-anchor="middle" fill="#374151" font-size="12" font-weight="600">FY25 Base</text>
            <!-- Connector -->
            <line x1="114" y1="98" x2="152" y2="98" stroke="#6B7280" stroke-dasharray="3 2"/>

            <!-- Bar 2: +2.9 Depot Consolidation (62% of lift) -->
            <rect x="152" y="74" width="76" height="24" fill="#0B3D91"/>
            <text x="190" y="65" text-anchor="middle" fill="#0B3D91" font-size="13.5" font-weight="800" font-family="{FONT_MONO}">+2.9</text>
            <text x="190" y="235" text-anchor="middle" fill="#111827" font-size="12" font-weight="700">Depot Mix</text>
            <line x1="228" y1="74" x2="266" y2="74" stroke="#6B7280" stroke-dasharray="3 2"/>

            <!-- Bar 3: +1.7 Tier-C Repricing -->
            <rect x="266" y="58" width="76" height="16" fill="#0B3D91"/>
            <text x="304" y="49" text-anchor="middle" fill="#0B3D91" font-size="13.5" font-weight="800" font-family="{FONT_MONO}">+1.7</text>
            <text x="304" y="235" text-anchor="middle" fill="#111827" font-size="12" font-weight="700">Repricing</text>
            <line x1="342" y1="58" x2="380" y2="58" stroke="#6B7280" stroke-dasharray="3 2"/>

            <!-- Bar 4: +0.6 Freight Terms / -0.6 Transition -->
            <rect x="380" y="58" width="76" height="10" fill="#CBD5E1" stroke="#6B7280"/>
            <text x="418" y="49" text-anchor="middle" fill="#4B5563" font-size="12.5" font-weight="700" font-family="{FONT_MONO}">Net 0.0</text>
            <text x="418" y="235" text-anchor="middle" fill="#4B5563" font-size="12">One-offs</text>
            <line x1="456" y1="58" x2="494" y2="58" stroke="#6B7280" stroke-dasharray="3 2"/>

            <!-- Bar 5: FY26 Target 18.4 -->
            <rect x="494" y="58" width="76" height="158" fill="#0B3D91"/>
            <text x="532" y="49" text-anchor="middle" fill="#0B3D91" font-size="14" font-weight="900" font-family="{FONT_MONO}">18.4</text>
            <text x="532" y="235" text-anchor="middle" fill="#0B3D91" font-size="12" font-weight="800">FY26 Plan</text>

            <!-- Delta Bracket + Callout Box -->
            <path d="M76 72 L76 18 L532 18 L532 32" fill="none" stroke="#0B3D91" stroke-width="1.5"/>
            <rect x="218" y="5" width="168" height="24" rx="3" fill="#EEF3FA" stroke="#0B3D91" stroke-width="1.2"/>
            <text x="302" y="21" text-anchor="middle" fill="#0B3D91" font-size="12" font-weight="800" font-family="{FONT_MONO}">+$4.6M (+540 bps)</text>

            <!-- Inline Callout Box -->
            <rect x="152" y="114" width="214" height="46" rx="3" fill="#EEF3FA" stroke="#0B3D91" stroke-width="1"/>
            <text x="162" y="132" fill="#0B3D91" font-size="11.5" font-weight="800">Key Driver Callout</text>
            <text x="162" y="149" fill="#1F2937" font-size="11">3-to-1 depot shift yields 62% of lift</text>
          </svg>
        </div>

        <!-- Exhibit B: Ranked Horizontal MECE Bars -->
        <div class="ex-box">
          <div class="ex-head">
            <span>EXHIBIT B: MARGIN RECOVERY BY MECE LEVER</span>
            <span class="mono">% OF TOTAL ($4.6M)</span>
          </div>
          <svg viewBox="0 0 510 248" width="100%" height="248" xmlns="http://www.w3.org/2000/svg">
            <line x1="158" y1="18" x2="158" y2="220" stroke="#111827" stroke-width="1.4"/>

            <!-- Bar 1: 44% Focal Navy -->
            <text x="148" y="48" text-anchor="end" fill="#111827" font-size="12.5" font-weight="700">Depot footprint</text>
            <rect x="158" y="28" width="234" height="30" fill="#0B3D91"/>
            <text x="400" y="48" fill="#0B3D91" font-size="13.5" font-weight="900" font-family="{FONT_MONO}">44%</text>

            <!-- Bar 2: 34% Focal Navy -->
            <text x="148" y="96" text-anchor="end" fill="#111827" font-size="12.5" font-weight="700">Tier-C repricing</text>
            <rect x="158" y="76" width="180" height="30" fill="#0B3D91"/>
            <text x="346" y="96" fill="#0B3D91" font-size="13.5" font-weight="900" font-family="{FONT_MONO}">34%</text>

            <!-- Bar 3: 14% Neutral Gray -->
            <text x="148" y="144" text-anchor="end" fill="#4B5563" font-size="12.5" font-weight="600">Carrier routing</text>
            <rect x="158" y="124" width="76" height="30" fill="#9CA3AF"/>
            <text x="242" y="144" fill="#4B5563" font-size="13" font-weight="700" font-family="{FONT_MONO}">14%</text>

            <!-- Bar 4: 8% Neutral Gray -->
            <text x="148" y="192" text-anchor="end" fill="#4B5563" font-size="12.5" font-weight="600">Packaging spec</text>
            <rect x="158" y="172" width="44" height="30" fill="#D1D5DB"/>
            <text x="210" y="192" fill="#4B5563" font-size="13" font-weight="700" font-family="{FONT_MONO}">8%</text>

            <!-- Spanning Delta Bracket for Top 2 = 78% -->
            <path d="M442 30 L456 30 L456 104 L442 104" fill="none" stroke="#0B3D91" stroke-width="1.8"/>
            <rect x="462" y="48" width="46" height="38" rx="3" fill="#EEF3FA" stroke="#0B3D91"/>
            <text x="485" y="65" text-anchor="middle" fill="#0B3D91" font-size="13" font-weight="900" font-family="{FONT_MONO}">78%</text>
            <text x="485" y="79" text-anchor="middle" fill="#1F2937" font-size="9.5" font-weight="700">Top 2</text>

            <!-- Callout Note -->
            <rect x="284" y="142" width="222" height="62" rx="3" fill="#F9FAFB" stroke="#D1D5DB"/>
            <text x="296" y="162" fill="#111827" font-size="11.5" font-weight="800">MECE Cut Discipline</text>
            <text x="296" y="179" fill="#4B5563" font-size="10.5">Direct 12-14px labels; zero legends;</text>
            <text x="296" y="194" fill="#4B5563" font-size="10.5">navy highlights focal bars only.</text>
          </svg>
        </div>
      </div>

      <!-- 12% 3-Column Hairline So-What Strip -->
      <div class="z-sowhat">
        <div class="sw-col">
          <div class="sw-h">1. Footprint First</div>
          <div class="sw-p">Exit 2 sub-scale leases in Q2; zero SLA impact on Tier-A accounts.</div>
        </div>
        <div class="sw-col">
          <div class="sw-h">2. Pricing Floor</div>
          <div class="sw-p">Raise 140 negative-margin SKUs by 9% with 30-day notice window.</div>
        </div>
        <div class="sw-col">
          <div class="sw-h">3. Governance Gate</div>
          <div class="sw-p">CFO tracks monthly bridge actuals; Q3 board review locks Phase 2.</div>
        </div>
      </div>

      <!-- 8% Source Footer -->
      <div class="z-footer mono">
        <span>Source: Internal ERP FY25 actuals; Regional Freight Audit (USD $M, nominal). ZERO FLOATING PREV/NEXT CONTROLS.</span>
        <span>04</span>
      </div>
    </div>

    <!-- Right: Exact Proportional Zone Ruler -->
    <div class="ruler-panel">
      <div class="ruler-head mono">PROPORTIONAL ZONE RULER (= 100%)</div>
      <div class="zone-rows">
        <div class="z-annot" style="height:14%">
          <div class="z-pct mono">14% - ACTION TITLE</div>
          <div class="z-desc">Complete falsifiable sentence with verb + impact (8-18 words).</div>
        </div>
        <div class="z-annot" style="height:10%">
          <div class="z-pct mono">10% - HERO CALLOUTS</div>
          <div class="z-desc">Bold tabular-nums metrics anchored directly above exhibits.</div>
        </div>
        <div class="z-annot" style="height:56%">
          <div class="z-pct mono">56% - DUAL MECE EXHIBITS</div>
          <div class="z-name">Balanced 6.2fr / 5.8fr Grid</div>
          <div class="z-desc" style="margin-top:4px">
            • Zero dead whitespace beside narrow charts<br/>
            • Legible 12-14px direct inline SVG labels<br/>
            • Spanning delta brackets &amp; callout boxes<br/>
            • Focus data in Navy (#0B3D91), context in Gray (#9CA3AF)
          </div>
        </div>
        <div class="z-annot" style="height:12%">
          <div class="z-pct mono">12% - 3-COL SO-WHAT STRIP</div>
          <div class="z-desc">1px hairline synthesis translating data into decisions.</div>
        </div>
        <div class="z-annot" style="height:8%">
          <div class="z-pct mono">8% - SOURCE FOOTER</div>
          <div class="z-desc">Provenance, units &amp; page # (no floating UI chrome).</div>
        </div>
      </div>
    </div>
  </div>

  <!-- BOTTOM 3 COLUMNS: SCQA PYRAMID | DOT-DASH STORYLINE | COLOR & WORD RULES -->
  <div class="bottom-grid">
    <!-- COL 1: SCQA PYRAMID -->
    <div class="card">
      <div class="card-head">
        <div class="card-title">SCQA PYRAMID ARCHITECTURE</div>
        <div class="card-sub mono">ANSWER ON SLIDE 1</div>
      </div>
      <svg viewBox="0 0 492 252" width="100%" height="252" xmlns="http://www.w3.org/2000/svg">
        <!-- Left: S-C-Q-A Spine -->
        <g transform="translate(0, 6)">
          <rect x="0" y="0" width="170" height="46" rx="4" fill="#F9FAFB" stroke="#D1D5DB"/>
          <text x="12" y="18" fill="#111827" font-size="11.5" font-weight="800" font-family="{FONT_MONO}">S · SITUATION</text>
          <text x="12" y="35" fill="#4B5563" font-size="10.5">Uncontroversial baseline</text>

          <rect x="0" y="58" width="170" height="46" rx="4" fill="#F9FAFB" stroke="#D1D5DB"/>
          <text x="12" y="76" fill="#111827" font-size="11.5" font-weight="800" font-family="{FONT_MONO}">C · COMPLICATION</text>
          <text x="12" y="93" fill="#4B5563" font-size="10.5">Change / gap / urgency</text>

          <rect x="0" y="116" width="170" height="46" rx="4" fill="#F9FAFB" stroke="#D1D5DB"/>
          <text x="12" y="134" fill="#111827" font-size="11.5" font-weight="800" font-family="{FONT_MONO}">Q · QUESTION</text>
          <text x="12" y="151" fill="#4B5563" font-size="10.5">Exact board decision</text>

          <rect x="0" y="174" width="170" height="52" rx="4" fill="#0B3D91"/>
          <text x="12" y="194" fill="#FFFFFF" font-size="11.5" font-weight="800" font-family="{FONT_MONO}">A · GOVERNING ANSWER</text>
          <text x="12" y="212" fill="#DBEAFE" font-size="10.5">Action + impact + horizon</text>
        </g>

        <!-- Right: MECE Pyramid -->
        <g transform="translate(194, 8)">
          <polygon points="148,4 218,74 78,74" fill="#0B3D91"/>
          <text x="148" y="45" text-anchor="middle" fill="#FFFFFF" font-size="11" font-weight="800">ANSWER</text>
          <text x="148" y="61" text-anchor="middle" fill="#DBEAFE" font-size="9.5" font-family="{FONT_MONO}">SLIDE 1</text>

          <!-- Connector lines -->
          <line x1="148" y1="74" x2="148" y2="94" stroke="#0B3D91" stroke-width="1.5"/>
          <line x1="48" y1="94" x2="248" y2="94" stroke="#0B3D91" stroke-width="1.5"/>
          <line x1="48" y1="94" x2="48" y2="112" stroke="#0B3D91" stroke-width="1.5"/>
          <line x1="148" y1="94" x2="148" y2="112" stroke="#0B3D91" stroke-width="1.5"/>
          <line x1="248" y1="94" x2="248" y2="112" stroke="#0B3D91" stroke-width="1.5"/>

          <!-- 3 MECE Pillars -->
          <rect x="6" y="112" width="84" height="54" rx="4" fill="#EEF3FA" stroke="#0B3D91"/>
          <text x="48" y="134" text-anchor="middle" fill="#0B3D91" font-size="11" font-weight="800">MECE 1</text>
          <text x="48" y="151" text-anchor="middle" fill="#374151" font-size="9.5">Cost Lever</text>

          <rect x="106" y="112" width="84" height="54" rx="4" fill="#EEF3FA" stroke="#0B3D91"/>
          <text x="148" y="134" text-anchor="middle" fill="#0B3D91" font-size="11" font-weight="800">MECE 2</text>
          <text x="148" y="151" text-anchor="middle" fill="#374151" font-size="9.5">Price Lever</text>

          <rect x="206" y="112" width="84" height="54" rx="4" fill="#EEF3FA" stroke="#0B3D91"/>
          <text x="248" y="134" text-anchor="middle" fill="#0B3D91" font-size="11" font-weight="800">MECE 3</text>
          <text x="248" y="151" text-anchor="middle" fill="#374151" font-size="9.5">Execution</text>

          <rect x="6" y="182" width="284" height="44" rx="4" fill="#F9FAFB" stroke="#D1D5DB"/>
          <text x="148" y="200" text-anchor="middle" fill="#111827" font-size="10.8" font-weight="800">Mutually Exclusive · Collectively Exhaustive</text>
          <text x="148" y="216" text-anchor="middle" fill="#6B7280" font-size="10">Zero overlapping buckets · Single dimension/level</text>
        </g>
      </svg>
    </div>

    <!-- COL 2: DOT-DASH STORYLINE SEQUENCE -->
    <div class="card">
      <div class="card-head">
        <div class="card-title">DOT-DASH STORYLINE TEST</div>
        <div class="card-sub mono">READ TITLES ONLY IN 90s</div>
      </div>
      <svg viewBox="0 0 502 252" width="100%" height="252" xmlns="http://www.w3.org/2000/svg">
        <!-- Vertical spine -->
        <line x1="22" y1="22" x2="22" y2="178" stroke="#0B3D91" stroke-width="2"/>

        <circle cx="22" cy="22" r="6" fill="#0B3D91"/>
        <text x="38" y="18" fill="#0B3D91" font-size="10" font-weight="800" font-family="{FONT_MONO}">SLIDE 1 (EXEC SUMMARY)</text>
        <text x="38" y="34" fill="#111827" font-size="11.5" font-weight="700">Two operational levers unlock +$4.6M EBITDA in 12 months.</text>

        <circle cx="22" cy="74" r="5" fill="#FFFFFF" stroke="#0B3D91" stroke-width="2"/>
        <text x="38" y="70" fill="#6B7280" font-size="10" font-weight="700" font-family="{FONT_MONO}">BECAUSE -> SLIDE 2 (DIAGNOSIS)</text>
        <text x="38" y="86" fill="#111827" font-size="11.5" font-weight="600">Sub-scale depots &amp; Tier-C discounts drive 81% of margin leak.</text>

        <circle cx="22" cy="126" r="5" fill="#FFFFFF" stroke="#0B3D91" stroke-width="2"/>
        <text x="38" y="122" fill="#6B7280" font-size="10" font-weight="700" font-family="{FONT_MONO}">THEREFORE -> SLIDE 3 (EVIDENCE)</text>
        <text x="38" y="138" fill="#111827" font-size="11.5" font-weight="600">Consolidating 3 depots + 9% repricing recovers +540 bps.</text>

        <circle cx="22" cy="178" r="5" fill="#FFFFFF" stroke="#0B3D91" stroke-width="2"/>
        <text x="38" y="174" fill="#6B7280" font-size="10" font-weight="700" font-family="{FONT_MONO}">SO THAT -> SLIDE 4 (ROADMAP)</text>
        <text x="38" y="190" fill="#111827" font-size="11.5" font-weight="600">Phased Q2-Q4 execution hits run-rate with 100% owner lock.</text>

        <!-- Banned Topic Labels Comparison -->
        <rect x="6" y="208" width="490" height="38" rx="4" fill="#FEF2F2" stroke="#FECACA"/>
        <text x="18" y="224" fill="#B91C1C" font-size="10.5" font-weight="800" font-family="{FONT_MONO}">X BANNED TOPIC LABELS (&lt; 5 WORDS / NO VERB):</text>
        <text x="18" y="239" fill="#991B1B" font-size="10.5">"Agenda" · "Market Overview" · "Financials" · "Next Steps"</text>
      </svg>
    </div>

    <!-- COL 3: COLOR DISCIPLINE & DENSITY RULE -->
    <div class="card">
      <div>
        <div class="card-head">
          <div class="card-title">COLOR &amp; DENSITY DISCIPLINE</div>
          <div class="card-sub mono">MONOCHROME + NAVY</div>
        </div>

        <div style="display:flex;flex-direction:column;gap:8px">
          <div style="display:flex;align-items:center;justify-content:space-between;padding:8px 10px;border:1px solid #0B3D91;background:#EEF3FA;border-radius:4px">
            <div style="display:flex;align-items:center;gap:8px;font-weight:800;font-size:11.5px;color:#0B3D91">
              <span style="width:16px;height:16px;background:#0B3D91;border-radius:2px;display:inline-block"></span>
              Consulting Navy (Focus)
            </div>
            <span class="mono" style="font-size:11px;font-weight:800;color:#0B3D91">#0B3D91</span>
          </div>

          <div style="display:flex;align-items:center;justify-content:space-between;padding:8px 10px;border:1px solid #E5E7EB;background:#F9FAFB;border-radius:4px">
            <div style="display:flex;align-items:center;gap:8px;font-weight:700;font-size:11.5px;color:#374151">
              <span style="width:16px;height:16px;background:#9CA3AF;border-radius:2px;display:inline-block"></span>
              Neutral Gray (Context)
            </div>
            <span class="mono" style="font-size:11px;color:#4B5563">#9CA3AF / #E5E7EB</span>
          </div>

          <div style="display:flex;align-items:center;justify-content:space-between;padding:8px 10px;border:1px solid #E5E7EB;background:#FFFFFF;border-radius:4px">
            <div style="display:flex;align-items:center;gap:8px;font-weight:700;font-size:11.5px;color:#111827">
              <span style="width:16px;height:16px;background:#111827;border-radius:2px;display:inline-block"></span>
              Ink &amp; Pure Paper
            </div>
            <span class="mono" style="font-size:11px;color:#4B5563">#111827 / #FFFFFF</span>
          </div>
        </div>
      </div>

      <div style="background:#111827;color:#FFFFFF;border-radius:5px;padding:11px 13px;margin-top:8px">
        <div style="display:flex;justify-content:space-between;align-items:baseline;margin-bottom:5px">
          <span class="mono" style="font-size:20px;font-weight:900;color:#93C5FD">&lt;= 180w / slide</span>
          <span class="mono" style="font-size:10px;color:#FCA5A5">FAIL &gt; 220w</span>
        </div>
        <div style="font-size:10.5px;color:#D1D5DB;line-height:1.38">
          • Printable 16:9 PDF purity: zero &lt;button&gt;/&lt;nav&gt; chrome<br/>
          • Zero 3px+ border-left bars or rainbow badges<br/>
          • Every exhibit carries explicit units + Source footer
        </div>
      </div>
    </div>
  </div>
</body>
</html>"""


# ---------------------------------------------------------------------------
# 5. DIETER RAMS UI REFERENCE SHEET
# ---------------------------------------------------------------------------
def build_rams_html() -> str:
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<style>
{BASE_RESET}
body {{
  background: #F7F7F5;
  color: #111111;
  padding: 20px 24px 18px 24px;
  display: flex;
  flex-direction: column;
  gap: 14px;
}}
.topbar {{
  height: 46px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  border-bottom: 1px solid #111111;
  padding-bottom: 10px;
}}
.topbar-title {{
  font-size: 18px;
  font-weight: 800;
  letter-spacing: 0.02em;
  color: #111111;
}}
.topbar-title span {{ color: #D9480F; }}
.topbar-meta {{
  display: flex;
  gap: 10px;
  align-items: center;
  font-size: 11.5px;
  color: #555555;
}}
.sig-pill {{
  background: #111111;
  color: #FFFFFF;
  padding: 4px 10px;
  border-radius: 3px;
  font-weight: 700;
}}
.top-grid {{
  height: 536px;
  display: grid;
  grid-template-columns: 1.56fr 1fr;
  gap: 16px;
}}
.panel {{
  background: #FFFFFF;
  border: 1px solid #E2E2DE;
  padding: 16px 20px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}}
.panel-head {{
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding-bottom: 8px;
  border-bottom: 1px solid #E2E2DE;
  margin-bottom: 12px;
}}
.panel-title {{
  font-size: 12px;
  font-weight: 800;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  color: #111111;
}}
.panel-sub {{
  font-size: 11px;
  color: #555555;
}}
/* Single-Sheet Blueprint Stage */
.paper-stage {{
  flex: 1;
  background: #F7F7F5;
  border: 1px solid #E2E2DE;
  padding: 24px 32px;
  position: relative;
  display: flex;
  align-items: center;
  justify-content: center;
  background-image:
    linear-gradient(to right, rgba(17,17,17,0.035) 1px, transparent 1px),
    linear-gradient(to bottom, rgba(17,17,17,0.035) 1px, transparent 1px);
  background-size: 16px 16px;
}}
.ui-sheet {{
  width: 680px;
  background: #FFFFFF;
  border: 1px solid #E2E2DE;
  padding: 24px 32px;
  position: relative;
}}
.sheet-hdr {{
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  padding-bottom: 16px;
  border-bottom: 1px solid #E2E2DE;
}}
.sheet-h1 {{
  font-size: 20px;
  font-weight: 700;
  color: #111111;
  letter-spacing: -0.01em;
}}
.sheet-status {{
  font-size: 12px;
  color: #555555;
}}
.sheet-table {{
  width: 100%;
  border-collapse: collapse;
  margin: 16px 0;
  font-size: 13px;
}}
.sheet-table th {{
  text-align: left;
  font-size: 11px;
  font-weight: 600;
  color: #555555;
  padding: 0 0 8px 0;
  border-bottom: 1px solid #E2E2DE;
}}
.sheet-table td {{
  padding: 9px 0;
  border-bottom: 1px solid #EFEFED;
  color: #111111;
}}
.sheet-table .num {{
  text-align: right;
  font-family: {FONT_MONO};
  font-variant-numeric: tabular-nums;
}}
.sheet-table tr.total td {{
  border-bottom: none;
  border-top: 1px solid #111111;
  font-weight: 700;
  padding-top: 10px;
}}
.sheet-form {{
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
  gap: 16px;
  padding-top: 14px;
  border-top: 1px solid #E2E2DE;
}}
.field-lbl {{
  display: block;
  font-size: 11px;
  font-weight: 600;
  color: #555555;
  margin-bottom: 6px;
}}
.field-input {{
  width: 240px;
  height: 36px;
  border: 1px solid #111111;
  outline: 2px solid #111111;
  outline-offset: 2px;
  padding: 0 10px;
  font-size: 13px;
  color: #111111;
  display: flex;
  align-items: center;
  background: #FFFFFF;
}}
.btn-row {{
  display: flex;
  gap: 12px;
  align-items: center;
}}
.btn-sec {{
  height: 36px;
  padding: 0 16px;
  background: #FFFFFF;
  border: 1px solid #C8C8C2;
  color: #111111;
  font-size: 12.5px;
  font-weight: 600;
  display: inline-flex;
  align-items: center;
}}
.btn-pri {{
  height: 36px;
  padding: 0 18px;
  background: #D9480F;
  border: 1px solid #D9480F;
  color: #FFFFFF;
  font-size: 12.5px;
  font-weight: 700;
  display: inline-flex;
  align-items: center;
}}
/* Technical Annotation Callouts on Paper Stage */
.dim-tag {{
  position: absolute;
  font-family: {FONT_MONO};
  font-size: 10px;
  font-weight: 700;
  padding: 2px 6px;
  background: #111111;
  color: #FFFFFF;
}}
.dim-tag.sig {{
  background: #D9480F;
}}
.tnum-guide {{
  position: absolute;
  top: 84px;
  right: 30px;
  height: 146px;
  width: 1px;
  border-right: 1.5px dashed #D9480F;
  pointer-events: none;
}}
.rail-guide {{
  position: absolute;
  top: 24px;
  left: 32px;
  bottom: 24px;
  width: 1px;
  border-left: 1.5px dashed #555555;
  opacity: 0.45;
  pointer-events: none;
}}
/* 90 / 9 / 1 Economy Bar */
.econ-bar {{
  height: 46px;
  display: flex;
  border: 1px solid #111111;
  margin-bottom: 12px;
}}
.e-90 {{
  width: 78%;
  background: linear-gradient(90deg, #F7F7F5 45%, #FFFFFF 45%);
  color: #111111;
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: 800;
  font-size: 12.5px;
  border-right: 1px solid #111111;
}}
.e-9 {{
  width: 16%;
  background: #111111;
  color: #FFFFFF;
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: 800;
  font-size: 12px;
}}
.e-1 {{
  width: 6%;
  background: #D9480F;
  color: #FFFFFF;
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: 900;
  font-size: 11px;
}}
.token-row {{
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 8px 0;
  border-bottom: 1px solid #EFEFED;
  font-size: 11.5px;
}}
.token-row:last-child {{ border-bottom: none; }}
.tk-left {{
  display: flex;
  align-items: center;
  gap: 8px;
  font-weight: 600;
}}
.tk-box {{
  width: 16px;
  height: 16px;
  border: 1px solid #C8C8C2;
}}
.grid-steps {{
  display: flex;
  gap: 8px;
  align-items: flex-end;
  padding-top: 10px;
  border-top: 1px solid #E2E2DE;
}}
.step-item {{
  flex: 1;
  text-align: center;
}}
.step-bar {{
  background: #111111;
  margin: 0 auto 4px auto;
  width: 100%;
}}
.step-lbl {{
  font-size: 10px;
  color: #555555;
  font-weight: 700;
}}
.bottom-panel {{
  flex: 1;
  background: #FFFFFF;
  border: 1px solid #E2E2DE;
  padding: 15px 20px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  min-height: 0;
}}
</style>
</head>
<body>
  <div class="topbar">
    <div class="topbar-title">DIETER RAMS FUNCTIONAL MINIMALIST UI REFERENCE SHEET <span>(UNOFFICIAL)</span></div>
    <div class="topbar-meta mono">
      <span>MASTER-SOULS / DIETER-RAMS-UI</span>
      <span class="sig-pill">8PX GRID · FLAT SHEET · 90 / 9 / 1</span>
    </div>
  </div>

  <!-- TOP SHOWCASE: BRAUN-TO-DIGITAL SINGLE-SHEET UI + 90/9/1 COLOR ECONOMY -->
  <div class="top-grid">
    <!-- LEFT: SINGLE-SHEET UI BLUEPRINT -->
    <div class="panel">
      <div class="panel-head">
        <div class="panel-title">BRAUN-TO-DIGITAL SINGLE-SHEET UI BLUEPRINT</div>
        <div class="panel-sub mono">8PX SPATIAL GRID · 1PX #E2E2DE HAIRLINES · ZERO DROP SHADOWS</div>
      </div>

      <div class="paper-stage">
        <div class="dim-tag" style="top:8px;left:12px">CANVAS #F7F7F5 · 8PX GRID</div>
        <div class="dim-tag" style="top:8px;right:12px">FLAT SHEET #FFFFFF · 1PX #E2E2DE</div>

        <div class="ui-sheet">
          <div class="rail-guide"></div>
          <div class="tnum-guide"></div>

          <div class="sheet-hdr">
            <div class="sheet-h1">Invoice #INV-2048</div>
            <div class="sheet-status mono">Due in 7 days · Unpaid</div>
          </div>

          <table class="sheet-table">
            <thead>
              <tr>
                <th>Deliverable</th>
                <th class="num">Hours</th>
                <th class="num">Rate</th>
                <th class="num">Amount</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <td>Acoustic enclosure CAD revision</td>
                <td class="num">8.0</td>
                <td class="num">$155.00</td>
                <td class="num">$1,240.00</td>
              </tr>
              <tr>
                <td>Tolerance verification &amp; audit log</td>
                <td class="num">2.5</td>
                <td class="num">$152.00</td>
                <td class="num">$380.00</td>
              </tr>
              <tr class="total">
                <td>Total due (USD)</td>
                <td class="num">10.5</td>
                <td class="num"></td>
                <td class="num">$1,620.00</td>
              </tr>
            </tbody>
          </table>

          <div class="sheet-form">
            <div>
              <span class="field-lbl">Purchase order reference</span>
              <div class="field-input mono">PO-88412</div>
            </div>
            <div class="btn-row">
              <div class="btn-sec">Download PDF</div>
              <div class="btn-pri">Approve payment</div>
            </div>
          </div>

          <!-- Inline Technical Spec Tags -->
          <div class="dim-tag" style="bottom:-22px;left:32px">LEFT RAIL ALIGNMENT + :FOCUS-VISIBLE 2PX</div>
          <div class="dim-tag sig" style="top:-22px;right:20px">TABULAR-NUMS DECIMAL RAIL</div>
          <div class="dim-tag sig" style="bottom:-22px;right:32px">EXPLICIT VERBS · 1 SIGNAL (#D9480F)</div>
        </div>
      </div>
    </div>

    <!-- RIGHT: 90/9/1 COLOR ECONOMY & SPATIAL TOKENS -->
    <div class="panel">
      <div>
        <div class="panel-head">
          <div class="panel-title">90 / 9 / 1 COLOR ECONOMY</div>
          <div class="panel-sub mono">1 SIGNAL ONLY</div>
        </div>

        <div class="econ-bar mono">
          <div class="e-90">90% NEUTRAL</div>
          <div class="e-9">9%</div>
          <div class="e-1">1%</div>
        </div>

        <div>
          <div class="token-row">
            <div class="tk-left"><span class="tk-box" style="background:#F7F7F5"></span>90% Paper Canvas &amp; Sheet</div>
            <span class="mono" style="color:#555555">#F7F7F5 / #FFFFFF</span>
          </div>
          <div class="token-row">
            <div class="tk-left"><span class="tk-box" style="background:#111111"></span>9% Primary &amp; Muted Ink</div>
            <span class="mono" style="color:#555555">#111111 / #555555</span>
          </div>
          <div class="token-row">
            <div class="tk-left"><span class="tk-box" style="background:#E2E2DE"></span>9% Hairline Rules (1px)</div>
            <span class="mono" style="color:#555555">#E2E2DE</span>
          </div>
          <div class="token-row">
            <div class="tk-left" style="color:#D9480F;font-weight:800"><span class="tk-box" style="background:#D9480F;border-color:#D9480F"></span>1% Primary Action Signal</div>
            <span class="mono" style="color:#D9480F;font-weight:800">#D9480F</span>
          </div>
          <div class="token-row">
            <div class="tk-left"><span class="tk-box" style="background:#B91C1C;border-color:#B91C1C"></span>Destructive / Error Only</div>
            <span class="mono" style="color:#B91C1C">#B91C1C</span>
          </div>
        </div>
      </div>

      <div>
        <div class="mono" style="font-size:10.5px;font-weight:800;color:#111111;margin-bottom:6px">8PX SPATIAL RHYTHM &amp; REQUIRED STATES</div>
        <div class="grid-steps">
          <div class="step-item"><div class="step-bar" style="height:6px"></div><div class="step-lbl mono">8px</div></div>
          <div class="step-item"><div class="step-bar" style="height:12px"></div><div class="step-lbl mono">16px</div></div>
          <div class="step-item"><div class="step-bar" style="height:18px"></div><div class="step-lbl mono">24px</div></div>
          <div class="step-item"><div class="step-bar" style="height:24px"></div><div class="step-lbl mono">32px</div></div>
          <div class="step-item"><div class="step-bar" style="height:34px"></div><div class="step-lbl mono">48px</div></div>
        </div>
        <div class="mono" style="font-size:10px;color:#555555;margin-top:8px">
          STATES: default · hover · active · :focus-visible · disabled · empty · error
        </div>
      </div>
    </div>
  </div>

  <!-- BOTTOM: SIDE-BY-SIDE SUBTRACTION RULE DIAGRAM -->
  <div class="bottom-panel">
    <div class="panel-head" style="margin-bottom:8px">
      <div class="panel-title">THE SUBTRACTION RULE: WENIGER, ABER BESSER (LESS, BUT BETTER)</div>
      <div class="panel-sub mono">DELETE DECORATIVE CHROME UNTIL NOTHING ELSE CAN BE REMOVED</div>
    </div>

    <svg viewBox="0 0 1510 272" width="100%" height="272" xmlns="http://www.w3.org/2000/svg">
      <!-- LEFT: CROSSED-OUT AI SAAS SLOP -->
      <g transform="translate(0, 4)">
        <rect x="0" y="0" width="596" height="260" fill="#F8FAFC" stroke="#DC2626" stroke-width="1.6"/>
        <rect x="0" y="0" width="596" height="28" fill="#DC2626"/>
        <text x="14" y="18" fill="#FFFFFF" font-size="11.5" font-weight="800" font-family="{FONT_MONO}">BEFORE: AI SAAS SLOP (DELETE ALL CROSSED CHROME)</text>

        <!-- Fake Sidebar -->
        <rect x="12" y="38" width="94" height="210" fill="#1E293B" opacity="0.88"/>
        <rect x="24" y="54" width="66" height="10" rx="2" fill="#475569"/>
        <rect x="24" y="76" width="54" height="8" rx="2" fill="#64748B"/>
        <rect x="24" y="96" width="62" height="8" rx="2" fill="#64748B"/>
        <rect x="24" y="116" width="48" height="8" rx="2" fill="#64748B"/>
        <line x1="12" y1="38" x2="106" y2="248" stroke="#EF4444" stroke-width="2.4"/>
        <line x1="106" y1="38" x2="12" y2="248" stroke="#EF4444" stroke-width="2.4"/>
        <rect x="16" y="132" width="86" height="20" fill="#DC2626"/>
        <text x="59" y="146" text-anchor="middle" fill="#FFFFFF" font-size="9.5" font-weight="800" font-family="{FONT_MONO}">FAKE SIDEBAR</text>

        <!-- 4 KPI Boxes with thick border-left & 25px shadows -->
        <g transform="translate(120, 42)">
          <!-- Simulated heavy drop shadow -->
          <rect x="6" y="10" width="106" height="58" rx="8" fill="#0F172A" opacity="0.16"/>
          <rect x="0" y="0" width="106" height="58" rx="8" fill="#FFFFFF" stroke="#CBD5E1"/>
          <rect x="0" y="0" width="6" height="58" rx="2" fill="#8B5CF6"/>
          <text x="14" y="24" fill="#64748B" font-size="9">KPI 1</text>
          <text x="14" y="44" fill="#111827" font-size="14" font-weight="800">98.4%</text>

          <rect x="122" y="10" width="106" height="58" rx="8" fill="#0F172A" opacity="0.16"/>
          <rect x="116" y="0" width="106" height="58" rx="8" fill="#FFFFFF" stroke="#CBD5E1"/>
          <rect x="116" y="0" width="6" height="58" rx="2" fill="#10B981"/>
          <text x="130" y="24" fill="#64748B" font-size="9">KPI 2</text>
          <text x="130" y="44" fill="#111827" font-size="14" font-weight="800">$1.6k</text>

          <rect x="238" y="10" width="106" height="58" rx="8" fill="#0F172A" opacity="0.16"/>
          <rect x="232" y="0" width="106" height="58" rx="8" fill="#FFFFFF" stroke="#CBD5E1"/>
          <rect x="232" y="0" width="6" height="58" rx="2" fill="#3B82F6"/>
          <text x="246" y="24" fill="#64748B" font-size="9">KPI 3</text>
          <text x="246" y="44" fill="#111827" font-size="14" font-weight="800">42</text>

          <rect x="354" y="10" width="106" height="58" rx="8" fill="#0F172A" opacity="0.16"/>
          <rect x="348" y="0" width="106" height="58" rx="8" fill="#FFFFFF" stroke="#CBD5E1"/>
          <rect x="348" y="0" width="6" height="58" rx="2" fill="#F59E0B"/>
          <text x="362" y="24" fill="#64748B" font-size="9">KPI 4</text>
          <text x="362" y="44" fill="#111827" font-size="14" font-weight="800">+14%</text>

          <!-- Strike across all 4 KPI boxes -->
          <line x1="-4" y1="54" x2="458" y2="4" stroke="#DC2626" stroke-width="2.5"/>
          <rect x="122" y="20" width="218" height="20" fill="#DC2626"/>
          <text x="231" y="34" text-anchor="middle" fill="#FFFFFF" font-size="9.5" font-weight="800" font-family="{FONT_MONO}">4 KPI BOXES + 25PX SHADOWS</text>
        </g>

        <!-- Neon Pills + Gradient Banner -->
        <g transform="translate(120, 122)">
          <rect x="0" y="0" width="84" height="24" rx="12" fill="#D1FAE5" stroke="#10B981"/>
          <text x="42" y="16" text-anchor="middle" fill="#065F46" font-size="10" font-weight="700">ACTIVE</text>
          <rect x="94" y="0" width="84" height="24" rx="12" fill="#EDE9FE" stroke="#8B5CF6"/>
          <text x="136" y="16" text-anchor="middle" fill="#5B21B6" font-size="10" font-weight="700">PRO PLAN</text>
          <rect x="188" y="0" width="84" height="24" rx="12" fill="#DBEAFE" stroke="#3B82F6"/>
          <text x="230" y="16" text-anchor="middle" fill="#1E40AF" font-size="10" font-weight="700">AI READY</text>
          <rect x="282" y="0" width="84" height="24" rx="12" fill="#FEF3C7" stroke="#F59E0B"/>
          <text x="324" y="16" text-anchor="middle" fill="#92400E" font-size="10" font-weight="700">SYNCED</text>
          <line x1="-4" y1="12" x2="374" y2="12" stroke="#DC2626" stroke-width="2.5"/>
          <text x="380" y="16" fill="#DC2626" font-size="10" font-weight="800" font-family="{FONT_MONO}">NEON PILLS</text>
        </g>

        <!-- Nested Box + Hype Copy -->
        <g transform="translate(120, 162)">
          <rect x="0" y="0" width="458" height="84" rx="10" fill="#FFFFFF" stroke="#94A3B8" stroke-width="1.5"/>
          <rect x="12" y="12" width="434" height="60" rx="8" fill="#EEF2FF" stroke="#818CF8"/>
          <text x="26" y="36" fill="#4338CA" font-size="12" font-weight="700">"Supercharge your invoice workflow with AI magic!"</text>
          <text x="26" y="56" fill="#64748B" font-size="10.5">[?] Mystery icon button  [Submit]  [Proceed]</text>
          <line x1="0" y1="84" x2="458" y2="0" stroke="#DC2626" stroke-width="2.2"/>
        </g>
      </g>

      <!-- CENTER: SUBTRACTION PASS -->
      <g transform="translate(618, 22)">
        <rect x="0" y="0" width="272" height="224" fill="#F7F7F5" stroke="#111111" stroke-width="1.4"/>
        <text x="136" y="28" text-anchor="middle" fill="#111111" font-size="12" font-weight="800" font-family="{FONT_MONO}">SUBTRACTION PASS</text>
        <line x1="18" y1="40" x2="254" y2="40" stroke="#E2E2DE"/>

        <text x="18" y="66" fill="#111111" font-size="11.5" font-weight="700">1. Delete fake sidebar nav</text>
        <text x="18" y="94" fill="#111111" font-size="11.5" font-weight="700">2. Cut 4 KPI cards &amp; shadows</text>
        <text x="18" y="122" fill="#111111" font-size="11.5" font-weight="700">3. Strip rainbow pills &amp; hype</text>
        <text x="18" y="150" fill="#111111" font-size="11.5" font-weight="700">4. Collapse nested boxes -> 1px</text>
        <text x="18" y="178" fill="#D9480F" font-size="11.5" font-weight="800">5. Lock 1 signal (#D9480F)</text>

        <line x1="18" y1="202" x2="244" y2="202" stroke="#111111" stroke-width="2"/>
        <polygon points="242,196 256,202 242,208" fill="#111111"/>
      </g>

      <!-- RIGHT: AFTER - SINGLE CALM FLAT SHEET -->
      <g transform="translate(912, 4)">
        <rect x="0" y="0" width="598" height="260" fill="#F7F7F5" stroke="#111111" stroke-width="1.6"/>
        <rect x="0" y="0" width="598" height="28" fill="#111111"/>
        <text x="14" y="18" fill="#FFFFFF" font-size="11.5" font-weight="800" font-family="{FONT_MONO}">AFTER: SINGLE CALM FLAT SHEET (100% FUNCTIONAL PIXELS)</text>

        <!-- Centered Flat White Sheet -->
        <rect x="54" y="46" width="490" height="174" fill="#FFFFFF" stroke="#E2E2DE" stroke-width="1.2"/>
        <text x="76" y="76" fill="#111111" font-size="15" font-weight="800">Invoice #INV-2048</text>
        <text x="522" y="76" text-anchor="end" fill="#555555" font-size="11" font-family="{FONT_MONO}">Due in 7 days</text>
        <line x1="76" y1="88" x2="522" y2="88" stroke="#E2E2DE"/>

        <text x="76" y="112" fill="#111111" font-size="12">Acoustic enclosure CAD revision</text>
        <text x="522" y="112" text-anchor="end" fill="#111111" font-size="12" font-family="{FONT_MONO}">$1,240.00</text>
        <line x1="76" y1="124" x2="522" y2="124" stroke="#EFEFED"/>

        <text x="76" y="146" fill="#111111" font-size="12" font-weight="700">Total due</text>
        <text x="522" y="146" text-anchor="end" fill="#111111" font-size="12" font-weight="700" font-family="{FONT_MONO}">$1,620.00</text>
        <line x1="76" y1="160" x2="522" y2="160" stroke="#E2E2DE"/>

        <!-- Quiet secondary + single orange primary -->
        <rect x="294" y="174" width="104" height="30" fill="#FFFFFF" stroke="#C8C8C2"/>
        <text x="346" y="193" text-anchor="middle" fill="#111111" font-size="11" font-weight="600">Download PDF</text>

        <rect x="408" y="174" width="114" height="30" fill="#D9480F"/>
        <text x="465" y="193" text-anchor="middle" fill="#FFFFFF" font-size="11" font-weight="700">Approve payment</text>

        <text x="299" y="244" text-anchor="middle" fill="#555555" font-size="11" font-weight="600" font-family="{FONT_MONO}">"GOOD DESIGN IS AS LITTLE DESIGN AS POSSIBLE."</text>
      </g>
    </svg>
  </div>
</body>
</html>"""


PLATES = [
    ("skills/pixar-story-spine/assets/reference-sheet.png", build_pixar_html),
    ("skills/mrbeast-retention-script/assets/reference-sheet.png", build_mrbeast_html),
    ("skills/steve-jobs-keynote/assets/reference-sheet.png", build_jobs_html),
    ("skills/mckinsey-deck/assets/reference-sheet.png", build_mckinsey_html),
    ("skills/dieter-rams-ui/assets/reference-sheet.png", build_rams_html),
]


def main() -> None:
    with sync_playwright() as p:
        launch_kwargs = {"headless": True}
        if os.path.exists(CHROME_PATH):
            launch_kwargs["executable_path"] = CHROME_PATH
        browser = p.chromium.launch(**launch_kwargs)

        for rel_path, builder in PLATES:
            html_doc = builder()
            assert "\u2014" not in html_doc, f"Em dash found in {rel_path}!"
            assert "https://" not in html_doc and "http://" not in html_doc.replace(
                "http://www.w3.org/2000/svg", ""
            ), f"External URL found in {rel_path}!"

            out_path = ROOT / rel_path
            out_path.parent.mkdir(parents=True, exist_ok=True)

            page = browser.new_page(
                viewport={"width": 1600, "height": 1000},
                device_scale_factor=1.5,
            )
            page.set_content(html_doc, wait_until="load")
            page.wait_for_timeout(120)

            dims = page.evaluate(
                """() => ({
                    scrollW: document.documentElement.scrollWidth,
                    scrollH: document.documentElement.scrollHeight,
                    clientW: document.documentElement.clientWidth,
                    clientH: document.documentElement.clientHeight,
                })"""
            )
            page.screenshot(path=str(out_path), clip={"x": 0, "y": 0, "width": 1600, "height": 1000})
            print(
                f"CAPTURED {rel_path} | scroll={dims['scrollW']}x{dims['scrollH']} "
                f"client={dims['clientW']}x{dims['clientH']} | size={out_path.stat().st_size:,}B"
            )
            page.close()

        browser.close()


if __name__ == "__main__":
    main()
