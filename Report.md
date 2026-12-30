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

The agent is a folder, [human-agentic-data-analysis](https://github.com/Vivid-Insights/human-agentic-data-analysis) on GitHub, that anyone can download and open in Obsidian, the Claude Code Desktop App or VS Code. The agent takes the user through a data analysis in nine steps:

1. Import and scope the data: record where the data came from, describe what is in it, and decide which part of it the analysis will use.
2. Frame the research question, from what the variables mean rather than from what they show, before anything is tested.
3. Visualise each sub-question with a chart or a table.
4. Answer each sub-question with a statistical test, giving an estimate and an interval.
5. Write the conclusions and the limitations.
6. Add the background from the literature, and write the abstract.
7. Read the whole report through and list what is still wrong.
8. Review the finished report as a reader who did not do the analysis would.
9. Export the report as a Word or PDF file.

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

A statistics course usually starts from a data set already in the right form and teaches the theory of a method before anything else. For a logistic regression that means learning how the fitted curve maximises the log-likelihood, measures of goodness-of-fit and variants of the model. Students can spend weeks on this before they open their own data, and when they do, they often find it needs a different test! We start instead from the question the user wants to answer. The agent proposes methods, and the user's task is to understand each one well enough to decide whether to use it, while making sure they understand it. This approach should not not replace a grounding in traditional statistics, since without one the user cannot judge what the agent proposes. But it allows the user to work with the agent to use a wider variety of methods.

The agent works through an analysis in nine steps (@fig-steps), from importing the data to exporting the report. The data to be used is chosen at step 1 and the question fixed at step 2, before any chart is drawn or test run, and the background and the abstract come last, once the findings are known.

::: figure {#fig-steps src="Code/outputs/figures/steps.png" width=wide alt="Nine numbered cards in three rows of three, joined by arrows. Step 1, import and scope the data: the user decides which part of the data to use. Step 2, frame the research question: the question is agreed before anything is tested. Step 3, visualisation: each chart is proposed and agreed, then made. Step 4, statistical tests: the method and its assumptions are agreed first. Step 5, conclusions and limitations: each limitation beside the conclusion it qualifies. Step 6, background and abstract: the literature goes in and the abstract is written last. Step 7, read through: the agent lists what is wrong and the user decides. Step 8, review: the agent reviews the report as an outside reader would, and the user decides. Step 9, export: a Word or PDF file, while the Markdown stays the version that is true."}
![[papers/0006-agentic-ai-data-science-statistics/Code/outputs/figures/steps.png]]
The nine steps of an analysis with the agent, in order. Each card gives the step's name and, below it, what is agreed or decided at that step.
:::

Within a step, each request goes through the same loop (@fig-step-loop). The instructions place it in one of the nine steps, and the agent reads what that step needs: the data summary for a question about the data, or the agreed sub-questions for a test. It then says what it proposes to do and what that method assumes, and stops. Only once the user has agreed the method does it run anything. It then takes the smallest step it can, writes only into the section of the report that the step owns, records what it did in the Analysis Log, and says what changed and what is still missing. The user closes the step. Because the agent has to stop and ask, the user adds to its context their understanding of the problem. 

::: figure {#fig-step-loop src="Code/outputs/figures/step_loop.png" width=wide alt="Two rows of cards joined by arrows. Top row: the user's request; which step the instructions put it in; read what that step needs; propose it and name what it assumes; then a violet card, the user agrees the method. A line runs down to the bottom row: run the smallest step; write only the section that step owns; record it in the Analysis Log; say what changed and what is still missing; then a violet card, the user closes the step."}
![[papers/0006-agentic-ai-data-science-statistics/Code/outputs/figures/step_loop.png]]
How one request moves through a step. Grey cards are what the agent does, in order from left to right; violet cards are the two points at which the user decides, first agreeing the method and then closing the step. 
:::

At step 2, for example, the research question is decided in the user's own words and an hypothesis is formulated. At this step, the agent works from the column names, their documentation and the summary written at step 1, and asks the user what the research question is. The questions are then written into the Introduction of the report, so the question is fixed before the data is analysed. In most cases, the analysis should still be described as exploratory,since others have usually studied the same data, and the question is the user's.

Another example of this is found at stage 4 where, before any statistical test is run, the agent helps the user draws a schematic representation of conditions for the hypothesis: one that meets the conditions for statistical significance  and one that fails. The agent then asks the user to say in their own words what the test estimates and assumes, since agreeing to a test is not the same as understanding it, and the test is run once the user can say which drawing their own fit would resemble.

The analysis produces two documents, both built up as the work proceeds. The report holds the argument, and each step adds its own part: the research questions at step 2, the figures at step 3, the methods and results at step 4, and so on. The process goes into the appendix, the running record of the data actually used, how the question was arrived at, the workings, and a log of every step, including what was tried and abandoned. Every number in the report is copied from generated output, and each figure has its own script, which reads the cleaned data or the exported coefficients of a model already fitted. 

At step 7 the agent reads the whole report in one pass and lists what is wrong, and the user decides what to fix. The agent also asks the user to reflect on the report against six questions, and quotes each passage where the answer might be no. Is each sub-question answered once, by one figure, test or table, and not repeated in several forms? What could be cut, since cutting is the skill that working with a language model needs most? Are there too many numbers, where a sentence such as "the other tests found no effect" would do, with the details in the appendix? Is the abstract easy to understand? Does the discussion return to each reference in the introduction and say what was found in relation to it? And where are the points of tension: results that pull in different directions, a finding that disagrees with a cited source, a limitation that weakens a claim, or a conclusion stronger than its result? The user's read-through then revises the argument as well as correcting errors, and it is where the report gets shorter.

#### Building the agent

The above design was the result of an iterative process, where one of the authors built the agent by carrying out real analyses with it. The first used the World Happiness data, and asked whether life expectancy affects how people rate their lives once income is allowed for, and the second was the deforestation analysis that became the course's worked example. We worked carefully, step by step, telling the agent as we went how we were working, which avoids what an agent left to itself typically does. We then used FRAMEWORK messages to write that way of working into the agent's instructions, so that future analyses would follow the same approach. The agent was built and run in Claude Code, using Claude Opus at medium to high reasoning effort.

What this process produced is a set of instructions that decide what is in the agent's context at each step. These are shown for steps 2, 4 and 6 (@fig-context). By the end of the process the instructions themselves were about 12,000 words. These are read at every step, and beyond them the agent reads only what the step needs. When the question is framed at step 2 it has the Data Summary, the column names and the candidate questions, and nothing about how the variables relate to each other. When the methods and results are written at step 4 it has the sub-questions, the script that fits the model, the numbers that come out of it and the two sections of the report being written. The data themselves never enter the context: a script reads them, and only the answer to each query comes back. At step 6 the agent needs the report and the papers, and no code. What one step writes, such as the research question or a row of the Analysis Log, is what a later step, or the next session, reads back in.

::: figure {#fig-context src="Code/outputs/figures/context_by_step.png" width=wide alt="Three columns, for step 2 (framing the question), step 4 (methods and results) and step 6 (background and abstract). Each column lists what is in the agent's context. All three start with the system prompt and tools and the instructions, about 12,000 words. Step 2 adds the Data Summary from the appendix, the column names and units, and the candidate questions; patterns in the data are off limits; it writes the research question. Step 4 adds the sub-questions from the appendix, the script that fits the model, its output of estimates and intervals, the Methods and Results of the report and the same sections of the sample report; the raw data is never opened; it writes the Methods and Results. Step 6 adds the report from start to finish, the papers and the same sections of the sample report; code and data are not needed; it writes the background and the Abstract."}
![[papers/0006-agentic-ai-data-science-statistics/Code/outputs/figures/context_by_step.png]]
What is in the agent's context at three of the nine steps. Grey rows are read at every step, violet rows are what that step reads, and the dashed row is what the step leaves out. Below each column is the part of the report the step writes. Redrawn from section 2.1 of the course.
:::

The word FRAMEWORK at the start of a message separates commands about the agent itself from requests about the analysis. When a message begins with it, the agent writes the new rule into its instructions, applies it to the work already done and commits it on its own, so the rule can be carried to the next analysis without the analysis coming with it. Applying a rule backwards often exposed work that had been wrong for days. Some rules came from our own mistakes. When one of us wrote a paragraph of the happiness report by hand and asked the agent to check it, it found an equilibrium described the wrong way round and three values read off a chart by eye, so a rule now has the agent check what the user writes and report each error, leaving the correction to the user.

Working this way means working at more than one level at once, which the course calls a dream within a dream, after the film Inception. At street level is the problem itself: the data, the question, the countries and the years, written up in the report and the appendix. One level up is how the agent helps. Early on we were not happy with the questions the agent was asking, and while answering them we were already deciding how it should work with the user next time. Above that is how the instructions themselves are organised: which files exist, what each is for, and which rules no longer fire and can go. At the top is how we see the field, and the report that comes out of an analysis is an argument about what the work is for, which shapes the next piece of work. A FRAMEWORK message moves the conversation up from the problem to one of these levels.

### Course description

The course is published online as notes and recorded videos at [wordalisation.com](https://wordalisation.com/courses/agentic-ai-for-statistics-and-data-science/), and follows on from an earlier course, Agentic AI for Research, which covers what agentic AI is and how to set it up. Its first part works through one analysis, of deforestation and income. It covers working one step at a time and keeping oneself in the loop, importing data and checking where it came from, settling a hypothesis before looking at the data, visualising each question, how agentic statistics differs from statistics as usually taught, carrying out and illustrating the tests, and turning the analysis into a report. Its second part is about adapting the approach to one's own work: what an agent has in its context and how to keep it relevant, skills that the agent loads only when needed, the levels at which one works with an agent, building a framework for one's own field, and thinking critically about the approach and about how far research can be automated.

We taught the course at Uppsala University to around fifty PhD students and academic staff in the Faculty of Science and Technology, over eight weeks in the autumn of 2026. Participants watched the videos in their own time and carried out an analysis of their own data, step by step, bringing their questions to a weekly drop-in on Zoom. They completed a diagnostic analysis with Claude before the course and another after it, and handed in their reports in December.
### Evaluating the course

[TO WRITE: Step 5. Here formulate a hypothesis and decide how you will analyse the data] 

## Results

*Steps 3, 4 and 5: the examples and evidence for each point, under the same sub-headings as the Methods, written in the same step as the point's Methods.*

### Experiences during agent design

During the development of the agent there were several the challenges, tensions and tradeoffs between how the out-of-the-box Claude answered questions and how we wanted it to answer in the final agent. Claude repeatedly tried to move faster than we did. In the deforestation analysis it finished importing the data and proposed going straight on to the research question, and we had to tell it to wait. Developing instructions to hold it back paid off: when we pushed instead on whether the data could answer the question at all, it proposed which countries to keep and said what that would cost.

Throughout the process, the agent's explanations were fluent whether or not they were right. At step 2 of the deforestation analysis it proposed testing the environmental Kuznets curve, in which forest loss rises with income among poorer countries and falls among the richest, by fitting a quadratic in log income. When we asked whether that was standard practice, it wrote down the equation it would fit, but then when questioned found its own test too weak, because a negative squared term does not show that the curve turns inside the range of the data.  Similarly, it at one point reported that results had been written into the appendix when the edit had never been made, and a claim it recorded about how the data classify burnt land proved false when checked against the publisher. Checking was our job, and the agent was good at it when asked: in a paragraph we had written by hand, it found an equilibrium described the wrong way round and three values read off a chart.

Before we ran the test for an inverted U, suggested by the agent to measure deforestation, we had it draw it (@fig-ushape). The peak of the curve has to lie inside the observed range of income, so that the slope is positive at the poor end and negative at the rich end. Drawing it changed how the agent explained the method. We also cut ideas it had that did not help understanding, such as Fieller intervals, and reordered the models so that a straight line came before the quadratic. 

One decision we made here was to allow the test itself to be decided on after the data had been plotted. The plots at step 3 showed a large cluster of countries that had permanently converted almost none of their forest, so a linear regression of the amount lost on income was the wrong test. We asked instead whether a country had permanently converted more than 2% of its year-2000 tree cover, and whether the chance of that depends on income. A yes-or-no outcome made logistic regression the natural model, and we preferred it to other classifiers because its parameters can be interpreted, which matters when a parameter is the result. This experience became the basis of a change in the agent design, so that the user is provided with a visual illustration of the test and asked to explain back to the agent how it works.

::: figure {#fig-ushape src="Code/outputs/figures/ushape_test.png" width=wide alt="Two panels, each showing a downward-bending curve of the log odds of forest loss against log income across the observed range, with short tangent lines at the lowest and highest income. Left: the curve rises then falls inside the range; the slope is positive at the lowest income and negative at the highest. Right: the curve falls across the whole range; the slope is negative at both ends."}
![[papers/0006-agentic-ai-data-science-statistics/Code/outputs/figures/ushape_test.png]]
The drawing of the inverted-U test made before the model was fitted. Both curves come from chosen coefficients, and nothing is fitted to data. Each panel shows the log odds of forest loss against log income, from the lowest to the highest income observed, with tangents at the two ends. Left: the curve turns inside the range, the slope is positive at the low end and negative at the high end, and an inverted U is supported. Right: the curve bends, but its peak lies below the lowest income, both end slopes are negative, and the result would be reported as a decline.
:::

When it came to writing, most of our work on the report was cutting. The agent offered a list of candidate results and we chose the two that answered the question. We cut the figure captions to about half their length, and cut an unsourced claim in the introduction back to what its source supports. We read every line and then had the agent check the text against the numbers. 

### Changes resulting from course participation 

During the course students were encouraged to post drafts of their work. Feedback from the teacher on that work resulted in improvements to stage 7, where the agent now asks the user to reflect on the report against six questions, set out in the Methods: about repetition, what could be cut, too many numbers, the structure of the abstract, whether the discussion returns to the introduction, and finding a balance between looking at the data and performing the correct analysis.

Reviewing the first nine reports handed in at the end of the course led to deeper changes. The same problems came up again and again, mostly about presentation rather than analysis: an abstract that said what was done but not what we now know, the same result given in many versions because the agent made each one easy to produce, figures that did not show the result their question was answered by, and measurements described only in axis labels, so that a reader could not say what one data point was. Several reports used methods their authors could not have explained, so at step 4 the agent now asks the user to say in their own words what a test estimates and assumes before it runs it. Several of the problems were also in the happiness sample report that the instructions pointed students to, so we shortened it and added the deforestation analysis as a second sample. We also added a review step before the export, so the agent now has nine steps. At step 8 the agent writes a short review of the finished report as an outside reader would give it: what works, then the big picture, the test and the figures, the design, length and numbers, and whether the discussion returns to the introduction. Its rules came from drafting the course reviews with the agent, whose first drafts sometimes overstated what a report said, so it quotes the report, checks each claim against it, and says so when the analysis is sound and the comments are about presentation.

### Changes resulting from reading hand-ins

Twenty seven handins were submitted by students on the course with applications ranging from health and epidemiology, such as malaria in young children and a blood marker of depression, and biology, such as gene expression in algae and the quality of sequencing libraries, through materials and energy, such as carbon for sodium-ion batteries, earth and climate, such as fractures in boreholes and ocean waves under wind over sea ice, and engineering, such as takeover requests in a driving simulator and workload with a collaborative robot, to artificial intelligence, such as memory use in chatbot conversations and classifiers for heart recordings. Each analysed data from the student's own research or from a public source.

The statistical instructions at step 4 gained rules for the problems that came up most often in the hand-ins. Before any test, the agent now asks the user to name the unit of replication, the experiment, run or participant that would have to be repeated for the result to count as reproduced, and to agree how large a difference would matter, so that with a large sample not everything detectable counts as a difference. Before fitting a straight line it plots the data with the fitted line on them, and before adjusting for a variable it checks that the data overlap enough to hold it fixed. It explains every equation in words, checks whether a choice such as a block length or a threshold changes the answer, and prefers one model on all the data to several on parts of it.

The writing steps changed because many reports were long and hard to follow, even where the analysis was careful. At step 6, before any drafting, the agent asks the user to write five or six plain sentences, as if to a colleague, on what the question was, what they did, what they found and what we now know, and builds the abstract and conclusion from them. The abstract is limited to 150 words and three numbers, the background to two paragraphs before the question, and every technical term is explained in everyday words and given one name. The Discussion ends with one plain sentence answering each question and one on what we now know. At step 7 a fresh agent with no other context reads the abstract, the introduction and the conclusion, each on its own, and says what was found, what the question is and what we now know.

At step 8 the agent reviews the finished report as a reader who did not do the analysis, in three to five short paragraphs of about 250 to 350 words addressed to the user. It opens with what works, naming the passage, figure or decision, then gives one labelled main point and at most two or three more. Its checklist is for looking, and covers the story (whether the study can be put in a few plain sentences, whether the abstract says what we now know, whether the most interesting result is the headline, and whether a null result is framed by what it rules out), the data and design (the unit of replication, whether a difference was defined before testing, and whether a choice of the analyst or a single unit drives the result), the tests (whether the natural test is used and named, whether the model's shape matches the data, and whether the intervals describe real uncertainty), the figures (whether each shows the result its question is answered by, and what one data point is) and the writing (one version of each result, one name for each thing, and a Discussion that returns to the Introduction). The rules for writing the review came from the reviews we wrote of the hand-ins. Where the agent infers, it asks a question; it raises only what it can stand behind, judges each report on its own terms, and then stops, leaving the changes to the user.

### Evaluating the course

[TO WRITE: Step 5.]

## Discussion

*Step 7, written straight after the Introduction: where the three points are answered. Ideally five paragraphs and no sub-headings: one per point in the order of the Methods, then the limitations, then looking ahead, linking back to the literature in the Introduction.*

## Data and code availability

*Step 11 states where the code, prompts and saved outputs behind the report can be found, and under what terms.*

## Disclaimer

This report was written with the help of agentic AI at every stage: gathering the material, describing the method, producing the figures, videos and interactive figures, checking the references and drafting the text. Each step was directed and reviewed by the authors, every quoted output comes from a saved file, and every number comes from code that can be re-run. Before publication the report was reviewed by the Vivid Insights team.

## References
