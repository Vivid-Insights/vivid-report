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

### 3. The diagnostic tests (before and after)

- **What they are.** Two Google Forms, a diagnostic test before the course and one after it. `Uppsala Course/Diagnostic test.md` gives the before task: an analysis, done alone with Claude before the course, of SCB's property price index for one- and two-dwelling buildings by region and year, in five steps (import and scope; frame a research question; visualise; statistical tests; conclusions and limitations), written up as a short report and submitted before the drop-in on Friday 16 October.
- **Where.** Before: https://docs.google.com/forms/d/e/1FAIpQLScHDjU0zZrzMSERMyMySmw_Dm_8ZZ-TSlV2fzbiER9yeJjqZA/viewform. After: https://docs.google.com/forms/d/e/1FAIpQLSdAIlS9q8OAo_zkqvViqt8VKsJNEnPhgpoU3OXTS0opnz2nUg/viewform. Neither could be opened from here: both ask for a Google sign-in. The questions are not yet recorded.
- **Why.** The user's evaluation of the course and the agent: what students did before and after.
- **Analysis.** Robin and Laura will analyse the responses (the user, 17 December 2026). The paper will take its results from their analysis.
- **Permission.** Not yet recorded: whether the students' responses may be reported, and in what form.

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
| 1 | 17 December 2026. Paper created as 0006, the number planned for it in paper 0001. Step 1 begun: the agent repository and its branches, the course and the diagnostic tests recorded in `Source Material`. The Bayesian dynamical-systems example left out (the user). The two forms need a sign-in and were not read. `Report.md` untouched. | `Source Material` |

## Code Summary

*Kept current whenever code is added or changed: what each script does, how to run it, what it reads and produces, and any model, prompt, seed or setting that affects the result. Installation belongs in [Setup.md](Setup.md).*

## References

*Sources behind the material, as distinct from the works the report cites.*
