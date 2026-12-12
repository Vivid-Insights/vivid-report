# Appendix

*The running record, filled from the first step. Everything a reviewer needs to check the report and that does not belong in it: where the material came from, what was decided and why, the workings, and what was tried and abandoned. Not published as part of the page.*

## Source Material

*Step 1. One entry per source: what it is, where it is (repository and commit, or file and checksum), why this source, what it may be used for, and any permission the user recorded. Copied files live in `Attachments/`.*

**What the report is about, in the author's words (12 December 2026).** Paper 0008, "Creating specialised data science agents", by Mahi and Florentine, as planned in `papers/0001-what-is-a-vivid-report/Appendix.md`. It is about the author's workspace, the Agentic ML Advisor. Written on the author's branch `paper/0008-specialised-data-science-agents`, to be merged into `main` later.

**1. The Agentic ML Advisor repository (the subject of the paper).**

- **Where it is:** `D:\CoRE AI Research Visit\human-agentic-data-analysis\human-agentic-data-analysis`, branch `florentine-demo`, public at <https://github.com/Mflorentine/Agentic-ML-Advisor> (branch `florentine-demo`). Other remotes: `david` (`soccermatics/Agentic-ML-Advisor`) and `upstream` (`Vivid-Insights/human-agentic-data-analysis`).
- **Commit used:** `3ba97f50cde71bd97eef7d5aa4f06fabf97272e9` ("README with short title report", 7 December 2026), which is on `origin/florentine-demo`. The plan in paper 0001 records `7d01339`, 198 commits earlier; `3ba97f5` is the state the Whole-Project Report describes.
- **What it is:** an Obsidian vault in which an AI agent (Claude Code, through the Claudian plugin) takes a user through a supervised machine-learning analysis in five steps. The agent proposes each step and writes and runs all the code; the user makes every decision, chosen from two to four numbered options. Its rules come from chapters 2, 3, 4 and 13 of Lindholm et al., *Machine Learning – A First Course for Engineers and Scientists* (smlbook.org), with every rule tagged as the book's ([B]), a book fact turned into advice ([B→I]) or the project's own ([I]). Each analysis keeps a Decision Record for every choice.
- **Working copy:** uncommitted changes only in `.obsidian/` settings, and two untracked items (`2026-12-12.md`, `Presentations/`). None of the files used here has uncommitted changes.
- **Permission:** the author's own work, in a public repository. The datasets in the analyses are public (UCI, PhysioNet, Kaggle) and cited in the Whole-Project Report. The paper may quote the Claude and Gemini reports: the author produced them herself for the evaluation (confirmed 12 December 2026).
- **Open: Mahi's part.** Mahi is listed as co-author in the plan, but none of the material recorded here is Mahi's. What Mahi contributes is to be agreed with Mahi and David (12 December 2026).
- **Authors (author, 12 December 2026), in this order:** Florentine Mukamana (University of Rwanda; Rwanda Polytechnic – Tumba College), David Sumpter (Uppsala University), and Mahi. David and Mahi are co-authors. Mahi's full name, affiliation and contribution are to be confirmed later with David and Mahi; until then the front matter holds `[CHECK: Mahi's full name]` and `[CHECK: Mahi's affiliation]`, which the release check refuses (author, 12 December 2026).

**2. Copied into `Attachments/Agentic-ML-Advisor/` (12 December 2026).** 24 files, taken from commit `3ba97f5` with `git archive` (no line-ending conversion) and kept at their paths in the repository. SHA-256 for each: `Attachments/Agentic-ML-Advisor.sha256`. All 24 match the commit byte for byte. Twelve of the files in the working copy differ only by Windows line endings (CRLF); the text is the same. Originals were not changed.

- `Whole-Project Report.md`: the report on the project, "An Agentic AI Workspace for Guided Development of Supervised Machine Learning Models". Three parts, each under the same heading in its Methods and Results: *Book-Grounded AI Agent Decision Framework* (how models are chosen, trained and validated), *Development of an Agentic AI Workspace* (how the rules were built from the book and changed during the work) and *Evaluation of Workspace Effectiveness* (the workspace's Auto MPG report against reports written by Claude and Gemini from one request). Seven tables, a Mermaid workflow figure, a Discussion, Limitations, and an appendix listing the material behind it. Copied as the paper's source, which exists outside this workspace.
- `instructions.md`: the agent's working contract: purpose, workspace layout, machine-learning scope, step-by-step working, the five steps, and how the contract is changed. Copied as the agent's prompt file.
- `ML Guide.md`: the guide the agent reads before every model decision. Part I is what the book says, with page references; Part II is how the advisor reasons (provenance tags, solution space, admissibility, prior ranking, cross-validation protocol, confidence, recommendation rule, flags for methods outside its scope); Part III is the record formats (Decision Record, Recommendation Report). Copied as the agent's prompt file.
- `Code/outputs/evaluation/scoring_checklist.md` (the eleven criteria, written 25 November 2026 before the chat reports were read), `scores.md` (the scores, with evidence quoted from each report), `shared_split.md` and `shared_split.json` (test errors of the recommended models on the workspace's split, with every prediction, seed and source checksum). `shared_split.json` is copied with its `.md` because the numbers come from it.
- `Code/outputs/project/provenance_tally.md`: the provenance tags in the *Rules applied* tables of the six analyses, by analysis (the Whole-Project Report's Table 5). Copied on 12 December 2026, from the same commit and in the same way, because point A uses its counts. Made by `Code/project_01_provenance_tally.py`, not copied; its `.json` is not copied.
- `Code/outputs/project/framework_changes.md`: the 9 changes to the method and 28 other changes to the workspace, each with date, what prompted it, basis, problem fixed and theme.
- `Demonstration/`: the six analyses in the Whole-Project Report, each a `Report.md` and `Appendix.md` (Decision Records, Recommendation Report, analysis log, code summary): Heart Failure (as `Demonstration Report.md` and `Demonstration Appendix.md`), Sepsis, Mobile Price, Heart Failure rerun, Student Dropout and Auto MPG. These are what the agent and the user produced together.
- `Attachments/Evaluation/Claude files/Claude report.md` and `fuel_model.py`, and `Attachments/Evaluation/Gemini Report.pdf`: the two one-request chat reports that `scores.md` scores and quotes. Not on the author's list; copied because they are the model outputs the evaluation rests on, and the report may quote them. Claude (claude.ai), 25 November 2026, and Gemini, 27 November 2026; models not recorded.

**3. In the repository, recorded but not copied.**

- `Code/outputs/project/provenance_tally.json` (the `.md` is copied, see 2), and `sepsis_flag_everyone_f2.md` and `.json`.
- `Attachments/smlbook/`: the local copy of the book (PDF and extracted text), not committed in the repository. Its title page reads "Second Edition", "This version: September 1, 2026", published by Cambridge University Press; checked on 12 December 2026 for the reference `lindholm2026`.
- `Code/outputs/evaluation/blind/package/`: three anonymised reports, instructions and a scoring sheet for a blind scorer. No blind scores yet.
- `Notes/Davids Changes.md`, `Notes/Florentine's Changes.md` (the summaries `framework_changes.md` is built from) and `Notes/Note for Florentine.md` (David, 16 October 2026, on the aim; its last commit asks to keep the method as close to the book as possible).
- `Attachments/Evaluation/auto-mpg.csv`: the data given to the chats. `Attachments/Evaluation/Excluded/`: Copilot and DeepSeek reports, excluded from the comparison.
- `Code/`: the interim cores and scripts for each analysis, and their outputs.
- `Demonstration/xG/`: an expected-goals analysis added by David on 10 November 2026. The Whole-Project Report says it is not part of that report. It prompted some method changes in `framework_changes.md`.
- `Project Report.md` (an empty template), `Glossary.md`, `Sample Report/`, `Templates/`, `README.md`, `Setup.md`.

**4. The author's slides and talks (not copied).** `D:\CoRE AI Research Visit\Presentation`: 32 items, with 51 older versions in `Hidden ppt/`, and build scripts and screenshots in `build/`, `build_student_dropout/`, `screens/` and `screenshots/` (copied, see 5). The most recent, with SHA-256:

- `Progress update for David - 7 December 2026.pptx` (3e2eac55…1c52): three slides: the three parts and where each stands, what the evaluation found, what remains.
- `Whole-Project A B C - 2 minutes.pptx` (a143c6d5…4752), 23 November 2026: three slides, A the machine-learning methods, B how it relates to smlbook.org, C training and validation.
- `Specific questions - 1 slide.pptx` (fb40960d…fe93), 23 November 2026: the question behind each of A, B and C.
- `Florentine_ppt_presentation_ 20.11.pptx` (386a3a3b…2101) and `Florentine_ppt_presentation_v24.pptx` (f43240de…f551), 20 November 2026: the 20-slide talk, "The user decides. The agent works. The book guides.", with appendices listing the rule changes by analysis and David's changes. Which of the two was given is not recorded.
- `Florentine_ppt_presentation - presentation transcript v2.docx` (6169af74…b8d580) and `- final speaker notes.docx` (a0f6654c…ff72): the spoken text for the talk.
- In the repository, untracked: `Presentations/Agentic ML Advisor - Status Update.pptx` (a9a753f4…def0), 9 December 2026, seven slides.

**5. Screenshots of the Auto MPG analysis (copied into `Attachments/media/screenshots/`, 12 December 2026).** From `D:\CoRE AI Research Visit\Presentation\screenshots\`, copied unchanged with their file names, 61 PNG files, 5.6 MB. SHA-256 for each: `Attachments/media/screenshots.sha256`; all 61 match the originals. They are screenshots of the agent's messages and question boxes in Claudian while the author worked through Auto MPG, 12 to 17 November 2026, numbered 1 to 48 by the author with a title each, plus some unnumbered (for example `step 1 closed .png`, `agree mthod.png`, and two of the Whole-Project Report). In the author's words they show the before and after of FRAMEWORK changes: for example `13a - Metric question first try.png` and `13b - Metric question after redo.png`, and `35 - Step 4b questions, too technical.png` and `38 - First message under the new rule.png`. Which pairs belong to which change in `framework_changes.md` is not yet recorded. The source folder also holds `Florentine's Changes - draft.png.docx`, a Word draft and not a screenshot. It was copied with the folder at first and removed on 12 December 2026 at the author's request; the original stays where it was. Some names are as the author saved them (`….png..png`; two files numbered 20 and two numbered 43). Permission: the author's own screenshots of her own sessions.

Nothing else for now (author, 12 December 2026).

## Framing

*Step 2. The reader, the kind of report (method, application, evaluation), the three points of the paper and what will show each, whether the report has a `What We Have Built` section, and what was considered and set aside.*

**Step 2 closed by the author, 12 December 2026.** The points, reader and kind are agreed; the abstract is a working draft, which step 8 revises. Carried forward, not settled: the text of `What We Have Built`, which the author will write; Mahi's full name, affiliation and contribution.

- **Reader:** teachers and researchers who want to use AI agents for data analysis with beginners, and people building specialised data science agents. After reading, they should be able to judge whether such an agent can be trusted, and to build one.
- **Kind of report:** a method. The six analyses are its applications, and the comparison with Claude and Gemini is its evaluation. In paper 0001's plan it is type 3, "Description of Agentic AI solutions, where human decision-making is placed at the centre".
- **The frame of the whole paper:** the user takes the decisions the workspace's contract gives them, each put to them as numbered options. This frames all three points and is not a point of its own (author, 12 December 2026).
- **Three points, equal room.** They follow the three parts of the Whole-Project Report, which are also the A, B and C of the author's slides.
  - **A, a book-grounded agent.** The agent's rules are written from chapters 2, 3, 4 and 13 of the book, each tagged as the book's ([B], [B→I]) or ours ([I]), and the model choice is computed by code. Shown by `instructions.md`, `ML Guide.md` (§7, §8, §17, §19), the Decision Records of the six analyses, and `provenance_tally.md`: of 329 rules applied, 206 trace to the book (153 [B], 53 [B→I]), 95 are ours, 6 are not in the guide and 22 have no tag.
  - **B, rules built from use.** While the six analyses were worked through, the method changed 9 times and the workspace 28 times; the largest group of the 28, 13 changes, concerned how the agent explains and asks. Shown by `framework_changes.md` and the before-and-after screenshots.
  - **C, the comparison with one-request chats.** Given the same car data and one request, Claude and Gemini compared several models but set no success criterion, cited no source and used the test data more than once; the workspace report met all eleven criteria, and its test error on the same 78 cars lay between those of the chat models. Shown by `scoring_checklist.md`, `scores.md`, `shared_split.md` and the Claude and Gemini reports.
- **Limits to keep with the points.**
  - A: the code that computes the model choice was an interim core the agent wrote for each analysis and the user approved; no expert has reviewed it, and the single reviewed core (`Code/advisor/`) is not built. No one outside the project has checked that the agent followed the book.
  - B: each method change was tried on the analyses that prompted it. 17 of the 28 workspace changes are David's, 16 of them from his expected-goals analysis, outside the six; 8 of the 13 communication changes are the author's. No user outside the project has worked through the workspace.
  - C: one dataset and one run of each chat; four criteria are ours and two partly ours, and criterion 8 favours the workspace by design; the scorer is the agent that helped build the workspace, and no blind scorer has scored the reports. Both Gemini models are our reconstructions, and its extra trees settings were tuned on its own split, which may have included some of the 78 test cars. On mean absolute error, Gemini's extra trees was lower than the workspace model (difference −0.15, interval −0.29 to −0.00).
- **Corrections to the author's first wording, accepted by the author (12 December 2026):**
  - "the user takes every decision" became "the user takes the decisions the contract gives them";
  - "most workspace changes" became "the largest group, 13 of 28";
  - "the rules are best built from real use" became "were built from use", since no comparison was made;
  - "at about the same accuracy" became "between the errors of the chat models, as re-run or reconstructed";
  - "reasonable models" became "compared several models".
- **What We Have Built:** yes, the report has one (author, 12 December 2026). The author will write it later; the `[TO WRITE]` marker stays until then.
- **Considered and set aside.**
  - "The user decides" as part of A: moved to the frame of the paper.
  - The six analyses' own results as a point (success criterion met in 4 of 6, selection confidence Low in 5): they are material for A and the applications, not a point.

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
| 1 | 12 December 2026. Paper created and opened with `paper.py new … --number 0008`. Step 1: the Agentic ML Advisor at commit `3ba97f5`, the author's slides and talks recorded; 23 files copied. | `Source Material`; `Attachments/Agentic-ML-Advisor/`, `Attachments/Agentic-ML-Advisor.sha256` |
| 2 | 12 December 2026. Author: the Claude and Gemini reports may be quoted; Mahi's part is open, to be agreed with Mahi and David. The Auto MPG screenshots (before and after FRAMEWORK changes) added; 62 files copied. No further material for now. | `Source Material`; `Attachments/media/screenshots/`, `Attachments/media/screenshots.sha256` |
| 3 | 12 December 2026. Author: `Florentine's Changes - draft.png.docx` removed from `Attachments/media/screenshots/` (a draft, not a screenshot), leaving 61 screenshots; checksum list updated. The step 1 summary of the material confirmed: the slides' A, B and C are the Whole-Project Report's three parts (A Book-Grounded AI Agent Decision Framework, B Development of an Agentic AI Workspace, C Evaluation of Workspace Effectiveness). Step 1 closed by the author. | `Source Material`; `Attachments/media/screenshots.sha256` |
| 4 | 12 December 2026. Step 2: the author's three points checked against the attachments; corrections accepted; the user's decisions made the frame of the paper; reader, kind (method) and a `What We Have Built` section agreed. `provenance_tally.md` copied for A. Working abstract written into `Report.md`; the book added to `references.yaml` as `lindholm2026`. | `Framing`; `Report.md` (`Abstract`, `What We Have Built`); `references.yaml`; `Attachments/Agentic-ML-Advisor.sha256` |
| 5 | 12 December 2026. Authors set in the front matter: Florentine Mukamana, David Sumpter, Mahi (name and affiliation to confirm). David and Mahi recorded as co-authors; Mahi's contribution to be described with Mahi. Step 2 closed by the author; the abstract's step note cut to its last two sentences. | `Report.md` (front matter, `Abstract`); `Source Material`; `Framing` |
| 6 | 12 December 2026. Mahi's placeholders in the front matter replaced by `[CHECK: Mahi's full name]` and `[CHECK: Mahi's affiliation]`; Mahi's name, affiliation and contribution to be confirmed later with David and Mahi. | `Report.md` (front matter); `Source Material` |

## Code Summary

*Kept current whenever code is added or changed: what each script does, how to run it, what it reads and produces, and any model, prompt, seed or setting that affects the result. Installation belongs in [Setup.md](Setup.md).*

## References

*Sources behind the material, as distinct from the works the report cites.*
