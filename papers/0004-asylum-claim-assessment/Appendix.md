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

## Framing

*Step 2. The reader, the kind of report (method, application, evaluation), the three points of the paper and what will show each, whether the report has a `What We Have Built` section, and what was considered and set aside.*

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
