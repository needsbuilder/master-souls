#!/usr/bin/env python3
"""
Build the 1600x760 GitHub Hero Banner PNG (docs/hero-3way.png) showcasing
Experiment 1's 3-Way One-Line Prompt Knockout:
  1. Default AI (No Skill)      -> baseline-s2.png
  2. steve-jobs-keynote         -> steve-jobs-s2.png
  3. mckinsey-deck              -> mckinsey-s2.png

Uses local Chrome via Playwright with zero external CDNs.
"""

import base64
import html
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
EXP_DIR = ROOT / "showcase" / "experiments" / "exp1-korean-deck"
OUT_PATH = ROOT / "docs" / "hero-3way.png"

WIDTH = 1600
HEIGHT = 760

CHROME_CANDIDATES = [
    os.environ.get("CHROME_PATH", ""),
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "/usr/bin/google-chrome",
    "/usr/bin/chromium",
    "/usr/bin/chromium-browser",
]

PANELS = [
    {
        "num": "01",
        "file": "baseline-s2.png",
        "label": "Default AI (No Skill)",
        "is_mono_label": False,
        "status": "AI SLOP · PURPLE CARDS + TEXT WALL",
        "status_color": "#B91C1C",
        "caption": "175 words · purple gradient KPI cards + 3 dense quote boxes (7 verifier fails)",
    },
    {
        "num": "02",
        "file": "steve-jobs-s2.png",
        "label": "steve-jobs-keynote",
        "is_mono_label": True,
        "status": "PASS · 35 WORDS · STAGE KEYNOTE",
        "status_color": "#0055D4",
        "caption": "35 words · dark floating bezel + single 3-node streaming diagram (0 errors)",
    },
    {
        "num": "03",
        "file": "mckinsey-s2.png",
        "label": "mckinsey-deck",
        "is_mono_label": True,
        "status": "PASS · ACTION TITLE + WATERFALL",
        "status_color": "#0F2D5C",
        "caption": "118 words · executive action title + WER bar & waterfall bridge (0 errors)",
    },
]


def detect_chrome() -> str | None:
    for candidate in CHROME_CANDIDATES:
        if candidate and os.path.isfile(candidate) and os.access(candidate, os.X_OK):
            return candidate
    return None


def image_to_data_uri(img_path: Path) -> str:
    if not img_path.is_file():
        raise FileNotFoundError(f"Missing required experiment image: {img_path}")
    encoded = base64.b64encode(img_path.read_bytes()).decode("ascii")
    return f"data:image/png;base64,{encoded}"


def font_face_css() -> str:
    fonts_dir = Path.home() / "Library" / "Fonts"
    weights = [
        (400, "Paperlogy-4Regular.ttf", "Paperlogy Regular"),
        (500, "Paperlogy-5Medium.ttf", "Paperlogy Medium"),
        (600, "Paperlogy-6SemiBold.ttf", "Paperlogy SemiBold"),
        (700, "Paperlogy-7Bold.ttf", "Paperlogy Bold"),
        (800, "Paperlogy-8ExtraBold.ttf", "Paperlogy ExtraBold"),
    ]
    blocks = []
    for weight, filename, local_name in weights:
        fpath = fonts_dir / filename
        if fpath.is_file():
            blocks.append(
                f"""@font-face {{
  font-family: "Paperlogy";
  src: local("{local_name}"), url("{fpath.as_uri()}") format("truetype");
  font-weight: {weight};
  font-style: normal;
}}"""
            )
    return "\n".join(blocks)


def build_html() -> str:
    cards_html = []
    for panel in PANELS:
        uri = image_to_data_uri(EXP_DIR / panel["file"])
        label_cls = "panel-label mono" if panel["is_mono_label"] else "panel-label"
        cards_html.append(
            f"""      <div class="panel">
        <div class="panel-head">
          <div class="panel-title-row">
            <div class="panel-title-group">
              <span class="panel-num">{html.escape(panel["num"])}</span>
              <span class="{label_cls}">{html.escape(panel["label"])}</span>
            </div>
            <span class="slide-tag">SLIDE 02 / 05</span>
          </div>
          <div class="status-line" style="color: {panel["status_color"]};">
            <span class="status-dot" style="background: {panel["status_color"]};"></span>
            <span>{html.escape(panel["status"])}</span>
          </div>
        </div>
        <div class="frame-box">
          <img src="{uri}" alt="{html.escape(panel["label"])}" />
        </div>
        <div class="panel-caption">{html.escape(panel["caption"])}</div>
      </div>"""
        )

    panels_markup = "\n".join(cards_html)
    fonts_css = font_face_css()

    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8" />
<style>
{fonts_css}

  * {{
    box-sizing: border-box;
    margin: 0;
    padding: 0;
  }}

  html, body {{
    width: {WIDTH}px;
    height: {HEIGHT}px;
    overflow: hidden;
    background: #F7F7F5;
    color: #111111;
    font-family: -apple-system, BlinkMacSystemFont, "Helvetica Neue", "Paperlogy", "Apple SD Gothic Neo", sans-serif;
    word-break: keep-all;
    -webkit-font-smoothing: antialiased;
    text-rendering: geometricPrecision;
  }}

  .canvas {{
    width: {WIDTH}px;
    height: {HEIGHT}px;
    padding: 18px;
    display: flex;
  }}

  .sheet {{
    width: 100%;
    height: 100%;
    background: #FFFFFF;
    border: 1px solid #E2E2DE;
    border-radius: 12px;
    padding: 28px 26px 22px 26px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    box-shadow: 0 1px 2px rgba(17, 17, 17, 0.03), 0 12px 30px rgba(17, 17, 17, 0.04);
  }}

  /* Top Header Strip */
  .header {{
    display: flex;
    flex-direction: column;
    gap: 14px;
    padding-bottom: 22px;
    border-bottom: 1px solid #ECECE8;
  }}

  .eyebrow-row {{
    display: flex;
    align-items: center;
    justify-content: space-between;
  }}

  .eyebrow {{
    font-family: "SFMono-Regular", ui-monospace, Menlo, Monaco, monospace;
    font-size: 12.5px;
    font-weight: 700;
    letter-spacing: 0.14em;
    color: #111111;
  }}

  .exp-meta {{
    font-family: "SFMono-Regular", ui-monospace, Menlo, Monaco, monospace;
    font-size: 11px;
    font-weight: 500;
    letter-spacing: 0.09em;
    color: #6E6E68;
  }}

  .prompt-pill {{
    display: flex;
    align-items: center;
    gap: 18px;
    background: #F7F7F5;
    border: 1px solid #E2E2DE;
    border-radius: 8px;
    padding: 15px 20px;
  }}

  .prompt-tag {{
    font-family: "SFMono-Regular", ui-monospace, Menlo, Monaco, monospace;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.11em;
    color: #555552;
    padding-right: 18px;
    border-right: 1px solid #DCDCD6;
    white-space: nowrap;
  }}

  .prompt-body {{
    display: flex;
    flex-direction: column;
    gap: 5px;
    min-width: 0;
  }}

  .prompt-ko {{
    font-family: "SFMono-Regular", ui-monospace, Menlo, "Paperlogy", "Apple SD Gothic Neo", monospace;
    font-size: 18px;
    font-weight: 600;
    color: #111111;
    letter-spacing: -0.015em;
    line-height: 1.3;
  }}

  .prompt-en {{
    font-family: "SFMono-Regular", ui-monospace, Menlo, Monaco, monospace;
    font-size: 13px;
    font-weight: 400;
    color: #555552;
    line-height: 1.35;
  }}

  /* 3-Column Comparison Grid (3 x 496px + 2 x 12px = 1512px exact) */
  .grid {{
    display: grid;
    grid-template-columns: repeat(3, 496px);
    gap: 12px;
    justify-content: space-between;
    align-items: start;
  }}

  .panel {{
    display: flex;
    flex-direction: column;
  }}

  .panel-head {{
    display: flex;
    flex-direction: column;
    gap: 7px;
    margin-bottom: 12px;
  }}

  .panel-title-row {{
    display: flex;
    align-items: baseline;
    justify-content: space-between;
    gap: 8px;
  }}

  .panel-title-group {{
    display: flex;
    align-items: baseline;
    gap: 9px;
  }}

  .panel-num {{
    font-family: "SFMono-Regular", ui-monospace, Menlo, Monaco, monospace;
    font-size: 12px;
    font-weight: 600;
    color: #8A8A84;
  }}

  .panel-label {{
    font-size: 17px;
    font-weight: 700;
    color: #111111;
    letter-spacing: -0.02em;
    line-height: 1.2;
  }}

  .panel-label.mono {{
    font-family: "SFMono-Regular", ui-monospace, Menlo, Monaco, monospace;
    font-size: 16px;
    font-weight: 700;
    letter-spacing: -0.02em;
  }}

  .slide-tag {{
    font-family: "SFMono-Regular", ui-monospace, Menlo, Monaco, monospace;
    font-size: 10.5px;
    font-weight: 500;
    color: #8A8A84;
    letter-spacing: 0.05em;
  }}

  .status-line {{
    display: flex;
    align-items: center;
    gap: 7px;
    font-family: "SFMono-Regular", ui-monospace, Menlo, Monaco, monospace;
    font-size: 11.5px;
    font-weight: 700;
    letter-spacing: 0.04em;
    line-height: 1.2;
  }}

  .status-dot {{
    width: 6.5px;
    height: 6.5px;
    border-radius: 50%;
    flex-shrink: 0;
  }}

  .frame-box {{
    width: 496px;
    height: 279px;
    border: 1px solid #DCDCD6;
    border-radius: 7px;
    overflow: hidden;
    background: #FFFFFF;
    box-shadow: 0 2px 10px rgba(17, 17, 17, 0.05);
  }}

  .frame-box img {{
    width: 100%;
    height: 100%;
    display: block;
    object-fit: cover;
  }}

  .panel-caption {{
    margin-top: 11px;
    font-size: 12.5px;
    font-weight: 400;
    color: #555552;
    line-height: 1.4;
    letter-spacing: -0.01em;
    font-variant-numeric: tabular-nums;
  }}

  /* Bottom Footer Strip */
  .footer {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding-top: 16px;
    border-top: 1px solid #ECECE8;
  }}

  .install-cmd {{
    font-family: "SFMono-Regular", ui-monospace, Menlo, Monaco, monospace;
    font-size: 13px;
    font-weight: 600;
    color: #111111;
    background: #F7F7F5;
    border: 1px solid #E2E2DE;
    border-radius: 6px;
    padding: 6px 14px;
    letter-spacing: -0.01em;
  }}

  .footer-meta {{
    font-size: 13px;
    font-weight: 500;
    color: #555552;
    letter-spacing: 0.005em;
    font-variant-numeric: tabular-nums;
  }}
</style>
</head>
<body>
  <div class="canvas">
    <div class="sheet">
      <header class="header">
        <div class="eyebrow-row">
          <div class="eyebrow">ONE IDENTICAL PROMPT · THREE COMPLETELY DIFFERENT WORLDS</div>
          <div class="exp-meta">EXPERIMENT 01 · NOTEPULSE PITCH DECK</div>
        </div>
        <div class="prompt-pill">
          <div class="prompt-tag">PROMPT</div>
          <div class="prompt-body">
            <div class="prompt-ko">"우리 신제품 AI 회의록 앱 'NotePulse' 투자자 발표자료 5장 HTML로 예쁘게 만들어줘."</div>
            <div class="prompt-en">"Build a 5-slide HTML investor pitch deck for our AI meeting notes app 'NotePulse'."</div>
          </div>
        </div>
      </header>

      <main class="grid">
{panels_markup}
      </main>

      <footer class="footer">
        <div class="install-cmd">npx skills add needsbuilder/master-souls</div>
        <div class="footer-meta">10 Visual Reference Plates · 10 Automated Verifiers · Live Interactive Demo</div>
      </footer>
    </div>
  </div>
</body>
</html>
"""


def main():
    html_doc = build_html()

    # Safety assertions: zero em dashes, zero external URLs
    assert "\u2014" not in html_doc, "Em dash (U+2014) found in generated HTML!"
    assert "https://" not in html_doc and "http://" not in html_doc, "External URL found in generated HTML!"

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    chrome_path = detect_chrome()

    with sync_playwright() as p:
        launch_kwargs = {"headless": True}
        if chrome_path:
            launch_kwargs["executable_path"] = chrome_path
        browser = p.chromium.launch(**launch_kwargs)
        page = browser.new_page(
            viewport={"width": WIDTH, "height": HEIGHT},
            device_scale_factor=1,
        )
        page.set_content(html_doc, wait_until="load")
        page.wait_for_timeout(150)

        dims = page.evaluate(
            """() => ({
                scrollW: document.documentElement.scrollWidth,
                scrollH: document.documentElement.scrollHeight,
                clientW: document.documentElement.clientWidth,
                clientH: document.documentElement.clientHeight,
                sheetScrollH: document.querySelector('.sheet').scrollHeight,
                sheetClientH: document.querySelector('.sheet').clientHeight,
            })"""
        )
        assert dims["scrollW"] == WIDTH and dims["scrollH"] == HEIGHT, f"Viewport overflow: {dims}"
        assert dims["sheetScrollH"] <= dims["sheetClientH"], f"Sheet overflow: {dims}"

        page.screenshot(
            path=str(OUT_PATH),
            clip={"x": 0, "y": 0, "width": WIDTH, "height": HEIGHT},
        )
        browser.close()

    print(
        f"CAPTURED {OUT_PATH.relative_to(ROOT)} | {WIDTH}x{HEIGHT} | "
        f"sheet={dims['sheetScrollH']}/{dims['sheetClientH']} | size={OUT_PATH.stat().st_size:,} B"
    )


if __name__ == "__main__":
    main()
