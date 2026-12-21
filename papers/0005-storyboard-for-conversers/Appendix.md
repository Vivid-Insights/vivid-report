# Appendix

*The running record, filled from the first step. Everything a reviewer needs to check the report and that does not belong in it: where the material came from, what was decided and why, the workings, and what was tried and abandoned. Not published as part of the page.*

## Source Material

*Step 1. One entry per source: what it is, where it is (repository and commit, or file and checksum), why this source, what it may be used for, and any permission the user recorded. Copied files live in `Attachments/`.*

**1. Ask Ashbourne, the working example (copied).** An information chatbot for a fictional English secondary school, built by the author and recorded with a full log. Source: `K:\Vivid\school_bot`, not under version control; files dated 9 November 2026. Copied on 9 November 2026 to `Attachments/school_bot/`, 73 files, byte-for-byte (SHA-256 compared after copying). Checksums for every file: `Attachments/school_bot.sha256`. The two deliverables are identical to the v4 copies in `log/versions/`: `storyboard.json` ec32dff92d3bafcd0c494b27f6c56c5d52d0fa537b44ad7e4460a0c5f091077a and `storyboard.html` b2152eb0a0442fb24345609f03d00032ddfdedbcbf470355e4b3f3938826c247.
- What is in it: the storyboard (JSON, with the HTML rendered from it); `log/` (`LOG.md` as the index, the builder's brief and instruction, the build agent's instruction, `agents.md`, 13 question rounds in both directions, `area-changes.md`, `build-report.md`, storyboard v1 to v4 as HTML and JSON with the scripts that made v2 to v4); `app/` (the chatbot, built from v3, with `BUILD_NOTES.md`, data files, code, static pages and tests); `data/few_shot_examples.csv`.
- Why this source: it is the one example whose whole build is recorded, and its domain has areas.
- May be used for: the Methods and the Results. Anything quoted comes from these saved files.
- Permission: the author's own build; the school, staff, forms and dates are fictional and no real person's data is in it.
- Not copied: `.pytest_cache` and `__pycache__` (generated), and `CLAUDE.md` and `.storyboard-config.json`, which belong to the generator, not in this paper. No keys or credentials were found. `log/LOG.md`, `log/agents.md` and `log/builder-instruction.md` name the generator and are copied unchanged.
- To keep in mind: the storyboard's builder was an AI persona (Jordan Hale), not a person. The app was built from v3 and not rebuilt from v4. Times written in `LOG.md` and `build-report.md` differ from the file times (for example the build agent "~04:40–04:55" against app files dated 04:12–04:25), so check before quoting a time.

**2. Ask-Afya storyboard (not yet copied).** `K:\Himang\Akwaaba\Report\Original\storyboard.html` and `Chat Bot Storyboard.md`. The author's own and the author can publish it (recorded in the earlier session's `history.md`). To be copied with checksums when the author asks.

**2b. Ask-Afya Ver3 storyboard, the working example for the Methods (copied 21 December 2026).** Copied unchanged to `Attachments/ask-afya-storyboard-2026-12-21.html` (388,231 bytes, SHA-256 `6a84d26eca3176e58f4ab4adb2ea441d52dce664d209e8c5f0882203f79834c1`); original `K:\Vivid\Afya\Ask-Afya-Ver3-AHA\storyboard.html`, saved 21 December 2026 23:03. A single HTML file whose Overview and Function Flows tabs are drawn from an embedded `STORYBOARD_DATA`; the Restructure, Areas and Prompts tabs are hand-built. Git: branch `restructure-abilities`, HEAD `b65193a`, with the abilities restructure of 16 December uncommitted in the working tree (the storyboard says so itself). The Overview now has one persona ("General Public"); the four named personas Ken, Amara, Kwame and Zainab appear only as names in the example conversations. The pre-restructure copy is `storyboard-before-restructure.html` in the same folder (not copied). The same folder holds `WORKLOG.md` (section 24 describes the restructure), `README.md` and `terminology.html`; `backend/.env` and the settings files were not read. Permission: the author's own project.

**3. BSC AI Career Coach storyboard (not copied, not to be published).** `K:\Himang\Akwaaba\Report\Original\BSC_storyboard.html`. Because She Can is a partner organisation. The author will not publish it (9 November 2026), so it is not copied here and not quoted in the paper.

**4. The author's structure notes and method outline (not copied).** `K:\Himang\Akwaaba\Report\Structure\` and `Method\Draft.md`. Drafts by the author, v2 and unfinished.

**5. Reference papers (saved 21 December 2026).** 77 PDFs in `Attachments/literature/<id>.pdf`, where `<id>` is the id in `literature-metadata.yaml`, with `MANIFEST.tsv` (id, file, bytes, SHA-256, source, status, title check, date). Not committed: the paper's `.gitignore` excludes `Attachments/literature/`, `Literature/` and every PDF. Made by `Code/fetch_literature.py`: 5 copied from the author's own files (Always On from `Downloads\Segah.pdf`, Melo da Silva et al. from `Downloads\36921-2558-30018-1-10-20250915.pdf`, the two Janssen PDFs from `K:\Himang\Akwaaba\References`, and Caut et al. from the author's `Literature\Wordalisation.pdf`), 72 downloaded from arXiv, the proceedings pages of Silva and Canedo, Gonçalves et al. and the ICML 2025 volume, Stanford, the author's page for Ahire et al., and a university open copy of Weizenbaum. Every file starts with `%PDF` and its first page matches the title in the metadata (no mismatches). Saving a paper is not reading it: `opened` in the metadata still records how far each was read, and most were read from the abstract only. Not saved: 4 free PubMed Central copies that only download through a browser (Adamopoulou et al., Laranjo et al., Goddard et al., Khan et al.), and 27 paywalled or web-only sources (the download list is at the end of the metadata file). One host (`werpapers.dimap.ufrn.br`, Gonçalves et al.) had an offline certificate-revocation server, so its download skipped the revocation check but not the certificate check. The Always On PDF carries no author names in its text, so the author list question stays with Crossref's four names.

**6. The Storyboarding progress document (copied, not literature).** `Attachments/storyboarding-progress-2026-10-06.pdf`, 12 pages, "Research progress, October 6, 2026", titled "Storyboarding: turning vague ideas into structured specifications for conversational agents". Copied unchanged from `Downloads`, SHA-256 starting 7a046bb9c78d8cfc. It defines "converser" ("a chatbot powered by an LLM designed for a specific audience and goal") and "Converser Builder", and describes the same problem as the report's abstract. Its author and permission are not recorded; read it and say who wrote it before it is cited.

## Framing

*Step 2. The reader, the kind of report (method, application, evaluation), the three points of the paper and what will show each, whether the report has a `What We Have Built` section, and what was considered and set aside.*

Provisional, 3 November 2026. Step 2 is still open.

**Reader.** Chatbot developers, especially developers of domain-specific chatbots. After reading, they should be able to use the process when building their own chatbot.

**Kind of report.** A method paper. Ask-Afya is the worked example, and BSC AI Career Coach is the second storyboard. It is a demonstration, not a test: no comparison with other ways of building and no claim about how well it works. The paper says so. The storyboard is described as an intermediate representation of a builder's high-level requirements, which is stored as a JSON file and rendered as an HTML page for people to read. The agent builds from the JSON. Updated 9 November 2026 after the school_bot build, in which the build agent was given the JSON only; this replaces the earlier notes that the JSON was the agent's form (until 6 November) and that the HTML was the artifact. It is not presented as an elicitation method or a documentation format.

**Chatbot, domain.** The paper is about domain-specific chatbots. Every chatbot has areas. A small domain such as Ask-Afya's does not need them dealt with separately. A large domain such as BSC's, with ten areas, does. Defining areas decides which parts of the domain the chatbot includes in its scope.

**Examples (updated 23 November 2026).** Ashbourne is set aside. The examples are Ask-Afya (`K:\Vivid\Afya\Ask-Afya-Ver3-AHA`) and BSC AI Career Coach (`K:\Vivid\BSCASCENDBOT-TEST`), whichever fits the point being shown, as the author decided. Earlier, on 9 November, the author said they would not publish the BSC storyboard; BSC is now used for examples in the Methods, drawn from its code. Whether the BSC storyboard itself may be quoted is to be confirmed. The author built a third example as a working example throughout the paper: Ask Ashbourne, an information chatbot for a fictional English secondary school (Ashbourne High School), in `K:\Vivid\school_bot`, with its log in `log/`. Its storyboard builder was an AI persona (Jordan Hale), not a person, so the example shows the process running and not a developer using it. Storyboard versions v1 to v4; the app was built from v3 and not rebuilt from v4. Not yet decided: whether it replaces or adds to the Ask-Afya portion in ISSUE-003. The tabs the paper covers: five, confirmed 9 November 2026. They are Overview, Area Flow (called Areas in school_bot), Function Flows, Data Sources and Pages & Features. Left out: Issues, Tests, Test Conversation, Prompts, Build Plan and Thresholds. BSC has no Pages tab.

**Terms for this paper (author's rules, 23 November 2026).**
- converser: use it throughout the report, never "chatbot", except inside a quotation from a paper or in a cited title. ("bot" in the author's own sentences was left alone.)
- function: an instance in a project (for example GetRiskAssessment). It can differ from project to project.
- ability: the general idea of what a function looks like and its general content, as a type (for example Change Context). Every instance of an ability is a function. Ask-Afya's functions currently mix abilities, and the storyboard will be updated.
- Scope: the report is general and usable for most conversers. The Results show a few functions with their flows, not every function as the earlier drafts did.

**The three points, revised 23 November 2026, in the author's words.**
A. How the conversations a chatbot handles are split into functions, and defining the set of abilities the functions have. (Settled.)
Refinement of A, 23 November 2026, later in the day: the focus is the abilities, with functions as examples or instances of them. The question A answers is what type of ability a converser should have in order to answer or hold a certain conversation. The slides now say so (A is titled "Abilities and their functions"). The abstract, the Introduction plan and the Methods heading still use the earlier wording until the author says to change them.
B. The structure of the prompt for the list of abilities. (Settled.)
C. How an area is defined using a list of these abilities, and how they interact within an area and between areas. (Not sure about this one yet.)
The author will supply the list of abilities. The data each function uses, which was point C on 16 November, is not a point in this version; where it goes is to be decided.

Superseded 23 November 2026 (the revision of 16 November):

**The three points, revised 16 November 2026, in the author's words.**
A. Listing the conversations the chatbot should handle, breaking them down and gathering them into areas and functions. Flow belongs here: the flow of a function, like a flowchart of when it is triggered and which action happens next.
B. Exploring what the structure of the prompt looks like, by explaining what it contains and then where each part came from.
C. The general category of data each function must use, and the data the prompt mentions or uses, explained further here.

Shape for these three: not yet decided. Pages & Features is on hold, neither in nor out. Whether the Prompts tab (Prompts & Instructions) is one of the tabs is not yet decided; it is where B's subject sits in the storyboard.

What the Ashbourne files hold for each (found 16 November 2026, to be checked when the Methods is written):
- A: round 12 sorted 12 likely questions in or out of scope and added 6; AF1 chose a mix of areas and functions; 4 process areas with stages and facets; 7 flows, each with trigger, type, status, inputs, outputs and steps.
- B: `app/data/system_prompt.txt` (the storyboard's prompt, word for word) and `build_system()` in `app/ashbourne/llm.py`, which appends five parts every turn (the school information for the reply, the rule on unconfirmed details, a rule on names, the routing note, the few-shot examples). The storyboard's `prompts[0].stalenessNote` says what the file leaves out. Live mode was only run against a mock; no real model output exists. The log records two agreed rules that a prompt drafted from the storyboard dropped (round 29).
- C: 7 data sources in the storyboard, each with a type (few-shot examples, area-facet knowledge, reference list, classifier rules), `usedBy` (the function) and `origin` (synthetic or newly wired up).

Step 2 closed by the author, 16 November 2026, after revising the points and the latter half of the abstract. For this state of the report the working example is the Ask-Afya storyboard, which the author will attach; the Ashbourne files stay in `Attachments/` for later. The Prompts tab stays in; Pages & Features is on hold. Carried forward, not settled: whether the report has a `What We Have Built` section; whether BSC is still a described example; how the paper says the Ashbourne storyboard was made (an AI persona answered its questions); the weights of the three points; the Ask-Afya portion in ISSUE-003.

Superseded by the revision above (6 to 9 November 2026):
1. How to represent the builder's context or high-level specification as a structured storyboard in HTML. The storyboard is the result. (Earlier wording, superseded 6 November 2026: the storyboard is a set of questions a developer asks and answers when building a chatbot for a domain.)
2. Breaking the domain into areas, and how information flows between them. This is the heaviest point.
3. Handling function flows within an area, with their inputs, outputs and calls.

**Shape.** Weighted. Point 2 carries more than the others. The order and the shared sub-headings in the Methods and Results do not change.

**What will show each point (to confirm).**
1. The question list for each tab, and the two storyboards themselves.
2. The Area Flow tab of the BSC storyboard. Its area lifecycle (flows A to C) is marked PROPOSED in v4, so what the agent has built of it is to be confirmed. Ask-Afya has no areas, so the demonstration below does not cover this point.
3. The function tables of both storyboards, and the portion of Ask-Afya the author will build (discuss variables, and the greeting), with its logs. See ISSUE-003.

**What We Have Built section.** Not yet decided.

**Considered and set aside.**
- A comparison with the usual software development life cycle or with prompting back and forth. Removed from the abstract on 3 November 2026.
- Testing the generated app as the third point. Replaced by a demonstration with no test.
- The storyboard generator, which asks the developer the questions. Not included in this paper (author's decision, 9 November 2026): the paper describes the storyboard method only. The school_bot example was produced with the generator, so how the paper says the example storyboard was made is still to be settled.
- The questions in the Overview tab that instruct the generator ("give suggestions", "generate→ask"). Not listed explicitly. The questions are presented as things a reader should ask themselves.

**Open.** Whether the Ask-Afya demonstration will include an area; what has been built of BSC's area model; what "information flows between areas" means in the method; permission to publish the BSC storyboard; one vocabulary for the steps of a function flow (the two storyboards label them differently); tracked in ISSUE-001 to ISSUE-003 in `Report/Issues.md`.

## Literature

*Step 3, and step 6 for anything new. One row per work considered: which of the three points or which paragraph it belongs to, who found it (the user or the agent), whether it was opened in full or rests on an abstract, and whether it is cited.*

| Work | Point or paragraph | Found by | Read | Cited |
| --- | --- | --- | --- | --- |
| Silva and Canedo (2022), ICAART, DOI 10.5220/0010801800003116 | Abstract: chatbot requirements include conversation flows | Agent, earlier session | Abstract and metadata re-checked 3 Nov 2026; earlier session read pp. 1–2 | Abstract |
| Gonçalves, Silva and Canedo (2024), WER 2024, DOI 10.29327/1407529.27-19 | Abstract: chatbot requirements include conversation flows and context-dependent behaviour | Agent, earlier session | Abstract and metadata re-checked 3 Nov 2026; earlier session read pp. 1–2 | Abstract |
| Yang et al. (2025), arXiv:2505.13360 v3, preprint | Abstract: the agent fills in missing context itself | Agent, earlier session | Abstract only, re-checked 3 Nov 2026 | Abstract |
| Caut et al. (2025), arXiv:2503.15509 v2 (13 March 2026), preprint | Methods, Wordalise; model for point B: the four-step prompt | The author (added the PDF) | Pages 1 to 5 of 11 read on 21 December 2026: abstract, introduction, workflow, the four prompt steps. The evaluation section is not read. | Methods, Wordalise paragraph |

The wider collection (108 sources, categorised by main content) is in `literature-metadata.yaml`: 4 agents searched the author's tag list on 20 November 2026, and the main session checked a sample against Crossref. Only the three rows above are cited. Most entries were read from the abstract only; 6 could not be opened and are on the download list at the end of that file. Two disagreements with the author's information are recorded there: the Always On paper's Crossref author list has no Pedro F. Campos, and the sentence the author quoted on transparency and role definition is not in Ahire et al. (2025).

## Method Facts

*Step 4. One row per fact the report states about the method, with the place in the code that makes it true. Re-checked in step 8 against the commit recorded here.*

| Fact | Where in the code | Commit |
| --- | --- | --- |
| Ask-Afya: AssessmentIntake is Gate and Engage with no model call: it asks for missing mandatory fields, stops on an emergency blood pressure or an age outside range, handles pregnancy, then asks about medication; it hands complete health values on | `backend/classes/functions/assessment_intake.py`, module docstring (the six steps in order) | Ask-Afya `b65193a` plus uncommitted working tree (branch `restructure-abilities`), read 21 Dec 2026 |
| Ask-Afya: RunAssessment is Change Context and Wordalise: the risk engine computes the report, which becomes the stored report, and the first summary is written by the model | `functions/run_assessment.py`, docstring and `execute` (`risk_engine.compute`, `description.stream_gpt`, `new_report`) | same |
| Ask-Afya: ExplainRisk hands the stored risk description to the shared wordalise call (job `explain_risk`) and returns no report update | `functions/explain_risk.py` | same |
| Ask-Afya: ExplainVariable is Clarification and Wordalise; the reference spreadsheet covers 5 of its 11 variables (`EXCEL_VARIABLE_KEYWORDS` against `VARIABLE_KEYWORDS`); the rest are explained from the model's own knowledge | `functions/explain_variable.py`, docstring and the two dictionaries | same |
| Ask-Afya: GiveAdvice is Search & Summarise and Wordalise: the advice comes from the model's own knowledge; there is no `advice.csv`, so `load_advice_examples` returns the 4 hard-coded examples; it returns no report update; the converser then applies the doctor/hospital disclaimer (Guard) | `functions/give_advice.py` docstring; `abilities/wordalise.py` `_ADVICE_DEFAULT_EXAMPLES` (4 questions) and `load_advice_examples`; `data/wordalisations/` holds no `advice.csv`; `converser.py` line 552 (`guard.doctor_disclaimer`) | same |
| Ask-Afya: SimulateChange is Simulate and Wordalise; it recomputes with a changed value, hands the result to wordalise (job `simulate_result`) and returns no report update | `functions/simulate_change.py`, docstring and final `return` (line 118) | same |
| Ask-Afya: Instructions returns fixed text with no model call, from one table with five entries (how_afya_works, out_of_scope, end_conversation, and two "share your health data first" texts); it replaces the former HowAfyaWorks, OutOfScope and EndConversation classes | `functions/instructions.py`, `TEXTS` and docstring | same |
| Ask-Afya: every reply the model writes goes through one call, `wordalise(job, **data)`; the jobs are explain_risk, explain_variable, give_advice, simulate_result and merge (before the restructure six places each built their own prompt) | `abilities/wordalise.py`, module docstring and `JOBS` | same |
| Ask-Afya: the Gate checks every message for an emergency blood pressure before routing | `abilities/gate.py` `check_message`; `converser.py` lines 428 to 432 | same |
| Ask-Afya: the router uses the Azure OpenAI client with `tool_choice="auto"` over eight function schemas, can pick several functions, and merges several answers with the wordalise `merge` job | `converser.py`: `AzureOpenAI` import (line 22), `FUNCTION_SCHEMAS` (line 30; eight names), `tool_choice` (line 446), `wordalise("merge"` (line 500) | same |
| Ask-Afya: the abilities Clarification, Search & Summarise, Simulate, Gate, Engage, Guard and Instructions are now named in the code's own docstrings; before the restructure the code used CHANGE_CONTEXT, WORDALISE, INSTRUCTIONS and CALCULATION | docstrings of `functions/*.py` and `abilities/*.py` | same |
| BSC: the router calls Azure OpenAI with `tool_choice: "required"` and `parallel_tool_calls: false`, so exactly one function runs | `supabase/functions/ai-career-coach/index.ts`, `routeWithAI` | BSC `fa47aa8` (2026-09-17) |
| BSC: adviseOnCareerTopic and addressMindsetChallenge are Wordalise functions in the code (BotemaAdvise, BoteMindset) | `botema-coach.ts` lines 71 and 132 | `fa47aa8` |
| BSC: inviteUserContext is an Engage function; howCoachWorks and answerOutOfScope are Instructions functions | `botema-coach.ts`: `BotemaInvite extends EngageFunction`, `BotemaHowItWorks` and `BotemaOutOfScope extends InstructionsFunction` | `fa47aa8` |
| BSC: a topic with no knowledge-base entry gets a prompt that says to answer from the model's own general knowledge | `bsc-knowledge.ts`, `GENERAL_FALLBACK` | `fa47aa8` |
| BSC: an area function (discussSalaryArea and nine others) is a Wordalise subclass; for each message in an area one classification call picks the stage, and the stage picks the facets shown to the model | `discussion-areas.ts` (header comment, lines 527 to 536), `discussion-coach.ts` (`DiscussArea extends WordaliseFunction`) | `fa47aa8` |
| BSC: captureUserBackground saves career stage, background, target role and goals across sessions | `supabase/functions/ai-career-coach/README.md` section 7; code in `bsc-functions.ts` | `fa47aa8` |
| BSC: the Azure deployment is named gpt-5-nano | the same README, section 6 (a deployment secret; the code was not read for the name) | `fa47aa8` |

## Workings

*Step 5. One sub-heading per example or evaluation: how each case was chosen, which outputs were generated with what model, prompt and configuration. Only what serves the writing: no bugs, set-up problems or debugging.*

## Log

*A numbered row per step taken, added as the work happens: what was done, what it changed, and where the output is. Decisions about the paper, not the troubleshooting behind them. Superseded decisions stay, marked as such. Review rounds, the disclaimer confirmation and publication are recorded here too.*

| # | What was done | Output |
| --- | --- | --- |
| 1 | 17 November 2026. The author wrote an outline under "What the Overview fixes": Overview > Definition (Domain; Audience/Tone) > Scope (What it does; How it decides; What is out of scope; Disclaimer). The agent replaced it with prose in that order and added the conversation states, which the outline did not have. Written from the Ask-Afya Ver3 storyboard only; not yet checked against the code. | `Report.md`, Methods |
| 2 | 23 November 2026. The agent drafted "Functions and their abilities" (Level A only: 8 abilities in a table, then the knowledge-source test) from the author's "Converser Function Types" doc, pasted into the chat on 23 November (doc dated 19 November, artifact link https://claude.ai/artifact/4E6G5XNt7tmrm1eVwTNdp4, not readable by the agent; the pasted text is the source and has not been saved as a file yet). Only Ask-Afya examples were used; the doc's BSC examples were left out because the BSC storyboard is not to be published. Ask-Afya facts rest on the doc, the Ver3 storyboard and `WORKLOG.md` §20 to §23, not yet on the code: the 6 of 11 variables outside the Aneurysm file, GiveAdvice's four fixed examples and the model-knowledge source. | `Report.md`, Methods |
| 3 | 23 November 2026. Step 2 closed on 16 November with the points and abstract in place; the three points were revised twice since (16 and 23 November, see Framing). The abstract's latter half, the Introduction plan and the Methods headings were updated to the points of 23 November. "Converser" replaced "chatbot" throughout the report. | `Report.md` |
| 4 | 20 November 2026. Literature search: four agents searched the author's tag list, the main session checked a sample against Crossref, and 108 sources were stored by category. Only silva2022, goncalves2024 and yang2025 are cited. | `literature-metadata.yaml` |
| 5 | 23 November 2026. Ask-Afya (`K:\Vivid\Afya\Ask-Afya-Ver3-AHA`) and BSC (`K:\Vivid\BSCASCENDBOT-TEST`) code checked against the Methods; 16 facts recorded in Method Facts. BSC examples added to the abilities table; guiding paragraph written for each of the eight abilities. | `Report.md`, Method Facts |
| 6 | 23 November 2026. Progress slides made (A, B, C with the questions each answers, then the eight abilities), as `.pptx` and `.html`; point A refocused on the abilities, with functions as instances. | `Slides/`, `Code/make_progress_slide.py` |
| 7 | 23 November 2026. Everything written up for the author to resume: where things stand, decisions, open questions, files. | `K:\Himang\Akwaaba\Report\Session-log.md` |
| 8 | 21 December 2026. Reference PDFs saved for 77 of 108 sources, each checked against its title; the author added Caut et al. in `Literature/`. The Storyboarding progress document found in Downloads and copied into Attachments. | `Attachments/literature/`, `Code/fetch_literature.py` |
| 9 | 21 December 2026. The author's Introduction draft was restructured at the author's request: paragraph 1 rewritten with the agent and context argument (cited to Silva and Canedo, Gonçalves et al. and Yang et al.), the Ask-Afya case moved to Background to A, the wordalisation summary moved to Background to B, the "This paper dives on…" sentence moved to paragraph 5. The author's original section is kept verbatim in `Backups/introduction-original-2026-12-21.md`. To undo: `python -I papers/0005-storyboard-for-conversers/Backups/restore_introduction.py "K:/Himang/Akwaaba/vivid-report/Report.md"` (replaces the whole Introduction, so save anything written there since first). | `Report.md`, `Backups/` |
| 10 | 21 December 2026. The author's Methods opening (three paragraphs before `### The storyboard and the two conversers`) was shortened to one paragraph that says the storyboard grew out of the team's work on Ask-Afya and the BSC AI Career Coach. Her two guiding questions (what converser, who is it for) were merged into the start of `#### What the Overview fixes`, with the audience written as "middle-aged African general public user"; the "three main questions" count was corrected (four are listed) and a [TO WRITE] marks the audience-definition citation (Salminen et al. 2021 is a candidate, not yet read). The whole Methods section as it stood is saved in `Backups/methods-original-2026-12-21.md`. To undo: `python -I papers/0005-storyboard-for-conversers/Backups/restore_methods.py "K:/Himang/Akwaaba/vivid-report/Report.md"`. |
| 11 | 21 December 2026. Ask-Afya's storyboard changed since it was first read (Overview now one persona; capabilities renamed after the restructure), so it was re-read in full, compared with the Methods and copied into `Attachments/` with its checksum. The Ask-Afya code was also restructured into shared abilities (branch `restructure-abilities`, uncommitted), so the nine Ask-Afya rows of Method Facts, which were checked against `20c37e9`, were replaced by ten rows checked against the restructured tree. The persona paragraph of the Methods was changed to one persona at the author's decision. Still stale in the Methods: the function names in Table 1 and its guiding paragraphs (GetRiskAssessment, HowAfyaWorks, OutOfScope, EndConversation), the sentence that matching goes to those functions, and "a fixed message handles them". | `Report.md`, Method Facts |
| 12 | 21 December 2026. At the author's request the Overview was split between Methods and Results. The Methods subsection `What the Overview fixes` now holds only the questions and how answering them helps; Ask-Afya's answers moved to a new Results subsection of the same name, each with a screenshot of the matching section of the saved storyboard (`Code/outputs/figures/storyboard/`, made by `Code/screenshot_storyboard.py`). The example-conversations section was not shown (open question with the author). Both sections as they were before are saved in `Backups/methods-results-before-split-2026-12-21.md`. To undo: `python -I papers/0005-storyboard-for-conversers/Backups/restore_methods_results.py "K:/Himang/Akwaaba/vivid-report/Report.md"`. Two inconsistencies inside the storyboard, not changed: the Conversation flow section still names GetRiskAssessment, HowAfyaWorks and OutOfScope, and the GiveAdvice row says 3 hard-coded examples where the code holds 4. | `Report.md`, `Code/` |

## Code Summary

*Kept current whenever code is added or changed: what each script does, how to run it, what it reads and produces, and any model, prompt, seed or setting that affects the result. Installation belongs in [Setup.md](Setup.md).*

`Code/make_progress_slide.py` makes `Slides/abc-progress.pptx` and `Slides/abc-progress.html`, the same two slides in two formats: the three points A, B and C with the questions each answers, then the eight abilities as cards with the five system steps. The HTML page is self-contained and opens in a browser (arrow keys or the buttons change slide; it prints one slide per page). It reads nothing; the text is written in the script from the author's wording of 23 November 2026. Run it from the workspace's `Code` folder with python-pptx added for that run only, so the project's dependencies are not changed: `uv run --with python-pptx python ../papers/0005-storyboard-for-conversers/Code/make_progress_slide.py`. The slide is not part of the report, and the paper's `.gitignore` keeps `*.pptx` out of git.

`Code/screenshot_storyboard.py`: photographs eight sections (seven are shown in the Results) of the Ask-Afya Overview tab from the saved copy in `Attachments/` into `Code/outputs/figures/storyboard/` (Playwright driving the installed Google Chrome). Run: `cd Code && uv run --with playwright python ../papers/0005-storyboard-for-conversers/Code/screenshot_storyboard.py`.

## References

*Sources behind the material, as distinct from the works the report cites.*
