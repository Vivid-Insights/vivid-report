"""Table: applications of a rule in the Decision Records in force, by provenance tag, for the six analyses.

Reads `Code/outputs/project/provenance_tally.md` as copied from commit 3ba97f5 of the Agentic ML Advisor
(`Attachments/Agentic-ML-Advisor/`). Its table is kept number for number; only names change, as agreed
with the author on 12 December 2026: the column `Rule rows` is named `Applications of a rule`, `UNLISTED`
is named `Not in the guide` and `no tag` is `No tag`; the row `Heart Failure (original)` is named
`Heart Failure`, as in Table 1; and the bold comes off the total row.

Writes `Code/outputs/tables/tag_tally.md` and checks the report's table (`::: table {#tab-tally}`) against
it. Also prints the numbers the text gives and that the table does not hold: the rows that trace to the
book ([B] + [B→I]) and the rows that carry [I] when counted by mention, from the file's own note.

    cd Code && uv run python ../papers/0008-specialised-data-science-agents/Code/tab_tag_tally.py
"""

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from paper_files import ADVISOR, report_path, table_rows, write_and_check  # noqa: E402

SOURCE = ADVISOR / "Code" / "outputs" / "project" / "provenance_tally.md"
RENAME = {"Rule rows": "Applications of a rule", "UNLISTED": "Not in the guide", "no tag": "No tag"}
RENAME_ROWS = {"Heart Failure (original)": "Heart Failure"}

text = SOURCE.read_text(encoding="utf-8")
rows = table_rows(text.splitlines())
header = [c.strip() for c in rows[0].strip("|").split("|")]
rows[0] = "| " + " | ".join(RENAME.get(c, c) for c in header) + " |"
rows = [r.replace("**", "") for r in rows]
for old, new in RENAME_ROWS.items():
    rows = [f"| {new} |" + r[len(f"| {old} |"):] if r.startswith(f"| {old} |") else r for r in rows]

total = [c.strip() for c in rows[-1].strip("|").split("|")]
if total[0] != "All six":
    raise SystemExit("The last row of the tally is not the total for all six analyses.")
cols = dict(zip([RENAME.get(c, c) for c in header], total))
book = int(cols["[B]"]) + int(cols["[B→I]"])
mentions = re.search(r"Tag mentions .*?\[I\] (\d+)", text)
if not mentions:
    raise SystemExit("The file's count of tag mentions is missing.")
i_mentions = int(mentions.group(1))

write_and_check("tag_tally", "tab-tally", rows)
print(f"  applications of a rule: {cols['Applications of a rule']}; trace to the book: {book}; "
      f"[I] by strongest tag: {cols['[I]']}; carry [I] by mention: {i_mentions} "
      f"({i_mentions - int(cols['[I]'])} counted under another tag)")

prose = report_path().read_text(encoding="utf-8")
for n in (cols["Applications of a rule"], str(book), str(i_mentions), str(i_mentions - int(cols["[I]"]))):
    if n not in prose:
        print(f"  note: {n} does not appear in the report yet")
