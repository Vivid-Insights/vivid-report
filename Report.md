---
title: "Keeping data scientists in the loop when using agentic AI"
slug: "agentic-ai-data-science-statistics"
folder: "papers/0006-agentic-ai-data-science-statistics"
report-number: "0006"
authors:
  - name: "David Sumpter"
    affiliation: [1]
  - name: "Robin Hollifeldt"
    affiliation: [1]
  - name: "Laura van Weesep"
    affiliation: [1]
  - name: "Jens Sjölund"
    affiliation: [1]
affiliations:
  1: Department of Information Technology, Uppsala University
date: 2026-10-09
version: "0.1"
keywords: []
references: references.yaml
---

## Abstract

AI agents can now carry out a whole data analysis from a single request: they load the data, choose a method, write and run the code and report what they found. @mitchell2026 argue that current agent designs make it hard for people to oversee what the agent does, and that long use of AI wears down the skills that oversight needs, so keeping a human in the loop has to be designed for, by leaving the user to exercise their own critical judgement. This report is about a course in agentic AI for statistics and data science, and its outcome. We present the course and an agent, which we built around keeping the human in the loop. We built the agent by going through two examples thoroughly, happiness and GDP, and deforestation, and changing the design to slow things down and answer questions. We then evaluate the course as a whole through questionnaires before and after it, to find out whether we helped keep the students in the loop.

*Step 8 revises it against the finished report. Keep this note below the working abstract until then.*

## What We Have Built

The agent is a folder, [human-agentic-data-analysis](https://github.com/Vivid-Insights/human-agentic-data-analysis) on GitHub, that anyone can download and open in Obsidian, the Claude Code Desktop App or VS Code. The agent takes the user through an analysis in eight steps, one step per request:

1. Import and scope the data: record where the data came from, describe what is in it, and decide which part of it the analysis will use.
2. Frame the research question, from what the variables mean rather than from what they show, before anything is tested.
3. Visualise each sub-question with a chart or a table.
4. Answer each sub-question with a statistical test, giving an estimate and an interval.
5. Write the conclusions and the limitations.
6. Add the background from the literature, and write the abstract.
7. Read the whole report through and list what is still wrong.
8. Export the report as a Word or PDF file.

The principle is that the agent does one step and then stops. Before it plots or tests anything it says what it proposes and what that assumes, and it waits for the user to agree. The agent is built for exploratory data analysis: looking for patterns in existing data, rather than testing a hypothesis fixed before the data were seen. 

The course, Agentic AI for Statistics and Data Science, is built around the agent. Its first part works through one example, forest loss against national income, from a raw download to a finished report, step by step. Its second part shows how to adapt the approach to one's own field: what the agent has in its context, skills it loads only when needed, the levels at which one works with an agent, and building a framework of one's own. The notes are published, with recorded videos, at [wordalisation.com](https://wordalisation.com/courses/agentic-ai-for-statistics-and-data-science/). We taught the course at Uppsala University over eight weeks in October to December 2026, with a diagnostic test before it and another after.

## Introduction

*Step 6, written after the Methods and Results: a review of the area in four to six paragraphs, citing at least 20 papers, building from the general to the specific, with one paragraph of background for each of the three points, in order.*

[TO WRITE: Moved here from the Methods on the author's instruction (18 December 2026), for step 6, as background to the course and the agent.]

The agent does one step of the analysis per request and then stops. It says what changed and what it found, asks whether the step is finished, and waits. It adds only the analysis, charts and prose that were asked for, where an agent left to itself would write the whole report. The design follows @mitchell2026, who describe how a stream of plans, tool calls and outputs faster than anyone can follow leaves the user approving actions they no longer read. Their answer is strategic friction, cognitive work deliberately required of the user before or alongside the agent's. Fixing the research question before any result exists is what they call a pre-commitment; having the agent say what it proposes to plot or test, and what that assumes, before it does so is action gating; and surfacing a whole step at a time is batch review. [CHECK: the terms pre-commitment, action gating and batch review, and the account of approval fatigue, against the full text of Mitchell et al. (2026); so far only its abstract has been read.]

## Methods

*Steps 3, 4 and 5, one point each — A, then B, then C — each written together with its Results: from the code and repository, thoroughly, with one sub-heading per point in the order of the Introduction, and every normative choice named.*

### An agent that keeps the data scientist in the loop

#### Design principles

A statistics course usually starts from a data set already in the right form and teaches the theory of a method before anything else. For a logistic regression that means how the fitted curve maximises the log-likelihood, and then tests, diagnostics and their variants. Students can spend weeks on this before they open their own data, and when they do, they often find it needs a different test! We start instead from the question the user wants to answer. The agent proposes methods, and the user's task is to understand each one well enough to decide whether to use it, learning the method as the analysis needs it. This should not not replace a grounding in traditional statistics, since without one the user cannot judge what the agent proposes. But it allows the user to work with the agent to use a wider variety of methods.

The agent works through an analysis in eight steps (@fig-steps), from importing the data to exporting the report. The order puts the decisions that shape the analysis first. The data to be used is chosen at step 1 and the question fixed at step 2, before any chart is drawn or test run, and the background and the abstract come last, once the findings are known.

::: figure {#fig-steps src="Code/outputs/figures/steps.png" width=wide alt="Eight numbered cards in two rows of four, joined by arrows. Step 1, import and scope the data: the user decides which part of the data to use. Step 2, frame the research question: the question is agreed before anything is tested. Step 3, visualisation: each chart is proposed and agreed, then made. Step 4, statistical tests: the method and its assumptions are agreed first. Step 5, conclusions and limitations: each limitation beside the conclusion it qualifies. Step 6, background and abstract: the literature goes in and the abstract is written last. Step 7, read through: the agent lists what is wrong and the user decides. Step 8, export: a Word or PDF file, while the Markdown stays the version that is true."}
![[papers/0006-agentic-ai-data-science-statistics/Code/outputs/figures/steps.png]]
The eight steps of an analysis with the agent, in order. Each card gives the step's name and, below it, what is agreed or decided at that step.
:::

Within a step, each request goes through the same loop (@fig-step-loop). The instructions place it in one of the eight steps, and the agent reads what that step needs: the data summary for a question about the data, or the agreed sub-questions for a test. It then says what it proposes to do and what that method assumes, and stops. Only once the user has agreed the method does it run anything. It then takes the smallest step it can, writes only into the section of the report that the step owns, records what it did in the Analysis Log, and says what changed and what is still missing. The user closes the step. Because the agent has to stop and ask, the user adds to its context what only they know: at step 2, for example, the research question is written down in the user's own words.

::: figure {#fig-step-loop src="Code/outputs/figures/step_loop.png" width=wide alt="Two rows of cards joined by arrows. Top row: the user's request; which step the instructions put it in; read what that step needs; propose it and name what it assumes; then a violet card, the user agrees the method. A line runs down to the bottom row: run the smallest step; write only the section that step owns; record it in the Analysis Log; say what changed and what is still missing; then a violet card, the user closes the step."}
![[papers/0006-agentic-ai-data-science-statistics/Code/outputs/figures/step_loop.png]]
How one request moves through a step. Grey cards are what the agent does, in order from left to right; violet cards are the two points at which the user decides, first agreeing the method and then closing the step. 
:::

The hypothesis is stated before the data is looked at. At step 2 the agent works from the column names, what they are documented to mean and the summary written at step 1, and asks the user what the research question is. The questions are then written into the Introduction of the report before any result exists, so what was asked is fixed before anything is known. The analysis stays exploratory, since others have usually studied the same data, and the question is the user's.

Before any test is run, the user has the agent write the test down and draw it. The drawing shows the equation's conditions for the hypothesis, with curves drawn from chosen coefficients: one that meets the conditions and one that fails them. The user then judges whether the test matches the question, and the test is run once the user can say which drawing their own fit would resemble.

The analysis produces two documents, both built up as the work proceeds. The report holds the argument, and each step adds its own part: the research questions at step 2, the figures at step 3, the methods and results at step 4, and so on. The process goes into the appendix, the running record of the data actually used, how the question was arrived at, the workings, and a log of every step, including what was tried and abandoned. Every number in the report is copied from generated output, and each figure has its own script, which reads the cleaned data or the exported coefficients of a model already fitted.

The agent questions the data before using it. It asks whether a file is the best available form of the data or only the most visible, since publishers withdraw series and replace them with summaries; in the happiness analysis the file needed had been withdrawn and was recovered from the Internet Archive. It scans for missing-value codes before summarising anything, and it describes a file before judging whether it can answer the question. Before interpreting any coefficient, it checks that the outcome is a measurement. In the happiness analysis a model was fitted to the year-on-year change in a health series that turned out to be interpolated between sparse observations, so the change it was fitted to was the slope of the interpolation, and the model could not have found anything.

At step 7 the agent reads the whole report in one pass and lists what is wrong, and the user decides what to fix. The error that recurred most while we built the agent was a document going stale beside a change: a table corrected while the sentence quoting it was not, or a caption still describing an earlier version of its figure.

#### Building the agent

We built the agent by carrying out real analyses with it, one step at a time. The first used the World Happiness data, and asked whether life expectancy affects how people rate their lives once income is allowed for, and the second was the deforestation analysis that became the course's worked example. The first attempt was simply to ask for the analysis. The agent downloaded the data, ran the statistics, drew the charts and wrote a report in one pass, all of it plausible, with no record of which choices it had made on our behalf. From then on, each time the agent did something we did not want, we wrote a rule instead of a correction, and had the agent apply the rule to the work already done. The agent was built and run in Claude Code, using Claude Opus at high reasoning effort.

To separate general commands about building the agent itself from requests about the analysis, we started prefixing such messages with the word FRAMEWORK. A message that begins with it changes the rules for how the agent works, and the agent writes the new rule into its instructions, applies it to the work already done and commits it on its own, so the rule can be carried to the next analysis without the analysis coming with it. Applying a rule backwards often exposed work that had been wrong for days. In the happiness analysis, for example, the user wrote a paragraph of the discussion by hand, with the direction of an equilibrium inverted and three values read off a chart by eye, and asked the agent to check it. It found all of them, and the rule that came from it has the agent check what the user writes and report each error, leaving the correction to the user.

Working this way means working at more than one level at once, which the course calls a dream within a dream, after the film Inception. At street level is the problem itself: the data, the question, the countries and the years, written up in the report and the appendix. One level up is how the agent helps. Early on we were not happy with the questions the agent was asking, and while answering them we were already deciding how it should work with the user next time. Above that is how the instructions themselves are organised: which files exist, what each is for, and which rules no longer fire and can go. At the top is how we see the field, and the report that comes out of an analysis is an argument about what the work is for, which shapes the next piece of work. A FRAMEWORK message moves the conversation up from the problem to one of these levels.

### Evaluating the course

[TO WRITE: Step 5.]

## Results

*Steps 3, 4 and 5: the examples and evidence for each point, under the same sub-headings as the Methods, written in the same step as the point's Methods.*

### Experiences from designing and using the agent

[TO WRITE: Plan for the Results (18 December 2026): experiences from designing the agent on the happiness analysis, then from using it on the deforestation analysis, each `####` one specific thing that came up and what the user did about it.]

#### Slowing the agent down

The tension we met most often was between the agent's speed and our understanding. Asked for one step, the agent finished the thought: a single step quietly became four, and the work it added was always plausible. Each addition took a decision away from the user, often one the user did not know had been made. The rules that came out of this are about pace: one step per request and then stop, nothing added that was not asked for, and sub-questions answered one at a time, with the method agreed before it is applied. Even with these rules, in the deforestation analysis the agent finished importing the data and proposed going straight on to the research question, and had to be told to wait. Pushed instead on whether the data could answer the question at all, it proposed which countries to keep and said what that would cost.

#### An introduction that anticipated its conclusions

[TO WRITE: From *How I Built This Folder*. The agent added a forward pointer to a limitation in the introduction, reasoning that it would otherwise promise more than the report delivered; it was a finding stated before any evidence for it. The test that settled it: would the sentence have to change if the numbers came out differently? (`full-history-backup` commits `6c8bd17`, `b9f215e`.)]

#### Checking the user's own writing

[TO WRITE: The user's hand-written paragraph in the happiness analysis, with an equilibrium inverted and three values read off a chart, which the agent checked and found all of; the rule to report errors and leave the correction to the user. The example is now in the Methods, in the FRAMEWORK paragraph; to decide whether it moves here.]

#### Questions that changed the hypothesis

[TO WRITE: Step 1, from course 1.2, merged here. The agent finished the import and proposed moving on to the research question, and had to be told to wait. Pushed on whether the data could answer the question, it proposed which countries to keep and said what that cost; asked what to divide through by, it said that belonged to step 2.]

In the deforestation analysis, at step 2, the agent proposed testing the environmental Kuznets curve, in which forest loss rises with income among poorer countries and falls among the richest. Asked to explain the curve, it wrote down the equation it would fit and found its own test too weak, because a negative squared term does not show that the curve turns inside the range of the data. Asked what forest loss measured, it split the question in two, since forest lost to fire grows back and forest cleared for farming does not.

[TO WRITE: Step 2, from course 1.3 and its list of seven questions. Country size: absolute loss measures how big a country is, so the outcome became loss as a share of forest, with a floor on forest area (one country with almost no tree cover showed a near-total "deforestation rate"). The Kuznets hypothesis as first written could not be estimated, and asked to explain it, the agent found its own test too weak. Loss to fire grows back and clearing for farming does not, so the question split in two. Seven questions found three errors: a false factual claim, a specification that could not be estimated, and a number carried over from step 1's console output.]

#### The plots changed the test

[TO WRITE: Step 3, from course 1.4 and 1.6. Plotted first, most countries had very little permanent loss, so a linear regression on the amount of loss was the wrong test, and the outcome became whether a country crossed a threshold. Charts proposed and agreed before they were drawn; data first, no fitted line.]

#### Drawing the test before running it

At step 4 the outcome was whether a country had permanently converted more than 2 percent of its tree cover, which made logistic regression the natural model, with the square of log income added to allow an inverted U. Before running it, the user had the agent draw the test (@fig-ushape). An inverted U needs the peak of the curve to lie inside the observed range of income, so that the slope is clearly positive at the poor end and clearly negative at the rich end. Drawing it changed how the agent explained the method, and terms that did not help, such as Fieller intervals, were cut. The user also set the order of the models, overruling the agent's: a straight line in the log odds first, then a rank correlation, then the quadratic.

::: figure {#fig-ushape src="Code/outputs/figures/ushape_test.png" width=wide alt="Two panels, each showing a downward-bending curve of the log odds of forest loss against log income across the observed range, with short tangent lines at the lowest and highest income. Left: the curve rises then falls inside the range; the slope is positive at the lowest income and negative at the highest. Right: the curve falls across the whole range; the slope is negative at both ends."}
![[papers/0006-agentic-ai-data-science-statistics/Code/outputs/figures/ushape_test.png]]
The drawing of the inverted-U test made before the model was fitted. Both curves come from chosen coefficients, and nothing is fitted to data. Each panel shows the log odds of forest loss against log income, from the lowest to the highest income observed, with tangents at the two ends. Left: the curve turns inside the range, the slope is positive at the low end and negative at the high end, and an inverted U is supported. Right: the curve bends, but its peak lies below the lowest income, both end slopes are negative, and the result would be reported as a decline.
:::

[TO WRITE: Step 4, continued, from course 1.6. The 2 percent threshold was the user's arbitrary choice, so the whole analysis was rerun at ten thresholds; the slope was negative at every one and the inverted-U condition met at none. A sweep that used to be slow enough to talk oneself out of now costs nothing.]

#### Choosing and cutting the report

[TO WRITE: Steps 5 and 6, from course 1.7. The agent offered a list of candidate results and the user chose the two that answered what was asked. Most of the work was cutting: analogies, detail restated from the methods, caution about non-problems. The background was written last, so the Kuznets curve, not established here, got a mention rather than a long debate.]


#### The course

[TO WRITE: Plan. The course built around the agent: part 1 runs one worked example, forest loss against income, through the steps from a raw download to a report; part 2 adapts the approach to the user's own field (context, skills, the levels of work, building a framework, critical thinking, the limits of automation). What it chose to emphasise. Appears only in the Results.]

### Evaluating the course

[TO WRITE: Step 5.]

## Discussion

*Step 7, written straight after the Introduction: where the three points are answered. Ideally five paragraphs and no sub-headings: one per point in the order of the Methods, then the limitations, then looking ahead, linking back to the literature in the Introduction.*

## Data and code availability

*Step 11 states where the code, prompts and saved outputs behind the report can be found, and under what terms.*

## Disclaimer

This report was written with the help of agentic AI at every stage: gathering the material, describing the method, producing the figures, videos and interactive figures, checking the references and drafting the text. Each step was directed and reviewed by the authors, every quoted output comes from a saved file, and every number comes from code that can be re-run. Before publication the report was reviewed by the Vivid Insights team.

## References
