# Appendix

*The running record, filled from the first step. Everything a reviewer needs to check the report and that does not belong in it: where the material came from, what was decided and why, the workings, and what was tried and abandoned. Not published as part of the page.*

## Source Material

*Step 1. One entry per source: what it is, where it is (repository and commit, or file and checksum), why this source, what it may be used for, and any permission the user recorded. Copied files live in `Attachments/`.*

**What the report is about, in the author's words (20 November 2026).** The report is about evaluating the opportunities and the risks of using generative AI for asylum claim assessment. It introduces "Becca – Case Reflection Assistant", an AI-powered tool that helps caseworkers review an asylum case file, quote the relevant law, check the existing evidence including country background (LIFOS), and audit their own logic and bias before issuing a binding decision. The key priority is a human in the loop.

**Reading material** (copied, unchanged, from `Asylum_Claim_Assessment_Project/` on 20 November 2026; originals left in place). Every file is in `Attachments/literature/`, which is not committed to git. Checksums (SHA-256) for all 28 files are in `Attachments/literature/SHA256SUMS.txt`.

- `related-papers/`: 11 files, scholarly articles and a legal opinion on AI tools in the asylum process. Includes `Embargoed_Anthropic full threat intel report.pdf`, marked embargoed; permission to use it is not yet recorded.
- `related-tools/`: 6 files, a GOV.UK evaluation of AI trials in asylum decision making, an AI Knowledge Hub page on asylum case summarisation, Swedish Migration Agency and Sweden Abroad pages, and an article on refugee protection and AI.
- `policy-files/`: 10 files, the EU AI Act, the Refugee Convention, the UNHCR Handbook and Guidelines on international protection, the EU Qualification Regulation, the EU asylum process guides, the Swedish Aliens Act and a Swedish migration document (`MIG_2007-12.pdf`). The user has these as material to read and review.
- `presentation/`: 1 file, the project presentation. It is the author's own work, not literature, so it is kept with the reading and is not committed.

**The app: Becca, the Case Reflection Assistant (the newer build).** Recorded on 21 November 2026, as the version the report describes.

- **Where it is:** `Asylum_Claim_Assessment_Project/Asylum_Case_Assistant/`. It is not copied, and it is not a git repository, so it has no commit. Its version is pinned by a SHA-256 manifest of its 80 files, `Attachments/app-manifest/Asylum_Case_Assistant.sha256.txt`. The virtual environment and `.env` are left out of the manifest, and `.env` was not opened.
- **Model:** Azure OpenAI, deployment `gpt-5-nano`, as set in `core/ai.py` on 19 November 2026.
- **Entry point:** `app.py`, which wraps `ui.py`. Start with `venv\Scripts\python -m streamlit run app.py`.
- **Permission:** the cases in `case_file/` and `data/cases.json` are described in the project log as fictional. Permission to show them is not yet recorded.
- **Earlier build:** `Asylum_Case_Assistant_project/` is a git repository, on `main`, with a trial version and a Gemini setting. It is not the version the report describes. Its branch `framework` has not been checked.

## Framing

*Step 2. The reader, the kind of report (method, application, evaluation), the three points of the paper and what will show each, whether the report has a `What We Have Built` section, and what was considered and set aside.*

**Step 2 closed, 4 December 2026. The working record below is the outcome.**

- **Reader:** people who pilot Becca and judge its risks.
- **Kind of report:** method.
- **Product:** Becca, the Case Reflection Assistant. Its scope is still open: the author's description has it reviewing the case file, quoting the law and checking country information (LIFOS); the project plan (version 2.0) has it questioning a caseworker's decision after they have made it.
- **Three points, equal room:**
  - **A, the tool:** what it is, who it is for, and how it works. Shown by the repository: its code, prompts and configuration.
  - **B, opportunities and risks:** opportunities are what AI can help immigration departments do, and how much it reduces caseworkers' workload. Risks are the ethics and responsible use of AI. The workload claim needs a measure, or must be stated as an expectation.
  - **C, human in the loop:** over-trust, over-reliance, and users pushing the tool beyond what it was programmed to do. Shown by the tests, to be checked, and by the literature on automation bias.
- **Three points, set on 4 December 2026, equal room (these replace the earlier A, B and C above, which are superseded):**
  - **A, the tool:** "We built a tool to help caseworkers understand what AI can do and can't do." Describes what the tool does at each step, in the `Methods`. "Understand" is an aim, not a result, since no tests have been run.
  - **B, simplification and risk:** what the tool simplifies, and the risks that could come with it: omissions, misquoted or invented law, wrong coverage labels, and checks dropped under time pressure. Shows the simplifications as possibilities, not results.
  - **C, decisions and experiment:** which decisions stay with the caseworker, which matches the human-in-the-loop priority; then the risks of over-reliance and of pushing the tool beyond its design, moved here from B; then a short proposal for an experiment that would test whether the decisions stay with the caseworker in practice. Labelled as design (built) and proposal (not run). The full experiment design goes in the Discussion's looking-ahead paragraph, not in the `Methods` or `Results`.
  - The current caseworker process is the shared opening sub-heading of the `Methods`, as a table with one row per step, with A, B and C each filling in one column.
- **Decisions, 4 December 2026:**
  - The Good and Bad assistant comparison is a new design, not yet in the tool. It is proposed in the abstract only and is not built.
  - Over-reliance is a C risk, not a B risk. B keeps what the tool simplifies and its errors.
  - Workload stays as an aim, stated as an aim, not a result.
  - The tool is called the Case Reflection Assistant (CRA) from now on. The name "Becca" is what the tool calls itself in its chat, which needs confirming.
- **Outcome.** The reader is people who pilot the tool and judge its risks. The kind of report is method. The points are A, the tool; B, simplification and risk; C, decisions and experiment, as recorded above. The report has a `What We Have Built` section, written by the author.
- **Considered and set aside.** The earlier A, B and C sets, which are superseded. Four points, which broke the three-point shape. The product as a shared opening sub-heading, which was replaced by A. The Good and Bad assistant as its own point, which now sits in C as a proposal. "Becca" as the tool's name, which is replaced by CRA.
- **Carried into step 3 and later, not settled here.**
  - The abstract's text is the author's. Its open points are recorded above: over-reliance and workload are not yet applied to it; the model name, the recap sentence, the spelling of the Home Office tool's name, the "(Table 1)" reference and four typos in it and in `What We Have Built` have not been corrected.
  - The name of the Bad assistant ("BeSumpter") is not decided.
  - The Good and Bad assistant is not built, and the plan does not yet describe it.
  - The source for how caseworkers work day to day is not yet found. The current-process table needs it.
  - The LIFOS link is awaited, and the Swedish side is unsearched.
  - Permission is not yet recorded for the embargoed report and the cases.

## Literature

*Step 6, and step 7 for anything new. One row per work considered: which of the three points or which paragraph it belongs to, who found it (the user or the agent), whether it was opened in full or rests on an abstract, and whether it is cited.*

| Work | Point or paragraph | Found by | Read | Cited |
| --- | --- | --- | --- | --- |

## Method Facts

*Steps 3 to 5, one point at a time. One row per fact the report states about the method, with the place in the code that makes it true. Re-checked in step 9 against the commit recorded here.*

| Fact | Where in the code | Commit |
| --- | --- | --- |

## Workings

*Steps 3 to 5. One sub-heading per example or evaluation: how each case was chosen, which outputs were generated with what model, prompt and configuration. Only what serves the writing: no bugs, set-up problems or debugging.*

## Log

*A numbered row per step taken, added as the work happens: what was done, what it changed, and where the output is. Decisions about the paper, not the troubleshooting behind them. Superseded decisions stay, marked as such. Review rounds, the disclaimer confirmation and publication are recorded here too.*

| # | What was done | Output |
| --- | --- | --- |

## Code Summary

*Kept current whenever code is added or changed: what each script does, how to run it, what it reads and produces, and any model, prompt, seed or setting that affects the result. Installation belongs in [Setup.md](Setup.md).*

## References

*Sources behind the material, as distinct from the works the report cites.*
