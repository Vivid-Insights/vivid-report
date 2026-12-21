"""Screenshots of the sections of the Ask-Afya storyboard that the Results show.

Reads the saved copy of the storyboard in Attachments/ (never the live file) and writes one PNG per
section into Code/outputs/figures/storyboard/. Each image is the section's own box, title included.

Run:  cd Code && uv run --with playwright python ../papers/0005-storyboard-for-conversers/Code/screenshot_storyboard.py
Needs Google Chrome installed (Playwright drives it with channel="chrome"; no browser download).
"""
from pathlib import Path

from playwright.sync_api import sync_playwright

PAPER = Path(__file__).resolve().parents[1]
SOURCE = PAPER / "Attachments" / "ask-afya-storyboard-2026-12-21.html"
OUT = PAPER / "Code" / "outputs" / "figures" / "storyboard"

# name -> id of the element inside the section whose enclosing .section is photographed
SECTIONS = {
    "overview-what": "overview-pitch",
    "overview-audience": "overview-personas",
    "overview-states": "overview-states",
    "overview-examples": "overview-examples",
    "overview-capabilities": "overview-capabilities",
    "overview-scope": "overview-scope",
    "overview-outofscope": "overview-outofscope",
    "overview-disclaimer": "overview-disclaimer",
}

OUT.mkdir(parents=True, exist_ok=True)
with sync_playwright() as p:
    browser = p.chromium.launch(channel="chrome")
    page = browser.new_page(viewport={"width": 1700, "height": 900}, device_scale_factor=1.5)
    page.goto(SOURCE.as_uri())
    page.wait_for_timeout(1500)
    for name, element_id in SECTIONS.items():
        section = page.locator(f"#{element_id}").locator("xpath=ancestor-or-self::div[contains(@class,'section')][1]")
        section.screenshot(path=str(OUT / f"{name}.png"))
        print("wrote", name)
    browser.close()
