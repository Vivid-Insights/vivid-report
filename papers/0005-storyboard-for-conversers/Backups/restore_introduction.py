"""Put the author's original Introduction (21 December 2026) back into Report.md.

Run:  python -I restore_introduction.py "K:/Himang/Akwaaba/vivid-report/Report.md"
It replaces everything from "## Introduction" to the line before "## Methods" with introduction-original-2026-12-21.md.
Anything written in the Introduction since the restructure is lost, so save it first if you want it.
"""
import sys
from pathlib import Path

report = Path(sys.argv[1])
original = (Path(__file__).resolve().parent / "introduction-original-2026-12-21.md").read_bytes().decode("utf-8")
raw = report.read_bytes().decode("utf-8")
nl = "\r\n" if "\r\n" in raw else "\n"
text = raw.replace("\r\n", "\n")
a = text.index("## Introduction\n")
b = text.index("\n## Methods", a)
text = text[:a] + original.replace("\r\n", "\n") + text[b:]
report.write_bytes(text.replace("\n", nl).encode("utf-8"))
print("restored the original Introduction")
