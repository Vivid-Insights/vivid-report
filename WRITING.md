# Writing the report

How the prose in `Report.md` is written, edited and checked. The rules are derived from David Sumpter's own writing and his corrections to drafts, and each comes with the sentence that produced it wherever that survives, because a rule without its before and after stops being usable a week later.

They are adapted from four places: David's own style guide, `Davids-Vault/David Agent/Writing style.md`, and its `Corrections.md`; the article rules in `communicating-individual-health risk/article/WRITING.md`; the house style in `agentic-ai-for-statistics-and-data-science/.claude/skills/writing-style/SKILL.md`; and the `Writing` section of `human-agentic-data-analysis/instructions.md`. `Code/tools/check.py` checks the part of this file a machine can check; the rest needs a reader.

## Which rule wins

1. **A correction an author has just made.** It outranks everything here. Write it into the corrections log at the end of this file in the same turn, with the sentence it came from, before and after.
2. **This file.**
3. **The source files above**, for anything this file does not cover. The vault's `Writing style.md` is the first of them to read.

## Editing the report

**Write in `Report.md`, together with the author.** Drafts, plans and revisions go into their section of the report as the step reaches them, so the author reads and edits them in place, as in `human-agentic-data-analysis`. The author decides what the paper says, and does so by editing the text as much as by answering. Text the author has written is theirs: change it only when they ask, and then as narrowly as the rules below say.

**When someone asks for a change, make that change and nothing else.** The failure has a shape: it starts from a real defect, such as a number that is now wrong, and instead of repairing it rewrites the surrounding prose so the repair sits comfortably. The result reads well, which is why it slips past. Reading well is not the test.

> "It takes me more time to formulate than you and it is my words which count." — David, 11 August 2026

- **Quote the sentence back before altering it**, when the change is more than a word.
- **If a correction seems to require rewriting a passage, the correction has probably been misunderstood.** Ask.
- **When a fact must be added and there is no clean slot, add a sentence** rather than reshaping the ones around it.
- **Read a short instruction narrowly.** "Get rid of the boxes" meant the three just added, and ten were deleted.
- **Never put a sentence in a co-author's section that they will read as their own.**

**Commit before editing.** Before an edit to `Report.md`, commit the current state, including any changes an author has made by hand, so each edit is a diff of its own. Push only when asked.

**When an author rewrites a passage by hand**: while they say they are working in the document, leave it alone. When they say `done`, compare with the last commit before their pass (`git diff`) and read the pass as a whole. Write the rules it implies into the corrections log, each with its before and after, stated as something checkable ("give the number before the qualification", not "write more clearly"). Say which were seen once and which recur, and ask about anything that might be an accident. Then apply them to the passages they did not rewrite.

**Leave the authors' typos alone and do not mention them.** A factual error — a wrong number, name or reference — is still raised.

## Voice

**First person plural.** "We built", "we found", "what we can say is". The report is an account of what people did.

**Plain and direct, to a reader who is an equal and not a specialist.** A coach, a clinician, a mentor and a developer may all read a Vivid report; none should need the others' jargon.

**Short to medium sentences, one idea each.** Split three clauses joined by "and … so" into two sentences. Paragraphs of two to five sentences; merge a one-sentence paragraph into its neighbour.

**Contractions are fine.** "so we can't say which direction the relationship runs".

**Prose, not bullet points**, in the body. A list is for something that is genuinely a list, such as the four prompt steps. The three points of the paper are stated in prose, in the `Abstract`.

**British spelling**: wordalisation, visualisation, behaviour, modelling, organisation, analyse. A quoted output keeps its own spelling.

## The concrete case comes first

Within a paragraph, and in the `Results`, open on the real example and let the general claim follow. The `Introduction` is the exception in its order of paragraphs, which build from the general to the specific; a paragraph within it can still open on a case. In a Vivid report the concrete cases are the player, patient or mentee, the text written about them, the configuration that changed it, and the specific mistake the model made.

> **Before (abstract):** Feature-specific thresholding over-emphasised the effects of categorical or low-variance features.
> **After (concrete first):** For an obese woman of 54 with normal blood pressure, the global scale says her body-mass index has no significant effect on its own; the feature-specific scale says it strongly increases her risk.

**Name a technical term once, gloss it in a clause, and do not let it return as an unglossed label.**

## What not to write

**No "not X, it's Y"**, in any costume: *not X but Y*, *isn't X — it's Y*, *not just X*, *less X than Y*. David: *"this is so AI sounding."* Say Y. Keep a negation only when a named person holds X and the report answers them.

> **Before:** Wordalisation isn't a replacement for the model — it's a way of communicating it.
> **After:** Wordalisation communicates what the model says.

**Say what it does.** Describe a method, an agent or a person by what they do. A list of what they leave out, used to lead up to what they do, makes the reader hold a negative and wait for the point. Keep a negation only when the reader would otherwise assume the opposite, and then say it once, plainly.

> **Before:** At step 2 the agent works only from the column names. It draws no plots and computes no correlations, and it asks the user what the research question is.
> **After:** At step 2 the agent works from the column names, what they are documented to mean and the summary written at step 1, and asks the user what the research question is.

**No Claudisms.** The vault's style guide names them, from David's correction of 14 November 2026 ("It is slipping back into Claudisms"): the reveal after a colon (*"it does not crash: it gives you…"*), the aphorism as an opener (*"The most dangerous number in an app is the one that looks right"*), the tidy closing verdict (*"Once the numbers were right, the answer was clear"*), and lists of exactly three where the material has two or four. Also *the real question is…*, *what makes this interesting is…*, *it's worth noting that…*.

**One idea at a time; do not layer.** A paragraph that moves from a quotation to an example to a second example to a third idea has lost its point. Say the thing, then the one case that shows it. What gets cut is the second story.

**No reversal openers** that name the subject and announce it is not really the subject (*…is only half the story*, *…and that is the easy part*).

> **Before:** This is step one of the eight, and most of it is not about data at all.
> **After:** Most of step one is setting up how you and the agent will work.

**Do not label the paper's points.** "The first point is…", "the second point is…" and "point A" are scaffolding for planning. In the report, write natural sentences that say what was done or found.

> **Before:** The first point is a presentation of the course and the agent around the idea of keeping the human in the loop.
> **After:** We present a course, and the agent it is built on, designed to keep the human in the loop.

**No throat-clearing.** Do not announce what a sentence will do and then do it. "The odds-ratio scale adds something the log-odds scale cannot" is a promise; the next sentence is the content. Keep the content.

**No figures of speech.**

> **Before:** The association is not simply the control variable wearing another name.
> **After:** The association holds even when the control variable is accounted for.

**No abstract gesturing.** Name the concrete thing: which configuration, which patient, what the text says, what is wrong with it.

> **Before:** Temporal precedence is not identification, though, and here it is weaker than it looks.
> **After:** A predictor built partly from later observations cannot establish which came first.

**No figurative shorthand for a model or a method.** "The mirror model" → "A further model."

**Do not state a measurement as though it were the definition.** "Productivity is measured as output per hour" → "One way of measuring productivity is output per hour."

**Say it once.** An idea in the introduction and again under its own heading has been given twice; cut the weaker version. No closing line that recaps the paragraph, no summarising flourish, no short sentence dropped in for emphasis (*"Nothing comes to rest there."* was deleted, and nothing was lost).

**No hedging pile-ups**, no "in today's rapidly evolving landscape", no jargon as shorthand for rigour, no sales language. A research report from Vivid is not a pitch for the method.

**Do not grade the evidence.** No *striking*, *reassuring*, *worrying*, *encouraging*, *impressive*, *remarkable*, *powerful*, *novel*. Give the magnitude and let the reader weigh it. What an analysis *can and cannot establish* is different, and belongs.

**The test for all of these: could a reader disagree with this sentence?** If not, it is decoration.

## Emphasis

**Nothing in the report body is bold.** Not a sentence, a phrase or a run-in heading. Bold makes the argument for the reader; the prose has to earn its emphasis through sentence order and word choice. The bold labels the build adds — *Figure 1.*, *Definition 1.* — are labels, not emphasis. `Appendix.md` and the working documents are scanned rather than read, and bold lead-ins are fine there.

## Numbers

**Numbers go in tables; the text says what they mean.** A paragraph that lists means and ranges is a table written out badly. Put the numbers in the table and write about what it shows: who came out ahead, when, and how the order changed. Do not repeat a table's numbers in the prose. A number the argument needs that is not in any table may stay.

> **Before:** With the detailed instructions the order reversed: Earpiece scored 3.50 to 3.78 on engagement against the agent's 3.15 to 3.34, and 3.09 to 3.35 on usefulness against 2.26 to 2.38.
> **After:** With the detailed instructions the order reversed, and Earpiece's answers were rated more engaging and more useful whatever information the judge had.

**The abstract says what was found in words.** "What was done and what was found", in the abstract's plan, asks what the work did and what it showed; it does not ask for numbers. A summary avoids specific tallies and summary numbers — counts, scores, percentages, test errors — and leaves them in the `Results` tables. `check.py` gives a style hint for any number in the abstract.

> **Before:** Of the 329 rules applied in them, 206 trace to the book and 95 are our own. While we did so, the method changed 9 times and the way the agent works with the user 28 times, and the largest group of those 28 changes, 13, concerned how the agent explains and asks.
> **After:** Most of the rules applied in them trace to the book. Most of the changes we made along the way were to how the agent works with the user, and the largest group concerned how it explains and asks. *(Illustration of the rule only; the author writes the paper's abstract.)*

## Honesty and grounding

**Every number, finding and quotation comes from a file in this workspace or a cited source.** `[CHECK: …]` or `[TO WRITE: …]` beats a plausible invention. The release build refuses to publish with either in place.

**Quote LLM output exactly, from the saved file**, in an `output`, `prompt` or `conversation` block. Never paraphrase an output and present it as what the model wrote. Hand-written examples are marked hand-written.

**Report the errors the model makes.** When an output contradicts its input, say so in the caption or the text.

> Three successive versions of a figure gave age the risk-age years that belong to body-mass index, until the synthetic text named the factor in each risk-age sentence. The paper says so.

**A model's estimate is not an observation.** A logistic regression gives the share with an outcome among people with the same measurements; it does not say what happened to the individual, and it is not causal. A converser's answer is what the converser said, not a fact about football.

**Do not overstate to sharpen a contrast.** *Nothing else*, *only*, *always*, *never* are usually both false and unnecessary.

**Say plainly when the evidence is thin**, such as a judge score from 20 texts or an evaluation not yet done.

**Other people's methods stay theirs.** The wordalisation stages and the LLM-as-a-judge and reconstruction evaluations are Caut and colleagues'; say so where they are used.

## Length

**Cut the length at the end.** Phase 6 of the drafting order is simplify and revise, and that is where a report gets shorter. Do not write short to begin with and then pad; write, then cut.

**Draft at about half the length that seems natural.** A methods section went from 782 to 319 words on David's instruction ("Half the length"), and a data paragraph to two sentences ("at most 2 sentences! One about data removed and observations removed and one about stepwise regression"). Keep only what the reader needs to follow the figure. Both corrections recur.

**Thorough is not long.** The `Methods` covers everything a reader needs to rebuild the method with the repository; it does that in short sentences, and the half-length rule still applies to each paragraph.

**Keep it the length asked for.** A summary is a sentence or two; three paragraphs means three.

## Terms used in this report

Use these consistently. If an author changes one, change it here in the same turn. This table belongs to the report, not the template: start it in step 3.

| Term | Meaning |
|---|---|
| wordalisation | the method, and one generated text ("a wordalisation"); British *-isation* throughout |
| normative model | the rules that turn numbers into words: thresholds, wording, comparisons |
| synthetic text | the rule-based text given to the LLM (Caut and colleagues' term) |
| converser | a domain-specific conversational agent built on the Vivid framework |
| normative choice | one decision in the normative model, such as where a threshold sits |

## Mechanics

- **One paragraph per line, no hard wraps**, with a blank line between paragraphs; diffs then show which paragraph changed.
- **`[TO WRITE: …]`** marks text still to write; **`[CHECK: …]`** marks something to verify. Never remove a `[CHECK]` without doing the check.
- **Captions say what the figure shows and how to read it**, not what it means.
- `FORMAT.md` has everything about the Markdown itself.

## Corrections log

New rules from the authors' corrections go here, newest first, each with the date, who made it, and the sentence before and after. Say whether it was seen once or recurs.

- **18 December 2026, David: say what it does, not what it doesn't; and write like the vault's style guide.** "FRAMEWORK Avoid these 'It draws no plots and computes no correlations, and it asks the user what the research question is.' types of what it doesn't do to introduce what it does. I thought you had clear writing instructions. Maybe have a look in my writing instructions for Davids Vault and check you have a clear style like that." Before (paper 0006, Methods): "It draws no plots and computes no correlations, and it asks the user what the research question is." After: "At step 2 the agent works from the column names, what they are documented to mean and the summary written at step 1, and asks the user what the research question is." The vault's `Writing style.md` and `Corrections.md` were read against this file, and three of their rules were missing here: say what it does; no Claudisms (reveal after a colon, aphorism openers, tidy closing verdicts, lists of three); one idea, no layering. All three added, and the vault named as a source. `check.py` hints on "draws no", "adds no", "does not …, and it". *Recurs*: the "not X, it's Y" rule is the same habit.

- **18 December 2026, David: `What We Have Built` links to the thing, and comes straight after step 2.** "FRAMEWORK What we have built should contain links to the github or site. And it should come after step 2 if the decision is made to have one." Before: the section was written at the start of step 3 and paper 0006's draft named the folder and the course without linking to either. After: it is written as soon as step 2 closes, before step 3, and links to the GitHub repository, the site, or both; `check.py` hints when it has no link. `The Structure of a Report` and `Writing What We Have Built` in `instructions.md`. *Recurs*: the entry below, the same day.

- **18 December 2026, David: `What We Have Built` is written first.** "I think we should add the what we have built section first. FRAMEWORK where does what we have built usually come?" Before: the contract placed the section on the page (after the `Abstract`, before the `Introduction`) and had step 2 decide whether to have one, but no step wrote it; paper 0006 began its `Methods` with the section still a `[TO WRITE]` note. After: step 2 puts the heading in, and step 3 opens by writing it, before the first point's `Methods`. `Step 2` and `Before the first point` in `instructions.md`. *Seen once.*

- **18 December 2026, David: "models" are modelling methods.** "FRAMEWORK: When asking about models, we usually don't mean what Claude model was used but more generally about modelling methods." Before: at the start of step 3 the agent asked "which Claude model and version did you use", following a bullet that said "State the models and software used … which LLM and version each part ran on". After: "models" means the statistical, mathematical or machine-learning models the work uses and explains; the LLM and software get one brief sentence in the `Methods`. `Before the first point` in `instructions.md`. *Seen once.*

- **17 December 2026, David: natural sentences, not labelled points.** "FRAMEWORK Don't write the first point and the second point like that. Write natural sentences about them." Before (paper 0006's working abstract): "The first point is a presentation of the course and the agent around the idea of keeping the human in the loop … The second point is the evaluation of the course as a whole through the questionnaire." After: each point is a natural sentence saying what was done or found; A, B and C and "the first point" stay in planning. `Do not label the paper's points` here; `Step 2` in `instructions.md`; `Code/tools/check.py` hints on "the first/second/third point" and "point A/B/C". *Seen once.*

- **15 December 2026, David: "what was done and what was found" is not a request for numbers.** "FRAMEWORK Make sure you understand that \"what was done and what was found\" does not imply talking about numbers. Indeed, a summary should avoid specific tallies or summary numbers." Before: the rule made an hour earlier still allowed "at most one or two numbers" in the abstract. After: the abstract avoids specific tallies and summary numbers altogether, and says what was done and found in words; `check.py` hints on any number. Paper 0008's abstract rewritten the same day. `Numbers` here; `The shape of each section`, `Step 2` and `Step 8` in `instructions.md`; `Code/tools/check.py`. *Recurs*: the entry below.

- **15 December 2026, David: no counts in the abstract.** "FRAMEWORK The abstract here has a lot of numbers, which is against the rules. How did that happen?" Paper 0008's working abstract, written in step 2 from a provenance tally and a change log, carried eleven numbers ("Of the 329 rules applied in them, 206 trace to the book and 95 are our own …"), and nothing caught them: the `Numbers` rule spoke of tables, which an abstract has none of; the abstract's moves ask for "what was found"; step 2 was told not to hold an abstract to a shape; and `check.py` did not look. After: the abstract says what was found in words, with at most one or two numbers a point needs; a count from a tally is not put in at step 2; step 8 takes numbers out; `check.py` hints when the abstract has more than two. `Numbers` here; `The shape of each section`, `Step 2` and `Step 8` in `instructions.md`; `Code/tools/check.py`. *Recurs*: the 18 October entry on numbers in tables is the same rule.

- **16 November 2026, David: Methods and Results point by point, then the Introduction.** "A good approach is to write methods and results as step 3, with introduction coming afterwards. We can write A methods and results, followed by B methods and results, and C methods and results. Only then do introduction as next step. We can be flexible about this but separate the steps in the figure and in the method through FRAMEWORK." Before: the revise phase was step 3 Introduction, step 4 Methods, step 5 Results, with the Discussion alone in phase 4 — ten steps. After: steps 3, 4 and 5 write the `Methods` and `Results` of A, then B, then C; step 6 is the `Introduction` and step 7 the `Discussion`, together in phase 4; abstract 8, read-through 9, review 10, publish 11 — eleven steps. The order is a default, and a departure is recorded in the `Log`. As in David's own sketch of the drafting order, where revise runs from the abstract to the A, B and C methods and results, and the start and end are the Introduction and Conclusion. `Phase 3` and `Phase 4` in `instructions.md`; the templates; `review.py`; `CLAUDE.md`. *Seen once.*

- **9 November 2026, David: a striking but serious figure design, in the Vivid colours.** "Can you make a bit more effort on this. Also use the vivid colour pallet from Vivid-Insights-Profile. FRAMEWORK: Work on and create a striking but serious design for figures." Before: the writing-process figure was six outlined steel-blue boxes with two lines of plain text, in Helvetica, and `viz_style` used a steel-blue-first palette. After: `viz_style` takes the Vivid Insights palette (violet accent, violet wash, violet-tinted ink; violet, amber, teal, rose, slate, sky for data) and fonts (Inter, Space Grotesk, IBM Plex Mono, bundled in `Code/fonts/`), and has diagram helpers; the figure is a numbered timeline with author and agent lanes. `Step 5` in `instructions.md`; `Code/viz_style.py`. *Seen once.*

- **7 November 2026, David: give download links for papers that could not be read.** "FRAMEWORK Always provide links for downloads when you can't download a paper and tell user to download." Before: replies said Smaldino (2019), Bainbridge (1983), Spearman (2018) and others were blocked, or read only at abstract level, without links or a request to download. After: each such paper is listed with its DOI link and any open copy, and the user is asked to download it. `Getting hold of paywalled sources` in `instructions.md`. *Seen once.*

- **7 November 2026, David: we write together in `Report.md`.** "FRAMEWORK The whole point of the report is that we write together here. Check how I worked in human-agentic-data-analysis to see how this interactive approach works." Before: the contract said to write report text only when asked, so drafts were held in chat or `outputs/` and the user saw them second-hand. After: as in `human-agentic-data-analysis`, each step writes its part straight into `Report.md` without asking, says what changed and invites edits; the user's edits in the file are read and built on; the decisions stay the user's. `Helping the User Write`, `Step-by-Step Working`, `Step 3`, `Step 5` and `Working Method` in `instructions.md`; `Editing the report` here; `CLAUDE.md`. *Recurs* (see the entries on the working abstract and on visibility).

- **7 November 2026, David: what was written must be visible in `Report.md`.** "FRAMEWORK I should be able to see what you have written in Report.md". Before: when David's editor saved an older copy over the drafted Introduction, the agent put the draft in `outputs/introduction-draft.md` and asked him to reload before it went back. After: a requested draft always goes into `Report.md`; if it is overwritten, commit the user's version, put the draft back around their changes and say what happened. `Step-by-Step Working` in `instructions.md`. *Seen once.*

- **7 November 2026, David: an editorial has no Results.** "FRAMEWORK Lets have a different structure for editorial. No Results. As you say, A B and C should be subheading." Before: every report, editorials included, had `Methods` and `Results` sharing sub-headings for A, B and C. After: an editorial is `Abstract`, `Introduction`, `Methods` with A, B and C as its `###` sub-headings, `Discussion` and the back matter; step 5 is skipped. `The Structure of a Report`, `Step 2` and `Step 5` in `instructions.md`; `FORMAT.md`. Paper 0001 is the first. *Seen once.*

- **7 November 2026, David: trim the abstract's step note when step 2 closes.** "FRAMEWORK Once step 2 is done, it should just say \"Step 7 revises it against the finished report. Keep this note below the working abstract until then.\"" Before: the full template note, beginning "Step 2 drafts this early…", stayed under the abstract until step 7. After: when step 2 closes it is cut to those two sentences. `Step 2` in `instructions.md`. *Seen once.*

- **7 November 2026, David: the abstract's shape is a suggestion.** "FRAMEWORK you are being too strict about the structure of the abstract. It is a suggestion. The important thing is it reads well and gets the points of the paper. Also, you have dropped the italatics Step 7 that we will come back later." Before: the agent kept raising the list inside paper 0001's abstract, and the short mentions of B and C, as open because the abstract was not one paragraph in seven moves; and the template's italic step note was deleted when the working abstract went in. After: the one paragraph and seven moves are offered as a guide; the test is that the abstract reads well and gets the points across; the italic note stays under the working abstract until step 7. `The Structure of a Report`, `Step 2` and `Step 7` in `instructions.md`; the template. *Seen once.*

- **7 November 2026, David: explain the three points and suggest them from the author's own text.** "FRAMEWORK We need to explain the 3 points to the author and allow them to adjust. It is a suggestion for writing. In this case the 3 points are the three after 'In this article,'." Before: step 2 said to ask the user what the paper says and not to offer a list of points for them to approve, so the agent asked the same question four times without explaining what a point is for. After: the user still goes first, and then the agent explains what the three points do across the sections, names the three the user's own text implies with where each came from, and lets them adjust. `Step 2` in `instructions.md`. *Seen once.*

- **7 November 2026, David: the working abstract lives in `Report.md`, and is edited with the user.** "FRAMEWORK At this point the text should be appearing in Abstract and you should be encouraging me to work with you to edit it." Before: David's statement of what the paper says, and a revised scope sentence he had asked for, were held in `Framing` while the three points were discussed. After: the user's own text goes into the `Abstract` as soon as they write it, rough and before the points are settled, and the editing happens there, with the agent saying what changed and asking them to work on it. `Step 2` in `instructions.md`. *Seen once.*

- **7 November 2026, David: editorial and opinion are kinds of paper.** "We should add editorial and opinion as a types of paper. This is an editorial." Before: step 2 offered method, application or evaluation. After: also an editorial (what the journal is for, or what an area is, written on behalf of the publication) and an opinion (a position argued by its authors, which the journal publishes without taking as its own). Paper 0001 is an editorial. `Step 2` in `instructions.md`. *Seen once.*

- **7 November 2026, David: close step 1 with a plain summary of the kinds of material.** "FRAMEWORK Before going to step 2, the summary you should provide should be a few bullet points in plain English sumarising the types of material being used along with some sentences of how it relates to each other." Before: a step-1 summary that listed sources, folders and file names, grouped by where they sit on disk. After: a few bullets naming the kinds of material in plain English, then a few sentences on how the kinds relate — which cover the same ground, which carry other people's approaches, which are the subject and which are the method. `Step 1` in `instructions.md`. *Seen once.*

- **7 November 2026, David: keep probing for material in step 1.** "FRAMEWORK you are taking me too quickly to step 2. You should probe me about other material. Maybe even suggest a search of my github or folders to gather more background." Before: the sources named at the start were read, recorded and the step offered for closing. After: after each source is recorded, ask what else there might be, naming kinds of material rather than asking for a list; offer to search `~/GitHub`, the vault, `Downloads`, `Documents`, `Dropbox` and `Desktop` and then do it, bringing candidates for the user to accept or reject; step 1 closes when the user says there is nothing else, not when the sources in hand have been read. `Step 1` in `instructions.md`. *Seen once.*

- **18 October 2026, David: numbers in tables, meaning in the text.** "This section is again too number heavy. FRAMEWORK Numbers should primarily be in tables and the text should explain what they mean." Before: "with usefulness between 4.16 and 4.39 against Earpiece's 2.66 to 2.95. With the detailed instructions the order reversed: Earpiece scored 3.50 to 3.78 on engagement against the agent's 3.15 to 3.34…" After: the paragraph says which answers were rated higher under which instructions, and the numbers stay in the table. Earlier the same day: "Avoid repeating numbers, just explain what the results show in the table." `Numbers` above; `Step 5` in `instructions.md`. *Recurs.*

- **18 October 2026, David: no provenance in the article; models in the Methods.** "FRAMEWORK Never say what git submission and where the model is saved etc. in the article, unless asked. Also GPT version and software used used should be in methods. Not the results." Before (Results): "through Earpiece's own code (commit `736867f5`) … The analysts ran on GPT-4o and the functions on GPT-4o-mini. … Every model call is saved in `Code/outputs/function-examples/`." After: commits and save locations go in the appendix; models and software are stated once in the `Methods`; quoted blocks on the page no longer show their file or model. `Step 4` and `Step 5` in `instructions.md`. *Seen once.*

- **14 October 2026, David: the Discussion has no sub-headings.** "FRAMEWORK the discussion should not have subheaders." Before: the Discussion carried a `###` for each of the three points, then `### Limitations` and `### Looking ahead`, sharing the Methods and Results sub-headings. After: it runs as continuous prose, one paragraph per point in the order of the Methods, then the limitations, then looking ahead; each paragraph's subject is clear from its first sentence. The Methods and Results keep their shared sub-headings. `The Structure of a Report` in `instructions.md`. *Seen once.*

- **14 October 2026, David: store only what serves the writing.** "I am not in the least bit interested in small errors or bugs you picked up along the way. Take away any random extra documentation of this sort. It will confuse things later." Before: the Appendix logged a script's mistakes, a library's label mismatch and which services were dev, and the Results reported a software bug. After: bugs, set-up problems and debugging are left out of the Appendix, the `Log` and the report; errors in a model's quoted text are still reported. `Working Method` in `instructions.md`. *Seen once.*

- **13 October 2026, David: the six-phase drafting order.** From David's `Writing workflow` keynote. Sketch; sketch the abstract; revise; write the start and end together; revise the abstract; simplify and revise. The ten steps now sit inside these six phases, and the paragraph plans for the `Abstract` (seven moves), `Introduction` (five paragraphs) and `Discussion` (five paragraphs) come from the same deck. The three points are called A, B and C when planning, equal by default, with a weighted shape allowed where the material needs it. `The Six Phases and the Ten Steps` in `instructions.md`. *Seen once.*

- **13 October 2026, David: FRAMEWORK suspends the friction rules.** Told to make every block visible in Obsidian, the agent had already asked twice and was about to ask a third time whether to change the build. Before: a FRAMEWORK message answered with a proposal and a question. After: the prefix is the decision; carry the change out in full, including the tools, the templates and the specimen, and report what was done. `Changing This Contract` in `instructions.md`. *Seen once.*

- **13 October 2026, David: the friction is for the writing, not for the workspace.** Asked to make an `output` block render in Obsidian, the agent spent three turns asking which of several options was meant, quoting "the decisions are yours", and ended by offering a menu instead of a fix. Before: a formatting request answered with questions about what the user intended. After: work out the route and do it; ask only when the task would be destructive, would change shared tooling or the contract, or would alter what the report claims. `What the friction is for` in `instructions.md`. *Seen once.*

- **13 October 2026, David: every report has the same structure, built on three points.** Abstract, an optional What We Have Built, Introduction, Methods, Results, Discussion. The three points are found early, put in a drafted abstract that serves as the template, given one background paragraph each in an Introduction of four to six paragraphs citing at least 20 papers, covered in the same order in the Methods and Results, and answered in a Discussion of ideally five paragraphs (one per point, limitations, looking ahead) that links back to the Introduction's literature. Before: Introduction, Method, Examples, Evaluation, Discussion, Limitations, with the background written last. After: `The Structure of a Report` in `instructions.md`. Also: the agent helps the user write and the user decides; the agent adds text when asked, never by default. *Seen once.*

The entries below were carried over from the health-risk article, where they were made, because they are about how David writes rather than about that article.

- **6 October 2026, David: keep sections short.** "Half the length of An example application." The section went from 782 to 319 words. *Recurs*: draft at about half the length that seems natural.
- **6 October 2026, David: an out-of-range value is stated as a bound.** Before: "equivalent to that of a 65 year old" (clipped). After: "equivalent to that of someone older than 65, the oldest age in the data". Say what the model was fitted to rather than giving a number it cannot support.
- **5 October 2026, David: unfinished sections carry a visible warning.** A section kept as notes opens with "[TO WRITE: …]". *Seen once.*
- **5 October 2026, David: "normative choices", not "decision axes".** Before: "We identified four key decision axes". After: "We identified four key normative choices". *Recurs.*
- **5 October 2026, David: describe a method in its authors' terms and order.** "Rewrite this paragraph using the original wordalisation paper as reference. Six sentences, one about each stage, and refer to the figure." *Seen once.*
- **5 October 2026, David: "interpretation", not "understanding".** Before: "can vastly change understanding of what is conveyed". After: "can vastly change interpretation of what is conveyed". *Seen once.*
- **3 October 2026, David: no reversal openers.** See `What not to write`.
- **1 August 2026, David: no "not X, it's Y".** "This is so AI sounding." See `What not to write`.
