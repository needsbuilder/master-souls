#!/usr/bin/env python3
"""
Capture pixel-accurate Before (Baseline) vs After (With Skill) PNG screenshots
for all 5 HTML benchmark pairs in master-souls.
"""

import os
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
BENCH = ROOT / "showcase" / "benchmarks"
OUT = ROOT / "showcase" / "assets"
OUT.mkdir(parents=True, exist_ok=True)

CHROME_PATH = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

TARGETS = [
    # (skill, viewport_w, viewport_h, mode, selector)
    ("steve-jobs-keynote", 1280, 720, "slide", ".slide"),
    ("mckinsey-deck", 1280, 720, "slide", ".slide"),
    ("dieter-rams-ui", 1280, 1080, "viewport", None),
    ("edward-tufte-charts", 1280, 1180, "viewport", None),
    ("amazon-6pager", 1024, 1280, "viewport", None),
]

def capture():
    with sync_playwright() as p:
        launch_kwargs = {"headless": True}
        if os.path.exists(CHROME_PATH):
            launch_kwargs["executable_path"] = CHROME_PATH
        browser = p.chromium.launch(**launch_kwargs)

        for skill, vw, vh, mode, selector in TARGETS:
            for variant in ("baseline", "with-skill"):
                html_path = BENCH / skill / f"{variant}.html"
                if not html_path.exists():
                    print(f"SKIP missing {html_path}")
                    continue

                page = browser.new_page(viewport={"width": vw, "height": vh}, device_scale_factor=2)
                page.goto(html_path.as_uri(), wait_until="networkidle")
                page.wait_for_timeout(300)

                out_file = OUT / f"{skill}-{variant}.png"
                if mode == "slide" and selector:
                    slides = page.locator(selector)
                    count = slides.count()
                    # Capture Slide 2 or Slide 3 (hero content slide) + Slide 1
                    # For keynote: Slide 3 (giant stat) or Slide 4 (bento); for mckinsey: Slide 1 (exec summary) & Slide 2 (exhibit)
                    target_idx = 0
                    if skill == "steve-jobs-keynote" and count >= 4:
                        slides.nth(3).screenshot(path=str(out_file))
                    elif skill == "mckinsey-deck" and count >= 2:
                        slides.nth(1).screenshot(path=str(out_file))
                    elif count > 0:
                        slides.nth(target_idx).screenshot(path=str(out_file))
                    else:
                        page.screenshot(path=str(out_file), full_page=False)
                else:
                    page.screenshot(path=str(out_file), full_page=False)

                print(f"CAPTURED {out_file.relative_to(ROOT)}")
                page.close()

        browser.close()

if __name__ == "__main__":
    capture()
