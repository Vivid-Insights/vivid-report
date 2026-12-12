"""Table: whether the prior ranking's first configuration led the cross-validation, in each of the six analyses.

Each analysis's final Decision Record gives its prior agreement (`ML Guide.md` §17): agree if the
cross-validation winner is the prior's first, partial if it is in the prior's top two, disagree
otherwise; configurations added in the diagnosis loop are left out. This script reads the six records
from the copies of commit 3ba97f5 of the Agentic ML Advisor (`Attachments/Agentic-ML-Advisor/Demonstration/`),
checks that each record in force gives the agreement stated here and that each reason quoted here is
word for word in its record, and writes `Code/outputs/tables/prior_agreement.md`. It then checks the
report's table (`::: table {#tab-prior}`) against it.

Two final records in force reproduce an earlier record's confidence unchanged, and their reason is
quoted from that earlier record: Heart Failure's DR-19 (from DR-18) and Sepsis's DR-20, which re-ran the
same recommendation under a changed core before the test (from DR-18). Auto MPG's reason is quoted after
its bold "disagree".

    cd Code && uv run python ../papers/0008-specialised-data-science-agents/Code/tab_prior_agreement.py
"""

import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from paper_files import ADVISOR, write_and_check  # noqa: E402

DEMO = ADVISOR / "Demonstration"
# (analysis, appendix, record in force, agreement, record holding the reason, the reason word for word)
ENTRIES = [
    ("Heart Failure", "Heart Failure/Demonstration Appendix.md", "DR-19", "disagree", "DR-18",
     "CV winner among prior-kept configurations `Tree`; prior order `Logistic`, `Logistic + L2`, `Tree`, `Logistic + poly`"),
    ("Sepsis", "Sepsis/Appendix.md", "DR-20", "agree", "DR-18",
     "the CV winner among the prior-kept configurations is `Logistic + L2`, the prior's first"),
    ("Mobile Price", "Mobile Price/Appendix.md", "DR-21", "disagree", "DR-21",
     "the CV winner among the prior-kept configurations is `Logistic + L2` (prior rank 3); the prior's rank 1 was shared by `kNN` and `Tree`"),
    ("Heart Failure rerun", "Heart Failure rerun/Appendix.md", "DR-17", "partial", "DR-17",
     "the CV winner among the prior-kept configurations, `Logistic + poly`, has prior rank 2"),
    ("Student Dropout", "Student Dropout/Appendix.md", "DR-26", "agree", "DR-26",
     "the CV leader by mean F2 is the prior's first"),
    ("Auto MPG", "Auto MPG/Appendix.md", "DR-35", "disagree", "DR-35",
     "The prior expected the exponential model first; cross-validation ranks the nearest-cases method first (DR-25, DR-29)."),
]


def record(text: str, dr: str) -> tuple[str, str]:
    m = re.search(rf"^### {dr} (.*?)\n(.*?)(?=^### |\Z)", text, re.M | re.S)
    if not m:
        raise SystemExit(f"{dr} not found")
    return m.group(1), m.group(2)


rows = ["| Analysis | Final record | Prior agreement | The record's reason |", "| --- | --- | --- | --- |"]
for analysis, file, dr, word, reason_dr, reason in ENTRIES:
    text = (DEMO / file).read_text(encoding="utf-8")
    head, body = record(text, dr)
    if "SUPERSEDED" in head.upper() or re.search(r"Supersedes / superseded by:\*\*\s*superseded by", body):
        raise SystemExit(f"{analysis}: {dr} is superseded")
    found = re.search(r"(?i:prior agreement)[^\n]*?(?<![a-z])(disagree|partial|agree)\b", body)
    if not found or found.group(1) != word:
        raise SystemExit(f"{analysis}: {dr} does not give the prior agreement as '{word}'")
    if reason not in record(text, reason_dr)[1]:
        raise SystemExit(f"{analysis}: the reason is not word for word in {reason_dr}")
    shown = dr if reason_dr == dr else f"{dr} (reason as in {reason_dr})"
    rows.append(f"| {analysis} | {shown} | {word} | {reason} |")

counts = Counter(e[3] for e in ENTRIES)
print(f"  agree {counts['agree']}, partial {counts['partial']}, disagree {counts['disagree']}")
write_and_check("prior_agreement", "tab-prior", rows)
