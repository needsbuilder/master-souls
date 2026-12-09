#!/usr/bin/env python3
"""
Render high-resolution monochrome editorial Before vs After comparison cards
for the 5 Markdown skills (video, marketing, essay) so all 10 skills have
visual proof on GitHub.
"""

import html
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "showcase" / "assets"
OUT.mkdir(parents=True, exist_ok=True)
CHROME_PATH = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

CARDS = [
    {
        "skill": "mrbeast-retention-script",
        "domain": "Video & Storytelling",
        "subtitle": "6-Minute YouTube Package: 48-Hour $500 Micro-SaaS Challenge ($1,000 Charity Stake)",
        "verifier": "check-retention-script.mjs",
        "before_status": "FAIL (3 violations)",
        "after_status": "PASS (0 violations)",
        "before_metrics": [
            "Titles <= 50 chars: 0 / 5 (shortest: 55 chars)",
            'Intro slop: 1 hit ("Hey guys...")',
            'AI buzzwords: 1 hit ("unlock")',
        ],
        "after_metrics": [
            "Titles <= 50 chars: 3 / 3 (40 to 43 chars)",
            "19 timestamped beats, max gap 28s (<= 45s)",
            "0 intro slop, 0 outro decay, 0 buzzwords",
        ],
        "before_label": "Primary Title & Hook (Baseline)",
        "before_excerpt": (
            'Title (67 chars - truncated on mobile):\n'
            '"I Tried to Make $500 With a Micro-SaaS in 48 Hours ($0 Ads, 0 Followers)"\n\n'
            'Hook (0:00 - 0:07):\n'
            '"I have 48 hours to build a real software product from scratch, launch it with zero '
            'followers and zero dollars in ads, and make 500 bucks. If I miss that goal by even '
            'one dollar, I\'m donating $1,000..."\n\n'
            'Mid-script slop caught: "Hey guys" intro note + "unlock" buzzword.'
        ),
        "after_label": "Locked Packaging & 5-Second Click-to-Payoff (With Skill)",
        "after_excerpt": (
            'Title (43 chars - full mobile visibility):\n'
            '"$0 to $500 SaaS in 48 Hours or I Pay $1,000"\n'
            'Thumbnail (3 focal elements, 0 repeated words): Sharpie over $1,000 check + '
            '$0.00 Stripe laptop + yellow "0 FOLLOWERS" stamp.\n\n'
            'Beat pacing: 19 unbroken visual/spoken beats (max gap 28s), explicit mid-video '
            'twist, live $1,000 charity payoff, and abrupt 6s binge bridge.'
        ),
    },
    {
        "skill": "pixar-story-spine",
        "domain": "Video & Storytelling",
        "subtitle": "90-Second Launch Film Narrative & Visual Beat Sheet: Harbor Caregiving App",
        "verifier": "check-story-spine.mjs",
        "before_status": "FAIL (2 violations)",
        "after_status": "PASS (0 violations)",
        "before_metrics": [
            "Protagonist flaw / tension anchors: 0 found",
            "Causal spine markers (Therefore/But): 0 / 6",
            "Chronological documentary VO without internal conflict",
        ],
        "after_metrics": [
            "Protagonist tension anchors: 5 (flaw, false belief, stakes)",
            "Causal spine markers: 6 / 6 (Therefore: 11, But: 5)",
            "0 preachy clichés, 0 SaaS buzzwords, 57 shoot-ready lines",
        ],
        "before_label": "Opening Voiceover (Baseline)",
        "before_excerpt": (
            '[0:02] "When my dad\'s health changed, our whole family showed up."\n'
            '[0:07] "We had three different group chats, a fridge covered in sticky notes, '
            'and two siblings calling from different time zones just trying to help."\n'
            '[0:16] "We were talking constantly. And somehow, we still missed the thing '
            'that mattered."\n\n'
            'Structural issue: Flat chronological summary ("and then..."), no flawed protagonist '
            'belief driving the mistake.'
        ),
        "after_label": "Flaw-Driven Causal Spine & Setup/Payoff (With Skill)",
        "after_excerpt": (
            'Internal Flaw: "Control-as-love - Elena believes holding every care detail in her '
            'own head across 3 group chats is the only way to keep her dad safe."\n\n'
            'Causal Turn (THEREFORE / BUT): Her stubborn "I\'ve got it" habit buries her '
            'brother\'s cardiology update under 19 unread chats -> 2:14 AM ER scare -> Harbor '
            'enters strictly as the earned catalyst after her low point.'
        ),
    },
    {
        "skill": "david-ogilvy-copy",
        "domain": "Marketing & Copy",
        "subtitle": "B2B Landing Page Copy: ColdVault Cold-Chain Pharmacy Temperature Sensor",
        "verifier": "check-ogilvy-copy.mjs",
        "before_status": "FAIL (1 violation)",
        "after_status": "PASS (0 violations)",
        "before_metrics": [
            "Headline candidates explored: 0 (single 1-shot guess)",
            'Generic filler line ("ColdVault eliminates that blind spot.")',
            "Unverified claims mixed in without guardrails",
        ],
        "after_metrics": [
            "Headline candidates: 3 winners distilled from 10 formulas",
            "9 distinct audited numeric facts (29 total proof mentions)",
            "0 banned SaaS buzzwords, 0 weak CTAs, 0 fabricated claims",
        ],
        "before_label": "Hero Headline & Body Opening (Baseline)",
        "before_excerpt": (
            'Headline (1-shot):\n'
            '"Protect Your Pharmacy\'s Biologics Before a Silent Freezer Failure Costs You $38,400."\n\n'
            'Body Opening:\n'
            '"When a compressor stalls at 2:00 AM or a storm knocks out power to your building, '
            'you do not find out until morning - when your entire inventory is already compromised. '
            'ColdVault eliminates that blind spot."'
        ),
        "after_label": "Fact-First Ogilvy Headline & Proof Architecture (With Skill)",
        "after_excerpt": (
            'Selected Headline (from 3 top candidates):\n'
            '"How 140 Independent Pharmacies Caught 19 Freezer Failures in 2026 - '
            'Saving an Average of $38,400 Per Incident"\n\n'
            'Unit-Economics Proof Table: $49/mo ($588/yr) vs. $38,400 average loss = '
            '65+ years of monitoring paid by catching one failure. Unverified proof slots '
            'explicitly tagged [INSERT VERIFIED ...].'
        ),
    },
    {
        "skill": "april-dunford-positioning",
        "domain": "Marketing & Copy",
        "subtitle": "Product Positioning & Sales Narrative: SQLGuard Pre-Merge Postgres CI Gate",
        "verifier": "check-positioning-canvas.mjs",
        "before_status": "FAIL (4 violations)",
        "after_status": "PASS (0 violations)",
        "before_metrics": [
            'Banned 1990s Mad-Libs formula ("For... who... Unlike...")',
            "3 of 5 Dunford dependency components missing/out of order",
            "Unvalidated assumptions blended directly into ICP bullets",
        ],
        "after_metrics": [
            "Mad-Libs template: CLEAN (0)",
            "5 / 5 Dunford components in strict dependency sequence",
            "3-style category stress-test + 5-beat live sales narrative",
        ],
        "before_label": "Positioning Statement (Baseline)",
        "before_excerpt": (
            '"For engineering leaders and backend teams at 15-to-80-engineer fintech and '
            'e-commerce companies shipping daily PostgreSQL migrations, who have experienced '
            'checkout outages, SQLGuard is a pre-merge CI migration safety gate that runs '
            'dry-runs in under 40 seconds... Unlike manual senior-DBA PR reviews..."\n\n'
            'Structural issue: Jumps straight to fill-in-the-blank slogan before proving '
            'competitive alternatives -> unique capabilities -> value.'
        ),
        "after_label": "5-Component Canvas & Category Stress-Test (With Skill)",
        "after_excerpt": (
            'Strict Dependency Sequence:\n'
            '1. Competitive Alternatives (manual DBA PR reviews, ad-hoc staging, hoping)\n'
            '2. Differentiated Capabilities -> 3. Differentiated Value -> 4. Best-Fit Traits\n'
            '5. Market Category: "Pre-Merge Postgres Migration Safety Gate" (Big Fish in a Small Pond)\n\n'
            'Stress-tests why NOT Head-to-Head vs. Liquibase/Flyway and why NOT inventing a '
            'fake category with zero search volume.'
        ),
    },
    {
        "skill": "paul-graham-essay",
        "domain": "Planning & Writing",
        "subtitle": "900-Word Essay: Why Bolted-On AI Features Fail While Narrow Tools Replace Workflows",
        "verifier": "check-pg-essay.mjs",
        "before_status": "FAIL (4 violations)",
        "after_status": "PASS (0 violations)",
        "before_metrics": [
            '5-paragraph school skeleton ("for three structural reasons")',
            'Consecutive "First," / "Second," / "Third," openers',
            "0 mid-essay questions (?), only 11.5% short punch sentences",
        ],
        "after_metrics": [
            "0 school-essay scaffolding, 0 corporate/academic jargon",
            "2 mid-essay self-interrogations + 6 concession/pivot turns",
            "18.2% short punches (<=8 words), 16.4 avg words/sentence",
        ],
        "before_label": "Thesis & Mechanical 3-Point Body (Baseline)",
        "before_excerpt": (
            '"Legacy software fails at AI productivity for three structural reasons: '
            'misplaced interfaces, the verification tax, and incumbent incentives.\n\n'
            'First, bolted-on AI almost always arrives as a chat box...\n'
            'Second, general-purpose assistants inside sprawling suites suffer from...\n'
            'Third, incumbents face powerful incentives not to simplify."'
        ),
        "after_label": "Concrete Reflex, Self-Interrogation & Plain Voice (With Skill)",
        "after_excerpt": (
            '"Before they type a word, their mouse drifts to the corner and clicks the tiny X '
            'to close the new AI assistant... Same models. Same stubborn human. No training '
            'session required."\n\n'
            '"Wait - does that mean every big software company is doomed? Not quite... Code '
            'autocomplete worked inside existing editors almost overnight..."\n\n'
            'Closing: "Small tools win not because they have smarter models, but because they '
            'have nothing old to defend."'
        ),
    },
]


def render_card_html(card: dict) -> str:
    before_li = "".join(f"<li>{html.escape(m)}</li>" for m in card["before_metrics"])
    after_li = "".join(f"<li>{html.escape(m)}</li>" for m in card["after_metrics"])
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    width: 1280px;
    background: #F7F7F5;
    color: #111111;
    font-family: -apple-system, BlinkMacSystemFont, "Inter", "Segoe UI", sans-serif;
    padding: 36px;
    -webkit-font-smoothing: antialiased;
  }}
  .sheet {{
    background: #FFFFFF;
    border: 1px solid #E2E2DE;
    padding: 34px 38px 32px;
  }}
  .header {{
    display: flex;
    justify-content: space-between;
    align-items: flex-end;
    padding-bottom: 18px;
    border-bottom: 1.5px solid #111111;
    margin-bottom: 24px;
  }}
  .eyebrow {{
    font-size: 12px;
    color: #666666;
    font-weight: 500;
    margin-bottom: 6px;
  }}
  h1 {{
    font-size: 28px;
    font-weight: 700;
    letter-spacing: -0.025em;
    color: #111111;
    font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
  }}
  .subtitle {{
    font-size: 14px;
    color: #555555;
    margin-top: 6px;
  }}
  .verifier-tag {{
    font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
    font-size: 12px;
    color: #444444;
    background: #F4F4F2;
    border: 1px solid #E2E2DE;
    padding: 6px 11px;
  }}
  .grid {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 28px;
  }}
  .col {{
    display: flex;
    flex-direction: column;
  }}
  .col-head {{
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    padding-bottom: 10px;
    border-bottom: 1px solid #D4D4D0;
    margin-bottom: 14px;
  }}
  .col-title {{
    font-size: 15px;
    font-weight: 700;
    color: #111111;
  }}
  .status {{
    font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
    font-size: 12.5px;
    font-weight: 700;
  }}
  .status.fail {{ color: #B91C1C; }}
  .status.pass {{ color: #166534; }}
  .metrics {{
    list-style: none;
    margin-bottom: 16px;
    padding: 12px 14px;
    background: #FAF9F6;
    border: 1px solid #E6E5E0;
  }}
  .metrics li {{
    font-size: 13px;
    line-height: 1.55;
    color: #222222;
    padding-left: 14px;
    position: relative;
  }}
  .metrics li::before {{
    content: "-";
    position: absolute;
    left: 0;
    color: #777777;
  }}
  .excerpt-label {{
    font-size: 11.5px;
    font-weight: 600;
    color: #666666;
    margin-bottom: 8px;
    letter-spacing: 0.01em;
  }}
  .excerpt {{
    flex: 1;
    background: #FFFFFF;
    border: 1px solid #E2E2DE;
    padding: 16px 18px;
    font-family: Georgia, "Times New Roman", serif;
    font-size: 14px;
    line-height: 1.62;
    color: #1A1A1A;
    white-space: pre-wrap;
  }}
  .col.after .excerpt {{
    border-color: #111111;
  }}
</style>
</head>
<body>
  <div class="sheet">
    <div class="header">
      <div>
        <div class="eyebrow">{html.escape(card["domain"])} · Independent A/B Benchmark (Same Model, Same Prompt)</div>
        <h1>{html.escape(card["skill"])}</h1>
        <div class="subtitle">{html.escape(card["subtitle"])}</div>
      </div>
      <div class="verifier-tag">Verifier: {html.escape(card["verifier"])}</div>
    </div>
    <div class="grid">
      <div class="col before">
        <div class="col-head">
          <div class="col-title">Baseline (No Skill)</div>
          <div class="status fail">{html.escape(card["before_status"])}</div>
        </div>
        <ul class="metrics">{before_li}</ul>
        <div class="excerpt-label">{html.escape(card["before_label"])}</div>
        <div class="excerpt">{html.escape(card["before_excerpt"])}</div>
      </div>
      <div class="col after">
        <div class="col-head">
          <div class="col-title">With {html.escape(card["skill"])}</div>
          <div class="status pass">{html.escape(card["after_status"])}</div>
        </div>
        <ul class="metrics">{after_li}</ul>
        <div class="excerpt-label">{html.escape(card["after_label"])}</div>
        <div class="excerpt">{html.escape(card["after_excerpt"])}</div>
      </div>
    </div>
  </div>
</body>
</html>"""


def main():
    with sync_playwright() as p:
        launch_kwargs = {"headless": True}
        if os.path.exists(CHROME_PATH):
            launch_kwargs["executable_path"] = CHROME_PATH
        browser = p.chromium.launch(**launch_kwargs)

        for card in CARDS:
            page = browser.new_page(viewport={"width": 1280, "height": 760}, device_scale_factor=2)
            page.set_content(render_card_html(card), wait_until="load")
            page.wait_for_timeout(150)
            out_file = OUT / f"{card['skill']}-diff.png"
            page.locator("body").screenshot(path=str(out_file))
            print(f"CAPTURED {out_file.relative_to(ROOT)}")
            page.close()

        browser.close()


if __name__ == "__main__":
    main()
