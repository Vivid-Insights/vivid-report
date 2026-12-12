"""Table: the eleven criteria used to score the reports, what a Yes requires, and where each comes from.

Reads the table under `## Criteria` in `Code/outputs/evaluation/scoring_checklist.md`, as copied from
commit 3ba97f5 of the Agentic ML Advisor (`Attachments/Agentic-ML-Advisor/`), and keeps it word for word.
Checks that it holds eleven criteria, numbered 1 to 11, writes `Code/outputs/tables/criteria.md`, and
checks the report's table (`::: table {#tab-criteria}`) against it, row for row.

    cd Code && uv run python ../papers/0008-specialised-data-science-agents/Code/tab_criteria.py
"""

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from paper_files import ADVISOR, table_rows, write_and_check  # noqa: E402

SOURCE = ADVISOR / "Code" / "outputs" / "evaluation" / "scoring_checklist.md"

text = SOURCE.read_text(encoding="utf-8")
section = re.search(r"^## Criteria\n(.*?)(?=^## )", text, re.M | re.S)
if not section:
    raise SystemExit("No Criteria section in the checklist.")
rows = table_rows(section.group(1).splitlines())
numbers = [r.split("|")[1].strip() for r in rows[2:]]
if numbers != [str(i) for i in range(1, 12)]:
    raise SystemExit(f"Expected criteria 1 to 11; found {numbers}")

write_and_check("criteria", "tab-criteria", rows)
