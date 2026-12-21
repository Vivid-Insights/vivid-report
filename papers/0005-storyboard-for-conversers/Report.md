---
title: "[TO WRITE: suggested in step 7, once the argument is settled]"
slug: "storyboard-for-conversers"
folder: "papers/0005-storyboard-for-conversers"
report-number: "0005"
authors:
  - name: "[TO WRITE: author]"
    affiliation: [1]
affiliations:
  1: Vivid Insights
date: 2026-10-09
version: "0.1"
keywords: []
references: references.yaml
---

## Abstract

Developing conversers using agents is much like developing software using agents as it requires the developer to gather requirements of what it should contain or look like and give it to the agent as context. But it is tricky to use regular methods of requirement elicitation and documentation as its requirements cover the states and flow of the conversation as well as its contents [@silva2022; @goncalves2024]. One of the tricky and tedious point a builder has to work on when building a converser is changing their requirements for what the bot should contain and how it should work like into a format that can easily provide context for the agent. Plus if any context is missing, the agent tries to fill it in on its own which might not give the result the builder wants [@yang2025]. In this paper we describe an intermediate representation of a builder's high-level requirements, called a “Storyboard”. A storyboard holds the software features of a converser, such as its pages and buttons, as well as its conversational requirements. This paper covers the conversational requirements. The builder splits the conversations the converser should handle into functions and defines the abilities those functions have. We then show the structure of the prompt that lists these abilities to the converser, what the prompt contains and where each part came from. Last, we describe how an area is defined from a list of these abilities, and how the abilities interact within an area and between areas.

*Step 7 revises it against the finished report. Keep this note below the working abstract until then.*

## Introduction

*Plan for the five paragraphs, one line each. Edit it here; each drafted paragraph replaces its line.*

1. The area: Define conversers, what type of context they need,  building conversers with agents, and how the context an agent is given decides what it builds.

   Imagine you want to build a converser for a particular domain: a mentoring converser that helps its users find or refine their career path, or a health converser that helps them understand the results of a hospital test. How do you decide what is important to make it work? In software terms, what requirements should it have, and what steps define them? A converser is a domain-specific chatbot whose builder defines the data it draws on and the conversations it can have. When an agent builds the converser, the builder has to hand it those requirements as context. A converser's requirements cover the states and flow of a conversation as well as its content, which ordinary requirements methods handle badly [@silva2022; @goncalves2024]. And when context is missing, the agent fills the gap itself, and the result may not be the one the builder wants [@yang2025].

2. Background to A: how the conversations a converser handles are split into functions, and how the abilities of those functions are defined.

   Take Ask-Afya, a cardiovascular risk converser. It fits a regression model to patient data, puts a person's own measurements into it to say where they stand, and explains the result in plain words. So it has to be able to hold a conversation about risk. It is aimed at middle-aged users who meet labels such as "BP" and "systolic" on their results, so it also has to be able to explain what a term means. Each of these is a different thing the converser must be able to do, and a builder has to decide which a given domain needs.

3. Background to B: the structure of the prompt that lists a converser's abilities, what goes into it and where each part comes from.

   The prompt behind each of those functions has a known structure. @caut2025 build a prompt in four steps: who it is, what it knows, what data to use and how to answer. The first sets the model's role in the system prompt. The second gives it question-and-answer pairs that show how an expert would explain the subject to a non-expert, including what the data cannot tell us. The third gives it the data in words: a template, which the authors call a normative model, turns statistics about the data into plain sentences before the model sees them. The fourth gives it examples of how to write the final text from those sentences. Because the model is handed the data as text and does not have to recall facts of its own, what it writes stays tied to that data, and the authors found that the texts represented the data accurately in both model-as-judge and human-as-judge evaluations [@caut2025]. These four steps describe a prompt for one task. A converser needs a prompt that covers a whole list of abilities and shows where each of its parts came from.

4. Background to C (not settled): how an area is defined from a list of abilities, and how the abilities interact within and between areas.
5. Roughly what this report does, in the order A, B, C.

   This paper dives on one of the methods you can use to gather and represent such requirements, specifically conversational requirements for conversers, so that you can use agents to build them.
## Methods

*Step 4: written from the code and repository, thoroughly, with one sub-heading per point in the order of the Introduction, and every normative choice named.*

The storyboard grew out of our work on two conversers, Ask-Afya and the BSC AI Career Coach. A storyboard is a set of questions that a builder answers about a converser, written down in a form that a person can read and an agent can build from. Each tab of the storyboard answers its own set of questions, and we go through the tabs in turn, starting with the Overview.

### The storyboard and the two conversers

Ask-Afya is a cardiovascular health converser for the general public. Users give basic health measurements (blood pressure, cholesterol, blood sugar, body-mass index and, if they wish, smoking, drinking and activity) in a form or in chat. Ask-Afya explains where they stand against American Heart Association (AHA) thresholds, answers questions about any one factor and gives general lifestyle advice based on their own results. It also computes a personalised risk age from a logistic-regression model. Before it runs an assessment it checks for three cases its model is not built for: a blood pressure in the hypertensive-emergency range, an age outside 35 to 65, and pregnancy. It is a demonstration project and not a medical device.

The storyboard is a web page with one tab for each part of the converser. We cover five of them for Ask-Afya: the Overview, the Function Flows, the Areas, the Prompts and the Data Sources.

Where Ask-Afya has no function for an ability, we take the example from a second converser: the AI Career Coach in Ascendency, the mentorship platform of Because She Can, which connects African women with tech mentors. The coach gives career advice in a widget on the platform. Both conversers split their behaviour into functions with one job each, and a router built on Azure OpenAI function calling chooses the function for each message. Ask-Afya's router can choose several functions for one message, and BSC's chooses exactly one. [CHECK: the model and version used for the routers and for the generation calls in both conversers (BSC's documentation names gpt-5-nano), the provider, and the main software and versions.]

### Conversations, functions and abilities

#### What the Overview fixes: audience, states, scope

The Overview answers several questions, and the first two define the converser. The first is what converser is being built: a medical converser, or one that guides new hires in a company? The answer sets the converser's purpose and the domain it works in, and gives it a name. If the converser relies on something that is not a conversation to do its core work, such as a prediction model or a search index, the answer should say what that part contributes, since this decides what the converser can legitimately claim to know.

The second question is who it is for: doctors who want help during their work, or patients who want something to refer to when they need medical knowledge? The answer sets the audience, and it is best made specific with further questions such as the age range, the profession and the language skills of the people who will use it. [TO WRITE: a line pointing to work on how to define an audience for a software product, so readers can go further. A candidate is Salminen et al. (2021) on persona development; its PDF still has to be read before it is cited.]

Knowing the audience tells a builder what kind of people will be talking to the converser, and so what the converser must be able to do. That step, from the audience to the conversations and abilities, is what the sections below describe.

Next, using the audience you have in mind, you define a general tone and structure your converser's response might look like by answering:

- What tone should it use in general? Warm, straight and matter of fact, informal etc.
- What should be the average length of its response?
- What type of words should it use? Technical, informal, simple etc.

The fourth question is whether the converser needs anything from the user before it can talk to them, such as health or financial data. If it does, the converser behaves differently before and after it has that data. The builder names each of these conversation states, what moves the conversation from one to the next, and which capabilities are available in each. The last of these is the one most easily left implicit, and it settles what the converser does when someone asks for something the current state cannot yet support.

The next questions are which of the things users could ask the converser should answer, and which it should not. A builder imagines the kinds of question users might ask, sorts them into those inside the converser's purpose and those outside it, and gives each kind an example question, since a category alone is ambiguous at its edges. The list of things it cannot answer matters as much as the list of things it can. It records the requests a user is likely to make that the converser must decline, and the edges where an answerable kind borders an unanswerable one, such as general guidance against individual professional advice, are where the converser is most likely to overstep.

The list of what the converser answers then becomes a plan for how it decides what to do: for each kind of request, what the converser does in response. This mapping from what the user asks to what the converser does is what the next section turns into functions.

What should the converser do with a request outside its scope? The builder groups the out-of-scope requests into kinds and writes a short answer for each, so the reply is fixed and is not left to the model. A good answer tells the user what the converser can help with, so the redirect is not a dead end. Every kind on the list of things it cannot answer should have an answer here.

The last question is whether the converser needs a disclaimer. A disclaimer says what the converser is for and what it must not be relied on for, and where users should go for authoritative advice. It matters most where the domain has professional or safety implications.

#### Functions and their abilities

A function is one thing a converser does for a message, chosen by a router. An ability is the general shape of a function and what it contains. A function is an instance of an ability in one project, and one function can have more than one ability. Eight abilities describe the functions a router chooses from (@tab-abilities). Each has a one-line definition and a rule that separates it from its nearest neighbour. Each ability also answers a decision a builder makes about how the converser should behave, and we take them in the order of the table.

::: table {#tab-abilities}
| Ability | What a function with it does | Told apart from | In Ask-Afya | In BSC |
| --- | --- | --- | --- | --- |
| Change Context | Turns data the person gives into a saved state by checking, converting or calculating it. Corrected data replaces the state. | Simulate, which saves nothing | GetRiskAssessment, which creates the risk report | updateCareerTopic, which sets the current topic, and captureUserBackground, which saves what the person says about themselves |
| Wordalise | Turns a whole result about the person into plain language, using the result and example answers so the reply has a set tone, length and structure. | Clarification, which answers one specific question | ExplainRisk, and the summary inside GetRiskAssessment | None |
| Clarification | Answers a specific question about one item using only data already inside the system. | Search & Summarise, which goes outside the system | ExplainVariable | adviseOnCareerTopic for topics its knowledge base covers, and addressMindsetChallenge |
| Search & Summarise | Answers from information that is not the system's own data, then condenses it. | Clarification, which uses internal data only | GiveAdvice | adviseOnCareerTopic for a topic its knowledge base does not cover |
| Simulate | Recalculates a what-if with a real value changed, then explains the difference. Nothing is saved. | Change Context, which saves the new result | SimulateChange | None |
| Engage | Replies with a question, often with tappable options, to ask for missing information, narrow a broad request or steer the person. | Instructions, which tells rather than asks | The missing-value and medication questions inside GetRiskAssessment | inviteUserContext |
| Discuss Area | Stays on one topic across several turns: finds the stage the person is at, picks matching material, records what is covered and wraps up. | Moving a person between areas, which does not stay on a topic | None | The area functions, such as discussSalaryArea |
| Instructions | Returns fixed, pre-written text with no model call. | Engage, which asks rather than tells | HowAfyaWorks, OutOfScope, EndConversation | howCoachWorks, answerOutOfScope |

Abilities of a function in a converser, with the functions in Ask-Afya and in BSC that carry each one. Neither converser searches the web, and Ask-Afya has no area function.
:::

A builder has to decide what the converser needs to know about the person, and what it does when that changes. This is the job of Change Context. A function with this ability takes what the person gives, checks it, converts it or calculates from it, and keeps the result as the state the other functions work from. In Ask-Afya the person's measurements become a risk report, and if they correct a value the function runs again and the new report replaces the old one.

A large part of building a converser is deciding how it sounds: its tone, the length of a reply, whether it is friendly or technical. This is where Wordalise comes in. A function with this ability gives the model an example of what a response could look like, along with the result it has to explain, so every reply comes back in the same voice. ExplainRisk does this in Ask-Afya, presenting a whole risk report in plain language for a middle-aged member of the public. Wordalise is named after wordalisation, the method of @caut2025: a template turns data into a synthetic text, and a model writes the final text from a prompt built in four steps.

People also ask about one specific thing, such as what systolic means or whether a number is high, and the builder decides where that answer may come from. A function with Clarification answers from data the converser already holds: the person's own value, reference material the builder supplied and results already calculated. ExplainVariable does this in Ask-Afya, so an explanation of a term stays inside material the builder has chosen.

Some questions cannot be answered from the converser's own data, because the answer changes with time or place or the builder has no material on it. Search & Summarise is the ability for these. The function looks the information up, or lets the model answer from what it learned in training, and condenses it. A builder should choose this knowingly, because a web search can name its source and the model's own knowledge cannot be checked. GiveAdvice works this way in Ask-Afya, and so does a BSC topic that has no knowledge-base entry.

People often ask what would change if one number were different. Simulate lets a converser answer that. The function recalculates with one of the person's real values changed, explains the difference and saves nothing, so the real result stays as it was. SimulateChange does this in Ask-Afya for a question such as what happens to the risk if the person loses 5 kg.

Sometimes the best reply is a question. A builder decides when the converser should ask instead of answering: when information is missing, when a request is too broad to answer well, or when the person should be steered towards a part of the converser. A function with Engage replies with a question, often with options to tap. Ask-Afya asks for missing measurements and about medication this way, and BSC's inviteUserContext invites the person to say more before the coach answers.

Some subjects take more than one turn, and the builder decides which are worth staying with. A function with Discuss Area stays on one topic across several turns, works out which stage the person has reached, picks the matching material, records what has been covered and wraps up when the conversation stalls. In BSC, discussSalaryArea does this for salary and negotiation. Ask-Afya has no function with this ability.

Some replies should never vary: a greeting, a description of what the converser can do, the answer to something out of scope, a farewell. The builder writes these once, and Instructions returns them as written with no model call. HowAfyaWorks, OutOfScope and EndConversation work this way in Ask-Afya.

Ask-Afya's functions mix abilities. GetRiskAssessment is a Change Context, and it also asks for missing values (Engage) and writes a summary (Wordalise). We classify a function from the prompt and everything sent with it, and not from its name. BSC's code labels adviseOnCareerTopic and addressMindsetChallenge Wordalise, but both answer from a knowledge base the builder wrote and neither has a calculated result about the person to present, so we class them as Clarification. When adviseOnCareerTopic gets a topic the knowledge base does not cover, its prompt tells the model to answer from its own general knowledge, and that call is Search & Summarise.

Three of the abilities differ by where the substance of an answer comes from, which we call the knowledge source. It is internal when the answer could be written from what is sent with the prompt: the person's inputs, the builder's reference files and results already calculated. It is external when the answer needs facts that are not sent, whether they are looked up on the web or come from what the model learned in training. A web search can name its source and the model's own knowledge cannot. GiveAdvice receives a risk profile that holds facts and no advice, so its tips come from the model's own knowledge and four fixed examples, and it is external. ExplainVariable is internal for the variables the reference file covers and external for the other six of its eleven.
#### Function flows

#### System steps around the functions

### The structure of the prompt

#### What a prompt contains

#### Where each part comes from

### Areas

## Results

*Step 5: the examples and evidence, under the same sub-headings as the Methods.*

### Conversations, functions and abilities

#### What the Overview fixes: audience, states, scope

Ask-Afya's storyboard answers the Overview questions in the order the Methods asks them. Each figure below is the section of its Overview tab that holds the answer.

::: figure {#fig-ov-what src="Code/outputs/figures/storyboard/overview-what.png" alt="The What this is section of Ask-Afya's storyboard, a paragraph describing the converser"}
![[papers/0005-storyboard-for-conversers/Code/outputs/figures/storyboard/overview-what.png]]
The "What this is" section of Ask-Afya's Overview tab.
:::

Ask-Afya answers what it does in a single paragraph (@fig-ov-what). It explains a person's own measurements against American Heart Association (AHA) thresholds, answers questions about any one factor, gives general lifestyle advice and computes a risk age from a logistic-regression model. Before it runs an assessment it screens for an emergency-range blood pressure, an age outside 35 to 65 and pregnancy, and it asks whether the readings are controlled by medication.

The audience is a middle-aged African general public user with little or no medical knowledge. The storyboard gives them one persona, a person who wants to understand their own heart health risk, and lists what they do: provide their own measurements, ask whether their risk is serious, ask what specific numbers mean and ask how to improve (@fig-ov-audience). The same card answers the tone and word-choice questions: plain language, no medical jargon and a warm, supportive tone. It does not say how long an answer should be.

::: figure {#fig-ov-audience src="Code/outputs/figures/storyboard/overview-audience.png" alt="The Who uses it section of Ask-Afya's storyboard, with one persona card"}
![[papers/0005-storyboard-for-conversers/Code/outputs/figures/storyboard/overview-audience.png]]
The "Who uses it" section of Ask-Afya's Overview tab.
:::

Ask-Afya needs a person's measurements before it can explain them, so its storyboard names two conversation states (@fig-ov-states). Before a report exists, a person can ask what Ask-Afya is, say hello or share measurements, and a question about results is answered by asking for data first. Once the measurements have cleared the safety checks and a report exists, the functions that explain it are available, and a new assessment overwrites the report.

::: figure {#fig-ov-states src="Code/outputs/figures/storyboard/overview-states.png" alt="The Conversation flow section of Ask-Afya's storyboard, with two state boxes joined by an arrow"}
![[papers/0005-storyboard-for-conversers/Code/outputs/figures/storyboard/overview-states.png]]
The "Conversation flow" section of Ask-Afya's Overview tab: the two states, the event that moves the conversation from the first to the second, and what is available in each.
:::

Its scope lists five things it answers and six it does not, each with an example question (@fig-ov-scope). Three of the six also have a reply of their own: naming a doctor or hospital, assessing a pregnant user and assessing someone outside 35 to 65.

::: figure {#fig-ov-scope src="Code/outputs/figures/storyboard/overview-scope.png" alt="The Scope section of Ask-Afya's storyboard, with a can-answer column and a cannot-answer column"}
![[papers/0005-storyboard-for-conversers/Code/outputs/figures/storyboard/overview-scope.png]]
The "Scope" section of Ask-Afya's Overview tab.
:::

The plan for how it decides what to do is a table of six rows, each a kind of request, the function that handles it and what that function does (@fig-ov-capabilities). Risk assessment is one function pair, AssessmentIntake and RunAssessment, labelled Change Context. Explaining the result, explaining a factor and giving advice are labelled Wordalise. A question about what Ask-Afya is and anything unmatched are two fixed replies labelled Instructions.

::: figure {#fig-ov-capabilities src="Code/outputs/figures/storyboard/overview-capabilities.png" alt="The How the bot decides what to do section of Ask-Afya's storyboard, a table of six rows" width=wide}
![[papers/0005-storyboard-for-conversers/Code/outputs/figures/storyboard/overview-capabilities.png]]
The "How the bot decides what to do" section of Ask-Afya's Overview tab: for each kind of request, the function called, its type and what happens.
:::

For a request outside its scope the storyboard gives one fixed reply, shown exactly as written every time (@fig-ov-outofscope). It says what Ask-Afya can help with and that it cannot give medical advice.

::: figure {#fig-ov-outofscope src="Code/outputs/figures/storyboard/overview-outofscope.png" alt="The When a question is out of scope section of Ask-Afya's storyboard, with the fixed reply"}
![[papers/0005-storyboard-for-conversers/Code/outputs/figures/storyboard/overview-outofscope.png]]
The "When a question is out of scope" section of Ask-Afya's Overview tab.
:::

The disclaimer says Ask-Afya is a demonstration project and not a certified medical device, that it has not been clinically validated, and that a reading of 180/120 mmHg or higher gets an urgent-care message that does not replace calling emergency services (@fig-ov-disclaimer).

::: figure {#fig-ov-disclaimer src="Code/outputs/figures/storyboard/overview-disclaimer.png" alt="The disclaimer box of Ask-Afya's storyboard"}
![[papers/0005-storyboard-for-conversers/Code/outputs/figures/storyboard/overview-disclaimer.png]]
The disclaimer on Ask-Afya's Overview tab.
:::

## Discussion

*Step 6: where the three points are answered. Ideally five paragraphs and no sub-headings: one per point in the order of the Methods, then the limitations, then looking ahead, linking back to the literature in the Introduction.*

## Data and code availability

*Step 10 states where the code, prompts and saved outputs behind the report can be found, and under what terms.*

## Disclaimer

This report was written with the help of agentic AI at every stage: gathering the material, describing the method, producing the figures, videos and interactive figures, checking the references and drafting the text. Each step was directed and reviewed by the authors, every quoted output comes from a saved file, and every number comes from code that can be re-run. Before publication the report was reviewed by the Vivid Insights team.

## References
