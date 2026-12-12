"""Figure: the same Auto MPG question before a FRAMEWORK change, at the first attempt after it, and after a redo.

Crops three of the author's screenshots of the Auto MPG session (14 November 2026) to the question box,
and saves each as one panel. Nothing else is changed: no scaling, no marks, no recolouring. The
screenshots in `Attachments/media/screenshots/` are left as they are; their checksums are in
`Attachments/media/screenshots.sha256`.

    (a) "13 - Metric question in plain words.png..png": the question before the change (asked 19:24 UTC)
    (b) "13a - Metric question first try.png": the first attempt after the change (20:30 UTC)
    (c) "13b - Metric question after redo.png": after the author asked the agent to redo the options (20:44 UTC)

Each crop starts at the question box's top border, found as the first row of the box's grey rule
(RGB 228, 228, 228); 13b is the question box already. The times are those of the session f74e09a5.

    cd Code && uv run python ../papers/0008-specialised-data-science-agents/Code/fig_option_rule.py
"""

from pathlib import Path

from PIL import Image

PAPER = Path(__file__).resolve().parents[1]
SHOTS = PAPER / "Attachments" / "media" / "screenshots" / "Auto MPG"
OUT = PAPER / "Code" / "outputs" / "figures"

# (panel, screenshot, top row of the question box, or None for the whole image)
PANELS = [
    ("a", "13 - Metric question in plain words.png..png", 467),
    ("b", "13a - Metric question first try.png", 150),
    ("c", "13b - Metric question after redo.png", None),
]
BORDER = (228, 228, 228)

OUT.mkdir(parents=True, exist_ok=True)
for panel, name, top in PANELS:
    im = Image.open(SHOTS / name).convert("RGB")
    w, h = im.size
    if top is not None:
        row = {im.getpixel((x, top)) for x in range(40, w - 40, 40)}
        if row != {BORDER}:
            raise SystemExit(f"{name}: row {top} is not the question box's top border")
        im = im.crop((0, top, w, h))
    path = OUT / f"option_rule_{panel}.png"
    im.save(path)
    print(f"  figure: {path.relative_to(PAPER)}  ({name}, crop from row {top or 0}, {im.size[0]} x {im.size[1]} px)")
