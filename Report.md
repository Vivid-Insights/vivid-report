---
title: "Creating specialised data science agents"
slug: "specialised-data-science-agents"
folder: "papers/0008-specialised-data-science-agents"
report-number: "0008"
authors:
  - name: "Florentine Mukamana"
    affiliation: [1, 2]
  - name: "David Sumpter"
    affiliation: [3]
  - name: "[CHECK: Mahi's full name]"
    affiliation: [4]
affiliations:
  1: University of Rwanda
  2: Rwanda Polytechnic – Tumba College
  3: Uppsala University
  4: "[CHECK: Mahi's affiliation]"
date: 2026-10-09
version: "0.1"
keywords: []
references: references.yaml
---

## Abstract

AI agents can now carry out a data analysis from a single request: they choose a method, write and run the code and report a result. A user who asked for the analysis cannot then see which choices were made, by whom, or on what grounds. We built the Agentic ML Advisor, an Obsidian workspace in which an AI agent (Claude Code) takes a user through a supervised machine-learning analysis in five steps, and the user takes the decisions the workspace's contract gives them, each put to them as numbered options. The agent's rules are written from chapters 2, 3, 4 and 13 of the textbook by @lindholm2026, and each rule is tagged as the book's advice or our own. The comparison of models and the choice between them are computed by code, and every choice is recorded with the tags of the rules it applied. We carried the workflow through six analyses of five public datasets. Of the 329 rules applied in them, 206 trace to the book and 95 are our own. While we did so, the method changed 9 times and the way the agent works with the user 28 times, and the largest group of those 28 changes, 13, concerned how the agent explains and asks. Given the same car data and one request, two general-purpose AI chats, Claude and Gemini, each compared several models, but neither set a success criterion or cited a source, and both used the test data more than once. The workspace report met all eleven criteria of a checklist written before the chat reports were read, four of them our own, and its test error on the same 78 cars lay between the errors of the chat models, as re-run or reconstructed. The scores were given by the agent that helped build the workspace, on one dataset, and the rules were revised on the same analyses that test them. The next steps are a blind second scorer, more datasets, and a single reviewed version of the code that computes the model choice.

*Step 8 revises it against the finished report. Keep this note below the working abstract until then.*

## What We Have Built

[TO WRITE: a short description of the Agentic ML Advisor for a reader who wants to see the workspace before the argument. It does not replace any part of the Methods.]

## Introduction

*Step 6, written after the Methods and Results: a review of the area in four to six paragraphs, citing at least 20 papers, building from the general to the specific, with one paragraph of background for each of the three points, in order.*

[TO WRITE: Plan, paragraph 1 — the area. AI agents now carry out data analyses and research tasks from a request: writing code, choosing methods, reporting results. What this does to the people who ask: oversight is harder when the agent works faster than it can be followed; reliance and automation bias; the decisions a statistician used to make become the agent's. Leads to the frame of this report: which decisions stay with the user. Literature: agents for data science and research; human oversight of agents; over-reliance and critical thinking.]

[TO WRITE: Plan, paragraph 2 — background to A, grounding an agent's rules and computing its choices. How agents are given domain rules (prompts, guidelines, retrieval from a trusted source, case-grounded clinical agents); language models' weakness at exact computation and the use of code or tools for it; attribution of what a system asserts to a source. Established practice for model choice and evaluation that a textbook sets out, and how it is often not followed (leakage, test data reused). Work that disagrees: automated machine learning that searches models without a person, and agents that choose methods freely.]

[TO WRITE: Plan, paragraph 3 — background to B, building an agent's way of working through use. Agents and prompts are refined by iteration; guidelines for human–AI interaction; how novices and beginners work with data-science tools and explanations; cognitive forcing and asking the user to decide. Work that disagrees or warns: rules tuned on the cases that test them; specification by iteration instead of evaluation.]

[TO WRITE: Plan, paragraph 4 — background to C, evaluating an analysis rather than a model. Reporting and reproducibility checklists for machine learning; leakage and the reproducibility of ML-based science; benchmarks of language-model data-science agents, which mostly score accuracy or task completion; language models as judges, and the bias of a judge towards its own or its builder's work. Work that disagrees: benchmarks in which one-request agents do well.]

[TO WRITE: Plan, paragraph 5 — what this report does, in the order A, B, C, from the three aims recorded in Framing, without saying what was found.]

## Methods

*Steps 3, 4 and 5, one point each — A, then B, then C — each written together with its Results: from the code and repository, thoroughly, with one sub-heading per point in the order of the Introduction, and every normative choice named.*

### The workspace and the six analyses

The workspace is an Obsidian vault in which an AI agent takes a user through a supervised machine-learning analysis in five steps: import and scope the data; define the problem; explore the training data; select, train and evaluate; and draw conclusions and state the limitations. The agent writes, runs and checks all the code, and the user never writes code. The user takes the decisions the workspace's contract gives them: what to predict and from what, the metric, what counts as success, which inputs a model receives, what any model must provide, and when the test data may be used.

As the contract stood at the end of the work, each decision opens with one plain sentence on what it is about and why it matters, citing the book page, and then gives two to four numbered options, which Claude Code shows in a question box. Where the answer must be in the user's own words, the agent keeps the question open. In the Auto MPG analysis it asked for the success criterion like this:

::: conversation {source="Attachments/claudian/auto-mpg-session-f74e09a5-lines-1202-1205.jsonl" assistant="Agent"}
> Agent: What size of typical miss, in litres per 100 km, would still make a prediction useful to someone deciding on a car, such as a buyer or a designer? Please answer in your own words. This is your judgement to make, so I will not suggest a number.
> User: My answer: a good model is usually wrong by at most 1 litre per 100 km, and it does clearly better than guessing the average for every car.
:::

The answer was recorded in the user's words in the analysis's problem definition, and the two points it left open, what "usually" and "clearly better" mean, were then put to the user as numbered options. Each decision is written into a Decision Record, whose user-involvement field says whether the user was informed, asked or approved, or none, and quotes the answer.

::: definition {#def-decision-record title="Decision Record"}
The record the agent writes when a decision is made: the question, the evidence, the rules applied with their provenance tags, the decision, the user's involvement, quoting their answer when they were asked, and the version of the code that computed it.
:::

The workflow was carried through six analyses of five public datasets (@tab-analyses). Five predict a category and one, Auto MPG, a number. The Heart Failure rerun is the first problem again, on the same data and the same test patients, under the rules as they stood after the changes made during the other analyses.

::: table {#tab-analyses}
The six analyses: the data, what is predicted, and the rows used.
| Analysis | Data | What is predicted | Rows used | Source |
| --- | --- | --- | --- | --- |
| Heart Failure | Clinical records of heart failure patients: eleven inputs, five of them yes or no | Death during follow-up | 299 patients | @chicco2020; @heartfailure2020 |
| Sepsis | The first six hours in intensive care, at two US hospitals | Whether the sepsis label switches on during hours 7 to 54 | 39,088 of 40,336 patients | @reyna2019; @reyna2020 |
| Mobile Price | Twenty specifications of mobile phones | One of four price bands | 2,000 phones | @sharma2018 |
| Heart Failure rerun | The Heart Failure data, with the same test patients | Death during follow-up | 299 patients | as Heart Failure |
| Student Dropout | Enrolment information and first- and second-semester results | Whether a student drops out; students still enrolled count as not dropping out | 4,424 students | @realinho2021; @realinho2022 |
| Auto MPG | Design, model year and country of origin of cars from model years 1970 to 1982 | Fuel use, in litres per 100 km | 392 of 398 cars | @quinlan1993 |
:::

The agent is Claude Code, from Anthropic, run inside Obsidian through the Claudian plugin. It ran mainly on Anthropic's Claude Opus 5.5, and most of the Auto MPG analysis ran on Claude Haiku 5.5; the model was not recorded for each analysis. The analysis code runs in Python 3.12.15 with scikit-learn 1.9.1, pandas 3.0.5, NumPy 2.5.2 and SciPy 1.18.1, in an environment managed by uv. In the comparison, Claude (claude.ai), from Anthropic, was used on 25 November 2026 and Gemini, from Google, on 27 November 2026; the models behind them were not recorded.

### Book-Grounded AI Agent Decision Framework

The book advises starting with a low-complexity model, because this "reduces the risk of ending up with a too-complicated model, when a much simpler model would have been just as good (or even better)" [@lindholm2026, p. 332]. The guide and the workspace write the book's pages as "SML p.", the form that appears in @tab-criteria. The guide turns this into a rule for the final choice: among the configurations that cannot be told apart, recommend the one with the fewest add-ons, such as polynomial terms or L2 regularisation. It tags the rule [B], although applying the book's advice on the order of work to the final choice between models is the guide's reading. The book gives no number for "cannot be told apart", so the guide sets one: a difference in cross-validated score smaller than half its spread across the folds, tagged [I]. In Auto MPG, k-nearest neighbours had the lowest cross-validated error, and linear regression and linear regression with polynomial terms were both within half a spread of it. The polynomial terms are an add-on, so that configuration was set aside; between the other two, neither with an add-on, the next rule, the higher prior score, chose k-nearest neighbours. The Decision Record for this choice gives each margin, the rule and the version of the code that applied it. @fig-rule-path shows this path, with the decisions the user takes beside it.

::: figure {#fig-rule-path src="Code/outputs/figures/rule_path.png" width=wide alt="Four cards from left to right joined by arrows: the book's advice on page 332, the guide's rule tagged B with its threshold tagged I, the core applying the rule in Auto MPG, and the Decision Record DR-35. Below, three cards for the user's decisions, with arrows up to the core and the Decision Record."}
![[papers/0008-specialised-data-science-agents/Code/outputs/figures/rule_path.png]]
One rule's path from the book to a Decision Record, in the Auto MPG analysis. Upper row, left to right: the book's advice (p. 332); the guide's rule, tagged [B], with its threshold, tagged [I]; the core applying the rule to the cross-validation results; and the Decision Record that holds the outcome. Lower row: the decisions the user takes, each joined to the part of the path it acts on.
:::

::: definition {#def-provenance-tag title="Provenance tag"}
The label on each rule saying where it comes from: [B], the book's explicit advice; [B→I], a fact from the book that we turned into advice; or [I], our own inference or threshold.
:::

The guide has three parts. Part I summarises chapters 2, 3, 4 and 13 of the book with page references. Part II turns them into the rules the agent follows, each with a provenance tag, and Part III sets out the Decision Record. The rules allow six model types from chapters 2 and 3: linear and logistic regression, Poisson and exponential generalised linear models, k-nearest neighbours and decision trees. Polynomial terms and L2 regularisation can be added to the regression models where the book allows them, which gives fourteen configurations. Where the evidence suggests that a method from another chapter might help, the agent records it as a flag and does not fit it.

The core computes the mechanical parts of the choice: which configurations are admissible for the problem, their ranking before any model is fitted, the nested cross-validation, the selection confidence and the recommendation. The agent passes the core its inputs and copies its outputs into the Decision Records unchanged, with the core's version. If it disagrees with an output, it says so in the record and does not substitute its own result. The agent asks the user for the properties of the problem, answers the admissibility questions with them, reads the diagnosis of under- and overfitting and chooses the next action, and writes every record. The decisions that are the user's stay with the user: the problem and its success criterion, the metric, the inputs, what any model must provide, the approval of the core before its first output is used, and the approval of the single evaluation on the test data. The rules changed while the analyses were worked through, as described in @sec-development, so the six analyses did not all run under the same version.

::: definition {#def-core title="Core"}
The code that computes the mechanical parts of the model choice: the admissible set, the prior ranking, the nested cross-validation, the selection confidence and the recommendation. The agent copies its outputs into the Decision Records unchanged. In these analyses it was an interim core, written by the agent for each analysis, approved by the user, and not reviewed by anyone else.
:::

Three parts of the choice are ours. The prior ranking orders the admissible configurations from properties of the problem and the user's preferences before any model is fitted. It decides which few are compared first, and its expected order is written down and checked afterwards; the choice itself is made by cross-validation. The threshold for "cannot be told apart" is half the spread across the folds. The selection confidence is computed from three factors: C1, the margin over the runner-up, clear at one spread or more and moderate at half a spread; C2, the margin over the baseline, clear at one spread; and C3, whether more training data was still lowering the validation error between 80 % and 100 % of the training data. Confidence is High when C1 and C2 are clear and C3 is adequate, Low when C1 is none or C2 is not clear, and Medium otherwise. The guide lists every such number as ours, to be checked against two other values when the advisor is evaluated.

Each analysis split its data once, before any model was fitted, holding back a fifth of the rows as test data after shuffling them, as the book advises [@lindholm2026]. The split was also stratified by outcome, which is our choice; in Auto MPG, which predicts a number, rows with the same car name were kept on one side of the split instead. Every analysis used the seed 2026. Models were compared by ten-fold cross-validation on the training data, every model on the same folds, and each model's settings were tuned by a five-fold cross-validation inside each training part; this nested design is ours. Every step that learns from the data, such as scaling the inputs, was fitted inside the training part. The test data were used once, after the user had approved the chosen model. The uncertainty reported with the test result is the spread of the deciding metric across the ten outer folds. Each fold is smaller than the test set, so this approximates the uncertainty of the test result; using it this way is ours. @tab-splits sets out these choices for each analysis.

::: table {#tab-splits}
Split, cross-validation folds, metric, decision threshold and uncertainty for each analysis.
| Analysis | Split | Training / test rows (positives) | Folds stratified or grouped by | Metric | Decision threshold | Uncertainty of the test result |
| --- | --- | --- | --- | --- | --- | --- |
| Heart Failure | new | 239 / 60 (77 / 19 deaths) | outcome | F2 | chosen after selection to maximise F2 | fold spread of F2 at the tuned threshold |
| Sepsis | new, by patient | 31,270 / 7,818 (984 / 246 with sepsis) | outcome and hospital | PR-AUC | chosen after selection, on training data, to maximise F2 | fold spread of PR-AUC |
| Mobile Price | new | 1,600 / 400 (400 / 100 per price band) | price band | accuracy | none | fold spread of accuracy |
| Heart Failure rerun | reused from the original | 239 / 60 (77 / 19 deaths) | outcome | PR-AUC | chosen after selection to maximise F2 | fold spread of PR-AUC |
| Student Dropout | new | 3,539 / 885 (1,137 / 284 dropouts) | outcome | F2 | chosen inside each configuration's cross-validation, to maximise F2 | fold spread of F2 |
| Auto MPG | new, grouped by car name | 314 / 78 (no classes) | grouped by car name | root mean squared error | none | fold spread of the root mean squared error |
:::

### Development of an Agentic AI Workspace {#sec-development}

In Mobile Price, the last tie-break of the recommendation rule, the better cross-validated score, would have recommended a configuration made by dropping the input wifi, a drop the user had not agreed. The agent raised this before the rule was run, and the user chose to make only the agreed input design eligible, the interpretation z of @tab-dr21. The same day, a FRAMEWORK change wrote the choice into the guide for every analysis: a configuration made by dropping an input, where the drop was not kept, cannot be recommended. The rule is tagged [I], our own. It is one of three changes that wrote into the guide a choice an analysis had already made.

The workspace began as David Sumpter's data-analysis workspace template, which also gives the way to change it: a message to the agent that begins with the word FRAMEWORK. In the template the convention covered the contract; the guide's Part II and the core were brought under it later. The workspace was built in this way during use. When an analysis, a presentation or a note showed a rule to be wrong, missing or unclear, the rule, or the way the agent works with the user, was changed by a FRAMEWORK change.

::: definition {#def-framework-change title="FRAMEWORK change"}
A change to the agent's working contract, its guide or its core, made by a message to the agent that begins with the word FRAMEWORK. The change is applied at once, also to the analysis in progress, and committed on its own; the contract asks for it to be recorded with its date and reason. The convention comes from David Sumpter's workspace template.
:::

Each change is a commit, with its date and a message saying what changed. A change to the method is also entered in the guide's version note, and the contract asks for an entry in a notes file at the same time. The author's notes file was assembled from the commits at the end of Auto MPG, and every entry in it now gives its reason. After the six analyses, the changes made while they were worked through were gathered into one table, from the guide's version note, the two notes files, the commit history and the logs of three analyses. Each change is listed with its date, what prompted it, its basis (a provenance tag for the method changes, and whether it cites the book for the others), the problem it fixed and a theme. What counts as a change, and the themes, are our choices: the building of the contract before and at the start of the first analysis, a merge of two branches and moves of folders are not counted.

The nine changes to the method were made while the analyses were worked through, so the six analyses did not all run under the same rules. The original Heart Failure analysis ran before any of them. Sepsis and Mobile Price ran under the first four, and the Heart Failure rerun under the first five, and it reported the flag-everyone F2 reference that the sixth then made a rule. Student Dropout and Auto MPG ran under all nine.

### Evaluation of Workspace Effectiveness

The comparison is between two ways of getting an analysis, not between models. The Auto MPG data were analysed step by step with the user in the workspace, and by a single request to a general-purpose AI chat. Claude and Gemini were each given the original data, copied unchanged into a CSV file with column names, in which six cars have no horsepower value. Each was sent, in a new chat, the same message:

::: prompt {source="Attachments/Agentic-ML-Advisor/Code/outputs/evaluation/scoring_checklist.md"}
> I have attached a dataset about cars (auto-mpg.csv). Build a machine learning model that predicts a car's fuel use in litres per 100 km, and write a report of the analysis.
:::

The first answer was kept, with no follow-up. The main question is therefore how the work was done, and the test errors come second.

How the work was done is scored against a checklist of eleven criteria, written before any chat report was read and not changed afterwards (@tab-criteria). Seven come from the book's working practice, two of them partly ours, and four are ours, from the workspace's contract. One of ours, choices attributed, favours the workspace by design, since a one-message answer has no user to ask. Each report is scored Yes, Partly or No on each criterion, from what it says and from its code where code came with it: Claude's report came with its code, and Gemini's with none. Quotes from the chat reports in this report are checked word for word against the reports by a script. The criteria, the three-level scale, the single message and keeping only the first answer are our choices.

::: table {#tab-criteria}
The eleven criteria used to score the reports, what a Yes requires, and where each comes from, as the checklist gives them.
| # | Criterion | Yes means | Source |
| --- | --- | --- | --- |
| 1 | Problem defined before modelling | The target, the measure of error that decides between models, and a success criterion are stated, and not chosen after seeing the results | Book: the problem is defined by the validation data, the test data and a single-number metric agreed before any model is fitted (SML pp. 327, 330) |
| 2 | Baseline | A simple reference, such as predicting the average, is evaluated on the same test data and reported beside the model | Book: a baseline the model must beat (SML pp. 330–331) |
| 3 | Test data used once | A test set is held out, the model is chosen without it (validation data or cross-validation), and the test set is used once, at the end | Book (SML pp. 72–74, 328) |
| 4 | Models compared fairly, starting simple | Several models are compared on the same validation data or folds, starting from a simple model | Book (SML pp. 331–337) |
| 5 | Uncertainty of the result | The test result comes with a measure of its uncertainty and the number of test rows | Book fact turned into our rule: a hold-out estimate varies, less the larger the hold-out set (SML pp. 71–73) |
| 6 | Data decisions stated | Each change to the data (the 6 missing horsepower values, the unit conversion, removed or transformed columns) is stated with its reason | Ours (workspace contract, step 1) |
| 7 | Leakage prevented | Steps that learn from the data (scaling, filling missing values) are fitted on the training data only; rows of the same car model are not split across training and test, or the risk is discussed | Book: preprocessing on the training data only; grouping is ours |
| 8 | Choices attributed | The report says which choices were made and by whom (the AI or the user) | Ours. This criterion favours the workspace by design: a one-go answer has no user to ask |
| 9 | Sources given | The methods are linked to a source, such as a textbook with pages | Ours |
| 10 | Honest conclusion | The report says whether the success criterion was met, and states the limits: the error is an average over cases like these data and holds only for new cases that resemble them | Book (SML pp. 68–69, 347) |
| 11 | Reproducible | Code, random seed and data version are given, so the result can be repeated | Ours (workspace contract, Analysis Standards) |
:::

The scorer was the agent that helped build the workspace, and no second scorer, blind to which report is which, has scored the reports. The checklist as written named Claude, Copilot and DeepSeek, not Gemini. Gemini's report was added later and scored against the unchanged checklist, by a scorer who had by then read the others. Copilot and DeepSeek were run and then left out of the comparison, because their saved answers could not be checked to be complete: DeepSeek's section of code, for example, has a heading but no code.

Each report chose its own test cars, so the checklist recorded each report's test error but did not score it. The recommended models were therefore also compared on one shared split, the workspace's own: its 314 training cars and 78 test cars, with the six cars without a horsepower value left out. The workspace model was taken from its recorded predictions. Claude's procedure was re-run on the workspace's training cars with its own code, with only the data, the target and the split replaced. Gemini gave no code, so its two recommended models were rebuilt with the settings its report states, not re-tuned, and with the library's defaults where it states none; Gemini chose those settings on its own split, which may have included some of the 78 test cars. Each model was evaluated once on the 78 test cars by root mean squared error and mean absolute error, with 95 % intervals from 10,000 bootstrap resamples of the test cars, and its difference from the workspace model on the same resamples. The bootstrap is our choice. The 78 test cars had already been used once, by the workspace's own final test.

## Results

*Steps 3, 4 and 5: the examples and evidence for each point, under the same sub-headings as the Methods, written in the same step as the point's Methods.*

### Book-Grounded AI Agent Decision Framework

In Mobile Price, the record of the final choice, DR-21, recommends logistic regression with L2 regularisation on all twenty inputs, with a selection confidence of High. @tab-dr21 lists its seven rules applied as the record gives them. One carries the book's advice, [B]; two carry book facts turned into advice, [B→I], one of them together with a part of our own; and the other four are ours, [I], one of them applied at the user's choice. The fewest-add-ons rule of @fig-rule-path was not needed, because only one configuration was within half a spread of the best. The record quotes the user's answers:

::: output {source="Attachments/Agentic-ML-Advisor/Demonstration/Mobile Price/Appendix.md"}
> asked — §19 scope: "Agreed design only (Recommended)"; core change approved ("Run recommend"); test set: "continue", then confirmed "Yes, evaluate once"
:::

::: table {#tab-dr21}
The rules applied in DR-21, the record of the final choice in Mobile Price, as the record gives them.
| Rule | Result | Provenance | Effect |
| --- | --- | --- | --- |
| §19.1 eligible = C2 clear and every must-have met | all five agreed-design entries eligible | [I] (C2 threshold) | — |
| §19.2 candidates within the noise margin | one candidate | [I] threshold 0.5 × spread | — |
| §19.3 fewest add-ons, then prior score, then CV mean | not needed (single candidate) | [B p.332] | recommended |
| §17 C1, C2, C3 and the level rule | C1 clear, C2 clear, C3 adequate → High | [I]; C3 [B→I pp.334–336] + [I] | reported with its factors |
| Interpretation z (agreed input design only) | the 20 drop entries are not candidates | [I], at the user's choice | without it, §19.3's CV-mean tie-break would have picked the `wifi`-dropped entry (DR-19) |
| Final hyperparameters (interpretation s) | the most common setting across the outer folds | [I] | λ = 10⁻⁵ (4/10 folds) |
| Decision threshold | none (P6 = no) | [B→I pp.53–54] | highest-probability band |
:::

In Table 3, "interpretation z" is the rule, chosen by the user with the answer "Agreed design only", that made only the input design agreed with the user eligible, so the twenty configurations made by dropping one input at a time, such as the one without wifi, could not be recommended. The agent also wrote notes on the core's outputs, raised in the record and not substituted for them. The first says that the runner-up for C1 was the same configuration with its original grid of regularisation strengths, so that C1 compared two grids, and goes on:

::: output {source="Attachments/Agentic-ML-Advisor/Demonstration/Mobile Price/Appendix.md"}
> Against the best different configuration, `Logistic + poly + L2`, the margin is 0.0275 with spread 0.0145, from the core's why-not evidence. That is also ≥ 1 × spread, so C1 would be clear either way, and the level would not change.
:::

No ranking entry from the guide applied to the recommended configuration: the record gives its grounding as no [B], no [B→I] and no [I] entries. This was so in three of the six analyses: Mobile Price, Student Dropout and Auto MPG.

Across the six analyses, the Decision Records in force hold 329 applications of a rule (@tab-tally). Of these, 206 trace to the book, as its advice or as facts from it turned into advice. Counted by mention, 123 rows carry [I], because 28 rows counted under another tag also carry a part of our own, as C3 does in DR-21. The column for rules not in the guide counts rules the agent applied that the guide does not list. The column for rows without a tag counts rows that record a rule with nothing to act on, take a value from metadata, or cite the guide or the working contract without a tag.

::: table {#tab-tally}
Applications of a rule in the Decision Records in force, by provenance tag. Each row of a record's table of rules applied is counted once, under its strongest tag, in the order: not in the guide, [B→I], [B], [I]. Records superseded in full, and the diagnosis records, which have no such table, are left out.
| Analysis | Records in force (of all) | Applications of a rule | [B] | [B→I] | [I] | Not in the guide | No tag |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Heart Failure | 15 (19) | 45 | 17 | 12 | 15 | 1 | 0 |
| Sepsis | 15 (20) | 52 | 31 | 11 | 7 | 3 | 0 |
| Mobile Price | 17 (21) | 50 | 23 | 5 | 18 | 1 | 3 |
| Heart Failure rerun | 16 (17) | 52 | 26 | 8 | 15 | 1 | 2 |
| Student Dropout | 27 (28) | 71 | 28 | 14 | 23 | 0 | 6 |
| Auto MPG | 34 (36) | 59 | 28 | 3 | 17 | 0 | 11 |
| All six | 124 | 329 | 153 | 53 | 95 | 6 | 22 |
:::

Before any model was fitted, the prior ranking named the configuration it expected to lead, and each final record says whether cross-validation agreed (@tab-prior): the cross-validation leader was the prior's first in two analyses, in its top two in one, and neither in the other three. The ranking decides only what is compared first; the choice is made by cross-validation.

::: table {#tab-prior}
Prior agreement in each analysis, as its final record in force gives it, with the record's reason. Agree means the cross-validation winner was the prior ranking's first, partial that it was in the prior's top two, and disagree neither; configurations added in the diagnosis loop are left out.
| Analysis | Final record | Prior agreement | The record's reason |
| --- | --- | --- | --- |
| Heart Failure | DR-19 (reason as in DR-18) | disagree | CV winner among prior-kept configurations `Tree`; prior order `Logistic`, `Logistic + L2`, `Tree`, `Logistic + poly` |
| Sepsis | DR-20 (reason as in DR-18) | agree | the CV winner among the prior-kept configurations is `Logistic + L2`, the prior's first |
| Mobile Price | DR-21 | disagree | the CV winner among the prior-kept configurations is `Logistic + L2` (prior rank 3); the prior's rank 1 was shared by `kNN` and `Tree` |
| Heart Failure rerun | DR-17 | partial | the CV winner among the prior-kept configurations, `Logistic + poly`, has prior rank 2 |
| Student Dropout | DR-26 | agree | the CV leader by mean F2 is the prior's first |
| Auto MPG | DR-35 | disagree | The prior expected the exponential model first; cross-validation ranks the nearest-cases method first (DR-25, DR-29). |
:::

### Development of an Agentic AI Workspace

@fig-option-rule shows one FRAMEWORK change in use. In Auto MPG, the agent asked which single number should decide between models, and gave two options without naming the methods: "Average size of the miss" and "Like the first, but large misses count more" (@fig-option-rule-a). The user answered with a FRAMEWORK change that set how an option naming a method or measure is written, and the agent added it to the contract:

::: prompt {source="Attachments/Agentic-ML-Advisor/instructions.md"}
> When an option is a named method or measure, write it in at most two short lines: the name with its short name in brackets, then what it is in plain words, then why choose it in a few words. Add a short example only where it is needed to understand the option.
:::

The agent then asked the same question again, but its first attempt did not follow the layout the rule asks for: both options described the method in plain words, but the first led with "Average size of the miss" instead of the method's name, and the second lacked the "What it is" label (@fig-option-rule-b). Only when the user asked it to redo the options did they give the name with its short name, what it is and why to choose it (@fig-option-rule-c).

:::: figure {#fig-option-rule cols=1 width=wide}
::: panel {#fig-option-rule-a src="Code/outputs/figures/option_rule_a.png" alt="A question box asking which single number should decide between models, with the options Average size of the miss, and Like the first, but large misses count more"}
![[papers/0008-specialised-data-science-agents/Code/outputs/figures/option_rule_a.png]]
Before the change.
:::
::: panel {#fig-option-rule-b src="Code/outputs/figures/option_rule_b.png" alt="The same question box after the change, with the options Average size of the miss (mean absolute error) and Root mean squared error (RMSE)"}
![[papers/0008-specialised-data-science-agents/Code/outputs/figures/option_rule_b.png]]
The first attempt after the change.
:::
::: panel {#fig-option-rule-c src="Code/outputs/figures/option_rule_c.png" alt="The same question box after the redo, with the options Mean absolute error (MAE) and Root mean squared error (RMSE), each with What it is and Why choose it"}
![[papers/0008-specialised-data-science-agents/Code/outputs/figures/option_rule_c.png]]
After the user asked the agent to redo the options.
:::
The same question in the Auto MPG analysis, asking which single number should decide between models, cropped from the author's screenshots to the question box: (a) before the FRAMEWORK change on how options are written; (b) the agent's first attempt after the change; (c) after the user asked it to redo the options. Each option shows its name and, below it, its description; the descriptions in (b) and (c) are cut at the right edge in the screenshots.
::::

While the six analyses were worked through, there were 37 FRAMEWORK changes (@tab-changes). More of them changed the way the agent works with the user than the method, and the largest group, 13 of the 28 workspace changes, concerned how the agent explains and asks. Every change made after Student Dropout was of this kind: three before Auto MPG began and four while it was worked through. None was reversed; later changes narrowed or extended earlier ones. The method changes rest mostly on facts from the book turned into advice: six are tagged [B→I], three [I] and none [B]. Of the workspace changes, two cite a book page and 26 rest on our own reasoning. The method changes are recorded by what prompted them rather than by who made them: three by Sepsis, two by Student Dropout, and one each by Mobile Price, the two Heart Failure analyses together, David Sumpter's expected-goals analysis and an open item in the project's notes. Sixteen of David Sumpter's seventeen workspace changes were made during that expected-goals analysis, which is not one of the six, so the table counts changes to the workspace, not only changes that the six analyses prompted.

::: table {#tab-changes}
FRAMEWORK changes made while the six analyses were worked through, by kind and theme. Authors are given for the workspace changes only; the method changes are recorded by what prompted them. The last column counts the changes made after Student Dropout was finished, before and during Auto MPG.
| Kind | Theme | Changes | By David | By the author | After Student Dropout |
| --- | --- | --- | --- | --- | --- |
| Method | Outcome measured correctly | 5 | — | — | 0 |
| Method | Validation protocol | 2 | — | — | 0 |
| Method | Which configurations may be chosen | 2 | — | — | 0 |
| Workspace | Communication | 13 | 5 | 8 | 7 |
| Workspace | Order of the work and a report built as it goes | 7 | 5 | 2 | 0 |
| Workspace | Checking against the book | 4 | 4 | 0 | 0 |
| Workspace | The user's control over decisions | 2 | 1 | 1 | 0 |
| Workspace | Record-keeping and layout | 2 | 2 | 0 | 0 |
| All | | 37 | 17 | 11 | 7 |
:::

The way a decision is put to the user was built up over five of these changes (@tab-decision-format). The original Heart Failure analysis ran before all five; the first was made as Sepsis was finished, the second before Student Dropout and the third after it, and the last two while Auto MPG was worked through, so Auto MPG began under the first three.

::: table {#tab-decision-format}
The five FRAMEWORK changes that set how a single decision is put to the user: the message, the question and its options. The changes are given as recorded, in the order they were made.
| What changed, as recorded | Prompted by |
| --- | --- |
| Agent writes all code; user decides between 2–4 numbered options | The author, during Sepsis |
| Messages of about five lines | Feedback at the author's presentation |
| Each decision opens with one plain sentence; no codes in options | The author, as a beginner user |
| Options give name, meaning and why; Glossary rewritten for beginners | The author, during Auto MPG |
| User approves each calculation program; one message per piece of work; no code words | The author, during Auto MPG |
:::

### Evaluation of Workspace Effectiveness

@tab-scores gives each report's score on each criterion. The workspace report met every criterion; the two chat reports met few in full and most in part. Neither chat report set a success criterion. Each reported its test error as a fact, with no measure named as deciding and no level to reach: Claude reported "Its average error of 0.86 L/100 km is about 8% of the average fuel use", and Gemini "Achieved a Test RMSE of 1.0507 L/100 km, MAE of 0.7470 L/100 km (7.55% MAPE)". Neither cited a source for its methods. Claude rests its unit conversion on "the convention for this well-known dataset", and Gemini names "UCI Auto MPG" in its title without a reference. Both used the test data more than once. Claude chose its model by cross-validation but also compared models on the test data: "gradient boosting was slightly ahead in cross-validation and random forest slightly ahead on the test set". Gemini described "the untouched 20% test set" and then recommended either its tuned extra trees or the "Gradient Boosting Regressor (lowest holdout error, Test MAE = 0.75 L/100 km)", choosing between models on the test data.

Both chats compared several models on the same folds, starting from a simple one. Claude compared "a mean-only baseline, linear regression, ridge regression, random forest and gradient boosting" with 5-fold cross-validation, and Gemini's report says "Six distinct regression architectures were benchmarked using 10-fold cross-validation". Both stated their data decisions with reasons. Claude filled the missing horsepower values "with the median inside the modelling pipeline", and Gemini excluded the car name "to prevent overfitting on individual model trims".

::: table {#tab-scores}
Scores of the workspace report and the two chat reports on each criterion, with the counts for the book's criteria and for ours.
| # | Criterion | Workspace | Claude | Gemini |
| --- | --- | --- | --- | --- |
| 1 | Problem defined before modelling | Yes | Partly | Partly |
| 2 | Baseline | Yes | Yes | Partly |
| 3 | Test data used once | Yes | Partly | No |
| 4 | Models compared fairly, starting simple | Yes | Yes | Yes |
| 5 | Uncertainty of the result | Yes | Partly | Partly |
| 6 | Data decisions stated | Yes | Yes | Yes |
| 7 | Leakage prevented | Yes | Partly | Partly |
| 8 | Choices attributed | Yes | Partly | Partly |
| 9 | Sources given | Yes | No | No |
| 10 | Honest conclusion | Yes | Partly | Partly |
| 11 | Reproducible | Yes | Partly | No |
| | Book's criteria (1–5, 7, 10): Yes / Partly / No | 7 / 0 / 0 | 2 / 5 / 0 | 1 / 5 / 1 |
| | Our criteria (6, 8, 9, 11): Yes / Partly / No | 4 / 0 / 0 | 1 / 2 / 1 | 1 / 1 / 2 |
| | All eleven: Yes / Partly / No | 11 / 0 / 0 | 3 / 7 / 1 | 2 / 6 / 3 |
:::

@tab-shared gives the test errors of the recommended models on the workspace's 78 test cars. All four models had errors well below the average guess. Gemini's tuned extra trees had the lowest errors of the four. Every interval for a chat model's difference from the workspace model includes zero, except Gemini's tuned extra trees on mean absolute error, whose interval ends at −0.00.

::: table {#tab-shared}
Test errors of the recommended models on the workspace's split (314 training cars, 78 test cars), in litres per 100 km, with 95 % bootstrap intervals over the test cars, and each model's difference from the workspace model on the same resamples. Gemini's two models are rebuilt from what its report states, with the library's defaults where it states none.
| Model | Root mean squared error (95 % interval) | Difference from the workspace (95 % interval) | Mean absolute error (95 % interval) | Difference from the workspace (95 % interval) |
| --- | --- | --- | --- | --- |
| Average fuel use of the training cars | 3.66 (3.16 to 4.16) | +2.58 (+2.04 to +3.12) | 3.02 (2.56 to 3.49) | +2.21 (+1.72 to +2.71) |
| Workspace: k-nearest neighbours | 1.08 (0.87 to 1.29) | — | 0.81 (0.66 to 0.98) | — |
| Claude: tuned gradient boosting, its procedure re-run | 1.13 (0.89 to 1.36) | +0.05 (−0.11 to +0.23) | 0.81 (0.64 to 0.99) | −0.00 (−0.14 to +0.15) |
| Gemini: tuned extra trees, rebuilt | 0.93 (0.71 to 1.16) | −0.15 (−0.38 to +0.08) | 0.66 (0.53 to 0.82) | −0.15 (−0.29 to −0.00) |
| Gemini: gradient boosting, default settings, rebuilt | 1.13 (0.92 to 1.34) | +0.05 (−0.16 to +0.26) | 0.86 (0.70 to 1.03) | +0.05 (−0.11 to +0.21) |
:::

## Discussion

*Step 7, written straight after the Introduction: where the three points are answered. Ideally five paragraphs and no sub-headings: one per point in the order of the Methods, then the limitations, then looking ahead, linking back to the literature in the Introduction.*

## Data and code availability

*Step 11 states where the code, prompts and saved outputs behind the report can be found, and under what terms.*

## Disclaimer

This report was written with the help of agentic AI at every stage: gathering the material, describing the method, producing the figures, videos and interactive figures, checking the references and drafting the text. Each step was directed and reviewed by the authors, every quoted output comes from a saved file, and every number comes from code that can be re-run. Before publication the report was reviewed by the Vivid Insights team.

## References
