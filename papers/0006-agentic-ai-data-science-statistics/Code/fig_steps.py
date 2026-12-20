"""Figure: the nine steps of an analysis with the agent, and what the user decides at each.

The steps and their order are those of `instructions.md` in human-agentic-data-analysis (main,
cbad9b0), `The Nine Steps`, where step 8, Review, was added after the course; the one-line descriptions follow course section 1.1 ("A step by step
approach to data science", agentic-ai-for-statistics-and-data-science at 03dfdb4).

    cd Code && uv run python ../papers/0006-agentic-ai-data-science-statistics/Code/fig_steps.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "Code"))
import viz_style as vs  # noqa: E402

vs.for_paper(__file__)

# (title, what happens, from course 1.1)
STEPS = [
    ("Import and\nscope the data", "The user decides which\npart of the data to use"),
    ("Frame the question", "The question is agreed\nbefore anything is tested"),
    ("Visualisation", "Each chart is proposed\nand agreed, then made"),
    ("Statistical\ntests", "The method and its\nassumptions agreed first"),
    ("Conclusions and\nlimitations", "Each limitation beside\nthe conclusion it qualifies"),
    ("Background and\nabstract", "The literature goes in;\nthe abstract is written last"),
    ("Read through", "The agent lists what is\nwrong; the user decides"),
    ("Review", "The agent reviews it as an\noutside reader; the user decides"),
    ("Export", "A Word or PDF file;\nthe Markdown stays true"),
]

W, H = 17.0, 9.0
NCOL = 3
X0, CW, CH, GAP, VGAP = 0.3, 5.2, 2.35, 0.4, 0.65
ROW_Y = [H - 0.3 - CH - r * (CH + VGAP) for r in range(3)]

for t in vs.themes():
    fig, ax = vs.diagram(W, H)
    for k, (title, note) in enumerate(STEPS):
        r, i = divmod(k, NCOL)
        x, y = X0 + i * (CW + GAP), ROW_Y[r]
        vs.card(ax, x, y, CW, CH, fill="panel", edge="grid")
        vs.eyebrow(ax, x + 0.28, y + CH - 0.42, f"Step {k + 1}")
        vs.display(ax, x + 0.28, y + CH - 0.62, title.replace("\n", " "), size=10, va="top", linespacing=1.15)
        ax.text(x + 0.28, y + 0.25, note, fontsize=7.6, color=vs.colour("muted"), va="bottom",
                linespacing=1.3)
        if i < NCOL - 1:
            vs.arrow(ax, (x + CW + 0.06, y + CH / 2), (x + CW + GAP - 0.06, y + CH / 2), colour_name="muted")
        elif r < 2:
            # from the end of one row down to the start of the next
            xr, xl = x + CW / 2, X0 + CW / 2
            mid = y - VGAP / 2
            ax.plot([xr, xr, xl], [y - 0.06, mid, mid], color=vs.colour("muted"), lw=1.2, zorder=2)
            vs.arrow(ax, (xl, mid), (xl, ROW_Y[r + 1] + CH + 0.06), colour_name="muted")
    vs.save(fig, "steps")
