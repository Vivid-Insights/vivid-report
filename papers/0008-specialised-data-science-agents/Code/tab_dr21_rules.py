"""Table: the rules applied in DR-21, the record of the final choice in Mobile Price, as the record gives them.

Reads `Demonstration/Mobile Price/Appendix.md` as copied from commit 3ba97f5 of the Agentic ML Advisor
(`Attachments/Agentic-ML-Advisor/`), takes the table under **Rules applied** in DR-21 unchanged, and
writes it to `Code/outputs/tables/dr21_rules_applied.md`. If the report holds the table
(`::: table {#tab-dr21}`), it checks that every row is word for word the record's, and stops if not.

    cd Code && uv run python ../papers/0008-specialised-data-science-agents/Code/tab_dr21_rules.py
"""

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from paper_files import ADVISOR, table_rows, write_and_check  # noqa: E402

SOURCE = ADVISOR / "Demonstration" / "Mobile Price" / "Appendix.md"

text = SOURCE.read_text(encoding="utf-8")
record = re.search(r"^### DR-21 .*?(?=^### )", text, re.M | re.S)
if not record:
    raise SystemExit("DR-21 not found in the Mobile Price appendix.")
block = re.search(r"^\*\*Rules applied\*\*\n(.*?)^\*\*Thresholds applied\*\*", record.group(0), re.M | re.S)
if not block:
    raise SystemExit("DR-21 has no Rules applied table.")
rows = table_rows(block.group(1).splitlines())
if len(rows) != 2 + 7:
    raise SystemExit(f"Expected a header, a rule and seven rows; found {len(rows)} lines.")

write_and_check("dr21_rules_applied", "tab-dr21", rows)
