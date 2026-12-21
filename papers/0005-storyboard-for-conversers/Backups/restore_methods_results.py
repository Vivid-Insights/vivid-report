"""Put Methods and Results back as they were before the Overview was split between them (21 December 2026, evening).

Run:  python -I restore_methods_results.py "K:/Himang/Akwaaba/vivid-report/Report.md"
Replaces everything from "## Methods" to the line before "## Discussion". Later edits to either section are lost.
"""
import sys
from pathlib import Path

report = Path(sys.argv[1])
original = (Path(__file__).resolve().parent / "methods-results-before-split-2026-12-21.md").read_bytes().decode("utf-8")
raw = report.read_bytes().decode("utf-8")
nl = "
" if "
" in raw else "
"
text = raw.replace("
", "
")
a = text.index("## Methods
")
b = text.index("
## Discussion", a)
text = text[:a] + original + text[b:]
report.write_bytes(text.replace("
", nl).encode("utf-8"))
print("restored Methods and Results")
