"""Figure: how a request moves through one step, and where the user decides.

Redrawn in the Vivid style from the course figure `vault_step_loop.png` (section 2.1, "Our statistics
agent", agentic-ai-for-statistics-and-data-science at 03dfdb4), with the same eight actions and the
two points at which the user decides. The actions are those of `instructions.md` in
human-agentic-data-analysis (main, c5fbb41): read what the step needs, propose and name the
assumptions, agree the method, take the smallest honest step, write only the section the step owns,
record it in the Analysis Log, say what changed, and ask whether the step is finished.

    cd Code && uv run python ../papers/0006-agentic-ai-data-science-statistics/Code/fig_step_loop.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "Code"))
import viz_style as vs  # noqa: E402

vs.for_paper(__file__)

ROWS = [
    ["The user's\nrequest", "Which step the\ninstructions\nput it in", "Read what\nthat step\nneeds", "Propose it, and\nname what it\nassumes"],
    ["Run the\nsmallest step", "Write only the\nsection that\nstep owns", "Record it in\nthe Analysis\nLog", "Say what changed\nand what is\nstill missing"],
]
GATES = ["The user\nagrees the\nmethod", "The user\ncloses the\nstep"]

W, H = 17.0, 7.5
X0, CW, CH, GAP = 0.3, 2.9, 1.75, 0.48
GW = 2.9
ROW_Y = [4.6, 0.4]          # bottom of each row of cards
FONT = 8.0

for t in vs.themes():
    fig, ax = vs.diagram(W, H)
    vs.eyebrow(ax, X0, ROW_Y[0] + CH + 0.45, "The agent")
    gx = X0 + 4 * (CW + GAP)
    vs.eyebrow(ax, gx, ROW_Y[0] + CH + 0.45, "The user")
    for r, (labels, gate, y) in enumerate(zip(ROWS, GATES, ROW_Y)):
        for i, label in enumerate(labels):
            x = X0 + i * (CW + GAP)
            vs.card(ax, x, y, CW, CH, fill="panel", edge="grid")
            ax.text(x + CW / 2, y + CH / 2, label, ha="center", va="center", fontsize=FONT,
                    color=vs.colour("ink"), linespacing=1.25)
            vs.arrow(ax, (x + CW + 0.06, y + CH / 2), (x + CW + GAP - 0.06, y + CH / 2),
                     colour_name="muted" if i < 3 else "accent")
        vs.card(ax, gx, y, GW, CH, fill="accent")
        ax.text(gx + GW / 2, y + CH / 2, gate, ha="center", va="center", fontsize=FONT,
                fontweight="semibold", color=vs.colour("on_accent"), linespacing=1.25)
    # from the first gate down to the start of the second row
    mid_y = (ROW_Y[0] + ROW_Y[1] + CH) / 2
    ax.plot([gx + GW / 2, gx + GW / 2, X0 + CW / 2], [ROW_Y[0] - 0.08, mid_y, mid_y],
            color=vs.colour("accent"), lw=1.2, solid_capstyle="round", zorder=2)
    vs.arrow(ax, (X0 + CW / 2, mid_y), (X0 + CW / 2, ROW_Y[1] + CH + 0.08))
    vs.save(fig, "step_loop")
