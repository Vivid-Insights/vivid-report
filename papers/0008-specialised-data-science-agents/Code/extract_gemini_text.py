"""Extract the text of Gemini's report (a PDF) once, so that the quotes from it can be checked.

Reads `Attachments/Agentic-ML-Advisor/Attachments/Evaluation/Gemini Report.pdf` and writes its text, page by
page and unchanged, to `Code/outputs/evaluation/gemini_report.txt`, with the SHA-256 of the PDF and of the
text in `Code/outputs/evaluation/gemini_report.sha256`. Nothing in the text is corrected or joined here;
`check_c_quotes.py` joins the words the PDF breaks across lines ("cross-" + new line + "validation")
before it checks a quote.

This workspace's Python environment has no PDF reader, so the script is run once with the environment of
the Agentic ML Advisor, which has pymupdf (agreed with the author, 12 December 2026):

    "D:/CoRE AI Research Visit/human-agentic-data-analysis/human-agentic-data-analysis/Code/.venv/Scripts/python.exe" -I \
        papers/0008-specialised-data-science-agents/Code/extract_gemini_text.py
"""

import hashlib
from pathlib import Path

import pymupdf

PAPER = Path(__file__).resolve().parents[1]
PDF = PAPER / "Attachments" / "Agentic-ML-Advisor" / "Attachments" / "Evaluation" / "Gemini Report.pdf"
OUT = PAPER / "Code" / "outputs" / "evaluation"

doc = pymupdf.open(PDF)
text = "".join(page.get_text() for page in doc)
OUT.mkdir(parents=True, exist_ok=True)
(OUT / "gemini_report.txt").write_text(text, encoding="utf-8", newline="\n")
sums = [(hashlib.sha256(p.read_bytes()).hexdigest(), p) for p in (PDF, OUT / "gemini_report.txt")]
(OUT / "gemini_report.sha256").write_text(
    "".join(f"{h} *{p.relative_to(PAPER).as_posix()}\n" for h, p in sums) + f"# pymupdf {pymupdf.__version__}, {len(doc)} pages\n",
    encoding="utf-8", newline="\n")
print(f"  {len(doc)} pages, {len(text)} characters; pymupdf {pymupdf.__version__}")
