"""Table: the scores of the workspace report and the two chat reports on the eleven criteria.

Reads the table under `## Summary` in `Code/outputs/evaluation/scores.md`, as copied from commit 3ba97f5 of
the Agentic ML Advisor (`Attachments/Agentic-ML-Advisor/`). Keeps the eleven rows word for word, takes the
bold off, and replaces the file's one total row by three: the book's criteria (1–5, 7 and 10), ours (6, 8,
9 and 11), and all eleven. The sources of the criteria are those of `scoring_checklist.md`. Checks that the
all-eleven counts equal the file's own total row, writes `Code/outputs/tables/scores.md`, and checks the
report's table (`::: table {#tab-scores}`) against it.

    cd Code && uv run python ../papers/0008-specialised-data-science-agents/Code/tab_scores.py
"""

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from paper_files import ADVISOR, table_rows, write_and_check  # noqa: E402

SOURCE = ADVISOR / "Code" / "outputs" / "evaluation" / "scores.md"
BOOK, OURS = {1, 2, 3, 4, 5, 7, 10}, {6, 8, 9, 11}
REPORTS = ["Workspace", "Claude", "Gemini"]

text = SOURCE.read_text(encoding="utf-8")
section = re.search(r"^## Summary\n(.*?)(?=^Copilot and DeepSeek|^## )", text, re.M | re.S).group(1)
rows = [r.replace("**", "") for r in table_rows(section.splitlines())]
header, rule, body, total = rows[0], rows[1], rows[2:13], rows[13]
cells = [[c.strip() for c in r.strip("|").split("|")] for r in body]
if [c[0] for c in cells] != [str(i) for i in range(1, 12)] or [c.strip() for c in header.strip("|").split("|")][2:] != REPORTS:
    raise SystemExit("The summary table is not the eleven criteria for Workspace, Claude and Gemini.")


def counts(group: set[int]) -> list[str]:
    out = []
    for k in range(len(REPORTS)):
        s = [c[2 + k] for c in cells if int(c[0]) in group]
        out.append(f"{s.count('Yes')} / {s.count('Partly')} / {s.count('No')}")
    return out


stated = [c.strip() for c in total.strip("|").split("|")][2:]
if counts(BOOK | OURS) != stated:
    raise SystemExit(f"All-eleven counts {counts(BOOK | OURS)} differ from the file's {stated}")
out = [header, rule] + body
for label, group in (("Book's criteria (1–5, 7, 10): Yes / Partly / No", BOOK),
                     ("Our criteria (6, 8, 9, 11): Yes / Partly / No", OURS),
                     ("All eleven: Yes / Partly / No", BOOK | OURS)):
    out.append(f"| | {label} | " + " | ".join(counts(group)) + " |")

write_and_check("scores", "tab-scores", out)
