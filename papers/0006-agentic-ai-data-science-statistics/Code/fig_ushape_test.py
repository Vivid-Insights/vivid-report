"""Figure: how an inverted U is tested — the drawing the agent was asked to make before the test was run.

Redrawn in the Vivid style from the deforestation analysis, `Code/14_figure_ushape_method.py` on the
`forests` branch of human-agentic-data-analysis (9508626), with the same chosen coefficients. Nothing
is fitted or read from data. Each panel is y = a (x - peak)^2 + c on x in [0, 1], where x stands for log
income across the observed range. Left: the peak lies inside the range, so the slope is positive at the
low end and negative at the high end. Right: the peak lies below the range, so both end slopes are
negative although the squared term is negative too.

    cd Code && uv run python ../papers/0006-agentic-ai-data-science-statistics/Code/fig_ushape_test.py
"""

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "Code"))
import viz_style as vs  # noqa: E402

vs.for_paper(__file__)

PANELS = [  # chosen, not estimated (as in the original script)
    {"peak": 0.45, "a": -6.0, "c": 1.5, "title": "The curve turns inside the range"},
    {"peak": -0.40, "a": -2.0, "c": 2.0, "title": "The curve bends but does not turn"},
]
x = np.linspace(0, 1, 400)
HALF = 0.14  # half-length of each tangent, in x

for t in vs.themes():
    fig, axes = vs.figure(16, 7.0, ncols=2, sharey=True)
    for ax, p in zip(axes, PANELS):
        a, peak, c = p["a"], p["peak"], p["c"]
        ax.plot(x, a * (x - peak) ** 2 + c, color=vs.colour("primary"), lw=2.2)
        for x0, ha in ((0.0, "left"), (1.0, "right")):
            y0 = a * (x0 - peak) ** 2 + c
            s = 2 * a * (x0 - peak)
            xs = np.array([x0 - HALF, x0 + HALF])
            ax.plot(xs, y0 + s * (xs - x0), color=vs.colour("secondary"), lw=1.6)
            ax.plot([x0], [y0], "o", color=vs.colour("secondary"), ms=5)
            sign = "slope positive" if s > 0 else "slope negative"
            dx = 0.06 if ha == "left" else -0.06
            # put the label on the side of the point away from the curve
            above = (s < 0) if ha == "left" else (s > 0)
            ax.text(x0 + dx, y0 + (0.3 if above else -0.32), sign, fontsize=9, color=vs.colour("secondary"),
                    ha=ha, va="bottom" if above else "top")
        ax.set_title(p["title"], fontsize=10)
        ax.set_xlim(-0.2, 1.2)
        ax.set_xticks([0, 1], ["lowest\nincome", "highest\nincome"])
        ax.set_xlabel("Log income, across the observed range")
    axes[0].set_ylabel("Log odds of forest loss")
    axes[0].set_yticks([])
    axes[0].set_ylim(-3.5, 2.45)  # room for the labels above and below the end points
    vs.save(fig, "ushape_test")
