"""Table: the FRAMEWORK changes from 16 October to 17 November 2026, by kind and theme.

Reads `Code/outputs/project/framework_changes.md` as copied from commit 3ba97f5 of the Agentic ML Advisor
(`Attachments/Agentic-ML-Advisor/`): its table A (the nine method changes, M1–M9) and table B (the 28
workspace changes, W1–W28). Counts each change by kind and theme, by author (workspace changes only:
the file gives the authors of W1–W28 in its `Counts` section; method changes are recorded by what
prompted them) and by whether they were made after Student Dropout was finished, which is checked against
Student Dropout's own records: every date in its appendix is its last day, and the changes dated later are
counted. Checks every count against the file's `Counts` section,
writes `Code/outputs/tables/changes.md`, and checks the report's table (`::: table {#tab-changes}`).

Theme names are written out in the table as the file's `Counts` section writes them.

    cd Code && uv run python ../papers/0008-specialised-data-science-agents/Code/tab_changes.py
"""

import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from paper_files import ADVISOR, write_and_check  # noqa: E402

SOURCE = ADVISOR / "Code" / "outputs" / "project" / "framework_changes.md"
THEMES = {  # the file's short theme name -> the name in its Counts section, in the table's order
    "Outcome measured correctly": "Outcome measured correctly",
    "Validation protocol": "Validation protocol",
    "Which configurations may be chosen": "Which configurations may be chosen",
    "Communication": "Communication",
    "Order of work and report": "Order of the work and a report built as it goes",
    "Checking against the book": "Checking against the book",
    "User's control": "The user's control over decisions",
    "Record-keeping and layout": "Record-keeping and layout",
}
MONTHS = {"Oct": 10, "Nov": 11}
DEMO = ADVISOR / "Demonstration"


def last_date(appendix: str) -> tuple[int, int]:
    """The latest (month, day) of 2026 written in an analysis's appendix, as 2026-MM-DD or 'D Month 2026'."""
    t = (DEMO / appendix).read_text(encoding="utf-8")
    iso = [(int(m), int(d)) for m, d in re.findall(r"2026-(1[01])-(\d{2})", t)]
    long = [({"October": 10, "November": 11}[m], int(d)) for d, m in re.findall(r"(\d{1,2}) (October|November) 2026", t)]
    return max(iso + long)


DROPOUT_END = last_date("Student Dropout/Appendix.md")

text = SOURCE.read_text(encoding="utf-8")


def ids(spec: str) -> set[str]:
    """'W1, W5–W20' -> {'W1', 'W5', ..., 'W20'}."""
    out = set()
    for part in re.split(r",\s*", spec):
        m = re.fullmatch(r"([MW])(\d+)(?:–[MW]?(\d+))?", part.strip())
        if m:
            a, b = int(m.group(2)), int(m.group(3) or m.group(2))
            out |= {f"{m.group(1)}{i}" for i in range(a, b + 1)}
    return out


changes = []
for row in re.findall(r"^\| ([MW]\d+) \| (\d+ \w{3}) \|.*\| ([^|]+) \|\s*$", text, re.M):
    cid, date, theme = row[0], row[1], row[2].strip()
    day, mon = date.split()
    changes.append((cid, "Method" if cid[0] == "M" else "Workspace", theme, (MONTHS[mon], int(day)) > DROPOUT_END))
if len(changes) != 37 or set(c[2] for c in changes) - set(THEMES):
    raise SystemExit(f"Expected 37 changes with known themes; found {len(changes)}")

authors = re.search(r"Workspace changes by author:\*\* David (\d+) \(([^)]*)\)[^;]*; Florentine (\d+) \(([^)]*)\)", text)
david, author = ids(authors.group(2)), ids(authors.group(4))
if (len(david), len(author)) != (int(authors.group(1)), int(authors.group(3))):
    raise SystemExit("The author lists do not give the file's author counts")

# the file's own counts, to check against
stated = {}
for line in re.findall(r"^- \*\*(?:Method|Workspace) changes by theme \(\d+\):\*\* (.*)$", text, re.M):
    for name, n in re.findall(r"(?:^|; )([^;(]+?) (\d+) \(", line):
        stated[name.strip().lower()] = int(n)
if sorted(stated) != sorted(v.lower() for v in THEMES.values()):
    raise SystemExit("The file's Counts section names other themes")
after = re.search(r"Workspace changes after 10 November:\*\* (\d+)", text)

rows = ["| Kind | Theme | Changes | By David | By the author | After Student Dropout |",
        "| --- | --- | --- | --- | --- | --- |"]
total = Counter()
for short, name in THEMES.items():
    group = [c for c in changes if c[2] == short]
    kind = group[0][1]
    n = len(group)
    if stated[name.lower()] != n:
        raise SystemExit(f"{name}: counted {n}, the file's Counts section says {stated[name.lower()]}")
    if kind == "Method":
        d = a = "—"
    else:
        d = sum(c[0] in david for c in group)
        a = sum(c[0] in author for c in group)
        total["d"] += d
        total["a"] += a
    late = sum(c[3] for c in group)
    total["n"] += n
    total["late"] += late
    rows.append(f"| {kind} | {name} | {n} | {d} | {a} | {late} |")
if total["late"] != int(after.group(1)):
    raise SystemExit("Changes after Student Dropout do not match the file's count of changes after 10 November")
rows.append(f"| All | | {total['n']} | {total['d']} | {total['a']} | {total['late']} |")

write_and_check("changes", "tab-changes", rows)
print(f"  changes {total['n']}; David {total['d']}, the author {total['a']}; after Student Dropout (last recorded {DROPOUT_END[1]}/{DROPOUT_END[0]}) {total['late']}")
