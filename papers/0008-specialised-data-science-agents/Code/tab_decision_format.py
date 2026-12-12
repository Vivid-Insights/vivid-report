"""Table: the five FRAMEWORK changes that built up how a decision is put to the user.

Reads table B of `Code/outputs/project/framework_changes.md` as copied from commit 3ba97f5 of the Agentic ML
Advisor (`Attachments/Agentic-ML-Advisor/`) and takes the rows W2, W4, W23, W26 and W28: the changes that
alter how a single decision is put to the user (the message, the question and its options), agreed with
the author on 12 December 2026. The change is given as the file gives it, without its commit; "Florentine"
in the file's "Prompted by" is written "the author", and "beginner use" "as a beginner user". No dates and
no change IDs are shown in the report; the file keeps them, and `Code/outputs/tables/decision_format_ids.md`
gives each row with its ID for the Appendix.

Checks the sentence the report gives on which analysis ran under which change, against the dates each
analysis's appendix records:
- the original Heart Failure analysis ended before W2;
- W2 was made while Sepsis was worked through, on its last recorded day;
- W4 was made after the Heart Failure rerun and Mobile Price, and before Student Dropout;
- W23 was made after Student Dropout;
- W26 and W28 were made while Auto MPG was worked through.

Writes `Code/outputs/tables/decision_format.md` and checks the report's table (`::: table {#tab-decision-format}`).

    cd Code && uv run python ../papers/0008-specialised-data-science-agents/Code/tab_decision_format.py
"""

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from paper_files import ADVISOR, write_and_check  # noqa: E402

SOURCE = ADVISOR / "Code" / "outputs" / "project" / "framework_changes.md"
DEMO = ADVISOR / "Demonstration"
ROWS = ["W2", "W4", "W23", "W26", "W28"]
MONTH = {"Oct": 10, "Nov": 11, "October": 10, "November": 11}


def span(appendix: str) -> tuple[tuple[int, int], tuple[int, int]]:
    """Earliest and latest (month, day) of 2026 written in an analysis's appendix."""
    t = (DEMO / appendix).read_text(encoding="utf-8")
    dates = [(int(m), int(d)) for m, d in re.findall(r"2026-(1[01])-(\d{2})", t)]
    dates += [(MONTH[m], int(d)) for d, m in re.findall(r"(\d{1,2}) (October|November) 2026", t)]
    return min(dates), max(dates)


text = SOURCE.read_text(encoding="utf-8")
found = {}
for cid, date, change, prompted in re.findall(r"^\| (W\d+) \| (\d+ \w{3}) \| ([^|]+) \| ([^|]+) \|", text, re.M):
    day, mon = date.split()
    found[cid] = ((MONTH[mon], int(day)), change.strip(), prompted.strip())

when = {c: found[c][0] for c in ROWS}
hf, sepsis = span("Heart Failure/Demonstration Appendix.md"), span("Sepsis/Appendix.md")
mobile, rerun = span("Mobile Price/Appendix.md"), span("Heart Failure rerun/Appendix.md")
dropout, auto = span("Student Dropout/Appendix.md"), span("Auto MPG/Appendix.md")
checks = {
    "Heart Failure ended before W2": hf[1] < when["W2"],
    "W2 within Sepsis": sepsis[0] <= when["W2"] <= sepsis[1],
    "W4 after Mobile Price and the rerun, before Student Dropout": max(mobile[1], rerun[1]) < when["W4"] < dropout[0],
    "W23 after Student Dropout": dropout[1] < when["W23"],
    "W26 and W28 within Auto MPG": all(auto[0] <= when[c] <= auto[1] for c in ("W26", "W28")),
}
for name, ok in checks.items():
    if not ok:
        raise SystemExit(f"Not borne out by the analyses' records: {name}")
    print(f"  checked: {name}")

rows = ["| What changed, as recorded | Prompted by |", "| --- | --- |"]
with_ids = ["| Change | What changed, as recorded | Prompted by |", "| --- | --- | --- |"]
for c in ROWS:
    change = re.sub(r"\s*\(`[^)]*`\)\s*$", "", found[c][1])
    prompted = found[c][2].replace("Florentine's", "the author's").replace("Florentine", "the author")
    prompted = prompted.replace("beginner use", "as a beginner user")
    prompted = prompted[0].upper() + prompted[1:]
    rows.append(f"| {change} | {prompted} |")
    with_ids.append(f"| {c} | {change} | {prompted} |")

write_and_check("decision_format", "tab-decision-format", rows)
(Path(__file__).resolve().parent / "outputs" / "tables" / "decision_format_ids.md").write_text(chr(10).join(with_ids) + chr(10), encoding="utf-8")
print("  table: Code/outputs/tables/decision_format_ids.md (with change IDs, for the Appendix)")
