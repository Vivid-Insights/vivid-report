# Lessons from reviewing the final reports

A summary for writing up paper 0006, prepared at David Sumpter's request on 30 December 2026 by the agent working in `human-agentic-data-analysis`. It summarises the issues David identified when reviewing the final reports of the course *Agentic AI for Statistics and Data Science* (Uppsala University, autumn 2026), and the lessons drawn from them.

**Provenance and permissions.** The reviews were written by David between 18 and 30 December 2026, with the agent drafting and checking parts of them; David edited every review and made the final decisions. The reviews and the students' reports are not in this repository and must not be copied here: they are students' work and contain personal details. This document names no student and describes the reports only by rough subject. All 27 submissions were reviewed. The changes the reviews led to are recorded, with commit references, in `Framework Changes from Student Feedback.md` on the `main` branch of `Vivid-Insights/human-agentic-data-analysis`.

## The reports

The reports covered a wide range of fields, each analysing data from the student's own research or a public source:

- **Health and epidemiology:** malaria in young children, child malnutrition and food insecurity, a blood marker of depression, the toxicity of a modified bone cement.
- **Biology:** gene expression in algae, DNA binding in microscopy, the spatial arrangement of gene activity in tissue, the quality of sequencing libraries.
- **Materials and energy:** carbon for sodium-ion batteries (two reports, one from a literature database the student built), alloy processing, the imaging of a porous metal layer.
- **Earth and climate:** rock chemistry and mineral exploration, fractures in boreholes, ocean waves and wind over sea ice (two reports), a comparison of flood-impact databases, a long temperature record.
- **Engineering and human factors:** takeover requests in a driving simulator, timing in a hardware-in-the-loop test bench, workload with a collaborative robot, grouping the electricity use of machines at an industrial site.
- **Artificial intelligence:** memory use in chatbot conversations, classifiers for heart recordings, a benchmark for diagnosing AI failures, how neural networks respond to unfamiliar inputs.

Most reports followed the agent's steps, and many were careful pieces of work. The problems below recurred across fields, which is what makes them lessons about working with an agent rather than about any one subject.

## The issues identified

### The story did not come through

- **The abstract said what was done, not what we now know.** This was the most common single comment. Many abstracts ended with a sentence that something "depends", "differs" or "was not statistically significant", or that the report "demonstrates a method", without saying what the reader should now believe.
- **Students' own summaries were clearer than their reports.** Several students wrote a plain summary in the email that came with the report, and it said what they had found better than the abstract did. Written quickly, to a person, in their own words, it came out plain; drafted section by section with the agent, it came out dense.
- **The question was not stated plainly, or the aim did not structure the questions.** In some reports the reader could not tell what the analysis was for until the Discussion. In others a technical hypothesis was stated, but never the plain question behind it.
- **The most interesting result was not the headline.** The headline was often the result the literature already predicted, while the more telling finding sat in an exception, a control experiment or a check: a network confident about pure noise, the share of variation lying between studies rather than within them.
- **Null results were undersold.** "Not statistically significant", repeated, read as "we found nothing", when the interval in fact ruled out large effects. The better reports said what the data could have detected; the others needed to.
- **The reviewer got lost.** In several reports the analysis was sound but the reviewer could not follow it. When the agent wrote a plain summary of such a report for the reviewer, it was almost always easier to understand than the author's version, although the authors had used AI too.

### Too much

- **Many versions of one result.** The same estimate with and without exclusions, with several measures, several metrics and several checks, each with intervals, p-values and fit statistics. The agent made each version easy to produce, and the student kept them all.
- **Machinery out of proportion to the question.** Complex multivariate tests, transmission models or neural networks where a simple comparison would have answered the question, and methods described at length but not used.
- **Repeated figures.** The same data plotted twice (as raw points and as means, or averaged and per repetition), tables that summarised a figure, and figures in a different chart style on every page.
- **Over-long reports.** Some ran to two or three times the expected length. The report that worked best on this count was four pages with one figure per question.

### The reader could not see what was measured or tested

- **What is one data point?** In several reports the measurement was described only in axis labels or footers, so a reader could not say what a single value was. Technical terms went unexplained, and the same quantity was given three or four different names.
- **Tests and equations not explained in words.** Formulas, estimators and statistics appeared without a sentence saying what they measure, and some students said they could not have explained them.
- **Figures did not show the result.** A figure showed the raw data but not the fitted result its question was answered by, or drew colour to stand for a confounding variable that the reader could not follow across hundreds of points. In one report a fitted line started at a dip, which exaggerated the slope.

### Statistical and design problems

- **The wrong unit of replication.** This was the most important statistical lesson. Intervals came from measurements within one experiment, one run or one section, when the question was whether the result would appear again in a new experiment. Samples within one experiment show how precisely it was measured, not whether it is reproducible. The natural analysis was often a paired comparison at the level of experiments, runs or participants.
- **The natural test was not used or not named.** A comparison within the same units was paired, but the report said otherwise or drew it as two separate groups. Separate analyses were fitted to overlapping parts of the data where one model on all of it would have answered every comparison at once.
- **No size of difference was defined in advance.** Anything statistically detectable counted as "a difference", however small, so with large samples most genes, or most comparisons, came out "different". One student had set a sensible margin for "steady" but none for "different".
- **Intervals and p-values that described no real uncertainty.** Confidence intervals for a share of the whole population, bootstraps over samples the student could generate without limit, p-values below any meaningful level from very large samples, and results given to two decimal places from a single run.
- **Correlations on a handful of averages.** A rank correlation computed on four group means, where one pair out of order is what chance often gives.
- **A straight line through data that bend.** Slopes fitted to data that were flat and then fell, adjustments for a variable where the data barely overlapped, and lines fitted separately to arbitrary blocks of time, so that the answer changed with the block length.
- **One unit driving the result.** A conclusion that held only because of one noisy scan, or one storm, with data excluded after the result disagreed with the hypothesis.
- **Measures built from each other.** Two variables where one was classified partly from the other, so that a link between them is partly built in.
- **Thin data where more was cheap.** A single one-minute run of a test bench the student controlled, or ten participants with every condition in the same order. Several reports could have used their own variability to design a better study, and did not.
- **Simulated data.** A few reports analysed data the agent had simulated, so the analysis mostly recovered the assumptions built into the simulation. Where the simulation had a known answer, the report did not check the analysis against it.
- **Groups presented as discovered when they were chosen.** Clustering always produces groups; one report described its groups as having "emerged" although the number of groups was a pragmatic choice and the groups changed with the analyst's settings. Stability across settings, or agreement with an independent classification, was not shown.
- **Undocumented data.** A large literature database, built in part automatically, was the basis of one analysis, but the report did not say how it was built or how values were extracted.

### What the better reports did

The reports that worked best shared a few habits: a plain summary that anyone could follow; questions fixed before looking, each answered by one figure; a figure whose title stated the finding and whose axis was labelled in plain words; a null result stated with what it could have detected; resampling at the level of the independent unit, with a demonstration that the naive version would have given the opposite conclusion; a limitation that says which way each known bias would push the result; the introduction written by the student in their own words; and, in several cases, a second AI session used as an independent reviewer that caught real mistakes.

## Lessons about reviewing with an agent

David drafted the reviews with the agent, and comparing his final versions with the agent's drafts showed how a useful review works:

- **Shorter, with one main point.** The reviewer cut most drafts by a third or more and kept one clearly labelled main point, with at most two or three others. A long list of small faults hid the one that mattered.
- **Questions where the reviewer was inferring.** Where a point rested on the reviewer's reading rather than on what the report said, it became a question: "Is the correlation calculated on the group averages? If so…".
- **Nothing the reviewer could not stand behind.** A point resting on subject knowledge the reviewer could not check was dropped, even when it seemed plausible, and numbers the agent suggested but had not computed were kept qualitative.
- **The agent's drafts overstated.** Early drafts said "most" where the report supported "many", stated an inference as fact, and once misdescribed a figure the agent had not been able to view. The agent's checks against the report caught some of this; the reviewer caught the rest.
- **No comparisons between reports.** A sentence such as "the best link between introduction and discussion in these reports" slipped into a draft and was removed: it tells the author nothing about their own report.
- **Concrete suggestions were the most valued.** The figure that would show the result, the simpler test, the paired comparison, the design for a future study with the sample size it would need.
- **"I got a bit lost" is useful feedback.** Saying so plainly, and following it with "As I understand it, you found…", helped more than a list of corrections.
- **Kindness and directness together.** The reviewer stated the main problem plainly, but softened anything that could read as doubting a student's honesty, and took care with students who said their statistics were weak.

## How the agent changed

Each lesson became a rule in the agent's instructions, worded generally so that no report can be recognised. In order:

1. **Step 4 (statistical tests):** draw each test on simulated data before running it; check the user can explain it in their own words; check the shape of the data before fitting a line and whether an adjustment has data behind it; explain every equation in words; name the unit of replication; decide in advance how large an effect matters; check whether a choice such as a block length changes the answer; prefer one model on all the data.
2. **Steps 5 and 6 (writing):** the user writes five or six plain sentences in their own words before any drafting, as if emailing a colleague, and the abstract and conclusion are built from them; the abstract is at most 150 words with at most three numbers; the Discussion ends with one plain sentence per question and one on what we now know.
3. **Step 7 (read-through):** the user reflects on repetition, cutting, numbers, the abstract, the link between Introduction and Discussion, and points of tension; the report is compared with both sample reports; and a cold-reader test gives the abstract, introduction and conclusion each on its own to a fresh agent, which must say what was found, what the question is and what we now know.
4. **A new step 8 (review):** the agent writes a short review in the style above, one main point, questions where it infers, nothing it cannot stand behind, no comparisons with other reports, and then stops, leaving the changes to the user.
5. **The sample reports:** the happiness sample, which had several of the same problems, was shortened by deleting whole sentences; the deforestation analysis, which students had used as their model, became a second sample.

## Points the write-up might draw out

- **The agent makes thoroughness cheap, so cutting becomes the skill.** Most of the problems were not errors of analysis but of excess: too many versions, too many numbers, too much machinery. Several students said so themselves.
- **The plain voice is the user's.** The clearest statements of what each study found were the students' own quick summaries, which is why the user now writes the plain version first.
- **Statistical judgement still has to come from the user.** The most serious problems, the wrong unit of replication and differences not defined in advance, are ones an agent will not raise unless asked, and that a careful-looking report can hide.
- **Reviewing with an agent works when the reviewer edits hard.** The agent read every page and figure and checked numbers; the reviewer decided what mattered, cut, and removed what they could not defend.
