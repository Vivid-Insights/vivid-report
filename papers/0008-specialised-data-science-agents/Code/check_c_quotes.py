"""Check the short quotes from the two chat reports in C's Results, word for word.

The build checks `output` blocks, but not quotes inside a sentence, so this script does it for C's Results
(agreed with the author, 12 December 2026). Each quote below must appear in the report, between double
quotes, and in its source:
- Claude: `Attachments/Agentic-ML-Advisor/Attachments/Evaluation/Claude files/Claude report.md`;
- Gemini: `Code/outputs/evaluation/gemini_report.txt`, the text extracted from its PDF by
  `extract_gemini_text.py`. The PDF breaks some words across lines, so the extracted text has, for example,
  "cross-" at the end of one line and "validation" at the start of the next. Before checking, a hyphen at
  the end of a line is joined to the next line without a space, and all other runs of white space become
  one space.

    cd Code && uv run python ../papers/0008-specialised-data-science-agents/Code/check_c_quotes.py
"""

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from paper_files import ADVISOR, PAPER, report_path  # noqa: E402

SOURCES = {
    "Claude": ADVISOR / "Attachments" / "Evaluation" / "Claude files" / "Claude report.md",
    "Gemini": PAPER / "Code" / "outputs" / "evaluation" / "gemini_report.txt",
}
QUOTES = [
    ("Claude", "Its average error of 0.86 L/100 km is about 8% of the average fuel use"),
    ("Gemini", "Achieved a Test RMSE of 1.0507 L/100 km, MAE of 0.7470 L/100 km (7.55% MAPE)"),
    ("Claude", "the convention for this well-known dataset"),
    ("Gemini", "UCI Auto MPG"),
    ("Claude", "gradient boosting was slightly ahead in cross-validation and random forest slightly ahead on the test set"),
    ("Gemini", "the untouched 20% test set"),
    ("Gemini", "Gradient Boosting Regressor (lowest holdout error, Test MAE = 0.75 L/100 km)"),
    ("Claude", "a mean-only baseline, linear regression, ridge regression, random forest and gradient boosting"),
    ("Gemini", "Six distinct regression architectures were benchmarked using 10-fold cross-validation"),
    ("Claude", "with the median inside the modelling pipeline"),
    ("Gemini", "to prevent overfitting on individual model trims"),
]


def flat(s: str) -> str:
    s = re.sub(r"-[ \t]*\r?\n[ \t]*", "-", s)   # a word broken across lines at its hyphen
    return re.sub(r"\s+", " ", s).strip()


sources = {k: flat(p.read_text(encoding="utf-8")) for k, p in SOURCES.items()}
report = flat(report_path().read_text(encoding="utf-8"))
bad = 0
for who, q in QUOTES:
    in_source = flat(q) in sources[who]
    in_report = f'"{flat(q)}"' in report
    if not (in_source and in_report):
        bad += 1
        print(f"  NOT OK ({who}; source {in_source}, report {in_report}): {q}")
print(f"  {len(QUOTES) - bad} of {len(QUOTES)} quotes word for word in their source and in the report")
if bad:
    raise SystemExit(1)
