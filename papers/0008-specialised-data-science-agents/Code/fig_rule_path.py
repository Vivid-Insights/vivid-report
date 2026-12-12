"""Figure 1: one rule's path from the book to a Decision Record, in the Auto MPG analysis.

Upper row, the rule: the book's advice (Lindholm et al., 2026, p. 332, "Try Simple Things First");
the guide's rule (`ML Guide.md` §7 principle 3 and §19 step 3, tagged [B SML p. 332]) with its
threshold (§19 step 2, below half a spread, tagged [I]); the core applying it to Auto MPG's
cross-validation results (`Code/Auto_MPG/core_recommend.py`); and the Decision Record DR-35
(`Demonstration/Auto MPG/Appendix.md`). Lower row, the decisions the user takes
(`instructions.md`, steps 2, 4b and 4g). Every label is taken from those files, at commit 3ba97f5
of the Agentic ML Advisor; the numbers are DR-35's.

    cd Code && uv run python ../papers/0008-specialised-data-science-agents/Code/fig_rule_path.py
"""

import sys
import textwrap
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "Code"))
import viz_style as vs  # noqa: E402

vs.for_paper(__file__)

# (eyebrow, title, body) for the rule's path, left to right
PATH = [
    ("The book · p. 332", "Try simple things first",
     "Start with a low-complexity model: it lowers the risk of ending with a too-complicated "
     "model where a simpler one would have been just as good."),
    ("The guide · §19", "Fewest add-ons",
     "Among configurations that cannot be told apart, recommend the one with the fewest add-ons. "
     "Cannot be told apart: a margin below half a spread."),
    ("The core · Auto MPG", "Applies the rule",
     "k-nearest neighbours best. Linear regression and linear regression with polynomial terms "
     "within half a spread. Fewest add-ons, then prior score: k-nearest neighbours."),
    ("Record · DR-35", "Records the choice",
     "Each margin, the rules with their tags, the threshold and the version of the code. "
     "Recommendation: k-nearest neighbours."),
]
# tags shown on the guide's card: (tag, what it marks, colour) — a colour per tag, as in every figure
TAGS = [("[B]", "the rule", "primary"), ("[I]", "the threshold", "secondary")]
# the user's decisions: (eyebrow, text, index of the path card it acts on, where the card sits)
USER = [
    ("Step 2", "Sets the success criterion and the metric", 2, 1),
    ("Step 4b", "Approves the core before its first output is used", 2, 2),
    ("Step 4g", "Approves the single evaluation on the test data", 3, 3),
]

W, H = 22, 10.45
GUTTER, RIGHT, GAP = 2.55, 0.25, 0.8
CW = (W - GUTTER - RIGHT - GAP * (len(PATH) - 1)) / len(PATH)
PAD = 0.2
CHARS = int((CW - 2 * PAD) * 7.6)       # Inter at 7.5 pt
PATH_Y, PATH_H = 4.35, 5.45
USER_Y, USER_H = 0.55, 2.15

for t in vs.themes():
    fig, ax = vs.diagram(W, H)
    xs = [GUTTER + i * (CW + GAP) for i in range(len(PATH))]

    # lane labels
    vs.eyebrow(ax, 0.25, PATH_Y + PATH_H - 0.45, "The rule", colour_name="accent_text")
    ax.text(0.25, PATH_Y + PATH_H - 0.7, "from the book\nto the record", fontsize=7.5, color=t.muted,
            va="top", linespacing=1.3)
    vs.eyebrow(ax, 0.25, USER_Y + USER_H - 0.45, "The user", colour_name="accent_text")
    ax.text(0.25, USER_Y + USER_H - 0.7, "decides", fontsize=7.5, color=t.muted, va="top")

    for i, (brow, title, body) in enumerate(PATH):
        x = xs[i]
        vs.card(ax, x, PATH_Y, CW, PATH_H, fill="panel", radius=0.16)
        vs.eyebrow(ax, x + PAD, PATH_Y + PATH_H - 0.45, brow, colour_name="muted", size=6.3)
        ax.text(x + PAD, PATH_Y + PATH_H - 0.65, title, fontsize=9.5, fontweight="semibold",
                color=t.ink, va="top")
        ax.text(x + PAD, PATH_Y + PATH_H - 1.3, textwrap.fill(body, CHARS), fontsize=7.5,
                color=t.ink, va="top", linespacing=1.4)
        if i:
            y = PATH_Y + PATH_H / 2
            vs.arrow(ax, (x - GAP + 0.12, y), (x - 0.12, y), lw=1.2, head=8)

    # the provenance tags on the guide's card
    gx = xs[1] + PAD
    for k, (tag, what, col) in enumerate(TAGS):
        ty = PATH_Y + 0.35 + (len(TAGS) - 1 - k) * 0.55
        vs.card(ax, gx, ty - 0.08, 0.72, 0.42, fill=col, radius=0.08, zorder=2)
        ax.text(gx + 0.36, ty + 0.13, tag, fontsize=7.5, fontweight="bold", color=t.on_accent,
                ha="center", va="center", zorder=3)
        ax.text(gx + 0.9, ty + 0.13, what, fontsize=7.5, color=t.ink, va="center")

    # the user's decisions, each joined to the part of the path it acts on
    for brow, text, target, slot in USER:
        x = xs[slot]
        vs.card(ax, x, USER_Y, CW, USER_H, fill="wash", radius=0.16)
        vs.card(ax, x, USER_Y + USER_H - 0.06, CW, 0.06, fill="accent", radius=0.0, zorder=2)
        vs.eyebrow(ax, x + PAD, USER_Y + USER_H - 0.45, brow, colour_name="accent_text", size=6.3)
        ax.text(x + PAD, USER_Y + USER_H - 0.7, textwrap.fill(text, CHARS), fontsize=7.5,
                color=t.ink, va="top", linespacing=1.4)
        sx = x + CW / 2
        tx = xs[target] + CW / 2 + (-0.6 if slot < target else 0.0)
        vs.arrow(ax, (sx, USER_Y + USER_H + 0.08), (tx, PATH_Y - 0.1), lw=1.0, head=7,
                 colour_name="accent_text")

    vs.save(fig, "rule_path")
