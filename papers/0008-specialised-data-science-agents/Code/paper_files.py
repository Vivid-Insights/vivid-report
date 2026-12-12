"""Shared helpers for this paper's table scripts: where the paper's files are, and how to read a table.

The paper's Markdown is `Report.md` at the top of the workspace while the paper is open, and
`Report.md` in this folder when it is put away; `report_path()` finds whichever names this folder.
"""

import re
from pathlib import Path

PAPER = Path(__file__).resolve().parents[1]
ROOT = PAPER.parents[1]
ADVISOR = PAPER / "Attachments" / "Agentic-ML-Advisor"
TABLES = PAPER / "Code" / "outputs" / "tables"


def report_path() -> Path:
    folder = f"papers/{PAPER.name}"
    for p in (ROOT / "Report.md", PAPER / "Report.md"):
        if p.exists() and re.search(rf'^folder:\s*"?{re.escape(folder)}"?\s*$', p.read_text(encoding="utf-8"), re.M):
            return p
    raise SystemExit(f"No Report.md names {folder} in its front matter.")


def table_rows(lines) -> list[str]:
    """The Markdown table rows (header, rule and body) among the lines, as written."""
    return [ln.rstrip() for ln in lines if ln.lstrip().startswith("|")]


def report_table(block_id: str) -> list[str] | None:
    """The table rows of the `::: table {#block_id}` block in the report, or None if it is not there yet."""
    text = report_path().read_text(encoding="utf-8")
    m = re.search(rf"^::: table \{{#{re.escape(block_id)}\}}\n(.*?)^:::$", text, re.M | re.S)
    if not m:
        return None
    return table_rows(ln.removeprefix("> ") for ln in m.group(1).splitlines())


def write_and_check(name: str, block_id: str, rows: list[str]) -> None:
    """Write the table to Code/outputs/tables/<name>.md, then check the report's table against it."""
    TABLES.mkdir(parents=True, exist_ok=True)
    out = TABLES / f"{name}.md"
    out.write_text("\n".join(rows) + "\n", encoding="utf-8")
    print(f"  table: {out.relative_to(PAPER)}")
    in_report = report_table(block_id)
    if in_report is None:
        print(f"  {block_id}: not in the report yet")
    elif in_report == rows:
        print(f"  {block_id}: the report's table matches, row for row")
    else:
        for i, (a, b) in enumerate(zip(in_report + [""] * len(rows), rows + [""] * len(in_report))):
            if a != b:
                raise SystemExit(f"{block_id}: row {i + 1} differs\n  report: {a}\n  source: {b}")
