"""Figure: what is in the agent's context at three of the eight steps.

Redrawn in the Vivid style from the course figure `context_anatomy_project.png` (section 2.1, "Our
statistics agent", agentic-ai-for-statistics-and-data-science at 03dfdb4), with the same three steps
and the same contents. The instructions are about 12,000 words (`instructions.md` on the `forests`
branch of human-agentic-data-analysis, 9508626). The course figure's count of rows in the raw data is
left out because it could not be traced to a saved output.

    cd Code && uv run python ../papers/0006-agentic-ai-data-science-statistics/Code/fig_context_by_step.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "Code"))
import viz_style as vs  # noqa: E402

vs.for_paper(__file__)

SHARED = ["System prompt and tools", "The instructions, 12,000 words"]
STEPS = [  # (eyebrow, title, what the step reads, what it leaves out, what it writes)
    ("Step 2", "Framing the question",
     ["Appendix: Data Summary", "Column names and units", "The candidate questions"],
     "Off limits: patterns in the data", "The research question"),
    ("Step 4", "Methods and results",
     ["Appendix: the sub-questions", "The script that fits the model", "Its output: estimates, intervals",
      "Report: Methods, Results", "Sample report: same sections"],
     "Never opened: the raw data", "Methods and Results"),
    ("Step 6", "Background and abstract",
     ["Report, start to finish", "The papers", "Sample report: same sections"],
     "Not needed: code and data", "Background and Abstract"),
]

W, H = 17.0, 9.3
X0, CW, GAP = 0.3, 5.2, 0.4
PAD, RH, RG = 0.25, 0.62, 0.14        # padding inside a column, row height, gap between rows
TOP = H - 1.35                         # top of the column cards
FONT = 7.8

for t in vs.themes():
    fig, ax = vs.diagram(W, H)
    for i, (eb, title, reads, left_out, writes) in enumerate(STEPS):
        x = X0 + i * (CW + GAP)
        vs.eyebrow(ax, x, H - 0.45, eb)
        vs.display(ax, x, H - 0.62, title, size=10, va="top")
        rows = [(s, "shared") for s in SHARED] + [(r, "step") for r in reads] + [(left_out, "out")]
        n = len(rows)
        col_h = 2 * PAD + n * RH + (n - 1) * RG
        vs.card(ax, x, TOP - col_h, CW, col_h, fill="panel", edge="grid")
        for k, (label, kind) in enumerate(rows):
            ry = TOP - PAD - (k + 1) * RH - k * RG
            rx, rw = x + PAD, CW - 2 * PAD
            if kind == "shared":
                vs.card(ax, rx, ry, rw, RH, fill="surface", edge="grid", radius=0.12)
                colour = "muted"
            elif kind == "step":
                vs.card(ax, rx, ry, rw, RH, fill="wash", edge="accent", radius=0.12)
                colour = "ink"
            else:
                p = vs.card(ax, rx, ry, rw, RH, fill="none", edge="muted", radius=0.12)
                p.set_linestyle((0, (3, 2)))
                colour = "muted"
            ax.text(rx + 0.2, ry + RH / 2, label, fontsize=FONT, va="center", color=vs.colour(colour),
                    fontstyle="italic" if kind == "out" else "normal")
        wy = TOP - col_h - 0.5
        vs.eyebrow(ax, x, wy, "Writes", size=6.8)
        ax.text(x, wy - 0.42, writes, fontsize=8.5, va="baseline", color=vs.colour("accent_text"),
                fontweight="semibold")
    vs.save(fig, "context_by_step")
