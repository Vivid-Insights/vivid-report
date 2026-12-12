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

## Methods

*Steps 3, 4 and 5, one point each — A, then B, then C — each written together with its Results: from the code and repository, thoroughly, with one sub-heading per point in the order of the Introduction, and every normative choice named.*

### The workspace and the six analyses

The workspace is an Obsidian vault in which an AI agent takes a user through a supervised machine-learning analysis in five steps: import and scope the data; define the problem; explore the training data; select, train and evaluate; and draw conclusions and state the limitations. The agent writes, runs and checks all the code, and the user never writes code. The user takes the decisions the workspace's contract gives them: what to predict and from what, the metric, what counts as success, which inputs a model receives, what any model must provide, and when the test data may be used.

Each decision opens with one plain sentence on what it is about and why it matters, citing the book page, and then gives two to four numbered options, which Claude Code shows in a question box. Where the answer must be in the user's own words, the agent keeps the question open. In the Auto MPG analysis it asked for the success criterion like this:

::: conversation {source="Attachments/claudian/auto-mpg-session-f74e09a5-lines-1202-1205.jsonl" assistant="Agent"}
> Agent: What size of typical miss, in litres per 100 km, would still make a prediction useful to someone deciding on a car, such as a buyer or a designer? Please answer in your own words. This is your judgement to make, so I will not suggest a number.
> User: My answer: a good model is usually wrong by at most 1 litre per 100 km, and it does clearly better than guessing the average for every car.
:::

The answer was recorded in the user's words in the analysis's problem definition, and the two points it left open, what "usually" and "clearly better" mean, were then put to the user as numbered options. Each decision is written into a Decision Record, whose user-involvement field says whether the user was informed, asked or approved, and quotes the answer.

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

The book advises starting with a low-complexity model, because this "reduces the risk of ending up with a too-complicated model, when a much simpler model would have been just as good (or even better)" [@lindholm2026, p. 332]. The guide turns this into a rule for the final choice: among the configurations that cannot be told apart, recommend the one with the fewest add-ons, such as polynomial terms or L2 regularisation. It tags the rule [B], although applying the book's advice on the order of work to the final choice between models is the guide's reading. The book gives no number for "cannot be told apart", so the guide sets one: a difference in cross-validated score smaller than half its spread across the folds, tagged [I]. In Auto MPG, k-nearest neighbours had the lowest cross-validated error, and linear regression and linear regression with polynomial terms were both within half a spread of it. The polynomial terms are an add-on, so that configuration was set aside; between the other two, neither with an add-on, the next rule, the higher prior score, chose k-nearest neighbours. The Decision Record for this choice gives each margin, the rule and the version of the code that applied it. @fig-rule-path shows this path, with the decisions the user takes beside it.

::: figure {#fig-rule-path src="Code/outputs/figures/rule_path.png" width=wide alt="Four cards from left to right joined by arrows: the book's advice on page 332, the guide's rule tagged B with its threshold tagged I, the core applying the rule in Auto MPG, and the Decision Record DR-35. Below, three cards for the user's decisions, with arrows up to the core and the Decision Record."}
![[papers/0008-specialised-data-science-agents/Code/outputs/figures/rule_path.png]]
One rule's path from the book to a Decision Record, in the Auto MPG analysis. Upper row, left to right: the book's advice (p. 332); the guide's rule, tagged [B], with its threshold, tagged [I]; the core applying the rule to the cross-validation results; and the Decision Record that holds the outcome. Lower row: the decisions the user takes, each joined to the part of the path it acts on.
:::

::: definition {#def-provenance-tag title="Provenance tag"}
The label on each rule saying where it comes from: [B], the book's explicit advice; [B→I], a fact from the book that we turned into advice; or [I], our own inference or threshold.
:::

The guide has three parts. Part I summarises chapters 2, 3, 4 and 13 of the book with page references. Part II turns them into the rules the agent follows, each with a provenance tag, and Part III sets out the Decision Record. The rules allow six model types from chapters 2 and 3: linear and logistic regression, Poisson and exponential generalised linear models, k-nearest neighbours and decision trees. Polynomial terms and L2 regularisation can be added to the regression models where the book allows them, which gives fourteen configurations. Where the evidence suggests that a method from another chapter might help, the agent records it as a flag and does not fit it.

The core computes the mechanical parts of the choice: which configurations are admissible for the problem, their ranking before any model is fitted, the nested cross-validation, the selection confidence and the recommendation. The agent passes the core its inputs and copies its outputs into the Decision Records unchanged, with the core's version. If it disagrees with an output, it says so in the record and does not substitute its own result. The agent asks the user for the properties of the problem, answers the admissibility questions with them, reads the diagnosis of under- and overfitting and chooses the next action, and writes every record. The decisions that are the user's stay with the user: the problem and its success criterion, the metric, the inputs, what any model must provide, the approval of the core before its first output is used, and the approval of the single evaluation on the test data. The rules changed while the analyses were worked through, as described under Development of an Agentic AI Workspace, so the six analyses did not all run under the same version.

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

### Development of an Agentic AI Workspace

### Evaluation of Workspace Effectiveness

## Results

*Steps 3, 4 and 5: the examples and evidence for each point, under the same sub-headings as the Methods, written in the same step as the point's Methods.*

### Book-Grounded AI Agent Decision Framework

### Development of an Agentic AI Workspace

### Evaluation of Workspace Effectiveness

## Discussion

*Step 7, written straight after the Introduction: where the three points are answered. Ideally five paragraphs and no sub-headings: one per point in the order of the Methods, then the limitations, then looking ahead, linking back to the literature in the Introduction.*

## Data and code availability

*Step 11 states where the code, prompts and saved outputs behind the report can be found, and under what terms.*

## Disclaimer

This report was written with the help of agentic AI at every stage: gathering the material, describing the method, producing the figures, videos and interactive figures, checking the references and drafting the text. Each step was directed and reviewed by the authors, every quoted output comes from a saved file, and every number comes from code that can be re-run. Before publication the report was reviewed by the Vivid Insights team.

## References
