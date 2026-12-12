"""Table: test errors of the recommended models on the workspace's split, with intervals and differences.

Reads the table under `## Results` in `Code/outputs/evaluation/shared_split.md`, as copied from commit 3ba97f5
of the Agentic ML Advisor (`Attachments/Agentic-ML-Advisor/`). Every number is kept as the file gives it.
Three things change in the layout, as agreed with the author on 12 December 2026: each error is written
with its interval in brackets, the models are named more shortly (NAMES below), and a minus sign is written
"−" rather than "-". Writes `Code/outputs/tables/shared_split.md` and checks the report's table
(`::: table {#tab-shared}`) against it.

    cd Code && uv run python ../papers/0008-specialised-data-science-agents/Code/tab_shared_split.py
"""

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from paper_files import ADVISOR, table_rows, write_and_check  # noqa: E402

SOURCE = ADVISOR / "Code" / "outputs" / "evaluation" / "shared_split.md"
NAMES = {
    "Baseline: average fuel use of the training cars": "Average fuel use of the training cars",
    "Workspace: k-nearest neighbours (recorded predictions)": "Workspace: k-nearest neighbours",
    "Claude: tuned gradient boosting (its procedure re-run on our training cars)": "Claude: tuned gradient boosting, its procedure re-run",
    "Gemini: tuned Extra Trees (our reconstruction)": "Gemini: tuned extra trees, rebuilt",
    "Gemini: gradient boosting, default settings (our reconstruction)": "Gemini: gradient boosting, default settings, rebuilt",
}
HEADER = ["Model", "RMSE", "RMSE 95% interval", "RMSE minus workspace (95% interval)",
          "MAE", "MAE 95% interval", "MAE minus workspace (95% interval)"]


def minus(s: str) -> str:
    return re.sub(r"(?<![\w])-(?=\d)", "−", s)


text = SOURCE.read_text(encoding="utf-8")
section = re.search(r"^## Results\n(.*?)(?=^## )", text, re.M | re.S).group(1)
rows = table_rows(section.splitlines())
if [c.strip() for c in rows[0].strip("|").split("|")] != HEADER:
    raise SystemExit("The Results table's columns are not the expected ones.")
out = ["| Model | Root mean squared error (95 % interval) | Difference from the workspace (95 % interval) "
       "| Mean absolute error (95 % interval) | Difference from the workspace (95 % interval) |",
       "| --- | --- | --- | --- | --- |"]
for r in rows[2:]:
    c = [x.strip() for x in r.strip("|").split("|")]
    if c[0] not in NAMES:
        raise SystemExit(f"Unexpected model: {c[0]}")
    out.append("| " + " | ".join([NAMES[c[0]], f"{c[1]} ({c[2]})", minus(c[3]), f"{c[4]} ({c[5]})", minus(c[6])]) + " |")
if len(out) != 2 + len(NAMES):
    raise SystemExit("Not every model was found.")

write_and_check("shared_split", "tab-shared", out)
