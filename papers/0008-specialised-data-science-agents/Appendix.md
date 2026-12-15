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

**2. Copied into `Attachments/Agentic-ML-Advisor/` (12 December 2026).** 26 files, taken from commit `3ba97f5` with `git archive` (no line-ending conversion) and kept at their paths in the repository. SHA-256 for each: `Attachments/Agentic-ML-Advisor.sha256`. All 26 match the commit byte for byte. Fourteen of the files in the working copy differ only by Windows line endings (CRLF); the text is the same. Originals were not changed.

- `Whole-Project Report.md`: the report on the project, "An Agentic AI Workspace for Guided Development of Supervised Machine Learning Models". Three parts, each under the same heading in its Methods and Results: *Book-Grounded AI Agent Decision Framework* (how models are chosen, trained and validated), *Development of an Agentic AI Workspace* (how the rules were built from the book and changed during the work) and *Evaluation of Workspace Effectiveness* (the workspace's Auto MPG report against reports written by Claude and Gemini from one request). Seven tables, a Mermaid workflow figure, a Discussion, Limitations, and an appendix listing the material behind it. Copied as the paper's source, which exists outside this workspace.
- `instructions.md`: the agent's working contract: purpose, workspace layout, machine-learning scope, step-by-step working, the five steps, and how the contract is changed. Copied as the agent's prompt file.
- `ML Guide.md`: the guide the agent reads before every model decision. Part I is what the book says, with page references; Part II is how the advisor reasons (provenance tags, solution space, admissibility, prior ranking, cross-validation protocol, confidence, recommendation rule, flags for methods outside its scope); Part III is the record formats (Decision Record, Recommendation Report). Copied as the agent's prompt file.
- `Code/outputs/evaluation/scoring_checklist.md` (the eleven criteria, written 25 November 2026 before the chat reports were read), `scores.md` (the scores, with evidence quoted from each report), `shared_split.md` and `shared_split.json` (test errors of the recommended models on the workspace's split, with every prediction, seed and source checksum). `shared_split.json` is copied with its `.md` because the numbers come from it.
- `Code/outputs/project/provenance_tally.md`: the provenance tags in the *Rules applied* tables of the six analyses, by analysis (the Whole-Project Report's Table 5). Copied on 12 December 2026, from the same commit and in the same way, because point A uses its counts. Made by `Code/project_01_provenance_tally.py`, not copied; its `.json` is not copied.
- `Code/outputs/project/framework_changes.md`: the 9 changes to the method and 28 other changes to the workspace, each with date, what prompted it, basis, problem fixed and theme.
- `Notes/Davids Changes.md` and `Notes/Florentine's Changes.md`: the running summaries of the FRAMEWORK changes made by David and by the author, two of the sources of `framework_changes.md`. Copied in step 4 (12 December 2026), from the same commit and in the same way, because point B rests on them.
  - David's file opens by saying most of his changes came out of his expected-goals analysis.
  - The author's file was first committed on 17 November 2026 and says "Every entry now has its reason".
- `Demonstration/`: the six analyses in the Whole-Project Report, each a `Report.md` and `Appendix.md` (Decision Records, Recommendation Report, analysis log, code summary): Heart Failure (as `Demonstration Report.md` and `Demonstration Appendix.md`), Sepsis, Mobile Price, Heart Failure rerun, Student Dropout and Auto MPG. These are what the agent and the user produced together.
- `Attachments/Evaluation/Claude files/Claude report.md` and `fuel_model.py`, and `Attachments/Evaluation/Gemini Report.pdf`: the two one-request chat reports that `scores.md` scores and quotes. Not on the author's list; copied because they are the model outputs the evaluation rests on, and the report may quote them. Claude (claude.ai), 25 November 2026, and Gemini, 27 November 2026; models not recorded.
  - The Gemini run, in the author's words (13 December 2026): she ran Gemini herself, in a new chat, with the same message and the same CSV, and kept its first answer as the PDF. This is her statement; the checklist, written before the Gemini run, does not list it.

**3. In the repository, recorded but not copied.**

- `Code/outputs/project/provenance_tally.json` (the `.md` is copied, see 2), and `sepsis_flag_everyone_f2.md` and `.json`.
- `Attachments/smlbook/`: the local copy of the book (PDF and extracted text), not committed in the repository. Its title page reads "Second Edition", "This version: September 1, 2026", published by Cambridge University Press; checked on 12 December 2026 for the reference `lindholm2026`.
- `Code/outputs/evaluation/blind/package/`: three anonymised reports, instructions and a scoring sheet for a blind scorer. No blind scores yet.
- `Notes/Note for Florentine.md` (David, 16 October 2026, on the aim; its last commit asks to keep the method as close to the book as possible). The two other notes files are copied (see 2).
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

**6. The Auto MPG analysis's Claudian chat (recorded in step 3, not copied).** Named by the author on 12 December 2026 as the source for the model used in Auto MPG.

- **Where it is:** `C:\Users\user\.claude\projects\d--CoRE-AI-Research-Visit-human-agentic-data-analysis-human-agentic-data-analysis\f74e09a5-caf6-4e2f-8fc4-a93b82bdb032.jsonl`, Claude Code's saved session f74e09a5 for the workspace, with two subagent transcripts in the folder of the same name. 15,252,112 bytes; SHA-256 d6aca7a93721b01ab5a4ce880ecf964f5a1059adca434fb792b785c837e1fcad, read 12 December 2026.
- **What it holds:** 5,186 entries from 12 November 2026 15:42 UTC to 25 November 2026 10:14 UTC. Every reply in it is from `claude-haiku-5-5`: 544 replies, written as 1,036 entries because Claude Code saves one reply as several entries, and 4 more entries (2 replies) in the subagents. No other model appears. 1,586 lines name the model: the 1,036 reply entries, 549 request entries and 1 attachment.
- **Basis for the model statement in the `Methods`:** Claude Haiku 5.5 for the Auto MPG analysis rests on this session. Claude Opus 5.5 for the other analyses rests on the commit records of the repository: 37 commits from 23 September to 10 November 2026 carry a "Co-Authored-By: Claude Opus 5.5" trailer (9 of them "(1M context)"), and 2 commits, on 3 and 6 October 2026, carry "Claude Opus 5". Only 39 of the 261 commits name a model, and no commit from 11 to 17 November names one. The model was not recorded for each analysis.
- **Not copied in full:** it is a full working session, 15 MB. The two lines the report quotes are copied (see 7).
- **Permission:** the author's own session.

**7. Two lines of the Auto MPG session (copied in step 3, 12 December 2026).** `Attachments/claudian/auto-mpg-session-f74e09a5-lines-1202-1205.jsonl`, SHA-256 0a386d9675f9c4dbc2870b0387ab5f0d327eca73d06b845df85deaaf1fb3a4cc.

- **What it is:** lines 1202 and 1205 of the session in 6, copied byte for byte and checked against the session after copying.
  - Line 1202 is the agent's message of 15 November 2026, 08:49:49 UTC, from `claude-haiku-5-5`, asking for the success criterion again in litres per 100 km.
  - Line 1205 is the author's reply at 08:59:49 UTC.
- **Why:** the `Methods` quotes the question and the answer as a `conversation` block, and the build checks them against this file.
- **Not covered by the checksums in 6:** the excerpt has its own checksum. The session's checksum, given in 6, identifies the file it came from.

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

**Step 3 closed by the author, 12 December 2026.** Point A's `Methods` and `Results` are written. Carried forward:
- **To step 4 (point B):** the history of how decisions are put to the user (W2, W23, W26), which the `Methods` leaves to B. In step 4 the author placed it in B's `Results`, with the screenshots (12 December 2026).

**Step 4, 12 December 2026: B's `Methods` (author).**
- The concrete case is M5 from Mobile Price. W23 and W28, and the screenshots, are kept for B's `Results`.
- The definition of FRAMEWORK change ends its second sentence with "; the contract asks for it to be recorded with its date and reason", at the author's wording (first "and recorded with its date and reason", changed by the author on 12 December 2026 so that it does not claim more than the record shows). The `Methods`' third paragraph says how the recording was done in practice: each change a commit with its date; the author's notes file assembled on 17 November from the commits, with every entry now giving its reason; and all changes from 16 October gathered into one table on 28 November.
- The two notes files are copied into `Attachments/`.
- The `Methods` gives only which version of the method rules each analysis ran under. The stages of how decisions are put to the user go to B's `Results`.
- **To step 7 (the Discussion's limitations), not in B's `Results` (author, 12 December 2026):** no user outside the project has worked through the workspace.

**Paragraph rule for this paper (author, 13 December 2026), as in the Whole-Project Report.** Tables, figures, definitions and quoted outputs do not count as paragraphs.
- `Methods` and `Results`: exactly three paragraphs for each of A, B and C. The opening `Methods` sub-section has at most three.
- `Introduction`: five paragraphs. These are the area, the background to A, to B and to C, and what this paper does.
- `Discussion`: five paragraphs, with no sub-headings. One each for A, B and C, one on the limits and one on next steps.

**Step 5 closed by the author, 13 December 2026, and with it phase 3 (revise).** Points A, B and C each have their `Methods` and `Results`. Carried forward to step 7 (the Discussion's limitations), as agreed: the scorer is the agent that helped build the workspace, with no blind scorer yet; one dataset and one run of each chat; four criteria ours and two partly ours; Gemini's models rebuilt, and its settings tuned on its own split.

**Step 5, 12 December 2026: C's `Methods` (author).**
- The opening point, in the author's words: the comparison is between two ways of getting an analysis, step by step with the user in the workspace or one request to a general-purpose AI chat, not between models. The checklist asks how the work was done; the test errors on one shared split are a second, smaller question.
- Said plainly in the `Methods`: the checklist as written named Claude, Copilot and DeepSeek, not Gemini; Gemini was added later and scored against the unchanged checklist; Copilot and DeepSeek were left out because their saved answers could not be checked to be complete.
- The criteria are a table (Table 3 on the page), built and checked by `Code/tab_criteria.py`. The message is quoted as a `prompt` block. Scores come from what each report says, and from its code where code came with it.
- The `Methods` says that Claude's procedure was re-run on the workspace's training cars, and that Gemini's two models were rebuilt with the settings its report states, not re-tuned.
- No calendar dates in the body, except the two days the chat reports were made.

**Step 4 closed by the author, 12 December 2026.** Point B's `Methods` and `Results` are written. The text beside Table 6 keeps "13 of the 28" at the author's choice, although the number is also in the table. Carried forward to step 7: no user outside the project has worked through the workspace; each change was tried on the analyses that prompted it; most workspace changes came from David's expected-goals analysis.
- **To step 7 (the Discussion's limitations):** the code version in a Decision Record can differ from the repository's by line endings (DR-35; see `Method Facts`). Also no one outside the project has checked the rules against the book, and the interim cores were not reviewed.
- **For later work on the shared core:** [I] thresholds as named constants (see `Method Facts`).

**Step 3, 12 December 2026: sub-headings, aims and models (author).**

- **Sub-headings.** The `Methods` opens with *The workspace and the six analyses*, for what the three points share. Then, in the `Methods` and `Results`, the author's three titles from the Whole-Project Report, in its Title Case:
  - A: *Book-Grounded AI Agent Decision Framework*;
  - B: *Development of an Agentic AI Workspace*;
  - C: *Evaluation of Workspace Effectiveness*.

  Here the tag tally sits under A; in the Whole-Project Report it sits under B. The six analyses' splits and datasets go under the opening sub-heading.
- **Aims, for the Introduction (step 6), not headings.** The author chose these wordings, checked against the material:
  - A: Develop an AI agent whose rules are grounded in chapters 2, 3, 4 and 13 of Lindholm et al. (2026), *Machine Learning – A First Course for Engineers and Scientists*, each rule tagged as the book's advice, a fact from the book we turned into advice, or our own, and whose model choice is computed by code.
  - B: Develop and refine an interactive, user-in-the-loop workspace that guides users through the supervised machine-learning workflow, revising the agent's rules and the way it works with the user through FRAMEWORK changes, the convention from David Sumpter's workspace template by which a message prefixed FRAMEWORK changes the agent's contract.
  - C: Evaluate the workspace by comparing its Auto MPG report with the reports that two general-purpose AI chats, Claude and Gemini, wrote from the same data and a single request, against a checklist of eleven criteria written before their reports were read.
- **What changed from the author's first wording of the aims:**
  - A: "tagged as the book's or our own" names the three tags.
  - B: "iteratively improve" became "revising", since the material does not show the changes made things better. "The FRAMEWORK method" became FRAMEWORK changes, a convention credited to David: it is already in the first commit of the repository, his "Data analysis workspace template" (`1932529`, 23 September 2026).
  - C: "the same dataset and task" became the same data and a single request, against the checklist. The chats had 398 cars and one message; the workspace dropped six cars and took five steps with the user.
- **Models and software.** Stated once, under the opening sub-heading of the `Methods`, with each provider. The basis for each model is in `Source Material` 6.
- **Defined terms.** Decision Record, provenance tag and core, as definition blocks in the `Methods` and in `Terms` below. They are kept in this Appendix rather than in the shared `WRITING.md`: the rule for shared changes puts a paper's own terms in its Appendix, although `instructions.md` says to add them to `WRITING.md`. The contradiction in the contract is to be raised with David.
- **The author's expectations for A's Results, with the corrections accepted:**
  - Every rule applied is recorded with its source, the book or ours. This is a claim about rules, not about choices.
  - 206 of the 329 rules applied trace to the book: 153 are its advice and 53 are book facts turned into advice.
  - Within an analysis, the expected order was written before any model was fitted and the recommendation follows a fixed rule. Across the project the rules changed nine times, which A states by naming the rules' version for each analysis.
  - Each Decision Record names its rules, their tags and the version of the code. No one outside the project has checked them against the book.
- **The simplicity rule's tag (author, 12 December 2026).** A reviewer may see this rule as [B→I] rather than [B]:
  - The guide tags "among configurations that cannot be told apart, the fewest add-ons" `[B SML p. 332]` (§7 principle 3, §19 step 3).
  - The book's advice on p. 332, in "Try Simple Things First", is about the order of work: start with a low-complexity model, so as not to end with a too-complicated one where a simpler one would have been as good.
  - Applying it to the final choice between models is the guide's reading. The `Methods` says so in one clause, and the tag is left as the guide has it.
- **For step 8, the abstract (author, 12 December 2026).** The abstract's "Of the 329 rules applied in them" should become "329 applications of a rule". The tally counts rows of the records' tables of rules applied, so a rule used in six records is counted six times. The `Results` already uses "applications of a rule".
- **For step 8, the abstract's numbers (David, 15 December 2026).** The working abstract has twelve numbers, which breaks the rule that the abstract says what was found in words, with at most one or two numbers a point needs (`Numbers` in `WRITING.md`, added the same day). They came in at step 2, from the provenance tally and the change log, before the `Results` existed. The author rewrites the findings sentences in words at step 8; the counts stay in Tables 4 and 6 and the C tables. `check.py` now flags it.

## Terms

*The terms this report depends on, used the same way throughout. Each is also a definition block in the `Methods`, where it is first used.*

| Term | Meaning |
| --- | --- |
| Decision Record | The record the agent writes when a decision is made: the question, the evidence, the rules applied with their provenance tags, the decision, the user's involvement (quoting their answer when they were asked) and the version of the code that computed it (`ML Guide.md` §24). |
| provenance tag | The label on each rule saying where it comes from: [B], the book's explicit advice; [B→I], a fact from the book that we turned into advice; or [I], our own inference or threshold (`ML Guide.md` §8). |
| core | The code that computes the mechanical parts of the model choice: the admissible set, the prior ranking, the nested cross-validation, the selection confidence and the recommendation. The agent copies its outputs into the Decision Records unchanged. In these analyses it was an interim core, written by the agent for each analysis, approved by the user, and not reviewed by anyone else (`instructions.md`, `Machine Learning Scope and Reasoning`). |

## Literature

*Step 6, and step 7 for anything new. One row per work considered: which of the three points or which paragraph it belongs to, who found it (the user or the agent), whether it was opened in full or rests on an abstract, and whether it is cited.*

| Work | Point or paragraph | Found by | Read | Cited |
| --- | --- | --- | --- | --- |
| Kapoor and Narayanan, "Leakage and the reproducibility crisis in ML-based science", arXiv:2207.07048 v1 (2022); published in *Patterns* 4, 100804 (2023), not opened | Paragraph 4 (C): leakage, test data | agent | arXiv v1: abstract and about a quarter of the full text. The PMC copy of the *Patterns* version was blocked; its numbers may differ from v1. | no |
| Kapoor et al. (19 authors), "REFORMS: Consensus-based recommendations for machine-learning-based science", *Science Advances* 10(18), eadk3452 (2024), doi:10.1126/sciadv.adk3452 | Paragraph 4 (C): reporting checklists | agent | Abstract, front matter and the checklist (Table 1) in full; Methods onwards not read | no |
| Zheng et al. (13 authors), "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena", NeurIPS 36, Datasets and Benchmarks (2023), arXiv:2306.05685 | Paragraph 4 (C): language models as judges; disagrees in part | agent | Abstract, and the full text up to section 4.3 (bias analysis and agreement results) | no |
| Panickssery, Bowman and Feng, "LLM evaluators recognize and favor their own generations", arXiv:2404.13076 (2024) | Paragraph 4 (C): self-preference of a judge | agent | Abstract only; venue not confirmed | no |
| Gu, Shang, Althoff, Wang and Drucker, "How do analysts understand and verify AI-assisted data analyses?", CHI 2024, doi:10.1145/3613904.3642497 | Paragraph 4 (C), or 1: checking an AI's analysis | agent | Abstract and about a quarter of the full text | no |
| Huang et al. (11 authors), "DA-Code: Agent data science code generation benchmark for large language models", EMNLP 2024, 13487–13521, doi:10.18653/v1/2024.emnlp-main.748 | Paragraph 4 (C): benchmarks of data-science agents | agent | Abstract only | no |
| Jing et al. (9 authors), "DSBench: How far are data science agents from becoming data science experts?", arXiv:2409.07703 (2024) | Paragraph 4 (C): benchmarks of data-science agents | agent | Abstract only; venue not confirmed | no |
| Chan et al. (12 authors), "MLE-bench: Evaluating machine learning agents on machine learning engineering", arXiv:2410.07095 (2024; arXiv says "ICLR version") | Paragraph 4 (C): benchmarks of ML agents | agent | Abstract only; venue not confirmed | no |
| Collins et al., TRIPOD+AI statement, *BMJ* 385 (2024) | Paragraph 4 (C): reporting checklists | agent | Not read: BMJ returned 403, PubMed blocked. Asked the author to download it. | no |
| Schluntz and Zhang, "Building effective agents", Anthropic Engineering, 19 December 2024 (the page names "Erik S."; paper 0001 cites Schluntz) | Paragraph 2 (A): workflows and agents | agent (from paper 0001) | Whole page | no |
| Zöller et al., "Clinical decision support in hematological malignancies using a case-grounded AI agent", *Nature Medicine* (2026), doi:10.1038/s41591-026-04494-4 | Paragraph 2 (A): grounded domain agents | agent (from paper 0001) | Not read: sign-in required. Asked the author to download it. | no |
| Gao et al. (8 authors), "PAL: Program-aided language models", ICML 2023, PMLR 202, 10764–10799 | Paragraph 2 (A): computation handed to code | agent | Abstract only | no |
| Schick et al., "Toolformer: Language models can teach themselves to use tools", NeurIPS 36 (2023), doi:10.52202/075280-2997; arXiv lists 8 authors, NeurIPS 9 | Paragraph 2 (A): tools for arithmetic and lookup | agent | Abstract only | no |
| Rashkin et al. (10 authors), "Measuring attribution in natural language generation models", arXiv:2112.12870; *Computational Linguistics* version not opened (403) | Paragraph 2 (A): attribution to a source | agent | arXiv abstract only | no |
| Feurer, Klein, Eggensperger, Springenberg, Blum and Hutter, "Efficient and robust automated machine learning", NeurIPS 28 (2015) | Paragraph 2 (A): disagreeing work, AutoML without a person | agent | Abstract only | no |
| Hutter, Kotthoff and Vanschoren (eds.), *AutoML: Methods, Systems, Challenges*, open-access book | Paragraph 2 (A): AutoML | agent | Book's own page only; year, publisher and DOI not seen, preface not readable | no |
| Hong et al. (27 authors), "Data Interpreter: An LLM agent for data science", arXiv:2402.18679 (2024) | Paragraph 2 (A): disagreeing work, end-to-end data-science agent | agent | Abstract only; no venue stated | no |

## Method Facts

*Steps 3 to 5, one point at a time. One row per fact the report states about the method, with the place in the code that makes it true. Re-checked in step 9 against the commit recorded here.*

| Fact | Where in the code | Commit |
| --- | --- | --- |
| Five steps: import and scope the data; define the problem; explore the training data; select, train and evaluate; conclusions and limitations | `instructions.md`, `The Five Steps` (Step 1 to Step 5 headings) | `3ba97f5` |
| The agent writes, runs and checks all the code; the user never writes code | `instructions.md`, `Step-by-Step Working`, "The agent does all the coding" | `3ba97f5` |
| A decision opens with one plain sentence citing the book page, then 2 to 4 numbered options, in Claude Code's question tool where available | `instructions.md`, `Step-by-Step Working`, the rules on putting decisions to the user | `3ba97f5` |
| The question stays open where the answer must be in the user's own words | `instructions.md`, `Step-by-Step Working`, "Keep the question open where the answer must be in the user's own words" | `3ba97f5` |
| Auto MPG: the success criterion is recorded in the user's words in the problem definition; "usually" and "clearly better" were then put as options | `Demonstration/Auto MPG/Appendix.md`, `Problem`; session f74e09a5, lines 1248 and 1344 (the two option questions) | `3ba97f5`; session SHA-256 d6aca7a9… |
| Decision Record fields, including the user-involvement field (none, informed, asked, approved, quoting the answer) | `ML Guide.md` §24.3 | `3ba97f5` |
| The six analyses: data, what is predicted, rows used | `Whole-Project Report.md`, `Introduction` (the numbered list) and `Methods` Table 1 | `3ba97f5` |
| Python 3.12.15, scikit-learn 1.9.1, pandas 3.0.5, NumPy 2.5.2, SciPy 1.18.1; uv | `Setup.md`, `What the environment contains` (checked by `check_env.py` on 14 October 2026); `Code/pyproject.toml` | `3ba97f5` |
| Simplicity among configurations that cannot be told apart is tagged [B SML p. 332] | `ML Guide.md` §7, principle 3; §19, step 3 | `3ba97f5` |
| The book's sentence at p. 332 | Local copy of the book, second edition draft of 1 September 2026, §13.2 "Try Simple Things First", top of p. 332 | (book) |
| "Cannot be told apart": margin below half the spread, tagged [I] | `ML Guide.md` §19, step 2; `Appendix to Part II`, row §19 | `3ba97f5` |
| Auto MPG: kNN best (CV mean 1.315); Linear (margin 0.066, half-spread 0.095) and Linear + poly (0.013, 0.109) candidates; kNN and Linear have no add-ons; prior scores 0 and −1 chose kNN | `Demonstration/Auto MPG/Appendix.md`, DR-35, `Section 19 trace`; `Code/Auto_MPG/core_recommend.py`, lines 100–113 | `3ba97f5` |
| The guide's three parts | `ML Guide.md`, headings of Part I, Part II and Part III | `3ba97f5` |
| Six model types, polynomial terms and L2, fourteen configurations; methods outside the chapters flagged, never fitted | `ML Guide.md` §9 and §23; `Whole-Project Report.md`, `Methods`, A | `3ba97f5` |
| What the core computes; the agent copies outputs unchanged with the code version and never substitutes its own result; what the agent does | `instructions.md`, `Machine Learning Scope and Reasoning`; `ML Guide.md` §7, "Who does what" | `3ba97f5` |
| The core is an interim script per analysis, approved by the user at step 4b, labelled "interim core, not reviewed" | `instructions.md`, `Machine Learning Scope and Reasoning` | `3ba97f5` |
| The user's decisions: problem and success criterion, metric, inputs, must-haves, approval of the core (4b), approval of the test (4g) | `instructions.md`, Step 2 and Step 4; `Whole-Project Report.md`, `Methods` | `3ba97f5` |
| Prior ranking, half-spread threshold and selection confidence (C1, C2, C3 and their levels) are ours; each [I] number is to be checked against two alternative values | `ML Guide.md` §15, §17, §19 and `Appendix to Part II`; `Whole-Project Report.md`, `Methods`, A | `3ba97f5` |
| Split, shuffling, stratification, grouping by car name, seed 2026, 10 outer and 5 inner folds, learned steps inside the fold, test used once, uncertainty from the fold spread, and Table 2 | `Whole-Project Report.md`, `Methods`, A (paragraphs and Table 1); `ML Guide.md` §3 and §16 | `3ba97f5` |
| B: in Mobile Price the last tie-break (better CV mean) would have recommended the `wifi`-dropped configuration; raised before `recommend` ran; the user chose "Agreed design only" (interpretation z) | `Demonstration/Mobile Price/Appendix.md`, DR-21 (`Rules applied`, interpretation z) and Analysis Log row 26 | `3ba97f5` |
| B: M5, FRAMEWORK change of 28 October 2026 (15:59), "Generalises interpretation z of the Mobile Price interim core"; tagged [I] | Commit `e1a2ed3` (message); `ML Guide.md` §19, opening paragraph; `framework_changes.md`, row M5 | `e1a2ed3`, `3ba97f5` |
| B: M5 is one of three changes that wrote into the guide a choice an analysis had already made (M2, M5, M9) | `framework_changes.md`, `Counts` | `3ba97f5` |
| B: the workspace began as David Sumpter's "Data analysis workspace template", which has the FRAMEWORK convention | First commit `1932529` (23 September 2026, soccermatics), `instructions.md` | `1932529` |
| B: a FRAMEWORK message changes the contract, the guide's Part II or the core; applied at once and to the analysis in progress; its own commit; entry in `Notes/Davids Changes.md` at the same time | `instructions.md`, `Changing This Contract` | `3ba97f5` |
| B: method changes are entered in the guide's version note | `ML Guide.md`, `Version` | `3ba97f5` |
| B: the author's notes file assembled on 17 November from the commits; every entry now gives its reason | `Notes/Florentine's Changes.md` (first commit `8c86faa`, 17 November 2026; opening paragraph) | `3ba97f5` |
| B: the table of changes built on 28 November from the version note, the two notes files, the git log and three analyses' logs; scope from 16 October; not counted: building the contract before 16 October, the merge of 10 November, folder moves | `framework_changes.md`, opening paragraphs | `3ba97f5` |
| B: the nine method changes between 18 October and 10 November; Heart Failure before any; Sepsis and Mobile Price under the first four; Heart Failure rerun under the first five, having reported the flag-everyone F2 reference that M6 then made a rule (corrected at the close of step 4; see the notes below); Student Dropout and Auto MPG under all nine | `framework_changes.md`, table A and `Counts`; `Whole-Project Report.md`, `Methods`, B | `3ba97f5` |
| C: Claude and Gemini each given the original data as a CSV with column names, six cars without horsepower, in a new chat, with the same message; first answer kept, no follow-up | `scoring_checklist.md`, `What is compared` (the message, quoted); `Whole-Project Report.md`, `Methods`, C | `3ba97f5` |
| C: eleven criteria written before any chat report was read, not changed afterwards; seven from the book (5 and 7 partly ours), four ours (6, 8, 9, 11); criterion 8 favours the workspace by design | `scoring_checklist.md`, opening paragraph and `Criteria` | `3ba97f5` |
| C: scored Yes, Partly or No from what each report says, and from its code where code came with it (Claude's `fuel_model.py` read and cited; Gemini came with no code) | `scoring_checklist.md`, `Scores`; `scores.md`, "What was read for each report" and criterion 3 | `3ba97f5` |
| C: the scorer is the agent that helped build the workspace; no blind scorer yet | `scores.md`, opening paragraph | `3ba97f5` |
| C: the checklist as written names Claude, Copilot and DeepSeek; Gemini added later and scored against the unchanged checklist; Copilot and DeepSeek excluded because their saved answers may not be complete (DeepSeek's code section has a heading but no code) | `scoring_checklist.md`, `What is compared`; `scores.md`, opening paragraph and lines 9 and 30 | `3ba97f5` |
| C: test errors recorded, not scored, because the reports use different test sets | `scoring_checklist.md`, `Recorded but not scored` | `3ba97f5` |
| C: shared split, the workspace's 314 training and 78 test cars, the six cars without horsepower left out; workspace from recorded predictions; Claude's procedure re-run with data, target and split replaced; Gemini's two models rebuilt with stated settings, not re-tuned, scikit-learn defaults otherwise, its settings chosen on its own split; RMSE and MAE, 95 % bootstrap intervals, 10,000 resamples, paired differences; the 78 cars already used once | `shared_split.md`, opening paragraph, `Results`, `Changes made to Claude's code`, `Gemini: our reconstruction`, `Limits` | `3ba97f5` |
| The rules changed during the analyses, so they did not all run under the same version | `Whole-Project Report.md`, `Methods`, B; `Code/outputs/project/framework_changes.md` | `3ba97f5` |

Notes from the check at the close of step 3 (12 December 2026), with the author's decision on each:
- **The decision format came in stages (decision: change the `Methods`).** The format at `3ba97f5` came in three parts (`framework_changes.md`):
  - 2 to 4 numbered options and "the agent writes all code": W2, 27 October;
  - one plain opening sentence: W23, 11 November;
  - options that give a name, a meaning and a reason: W26, 15 November.

  The `Methods` now says "As the contract stood at the end of the work". The history is left to point B.
- **The user's approval of the core (decision: no change; all six record it).**
  - Heart Failure: DR-12, "core.py approved.", and Analysis Log row 23.
  - Sepsis: DR-13, the extended core approved before it was run, and Log row 13.
  - Mobile Price: Log row 16, "Run it".
  - Heart Failure rerun: Log row 17, "Run it".
  - Student Dropout: "the user approved the interim core before it ran", in its records at step 4.
  - Auto MPG: DR-26, "Approve the script".
- **The core's inputs in Auto MPG (decision: Appendix only; the values match).** `Code/Auto_MPG/core_recommend.py` has the prior scores (`prior_score`, line 112) and the add-on counts (`add_ons`, line 52) typed into the script, not read from the ranking's output. They match `Code/outputs/Auto_MPG/core_prior.json` at `3ba97f5`: Exponential 1, Exponential + L2 1, kNN 0, Tree 0, Linear −1, Linear + poly −1; add-ons 0 except Exponential + L2 and Linear + poly, 1.
- **The [I] thresholds as named constants (decision: no change to the report; a point for the shared core later).** In Auto MPG's `core_recommend.py` the half-spread threshold is written in the code as `0.5 * s` (line 109), not as a named constant as `instructions.md` asks. The `Methods` does not claim it is a named constant. When the single reviewed core (`Code/advisor/`) is built, its thresholds should be named constants, as the contract asks.
- **The core's version in DR-35 (decision: note it, and flag it for the Discussion's limitations, step 7).** DR-35 gives `core_recommend.py` the SHA-256 63165b95…, which is the file on disk with Windows line endings. The same code as committed, with Unix line endings, has SHA-256 ede6c1d1…. A reader who clones the repository gets the second value, so the code version a record names cannot always be matched byte for byte from the repository.
- **The user-involvement values (decision: add "or none").** The guide's §24.3 has none, informed, asked and approved. The `Methods` now names all four.
- **Facts resting on the Whole-Project Report.** Tables 1 and 2 were read against the analyses' own records: the training and test counts, the 39,088 Sepsis patients, the eleven Heart Failure inputs, hours 7 to 54, and seed 2026. All match.

Notes from the check at the close of step 5 (13 December 2026), C's `Methods` and `Results` read against the evaluation files and the saved sessions, with the author's decisions (13 December 2026):
- **"Written before any chat report was read and not changed afterwards" holds.** The checklist was written once, in session 09ced103 at 10:04:20 UTC on 25 November 2026, and the committed file is byte for byte that write. The chat reports were first opened in that session from 10:04:23. No saved session for the workspace opens a chat report before 10:04:20. The checklist's only commit, `64c2c15` on 27 November, came after Gemini was read, but the file did not change.
- **"Claude ended on" is wrong.** "Its average error of 0.86 L/100 km is about 8% of the average fuel use" is in line 65 of the 103-line report, where it chooses its model, not at the end. Decision: "Claude reported".
- **Gemini recommended two models, not one.** Its sentence reads "either the Tuned Extra Trees Regressor (lowest cross-validation variance, …) or Gradient Boosting Regressor (lowest holdout error, …) is recommended". The `Results` said it "recommended the Gradient Boosting Regressor". Decision: "recommended either its tuned extra trees or the \"Gradient Boosting Regressor (lowest holdout error, …)\"".
- **Table 10's caption** says Gemini's two models "are rebuilt from the settings its report states". Its gradient boosting uses the library's defaults, because the report states no tuned settings for it. The row's label says "default settings", but the caption did not. Decision: "rebuilt from what its report states, with the library's defaults where it states none".
- **Resting on the Whole-Project Report only:** that Gemini was run in a new chat, with the first answer kept. The checklist, written before Gemini, lists only Claude, Copilot and DeepSeek. Decision: recorded as the author's statement (`Source Material` 2).
- **Claude's code re-run:** the `Methods` says "with only the data, the target and the split replaced". `shared_split.md` also maps two column names and leaves out parts that do not affect the tuned model.
- **Form against the specimen.**
  - The quotes from the chat reports are inside sentences, checked by a script rather than by the build, so the page does not mark them as quoted output as it marks `output` blocks. Decision: one sentence in C's `Methods` says the quotes are checked word for word against the reports by a script.
  - "SML p." appears in Table 3 without being explained; Table 4 writes "[B p.332]". Decision: explained once, where the book is first cited in the body (A's `Methods`). The guide does not say what "SML" stands for, so the report does not expand it.
  - C's `Results` repeats one number from Table 10 ("−0.00") in the text. Decision: kept.

Notes from the check at the close of step 4 (12 December 2026), B's `Methods` read against the records, with the author's decision on each:
- **The Heart Failure rerun and M6.**
  - The `Methods` says the rerun ran under the first six method changes, as the Whole-Project Report does.
  - Its commits run from 16:25 to 21:25 on 28 October, with a pointer edit on 29 October at 09:08. Its appendix records only 28 October. M5 was committed at 15:59 that day, just before the rerun began. M6 (`2a821ed`) was committed on 30 October at 11:50, after the rerun was finished, and no later commit touches the rerun.
  - By the records, the rerun ran under the first five. It already reports the flag-everyone F2 as context, which M6 then wrote into the guide.
  - Decision: the `Methods` now says "the Heart Failure rerun under the first five, and it reported the flag-everyone F2 reference that the sixth then made a rule". The times are: M5 `e1a2ed3`, 28 October 15:59 (+01:00); rerun commits from `86987c2` (28 October 16:25, step 1) to `8e7b678` (21:25, step 5 closed), and `3b36714` (29 October 09:08); M6 `2a821ed`, 30 October 11:50. The Whole-Project Report's "first six" differs from this paper.
- **Mobile Price and M5.** Mobile Price was worked through on 28 October, 09:36 to 16:04. Its recommendation (DR-21, 14:41) came before M5 (15:59), so "ran under the first four" holds.
- **Sepsis** ran from 15 to 27 October, with M2 to M4 made on its last day. The Whole-Project Report says its first diagnosis pass was re-run after M4. "Ran under the first four" holds.
- **The original Heart Failure analysis** was worked through on 14 October; the later dates in its records are review edits (26 October). "Ran before any of them" holds.
- **"Each change is a commit."** 36 of the 37 rows of `framework_changes.md` name a commit. W1 (David, 16 October, purpose section and report template) names none. Decision: the sentence is kept, and W1's commit is recorded here: `52a163f`, soccermatics, 16 October 2026 13:55 (+02:00), "instructions: state the purpose — a report consistent with how the book's authors would work", in the history of `3ba97f5`. It changes only `instructions.md`; the report template that W1 also names is not in this commit.
- **"Its basis as a provenance tag."** Only the method changes have a tag ([B→I] or [I]). The workspace changes' basis is "ours" or "cites a book page". Decision: "its basis (a provenance tag for the method changes, and whether it cites the book for the others)".
- **"The workspace began as David Sumpter's … template, which also gives the way to change it: a message … changes the contract, the guide's Part II or the core."** The first commit (`1932529`) has the FRAMEWORK convention for the contract. The guide's Part II and the core were brought under it later, as the contract stood at `3ba97f5`. Decision: the `Methods` says the template's convention covered the contract at first, and the guide's Part II and the core were brought under it later.
- **Committed on its own.** In Auto MPG the author asked the agent not to commit, and not to add entries to `Notes/Davids Changes.md`. So, for example, the option rule (W26) was added to the contract on 14 November and committed on 15 November. The definition says "the contract asks for it to be recorded", which covers this.

## Workings

*Steps 3 to 5. One sub-heading per example or evaluation: how each case was chosen, which outputs were generated with what model, prompt and configuration. Only what serves the writing: no bugs, set-up problems or debugging.*

### The success-criterion question (the `Methods`, opening sub-heading)

- **Chosen by:** the author, 12 December 2026, as the question in which the agent said the success criterion was the author's judgement and would not suggest a number.
- **Source:** session f74e09a5, line 1202 (the agent, 15 November 2026, 08:49:49 UTC, `claude-haiku-5-5`) and line 1205 (the author, 08:59:49 UTC), copied as `Attachments/claudian/auto-mpg-session-f74e09a5-lines-1202-1205.jsonl`.
- **What is quoted:**
  - The agent's turn is the second paragraph of its message. The first paragraph, "Here is the success-criterion question again. For more information, look in the dictionary, Glossary.md.", is left out.
  - The author's turn is the first sentence of her message. The rest of the message, a wording instruction and a FRAMEWORK change to `Glossary.md`, is left out.
- **Context, not quoted:**
  - The agent first asked on 14 November (line 894), in gallons per 100 miles, with the same closing sentence.
  - The author first changed the target to litres per 100 km, and then had Glossary entries added, before answering.
- **Model:** the reply is from Claude Haiku 5.5. The `Methods` says most of the Auto MPG analysis ran on it.

### Example 1, A's `Results`: DR-21 of Mobile Price

- **Chosen by the rule agreed with the author (12 December 2026):**
  - a final recommendation record from an analysis other than Auto MPG, which the `Methods` uses;
  - its rules applied carry all three tags;
  - it quotes the user's answers;
  - it records the agent's notes on the core's output without substituting them.

  DR-21 is the record with the most rules among those that qualify. Student Dropout's DR-26 also has seven, but its only [B→I] is a count of zero in its grounding row.
- **Source:** `Attachments/Agentic-ML-Advisor/Demonstration/Mobile Price/Appendix.md`, DR-21 (28 October 2026). The model is not recorded for this analysis; the commit records point to Claude Opus 5.5.
- **What is quoted:**
  - The user-involvement line, after its label "User involvement:".
  - From the first of the agent's notes, the two sentences beginning "Against the best different configuration". The note's opening, "C1's runner-up is the same structural configuration (`Logistic + L2`, with the original λ grid), so C1 here compares two λ grids rather than two configurations", is described in the text, not quoted.
  - The record's question and decision are described in the text, not quoted: they are not one passage in the file, and the build checks each `output` block as one passage.
- **The table of seven rules** is written by `Code/tab_dr21_rules.py` from the record and checked by it, row for row, against the report. The build cannot check a quoted table (`::: box` skips its check when the text holds `|`), and the shared build is left unchanged at the author's request.
- **How the rules' tags are counted in the text:** [B] in one row (§19.3); [B→I] in two (§17, with an [I] part, and the decision threshold); [I] only in four (§19.1, §19.2, interpretation z at the user's choice, final hyperparameters).

### Example 2, A's `Results`: the tag tally

- **Source:** `Attachments/Agentic-ML-Advisor/Code/outputs/project/provenance_tally.md`, made in the repository by `Code/project_01_provenance_tally.py`, which was not copied.
- **Table:** written by `Code/tab_tag_tally.py`, number for number, with only names changed, as agreed with the author:
  - the column "Rule rows" becomes "Applications of a rule", replacing "Rules applied" (12 December 2026);
  - "UNLISTED" becomes "Not in the guide", and "no tag" becomes "No tag";
  - the row "Heart Failure (original)" becomes "Heart Failure", as in Table 1;
  - the bold comes off the total row.

  The script checks the report's table against it.
- **Table 3's labels, explained in the text (author, 12 December 2026).** Interpretation z is the user's choice in DR-21, "Agreed design only (Recommended)": only the agreed input design (all 20 inputs) is eligible. The 20 configurations made by dropping one input each in backward elimination (DR-19, none kept) count for the breadth note only, so the `wifi`-dropped one could not be recommended. Source: `Demonstration/Mobile Price/Appendix.md`, DR-19 and DR-21.
- **Numbers in the text, not in the table:**
  - 206 rows trace to the book: [B] 153 plus [B→I] 53.
  - 123 rows carry [I] by mention, from the file's note on tag mentions. That is 28 more than the 95 counted under [I] as their strongest tag.

  The script prints these from the file.

### Example 3, A's `Results`: prior agreement in each analysis

- **Agreed with the author (12 December 2026):** a short table, read from the analyses' own records, with a checking script, and one or two sentences: the ranking decides only what is compared first; the choice is made by cross-validation.
- **What is compared:** the "prior agreement" field of each final record in force (`ML Guide.md` §17). It compares the cross-validation winner with the prior ranking's first, not the whole expected order: agree if the winner is the prior's first, partial if it is in the prior's top two, disagree otherwise. Configurations added in the diagnosis loop are left out. The text and caption say this.
- **The records in force:**
  - Heart Failure DR-19, which supersedes DR-18;
  - Sepsis DR-20, which supersedes DR-18;
  - Mobile Price DR-21; Heart Failure rerun DR-17; Student Dropout DR-26; Auto MPG DR-35.

  DR-19 and DR-20 reproduce the confidence of the record they supersede, so their reason is quoted from that record.
- **Counts:** agree 2 (Sepsis, Student Dropout), partial 1 (Heart Failure rerun), disagree 3 (Heart Failure, Mobile Price, Auto MPG), as in the Whole-Project Report.
- **Sepsis, not in the table.** Its Recommendation Report also says that, against the agent's fuller expectation of the order (DR-13), the outcome is partial. The table uses the §17 field throughout.

### Example 1, B's `Results`: the option rule, before and after (Figure 2)

- **Chosen by the author (12 December 2026):** the pair she used in her presentation, with 13a added between them. 13 → 13b is the before-and-after; 13a, the lapse in between, is shown and said plainly in the text. Three panels, cropped to the question box.
- **Order of events, session f74e09a5 (UTC, 14 November 2026):**
  - 19:24, line 740: the question with options "Average size of the miss" and "Like the first, but large misses count more" (screenshot 13, saved 21:47 local time).
  - 20:28, line 746: the author answers with a FRAMEWORK message, asking that an option naming a method read "Name (short name): what it is, in plain words. Why choose it: a few words", with no entry in `Notes/Davids Changes.md` and no commit.
  - 20:30, lines 776–777: the rule is added to `instructions.md`; the agent re-asks "in the new format", with "Average size of the miss (mean absolute error)" first and no "What it is" (13a).
  - 20:44, line 778: the author asks it to "redo the two options so they follow the new rule the same way"; line 788 is the redo (13b).
- **The rule as committed:** W26, `6f1ca1c`, 15 November 2026 09:49 (+01:00), "options with name, meaning and why; Glossary simplified for beginners". The quoted text is the same at `6f1ca1c` and `3ba97f5`, and the `prompt` block is checked against the copied `instructions.md`.
- **The crops:** made by `Code/fig_option_rule.py`. 13 from row 467 and 13a from row 150, the top border of the question box (RGB 228, 228, 228), checked by the script; 13b whole. Nothing else is changed. The descriptions in 13a and 13b are cut at the right edge in the screenshots themselves, and the caption says so.
- **Model:** the session's replies are all Claude Haiku 5.5 (`Source Material` 6).
- **The sentence on 13a, corrected by the author (12 December 2026).** Before: "neither option said what the method is". After: both options described the method in plain words; the first attempt missed the layout the rule asks for, since the first option led with "Average size of the miss" instead of the method's name, and neither was laid out as name, what it is, why choose it. In 13a the second option, "Root mean squared error (RMSE)", has its name with its short name, a description and "Why choose it"; what it lacks against 13b is the "What it is:" label, and its description uses "square root", a word the author then asked to avoid.

- **Reworded again by the author (12 December 2026)**, with the more precise wording: the first option missed the layout, and the second lacked the "What it is" label.

### Calendar dates out of the report body (author, 12 December 2026)

- **Decision:** the body says the order of events and which analysis was running, not calendar dates. The dates stay here and in `framework_changes.md`. The only dates kept in the body are the two when the chat reports were made, in the models and software paragraph, because the models were not recorded.
- **What changed:**
  - B's `Methods`: "The same day" for M5. The notes file was assembled "at the end of Auto MPG", and the table "after the six analyses". The contract's building is "before and at the start of the first analysis", and the merge is "a merge of two branches". The method changes were made "while the analyses were worked through".
  - Figure 2's caption: "in the Auto MPG analysis".
  - Table 6: no date range in the text or caption, and the column "After 10 November" is renamed "After Student Dropout".
- **The dates behind the wording:**
  - Student Dropout's appendix records only 10 November 2026, and it was submitted that evening (commit "Submit Student Dropout to Demonstration", 22:02 +01:00).
  - W22–W24 were made on 11 November, before Auto MPG; W25–W28 on 12–17 November, during it. Auto MPG's session began on 12 November, 15:42 UTC.
  - The author's notes file was first committed on 17 November, the last day of Auto MPG.
  - `framework_changes.md` was built on 28 November.
  - `Code/tab_changes.py` reads Student Dropout's last recorded date from its appendix.

### Example 2, B's `Results`: the changes by kind and theme (Table 6)

- **Agreed with the author (12 December 2026):** the table and its columns; "—" for the method changes' authors, with one sentence on what prompted them; the limit that 16 of David's 17 workspace changes came from his expected-goals analysis.
- **Source:** `Attachments/Agentic-ML-Advisor/Code/outputs/project/framework_changes.md`, tables A and B and the `Counts` section.
- **Counts:** made by `Code/tab_changes.py` from the 37 rows. Workspace authors come from the change IDs in the file's `Counts` (David W1, W5–W20; the author W2, W3, W4, W21–W28). "After 10 November" is the date of each row, from 11 November. Each theme count, the author totals and the count after 10 November are checked against the file's own `Counts` section.
- **Numbers in the text, not in the table, from `Counts`:**
  - method changes by basis: [B→I] 6, [I] 3, [B] 0;
  - workspace changes by basis: book page 2, ours 26;
  - method changes by prompt: Sepsis 3, Student Dropout 2, and 1 each for Mobile Price, the two Heart Failure analyses, the expected-goals analysis (M7) and the open item in `Note for Florentine.md` (M3);
  - David 16 of 17 on 9–10 November, during the expected-goals analysis;
  - none reversed.

### Example 3, B's `Results`: how a decision is put to the user (Table 7)

- **Agreed with the author (12 December 2026):** five rows only (W2, W4, W23, W26, W28), no Date column, and one sentence on which analysis ran under which change, without dates. One screenshot pair only (Figure 2).
- **The rule for the rows:** the changes that alter how a single decision is put to the user, that is, the message, the question and its options. Left out:
  - W22 (at most two numbers per message) and W24 (explain the user's own analysis);
  - the glossary (W7, W27), the welcome (W25), page references (W6), and the report's layout.
- **The table:** made by `Code/tab_decision_format.py`. The change is given as `framework_changes.md` gives it, without the commit. In "Prompted by", "Florentine" is written "the author", and "beginner use" "as a beginner user" (author, 12 December 2026).
- **Change IDs, kept here and not in the report (author, 12 December 2026).** Table 7's rows, in order: W2, W4, W23, W26, W28. The same rows with their IDs are written to `Code/outputs/tables/decision_format_ids.md`.
- **The dates behind the sentence, from `framework_changes.md` and the analyses' appendices (each checked by the script):**
  - W2, 27 October: the original Heart Failure analysis's last recorded date is 26 October, and Sepsis's last is 27 October.
  - W4, 3 November: after Mobile Price and the rerun, which end on 28 October, and before Student Dropout, on 10 November.
  - W23, 11 November: after Student Dropout.
  - W26, 15 November, and W28, 17 November: within Auto MPG, 11 to 17 November in its appendix.

### Examples 1 and 2, C's `Results`: scores, quotes and shared split (Tables 9 and 10 on the page)

- **Agreed with the author (12 December 2026):** C's `Results` shows how the work was done first, then the test errors. The limits (the scorer, one dataset, the reconstructions) are left to the Discussion.
- **Table 9, the scores:** from the `Summary` table of `scores.md`, by `Code/tab_scores.py`. The bold is taken off, and three total rows are added: the book's criteria (1–5, 7, 10), ours (6, 8, 9, 11), and all eleven, checked against the file's own total.
- **Table 10, the shared split:** from the `Results` table of `shared_split.md`, by `Code/tab_shared_split.py`. The numbers are as the file gives them, each error with its interval in brackets, the models named more shortly, and minus signs written "−".
- **Quotes from the chat reports:** eleven short quotes inside sentences, chosen with the author, each checked by `Code/check_c_quotes.py` against its source and against the report.
  - Claude's are checked against `Claude report.md`.
  - Gemini's are checked against `Code/outputs/evaluation/gemini_report.txt`. That text was extracted once from `Gemini Report.pdf` by `Code/extract_gemini_text.py`, run with the Agentic ML Advisor's environment (pymupdf 2.2), since this workspace's environment has no PDF reader.
  - PDF SHA-256 0399be31…5003, the same as recorded when it was copied; text SHA-256 a7acdf06…3a38 (`gemini_report.sha256`).
  - The PDF breaks words across lines, as "cross-" and "validation", so before checking, a hyphen at the end of a line is joined to the next line without a space, and other white space is made one space (the author's note, 12 December 2026). Nothing in the extracted file is changed.
- **Shortened by me:** Gemini's sentence goes on after "(7.55% MAPE)" with "and R2 = 0.9089"; the quote stops before it, because the extraction writes R² as "R2". The text says four measures were reported only in the description of `scores.md`, not in the report.
- **Corrected in the text before it was shown:** "every interval for a difference from the workspace model includes zero" became "a chat model's difference", since the average guess's interval does not include zero.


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
| 7 | 12 December 2026. Step 3 (point A) opened. Sub-headings agreed (the opening *The workspace and the six analyses*, then the author's three titles in Title Case) and put in the `Methods` and `Results`, still empty. Aims for the Introduction agreed. Models and software, with providers, written under the opening sub-heading. Decision Record, provenance tag and core written as definition blocks and in `Terms`. Auto MPG's Claudian session recorded as the source for Claude Haiku 5.5. | `Report.md` (`Methods`, `Results`); `Framing`; `Terms`; `Source Material` |
| 8 | 12 December 2026. Step 3: paragraph plan for the opening and for A's `Methods` agreed. The opening (four paragraphs, the success-criterion exchange quoted from the session, Table 1) and A's `Methods` (five paragraphs, Table 2) written. Two session lines copied for the quote. Each fact entered in `Method Facts`. Dataset references marked `[CHECK]` until opened. Method figure (one rule's path) proposed, not drawn. | `Report.md` (`Methods`); `Attachments/claudian/`; `Method Facts`; `Workings`; `Source Material` 7 |
| 9 | 12 December 2026. Author's decisions on the step 3 text:<br>(1) One clause added to A's first paragraph, saying that applying the book's advice on the order of work to the final choice is the guide's reading; the possible [B→I] reading is recorded in `Framing`.<br>(2) The eight dataset sources opened and added to `references.yaml`, and a Source column added to Table 1 in place of the `[CHECK]`. How far each was read:<br>– the UCI pages for Heart Failure Clinical Records, Students' Dropout and Auto MPG, and the PhysioNet page for the sepsis challenge, opened in full;<br>– the Kaggle dataset read from its metadata (owner, version 1, 28 January 2018);<br>– Chicco and Jurman (2020) and Reyna et al. (2020) checked against their Europe PMC records and abstracts. The publishers' pages and PubMed Central blocked the full text. Open copies: PMC6998201 and PMC6964870.<br>– Realinho et al. (2022) opened on the MDPI page.<br>(3) Figure 1 drawn as proposed, checked in both themes at full width, and referred to in A's first paragraph by one added sentence. | `Report.md` (`Methods`); `references.yaml`; `Code/fig_rule_path.py`; `Code/outputs/figures/`; `Framing`; `Code Summary` |
| 10 | 12 December 2026. A's `Methods` closed by the author. A's `Results`: examples 1 and 2 agreed one at a time and written.<br>– Example 1 is DR-21 of Mobile Price: two checked `output` blocks (the user-involvement line and part of the agent's first note) and Table 3, its seven rules, written and checked by a script.<br>– Example 2 is Table 4, the tag tally, from `provenance_tally.md`, written and checked by a script.<br>The text says that no ranking entry from the guide applied to the recommended configuration, as in three of the six analyses. "329 applications of a rule" is used in the `Results`, and the change to the abstract is noted for step 8.<br>Author's decisions on the text: the first quote is kept as it is, with no third block. In Table 4, through the script, the row is renamed "Heart Failure" and the column "Applications of a rule". Table 3 is kept word for word, and one sentence explains interpretation z. | `Report.md` (`Results`); `Code/tab_dr21_rules.py`, `Code/tab_tag_tally.py`, `Code/paper_files.py`; `Code/outputs/tables/`; `Workings`; `Framing` |
| 11 | 12 December 2026. A's `Results`, example 3: Table 5, prior agreement in each analysis, read from the final records in force by `Code/tab_prior_agreement.py`, with two sentences: the ranking decides only what is compared first; the choice is made by cross-validation. | `Report.md` (`Results`); `Code/tab_prior_agreement.py`; `Code/outputs/tables/prior_agreement.md`; `Workings` |
| 12 | 12 December 2026. Closing checks for step 3.<br>– A's `Methods` was read against the code and the records, and six differences were decided by the author (`Method Facts`, notes). The `Methods` now says the decision format is "as the contract stood at the end of the work", and names "none" among the user-involvement values. The user's approval of the core is recorded in all six analyses, so that sentence is unchanged.<br>– The form was compared with the specimen. The reference to B became a section link (`{#sec-development}`); the rest of the comparison changed nothing.<br>Step 3 closed by the author. | `Report.md` (`Methods`); `Method Facts`; `Framing` |
| 13 | 12 December 2026. Step 4 (point B) opened. B's `Methods` plan agreed with the author: M5 as the concrete case; the definition of FRAMEWORK change, with the author's addition; the two notes files copied with checksums; only the version of the method rules per analysis in the `Methods`, the decision-format history moved to B's `Results`. B's `Methods` written in four paragraphs, with the definition. | `Report.md` (`Methods`); `Attachments/Agentic-ML-Advisor/Notes/`; `Source Material`; `Method Facts`; `Framing` |
| 14 | 12 December 2026. B's `Methods` closed by the author (definition reworded: "the contract asks for it to be recorded with its date and reason"). B's `Results`: the author's expectations checked ("the largest group", not "mostly"); the order of events behind screenshots 13, 13a and 13b read from the session. Example 1 written: Figure 2, three cropped panels, with the rule quoted as a `prompt` block and the lapse at 13a said plainly. | `Report.md` (`Results`); `Code/fig_option_rule.py`; `Code/outputs/figures/option_rule_*.png`; `Workings` |
| 15 | 12 December 2026. The sentence on Figure 2b corrected by the author: the first attempt described the methods in plain words but missed the layout. B's `Results`, example 2: Table 6, the 37 FRAMEWORK changes by kind and theme, made and checked by `Code/tab_changes.py`, with the text on basis, what prompted the method changes, and the limit that 16 of David's 17 workspace changes came from his expected-goals analysis. | `Report.md` (`Results`); `Code/tab_changes.py`; `Code/outputs/tables/changes.md`; `Workings` |
| 16 | 12 December 2026. Author: calendar dates taken out of the report body, except the dates of the chat reports. They are replaced by the order of events and the analysis that was running; Table 6's column becomes "After Student Dropout", checked against Student Dropout's records. The Figure 2b sentence reworded. B's `Results`, example 3: Table 7, five rows, no dates, with one sentence on which analysis ran under which change, checked against the analyses' recorded dates. | `Report.md` (`Methods`, `Results`); `Code/tab_changes.py`, `Code/tab_decision_format.py`; `Code/outputs/tables/`; `Workings` |
| 17 | 12 December 2026. Table 7: "The author, as a beginner user"; the change-ID column taken out of the report, with the IDs kept in this Appendix and in `decision_format_ids.md`. "No user outside the project has worked through the workspace" goes to the Discussion's limitations, not B's `Results` (`Framing`). Closing checks for step 4 done: B's `Methods` read against the commits and records, and the form compared with the specimen. The differences are listed in `Method Facts`, notes, for the author to decide. | `Report.md` (`Results`); `Code/tab_decision_format.py`; `Code/outputs/tables/`; `Framing`; `Method Facts` |
| 18 | 12 December 2026. The author's decisions on the step 4 check. The rerun ran under the first five method changes, and reported the F2 reference the sixth made a rule; the times are recorded. W1's commit `52a163f` is recorded, and "Each change is a commit" is kept. The basis is a provenance tag for method changes, and book or not for the others. The template's convention covered the contract at first. "13 of the 28" is kept. Step 4 closed by the author. | `Report.md` (`Methods`); `Method Facts`; `Framing` |
| 19 | 12 December 2026. Step 5 (point C) opened. C's `Methods` plan agreed and written in four paragraphs: two ways of getting an analysis, with the message quoted; the checklist, with the criteria table built and checked by `Code/tab_criteria.py`; who scored, and which chats, with Gemini's later addition and the exclusion of Copilot and DeepSeek said plainly; the shared split. The page renumbers the tables: the criteria are Table 3. | `Report.md` (`Methods`); `Code/tab_criteria.py`; `Code/outputs/tables/criteria.md`; `Method Facts`; `Framing` |
| 20 | 12 December 2026. C's `Results`, agreed with the author and written: how the work was done (Table 9, the scores, with eleven short quotes from the two chat reports, checked by `Code/check_c_quotes.py`), then the test errors on the shared split (Table 10). Gemini's PDF text extracted once with the Agentic ML Advisor's environment. The limits are left to the Discussion. | `Report.md` (`Results`); `Code/extract_gemini_text.py`, `check_c_quotes.py`, `tab_scores.py`, `tab_shared_split.py`; `Code/outputs/`; `Workings` |
| 21 | 13 December 2026. Closing checks for step 5. The checklist is confirmed as written before any chat report was read (session 09ced103) and unchanged. Three fixes made: "Claude reported"; Gemini recommended either of two models; Table 10's caption on default settings. The Gemini run is recorded as the author's statement. One sentence says the quotes are checked by a script, and "SML p." is explained once. Step 5 and phase 3 closed by the author. | `Report.md` (`Methods`, `Results`); `Source Material`; `Method Facts`; `Framing` |

## Code Summary

*Kept current whenever code is added or changed: what each script does, how to run it, what it reads and produces, and any model, prompt, seed or setting that affects the result. Installation belongs in [Setup.md](Setup.md).*

- **`Code/fig_rule_path.py`**: Figure 1, one rule's path from the book to a Decision Record in Auto MPG, with the user's decisions beside it.
  - Run: `cd Code && uv run python ../papers/0008-specialised-data-science-agents/Code/fig_rule_path.py`.
  - Reads no data. Its labels are written in the script from `ML Guide.md` §7 and §19, the book's p. 332, `Code/Auto_MPG/core_recommend.py`, DR-35 of `Demonstration/Auto MPG/Appendix.md`, and `instructions.md` steps 2, 4b and 4g, all at commit `3ba97f5`.
  - Writes `Code/outputs/figures/rule_path.png` and `Code/outputs/figures/dark/rule_path.png`, 22 × 10.45 cm at 300 dpi, drawn with `viz_style` diagram helpers.
  - Colours: [B] violet (`primary`) and [I] amber (`secondary`). The same colours are kept for these tags in later figures.
- **`Code/tab_dr21_rules.py`**: Table 3, the rules applied in DR-21 of Mobile Price.
  - Run: `cd Code && uv run python ../papers/0008-specialised-data-science-agents/Code/tab_dr21_rules.py`.
  - Reads `Attachments/Agentic-ML-Advisor/Demonstration/Mobile Price/Appendix.md`.
  - Writes `Code/outputs/tables/dr21_rules_applied.md`.
  - Checks the report's `tab-dr21` row for row, and stops if any row differs or if the record does not hold seven rules.
- **`Code/tab_tag_tally.py`**: Table 4, the tag tally.
  - Run: `cd Code && uv run python ../papers/0008-specialised-data-science-agents/Code/tab_tag_tally.py`.
  - Reads `Attachments/Agentic-ML-Advisor/Code/outputs/project/provenance_tally.md`.
  - Writes `Code/outputs/tables/tag_tally.md`.
  - Checks the report's `tab-tally` row for row, and prints the numbers the text gives (206; 123 and 28).
- **`Code/tab_prior_agreement.py`**: Table 5, prior agreement in each analysis.
  - Run: `cd Code && uv run python ../papers/0008-specialised-data-science-agents/Code/tab_prior_agreement.py`.
  - Reads the six analyses' appendices in `Attachments/Agentic-ML-Advisor/Demonstration/`.
  - Checks that each final record named is in force and gives the agreement shown, and that each reason quoted is word for word in its record.
  - Writes `Code/outputs/tables/prior_agreement.md`, checks the report's `tab-prior` row for row, and prints the counts (agree 2, partial 1, disagree 3).
- **`Code/fig_option_rule.py`**: Figure 2, panels (a) to (c).
  - Run: `cd Code && uv run python ../papers/0008-specialised-data-science-agents/Code/fig_option_rule.py`.
  - Reads three screenshots in `Attachments/media/screenshots/Auto MPG/` (13, 13a, 13b) and crops them to the question box, checking that the crop starts on the box's top border.
  - Writes `Code/outputs/figures/option_rule_a.png`, `_b.png` and `_c.png`. No scaling or marks; one version only, since the screenshots are of the light theme.
- **`Code/tab_changes.py`**: Table 6, the FRAMEWORK changes by kind and theme.
  - Run: `cd Code && uv run python ../papers/0008-specialised-data-science-agents/Code/tab_changes.py`.
  - Reads `Attachments/Agentic-ML-Advisor/Code/outputs/project/framework_changes.md`.
  - Counts the 37 changes by kind, theme, author (workspace only) and date; checks every count against the file's `Counts` section.
  - Writes `Code/outputs/tables/changes.md` and checks the report's `tab-changes` row for row.
- **`Code/tab_decision_format.py`**: Table 7, the five changes to how a decision is put to the user.
  - Run: `cd Code && uv run python ../papers/0008-specialised-data-science-agents/Code/tab_decision_format.py`.
  - Reads `framework_changes.md`, table B, and the six analyses' appendices, for their recorded dates.
  - Checks the order the report states (which analysis ran under which change).
  - Writes `Code/outputs/tables/decision_format.md` and checks the report's `tab-decision-format` row for row.
  - Also writes `Code/outputs/tables/decision_format_ids.md`, the same rows with their change IDs, for this Appendix.
- **`Code/tab_changes.py`** (changed): its last column is now "After Student Dropout", the changes dated after Student Dropout's last recorded date, still checked against the file's count of 7.
- **`Code/tab_criteria.py`**: the criteria table (Table 3 on the page).
  - Run: `cd Code && uv run python ../papers/0008-specialised-data-science-agents/Code/tab_criteria.py`.
  - Reads the `Criteria` table of `Attachments/Agentic-ML-Advisor/Code/outputs/evaluation/scoring_checklist.md` and keeps it word for word.
  - Writes `Code/outputs/tables/criteria.md` and checks the report's `tab-criteria` row for row.
- **`Code/extract_gemini_text.py`**: extracts the text of `Gemini Report.pdf` once, unchanged, to `Code/outputs/evaluation/gemini_report.txt`, with checksums in `gemini_report.sha256`. It is run with the Agentic ML Advisor's environment, which has pymupdf; the command is in its docstring.
- **`Code/check_c_quotes.py`**: checks the eleven quotes in C's `Results` word for word against the Claude report and the extracted Gemini text, and against the report. A hyphen at a line end is joined to the next line first.
- **`Code/tab_scores.py`**: Table 9, the scores, from `scores.md`, with totals for the book's criteria and ours; checks the report's `tab-scores`.
- **`Code/tab_shared_split.py`**: Table 10, the shared-split errors, from `shared_split.md`; checks the report's `tab-shared`.
- **`Code/paper_files.py`**: helpers for the table scripts. It finds the paper's `Report.md`, at the top while the paper is open and in the folder otherwise; reads Markdown tables; and writes and checks a table.

## References

*Sources behind the material, as distinct from the works the report cites.*
