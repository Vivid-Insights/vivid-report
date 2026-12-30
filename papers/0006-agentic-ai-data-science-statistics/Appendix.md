# Appendix

*The running record, filled from the first step. Everything a reviewer needs to check the report and that does not belong in it: where the material came from, what was decided and why, the workings, and what was tried and abandoned. Not published as part of the page.*

## Source Material

*Step 1. One entry per source: what it is, where it is (repository and commit, or file and checksum), why this source, what it may be used for, and any permission the user recorded. Copied files live in `Attachments/`.*

### 1. The agent: `human-agentic-data-analysis`

- **What it is.** The data-analysis workspace the paper is about: an Obsidian vault in which an agent (Claude Code, through Claudian) works through a data analysis with the user in eight steps, one step per request — import and scope, frame the question, visualise, model, conclusions and limitations, background and abstract, read-through, export. The contract is `instructions.md`; `Report.md` and `Appendix.md` are empty templates; `Sample Report/` holds a finished example.
- **Where.** `~/GitHub/human-agentic-data-analysis`, remote `Vivid-Insights/human-agentic-data-analysis`. Branches:
  - `main` at `c5fbb41` (24 November 2026), 17 commits from `1932529` "Data analysis workspace template" (23 September 2026). The released template. Nine later commits change the contract (ask whether a step is complete; compare with the sample; Limitations as its own section; export; missing-value codes).
  - `full-history-backup` at `d25d0a5` (23 September 2026), 149 commits from 1 September 2026. The history of building the agent before it was squashed into `main`'s first commit: the World Happiness worked example, "Framework Notes", and the FRAMEWORK commits that wrote the rules. This is the record of using FRAMEWORK to build the original agent.
  - `forests` at `9508626` (3 November 2026), 27 commits: the forest-loss analysis used as the worked example in part 1 of the course.
  - `socio-dynamical-systems` (checked out locally) and the `sds` remote: the Bayesian dynamical-systems specialisation, with `Session Notes - Building a Specialised Statistical Agent.md`. Out of scope (the user, 17 December 2026).
  - `Patrick` at `6a53683`: not yet looked at.
- **Why.** It is the method the report describes.
- **Not yet read in full.** `instructions.md` at each commit, the `full-history-backup` log commit by commit, the sample reports.

### 2. The course: `agentic-ai-for-statistics-and-data-science`

- **What it is.** David's course on doing statistics and data science with an agent, published as web pages from an Obsidian vault. Part 1 (1.1–1.8) runs one worked example, forest loss against income, through the agent's steps; part 2 (2.1–2.8) covers context, skills, the levels of work ("a dream within a dream"), adapting the framework, ethics and full automation. `How I Built This Folder.md` is an account of how the agent's contract was built with FRAMEWORK messages: one real analysis worked step by step, a rule written each time the agent did something unwanted, applied backwards and committed on its own. `Uppsala Course/` holds the delivery material for the Uppsala course, including `Diagnostic test.md` and `Timeplan.md`. `Transcripts/` holds transcripts of the course videos.
- **Where.** `~/GitHub/agentic-ai-for-statistics-and-data-science`, `main` at `03dfdb4` (24 November 2026). The working copy has uncommitted changes (`2.6 Ethical aspects of Agentic AI.md` deleted, `.gitignore` and a plugin setting modified).
- **What the user said to use.** Section 1 for how the agent was built, 2.1 (`Context`, especially `Our statistics agent`), and parts of what follows. Not 2.4 and 2.5 as worked examples: 2.4 is the Bayesian dynamical-systems build, which this paper leaves out, though its section `FRAMEWORK` describes the convention itself.
- **Read so far.** `Overview`, the headings and opening of 1.1, `Our statistics agent` in 2.1, `How I Built This Folder` in full, `Uppsala Course/Diagnostic test.md` and the start of `Uppsala Course/README.md`.

### 3. The diagnostic tests (pre- and post-course surveys)

- **What they are.** Two Google Forms owned by Robin Hollifeldt and shared with David: "Agentic AI pre-course survey" (Drive id `1Be95QByL6mVum0e3TjEHeTcl8pvANusoV2_YopM31bI`, created 6 October 2026, last changed 16 October) and "Agentic AI POST-course survey" (`12Xs3135MOWeoK3_XiGc7CYo2pcL2I07q26sJJKIVorM`, created 9 October, last changed 30 November). Each asks the student to upload, as a PDF, the report from an analysis done with agentic AI in five steps: import and scope the data; frame a research question; visualise the data; perform statistical tests; give conclusions and limitations. The data differ:
  - pre-course: SCB's property price index for one- and two-dwelling buildings by region and year (`BO0501B/FastprisSHRegionAr`), as in `Uppsala Course/Diagnostic test.md`, due before the drop-in on 16 October;
  - post-course: SCB's monthly electricity trading prices (`EN0301A/SSDManadElhandelpris`).
  The task wording is taken from the titles of the forms' upload folders in Drive. The rest of each form's questions has not been read: the public links ask for a sign-in, and Drive will not export a form.
- **Responses.** The uploaded reports sit in the forms' "(File responses)" folders in Robin's Drive, for example student PDFs uploaded on 14–15 October. Not opened, and not to be copied into this repository: they are students' work, and Robin and Laura analyse them.
- **Permission.** Obtained in the questionnaire itself (the user, 17 December 2026). The wording of the consent question is still to be recorded from the form.
- **Analysis.** Robin and Laura (the user, 17 December 2026). The paper takes its results from their analysis.
- **Links.** Before: https://docs.google.com/forms/d/e/1FAIpQLScHDjU0zZrzMSERMyMySmw_Dm_8ZZ-TSlV2fzbiER9yeJjqZA/viewform. After: https://docs.google.com/forms/d/e/1FAIpQLSdAIlS9q8OAo_zkqvViqt8VKsJNEnPhgpoU3OXTS0opnz2nUg/viewform.

### 4. The course recordings and their transcripts

- **What they are.** Recorded lessons of the course, published on David's YouTube channel (@davidsumpter5374). `course.yml` in the course repository gives each recorded lesson's video id, length and transcript; `Transcripts/` holds eleven transcripts (about 29,000 words), among them the course overview, *Keeping yourself in the loop when working with agentic AI* (1.1), the five *Agentic data science step* videos (1.2–1.7), and *What is in an agent's context* (2.1). The video masters are in a media folder outside git.
- **Where.** `~/GitHub/agentic-ai-for-statistics-and-data-science` at `03dfdb4`: `course.yml`, `Transcripts/`, `Transcripts/Videos.md`.
- **Why.** What David said while using the agent, for quotation and for the course as delivered. Not yet read.

### 5. Report 0001, *What is a Vivid Report*

- **What it is.** The editorial for the series, in this workspace. It names this report as "a course in which statisticians and data scientists stay in control of an agent doing their analysis", places it among the third type of report (agentic AI solutions with human decision-making at the centre), and cites the literature on keeping the human in the loop (Mitchell et al. 2026; Lee et al. 2025; Kosmyna et al. 2025) that frames this kind of study.
- **Where.** `papers/0001-what-is-a-vivid-report/`, last changed in `43660a5`.
- **Why.** The user: it helps frame this kind of study.

### 6. Lessons from reviewing the final reports

- **What it is.** A summary of the issues David found reviewing the final reports of *Agentic AI for Statistics and Data Science* (autumn 2026), the lessons drawn from them, and how each became a rule in the agent. Prepared by the agent working in `human-agentic-data-analysis` at David's request (the document dates it 30 December 2026); copied into this paper by David on 29 December 2026.
- **Where.** `Attachments/Lessons from reviewing the final reports.md`, SHA-256 `7a303fd9472fab69f48d00ede2e0f74f8433485197b180cf7d9c24897e3ef2ac`. The changes it describes are recorded, with commits, in `Framework Changes from Student Feedback.md` on `main` of `human-agentic-data-analysis` (`90dad7b`).
- **Permissions.** It names no student and describes the reports only by rough subject; the reviews and the reports themselves stay out of this repository. The author gives 27 submissions (30 December 2026); the document says 26 had been reviewed when it was written, the framework record "all 23 course reviews".
- **Why.** The user: the source for `Changes resulting from reading hand-ins`.

### Authors

David Sumpter, Robin Hollifeldt, Laura van Weesep and Jens Sjölund (the user, 17 December 2026). Jens Sjölund contributed to the original design of the agent. Laura van Weesep took part in the earlier course, *Agentic AI for Research* (what agentic AI is), and analyses the surveys with Robin. Affiliation: all at the Department of Information Technology, Uppsala University. Still to confirm: the order of authors, and the spelling "van Weesep" (given in lower case). Set in the front matter in step 2.

## Framing

*Step 2. The reader, the kind of report (method, application, evaluation), the three points of the paper and what will show each, whether the report has a `What We Have Built` section, and what was considered and set aside.*

**Step 2 closed by the author, 17 December 2026.** Two points (A, with how the agent was built as its `Methods`; C, the evaluation of the course as a whole), readers, kind, authors, title and What We Have Built agreed. The abstract is a working draft, which step 8 revises. Carried forward: what A's `Results` holds; the measure for C (Laura van Weesep and Robin Hollifeldt).

**Step 1 closed by the author, 17 December 2026**, with a correction to the summary: the subject is the course and its outcome, and the agent is part of the course.

**The author's three points (17 December 2026), as first stated:**
- **A.** The structure of the agent, and how it was built by working through two examples: happiness and GDP (the World Happiness sample on `full-history-backup`), and deforestation (`forests`). The idea of an agent that keeps the author in the loop, as Mitchell, Ghosh and Passi (2026) suggest; builds on that literature.
- **B.** The content of the course: what was chosen to emphasise.
- **C.** The evaluation of the agent through the pre- and post-course questionnaires: could we help keep the students in the loop?

**Revised by the author (17 December 2026):**
- **A.** A presentation of the course and the agent around the idea of keeping the human in the loop (Mitchell, Ghosh and Passi 2026), building on that literature. Replaces A as first stated, and takes in B as first stated (the course content).
- **B.** How the agent was built: by going through two examples thoroughly (happiness and GDP; deforestation) and changing the design to slow things down and answer questions. Was the second half of A.
- **C.** Unchanged.

**Two points, not three (the author, 17 December 2026, after the team meeting).** Jens Sjölund's point: B is the method for A. The paper has two main points:
- **A.** The course and the agent, built around keeping the human in the loop. Its `Methods` is what B was: how the agent was built by working through the two examples (happiness and GDP; deforestation) and changing the design to slow things down and answer questions.
- **C.** The evaluation through the pre- and post-course diagnostic tests (now the second point).
C evaluates the course as a whole, not the agent alone (the author, 17 December 2026). The abstract keeps a sentence each on A and on how it was built. Superseded: B as a point of its own. Open for step 3: what A's `Results` holds, given that A has no student examples.

**Further decisions (the author, 17 December 2026):**
- **A** presents the course and the agent; it has no worked example of a student. Examples are what C tests.
- **C** asks whether the students contributed more to the second analysis than to the first. What counts, and how it is measured, is for Laura van Weesep and Robin Hollifeldt to decide; the paper waits for their analysis before saying anything about it.
- **B** is the author's own build; Jens Sjölund helped shape the approach. Who did what is not a focus for now.
- **What We Have Built:** yes, showing both the agent and the course. Heading added to `Report.md` with a `[TO WRITE]` note.
- **Authors:** David Sumpter, Robin Hollifeldt, Laura van Weesep, Jens Sjölund, all at the Department of Information Technology, Uppsala University. Order as first listed; the author to confirm.

**Reader:** mainly users of the agent: data scientists who want to work with agentic AI and stay in the loop. A smaller part is for people who might want to teach a course like this (the author, 17 December 2026).

**Title:** "Keeping data scientists in the loop when using agentic AI" (the author, 17 December 2026), after "Using agentic AI to do data science while keeping them in the loop".

**Kind:** an application with an evaluation: the agent used in a course, and an evaluation of whether it helped keep the students in the loop (the author, 17 December 2026).

**What will show each point:**
- **A.** The agent's contract (`instructions.md` on `main`) and its eight steps; the course notes (part 1, and 2.1 on context and the step loop); the course recordings.
- **B.** The build history of the agent: `full-history-backup` (happiness and GDP) and `forests` (deforestation), with the FRAMEWORK commits that slowed the agent down and made it ask; *How I Built This Folder*.
- **C.** Laura van Weesep's and Robin Hollifeldt's analysis of the pre- and post-course diagnostic tests. Not yet available.

**Hand-over: the evaluation is Robin's and Laura's (David, 22 December 2026).** The evaluation of the course, the `### Evaluating the course` sub-sections of the `Methods` and the `Results`, belongs to Robin Hollifeldt and Laura van Weesep. When either of them opens the paper to work on it, take them through the steps from step 1 for their part, as for a paper of their own:
- **Step 1, their material:** the pre- and post-course diagnostic tests (Robin's two Google Forms, recorded above in `Source Material`), the reports the participants uploaded, and anything they have made from them, such as marking schemes or codings. Record each in `Source Material`, with its permission. The uploaded reports are not copied into this repository.
- **Step 2, their point:** what the evaluation asks, what would count as an answer, and what will show it. Their sentence for the `Abstract` goes into the abstract in their own words. Record it here in `Framing`.
- **Then their `Methods` and `Results`** under `Evaluating the course`, as steps 3 to 5 describe: the hypothesis and analysis first, then the results, with every number from a saved output.
The rest of the paper is David's and Jens's: read it for context, and change it only when they ask.

## Literature

*Step 6, and step 7 for anything new. One row per work considered: which of the three points or which paragraph it belongs to, who found it (the user or the agent), whether it was opened in full or rests on an abstract, and whether it is cited.*

| Work | Point or paragraph | Found by | Read | Cited |
| --- | --- | --- | --- | --- |

## Method Facts

*Steps 3 to 5, one point at a time. One row per fact the report states about the method, with the place in the code that makes it true. Re-checked in step 9 against the commit recorded here.*

| Fact | Where in the code | Commit |
| --- | --- | --- |
| The agent does one step per request, says what changed and what it found, asks whether the step is finished, and stops | `instructions.md`, `Step-by-Step Working`, "Do one step per request" (line 21) | `human-agentic-data-analysis` `main` `c5fbb41` |
| It adds no analysis, statistics, charts, findings, conclusions or report prose that were not asked for | `instructions.md`, "Do not run ahead" (line 22) | `c5fbb41` |
| It agrees the method, and names its assumptions, before applying it | `instructions.md`, "Agree the method before applying it" (line 37) | `c5fbb41` |
| At step 2 it asks the user what the research question is | `instructions.md`, step 2, "Ask the user what the research question is" (line 114) | `c5fbb41` |
| At step 2 it tests nothing: no statistics, plots, correlations or comparisons | `instructions.md`, step 2, "Do not test anything" (line 117) | `c5fbb41` |
| At step 2 it works from metadata only: column names, documented meanings and the Data Summary | `instructions.md`, step 2, "Work from metadata only" (line 118) | `c5fbb41` |
| The research questions are written into the Introduction before any analysis starts | `instructions.md`, step 2 (line 125) | `c5fbb41` |
| Report built up step by step, each step adding only its own part; Appendix as the running record (Data Summary, Research Question, Analysis, Analysis Log) | `instructions.md`, Workspace Contract table and line 38 | `c5fbb41` |
| Every number from generated output; one script per figure, reading only cleaned data or exported coefficients, never refitting | `instructions.md`, lines 174 and 145 | `c5fbb41` |
| Best available form of the data; missing-value codes; describe before judging; outcome must be a measurement | `instructions.md`, lines 89–91 and 169 | `c5fbb41` |
| Happiness analysis: withdrawn file recovered from the Internet Archive; model fitted to the change in an interpolated health series | *How I Built This Folder* (course repository, `03dfdb4`), "What the analysis taught the contract" | — |
| Writing rules: no grading, no bold; read-through at step 7; stale documents the most recurrent failure | `instructions.md` lines 183, 354, `Step 7` (line 236); *How I Built This Folder*, "What went wrong repeatedly" | `c5fbb41` |
| FRAMEWORK: prefix started part way in; rule written into the instructions, applied backwards, committed on its own; applying backwards exposed old errors; the user's hand-written paragraph (equilibrium inverted, three values read off a chart) checked by the agent, giving the rule to check the user's writing | *How I Built This Folder*, "The convention that made it work" and "What the writing taught the contract"; `full-history-backup` commit `3587119` ("FRAMEWORK: check the user's own writing and report errors in it") | — |
| The levels of work (problem; how the agent helps; how the framework is organised; how we see the field), and "a dream within a dream" | course 2.3 (`03dfdb4`) | — |
| At step 7 the agent asks the user to reflect on six questions (each sub-question answered once; what could be cut; too many numbers; could anyone understand the abstract; does the discussion return to the introduction; where are the points of tension), quotes the passages, and lets the user decide | `instructions.md`, `Step 7 — Read through`, added by the author on 18 December 2026 | `human-agentic-data-analysis` `main` `a6c1626`, `e9bfa39` |
| Step 4: the agent draws each test before running it, from simulated or schematic data, never the real data; then checks that the user understands it, in their own words | `instructions.md`, step 4, lines 168–169 | `human-agentic-data-analysis` `main` `ae18bee`, `7fe04f8` |
| What is in the context at each step: the instructions (about 12,000 words) at every step; step 2 the Data Summary, column names and candidate questions, nothing on relationships between variables; step 4 the sub-questions, the model script, its output, the Methods and Results and the sample report's same sections, never the raw data; step 6 the report and the papers, no code; what is written is read back in later | course 2.1, "Our statistics agent" and `context_anatomy_project.png` (`03dfdb4`); `instructions.md` step 2 "Work from metadata only" (line 118, `main`); word count 12,036 (`instructions.md`, `forests`, `9508626`) | — |
| The deforestation example: Kuznets curve proposed and explained, loss split into permanent conversion and fire; logistic model with squared log income; the inverted-U conditions drawn; Fieller intervals cut; model order set by the user | course 1.3 and 1.6 (`agentic-ai-for-statistics-and-data-science` `03dfdb4`) | — |
| Step 6: before any drafting, the user writes five or six sentences as if to a colleague, and the abstract and conclusion are built from them; the abstract at most 150 words and three numbers; technical terms in everyday words, one name per thing | `instructions.md`, step 6, lines 227–234 | `human-agentic-data-analysis` `main` `90dad7b` (from `84d2390`) |
| Step 5: the Discussion ends with one plain sentence per question and one on what we now know | `instructions.md`, step 5, line 208 | `90dad7b` |
| Step 7: cold-reader test, a fresh agent given the abstract, the introduction and the conclusion each alone | `instructions.md`, step 7, line 258 | `90dad7b` |
| Step 4: check the shape before fitting a line, and draw the fit; check overlap behind an adjustment; explain every equation in words; name the unit of replication; decide how large an effect matters before testing; check whether a choice changes the answer; prefer one model on all the data | `instructions.md`, step 4, lines 170–178 | `90dad7b` (from `cada178`, `34bff94`) |
| Step 8: one labelled main point and at most two or three more, about 250 to 350 words; inferences as questions; only what it can stand behind; the report judged on its own terms; it stops and leaves the changes to the user | `instructions.md`, step 8, lines 280–282, 321–326 | `90dad7b` (from `34bff94`, `772f99c`, `03f3c5a`) |

## Workings

*Steps 3 to 5. One sub-heading per example or evaluation: how each case was chosen, which outputs were generated with what model, prompt and configuration. Only what serves the writing: no bugs, set-up problems or debugging.*

## Log

*A numbered row per step taken, added as the work happens: what was done, what it changed, and where the output is. Decisions about the paper, not the troubleshooting behind them. Superseded decisions stay, marked as such. Review rounds, the disclaimer confirmation and publication are recorded here too.*

| # | What was done | Output |
| --- | --- | --- |
| 1 | 17 December 2026. Paper created as 0006, the number planned for it in paper 0001. Step 1 begun: the agent repository and its branches, the course and the diagnostic tests recorded in `Source Material`. The Bayesian dynamical-systems example left out (the user). The two forms need a sign-in and were not read. `Report.md` untouched. | `Source Material` |
| 2 | 17 December 2026. The two surveys found in Drive (Robin's forms) and their tasks recorded; their questions could not be read. Course recordings, report 0001 and the authors recorded. The user: permission is in the questionnaire; nothing else to gather beyond these. | `Source Material` |
| 3 | 17 December 2026. Step 2: the author's points put into the abstract and revised after the team meeting (two points; B became A's Methods; C evaluates the course as a whole); background sentences on agentic AI and Mitchell et al. (2026) added; authors, title, readers and kind set; What We Have Built heading added. Step 2 closed by the author; the abstract's step note cut to its last two sentences. | `Report.md` (front matter, `Abstract`, `What We Have Built`); `references.yaml`; `Framing` |
| 4 | 18 December 2026. Step 3 opened. The author: the first point's `Methods` is a summary of the FRAMEWORK approach and the "dream within a dream", with examples of the agent getting ahead of itself and how it was slowed down, opened by the principles of the design; the `Results` echo the principles, shorter, through the folder and how someone works there. Departure from the usual shape: the course gets its own `####` in the `Results` only. Drawing the statistical test before running it (course 1.6) is a key part. Paragraph 1 drafted from course 1.5, paragraph 2 from course 1.1, with a `[CHECK]` on terms attributed to Mitchell et al. (2026). The agent was built with Claude Opus at high reasoning effort (the author). | `Report.md` (`Methods`, `Results`); `Method Facts` |
| 5 | 18 December 2026. `What We Have Built` drafted (the agent and the course), as the contract now has it, straight after step 2; links added to the GitHub repository and the course site, both checked to resolve. Departure: it was written after step 3 had opened, before the contract was changed. | `Report.md` (`What We Have Built`) |
| 6 | 18 December 2026. The author: the paragraph on Mitchell et al. (2026) belongs in the Introduction; moved there unchanged, with its `[CHECK]`, for step 6. In its place in the Methods, a paragraph on the loop each request goes through, from course 2.1 ("Our statistics agent"), with Figure 1, the course's step-loop figure redrawn in the Vivid style by `Code/fig_step_loop.py`. | `Report.md` (`Introduction`, `Methods`); `Code/outputs/figures/step_loop.png` |
| 7 | 18 December 2026. The author: the specific example belongs in the building section or the Results. The deforestation details (the Kuznets curve, the split of forest loss, the inverted-U test, the order of the models) moved from the design principles to a new `####` in the Results, "Illustrating a method before using it", with Figure 3, the inverted-U drawing redrawn by `Code/fig_ushape_test.py` from the forests-branch script. The principle paragraphs now state the principle only. | `Report.md` (`Methods`, `Results`) |
| 8 | 18 December 2026. Results restructured as "Experiences from designing and using the agent" (the author's heading), with merged `####` sections: slowing the agent down; an introduction that anticipated its conclusions; checking the user's own writing; questions that changed the hypothesis; the plots changed the test; drawing the test before running it; choosing and cutting the report; the course. The Methods' "Slowing the agent down" removed. The author: the FRAMEWORK paragraph's example stays in the Methods and the Results heading stays too, as they are; the Methods and Results are to be iterated again once the Results are written. | `Report.md` (`Methods`, `Results`) |
| 9 | 18 December 2026. The author: the Results should be about the biggest tensions; details of the data are unimportant; how the agent shaped statistical understanding and how we took it slowly are central. Results reorganised by tension and drafted: speed against understanding; fluency against correctness; the agent's method against the user's understanding of it (with Figure 3); verbosity against ownership. Set aside as data detail: country size and the floor on forest area, the split between fire and permanent conversion, how the data distinguishes them. Sources: *How I Built This Folder*; course 1.2, 1.3, 1.6, 1.7. | `Report.md` (`Results`) |
| 10 | 18 December 2026. Correction by the author: the agent was not built from a first one-pass attempt followed by corrections. "What I did was work carefully step by step informing it how I was working. This approach avoids what Claude might typically do. I then used FRAMEWORK so that future analysis would follow the same approach." The Building the agent paragraph changed to say so. *How I Built This Folder* tells it as starting from a failure; the author's account here takes precedence. | `Report.md` (`Methods`) |
| 11 | 18 December 2026. The author added feedback questions to step 7 of the agent's instructions (`a6c1626`, `e9bfa39` on `main`, after the `c5fbb41` recorded in step 1). A paragraph on them added to the design principles, after the read-through paragraph. The same day the author also changed step 4 (`ae18bee`, `7fe04f8`, `1b6d942`): draw an illustration of each test, on simulated data, and check the user understands it before it is run; the Methods paragraph on drawing the test is now backed by the instructions. | `Report.md` (`Methods`); `Method Facts` |
| 12 | 18 December 2026. Results shortened at the author's direction, drawing on the course (1.2, 1.3, 1.6, 1.7) and on the Analysis Log of the deforestation analysis (`forests` branch, `9508626`, `Appendix.md`), keeping only what bears on the design principles: the agent reporting an appendix edit it had not made (row 39); a recorded claim about burnt land found false against the publisher (rows 14, 17); tests reordered at the user's direction (row 41); the drawing of the test (row 42); Fieller dropped (row 45); captions cut by about half (row 55); an unsourced introduction claim cut back (rows 56–57). The threshold sweep was dropped from the Results. | `Report.md` (`Results`) |
| 13 | 19 December 2026. At the author's request, a paragraph near the start of Building the agent on what the building process produced: instructions that set what is in the agent's context at each step. With it, Figure 3, the context at steps 2, 4 and 6, redrawn by `Code/fig_context_by_step.py` from the course figure in 2.1. The course figure's row count for the raw data was left out, since no saved output could be found for it. | `Report.md` (`Methods`) |
| 14 | 19 December 2026. At the author's request, three sentences in the Results on moving from linear to logistic regression in the deforestation analysis, after the author's sentence that the test was decided after the data were plotted. Source: course 1.6 (`03dfdb4`), paragraphs on the cluster of countries near zero, the 2% threshold and why logistic regression; forests `Appendix.md` (`9508626`), `Research Question` and Analysis Log row 35. | `Report.md` (`Results`) |
| 15 | 20 December 2026. The author added a review step to the agent (`cbad9b0`, `0f4905f` on `main` of human-agentic-data-analysis): new step 8, Review, an outside reader's feedback on the finished report, from what the author found reviewing the reports handed in; export becomes step 9. A paragraph on it added to `Changes resulting from course participation`. Made stale and updated: "eight steps" in What We Have Built (and its list), the Methods steps and loop paragraphs, the context-figure caption; Figure 1 redrawn by `Code/fig_steps.py` as nine cards in three rows, its alt text and caption updated. The same push also moved the deforestation analysis into `Sample Report/` (`76aee7d`). | `Report.md`; `Code/fig_steps.py` |
| 16 | 21 December 2026. The paragraph on reviewing the final reports rewritten at the author's request from `Framework Changes from Student Feedback.md` (human-agentic-data-analysis, `main`, `3a095ae`): the recurring problems in the first nine final reports, the step-4 own-words check (`7fe04f8`) and why, the sample reports shortened and the deforestation one added (`874c7ce`, `4b63d39`, `76aee7d`), and the review step (`cbad9b0`) with where its fairness rules came from. No student or report is identified, as in the source. | `Report.md` (`Results`) |
| 17 | 29 December 2026. At the author's request ("Use these to write three paragraphs on 'Changes resulting from reading hand-ins'"), three paragraphs written under the author's new `Results` sub-heading from `Attachments/Lessons from reviewing the final reports.md`: the plain summary written by the user first (steps 5–7), the statistical problems and the step-4 rules, and what drafting the reviews with the agent taught (step 8). Each fact checked against `instructions.md` at `90dad7b` (Method Facts). The count of reviewed reports left out, as the two records differ (26 of 27, or 23). About 580 words. | `Report.md` |
| 18 | 29 December 2026. The author: "I'm not interested how they handed in the work! How did we improve the instructions based on the hand-ins? What was the content of the review step". The three paragraphs of row 17 replaced: the step-4 rules; the writing rules of steps 5–7; the content of step 8 (form, opening, main point, the checklist's five groups, how it is written, and that it stops). The email summaries and the comparison of drafted and final reviews taken out. Every fact against `instructions.md` at `90dad7b`, steps 4–8. About 530 words. | `Report.md` |
| 19 | 30 December 2026. The author's sentence "Twenty seven handins were submitted by students on the course with applications ranging from...." completed at the author's request ("Fill in what the students submitted on"), from the list of subjects in `Attachments/Lessons from reviewing the final reports.md`, "The reports": six fields with two examples each (one for materials and energy), at the level of rough subject so that no student can be identified, and that each analysed their own research data or a public source. The author's count of 27 settles the discrepancy noted in Source Material 6. | `Report.md` |

## Code Summary

*Kept current whenever code is added or changed: what each script does, how to run it, what it reads and produces, and any model, prompt, seed or setting that affects the result. Installation belongs in [Setup.md](Setup.md).*

- `Code/fig_steps.py`: Figure 1, the nine steps (`cbad9b0`) and what is agreed or decided at each, from `instructions.md` (`c5fbb41`) and course 1.1. Reads nothing. Writes `Code/outputs/figures/steps.png` and `dark/`.
- `Code/fig_context_by_step.py`: Figure 3, what is in the agent's context at steps 2, 4 and 6. Redrawn from the course figure `context_anatomy_project.png` (2.1, `03dfdb4`). Reads nothing. Writes `Code/outputs/figures/context_by_step.png` and `dark/`.
- `Code/fig_ushape_test.py`: Figure 3, the inverted-U test drawn from chosen coefficients (peaks 0.45 and −0.40, as in `Code/14_figure_ushape_method.py` on the `forests` branch, `9508626`). Reads nothing. Writes `Code/outputs/figures/ushape_test.png` and `dark/`.
- `Code/fig_step_loop.py`: Figure 1, how one request moves through a step and where the user decides. Redrawn from the course figure `vault_step_loop.png` (agentic-ai-for-statistics-and-data-science, 2.1, `03dfdb4`); the eight agent actions follow `instructions.md` (human-agentic-data-analysis `main`, `c5fbb41`). Reads nothing. Writes `Code/outputs/figures/step_loop.png` and `dark/step_loop.png`. Run: `cd Code && uv run python ../papers/0006-agentic-ai-data-science-statistics/Code/fig_step_loop.py`.

## References

*Sources behind the material, as distinct from the works the report cites.*
