## Methods

*Step 4: written from the code and repository, thoroughly, with one sub-heading per point in the order of the Introduction, and every normative choice named.*

Now that you're aware of what we're building, it is time to talk how you can define it so that you can feed to an agent to build it for you. From our previous work so far, we have defined a Storyboarding method that can be used to represent the requirements we have mentioned so far. While the representation of it on the file matters, essesntially what we're doing is defining a set of questions you must answer and reprsenting that in a form that is easily understandable by you(a builder) and the builder agent. 

When building conversers there are several points you must consider. The very first one is "What converser are you building?", is it a medical chatbot? Are you building a chatbot to guide your new hires at your company? Your answer for this will then determine, the purpose or goal of your converser and set the domain you will be working in. the next question you will ask is "Who is it for?", is it for Doctors that need assistance during their work or patients that want something to refer to when they need medical knowledge?

Answering this will determine the audience for your converser and it is best to specify as much as possible by answering additional questions like "What age range will they be in", "What profession do they have?" etc, (read online papers for how to define your audience for a software/chatbot product and add a line that refers to it so people can read further on how to define an audience. ) Answering these questions will help you define what your target audience looks like, which in turn defines how your converser must interact with them. In the case of Ask-Afya, We asked three main questions. "Who will use it?", "In what age range" and "what type of language skills do they need", and "do they have to be a medical professional or just patients"?And used our purpose of making the converse to decide our audience is African middle aged users with little to no medical knowledge. Knowing your audience means you know the type of people conversating with your converser and will help you define what your converser must be able to do.

### The storyboard and the two conversers

Ask-Afya is a cardiovascular health converser for the general public. Users give basic health measurements (blood pressure, cholesterol, blood sugar, body-mass index and, if they wish, smoking, drinking and activity) in a form or in chat. Ask-Afya explains where they stand against American Heart Association (AHA) thresholds, answers questions about any one factor and gives general lifestyle advice based on their own results. It also computes a personalised risk age from a logistic-regression model. Before it runs an assessment it checks for three cases its model is not built for: a blood pressure in the hypertensive-emergency range, an age outside 35 to 65, and pregnancy. It is a demonstration project and not a medical device.

The storyboard is a web page with one tab for each part of the converser. We cover five of them for Ask-Afya: the Overview, the Function Flows, the Areas, the Prompts and the Data Sources.

Where Ask-Afya has no function for an ability, we take the example from a second converser: the AI Career Coach in Ascendency, the mentorship platform of Because She Can, which connects African women with tech mentors. The coach gives career advice in a widget on the platform. Both conversers split their behaviour into functions with one job each, and a router built on Azure OpenAI function calling chooses the function for each message. Ask-Afya's router can choose several functions for one message, and BSC's chooses exactly one. [CHECK: the model and version used for the routers and for the generation calls in both conversers (BSC's documentation names gpt-5-nano), the provider, and the main software and versions.]

### Conversations, functions and abilities

#### What the Overview fixes: audience, states, scope

The Overview starts by fixing the domain: a person's own cardiovascular risk, read against AHA thresholds, with a logistic-regression risk age beside it. Anything else is outside it.

It then names the audience, the general public, through four personas. Ken wants honest answers without a lecture, Amara is motivated by her family, Kwame wants his priorities in order and Zainab wants reassurance. Each persona has a tone (direct, plain-spoken, pragmatic, and informative without alarm), a risk tier (high, high, middle and low) and two variables to ask about.

The Overview also fixes two conversation states. Before a report exists, a user can ask what Ask-Afya is or give measurements, and a question about results is answered by asking for data first. Once a report exists, the functions that explain it open up, and a new assessment overwrites it.

Its scope lists five things Ask-Afya answers: what it is and how to use it, running a risk assessment, what the overall and per-factor results mean, general definitions of the tracked factors, and practical advice based on the person's own results. Each comes with an example question. The Overview also says how a message is matched: new measurements go to GetRiskAssessment, a question about the result to ExplainRisk, a named factor to ExplainVariable, a request for next steps to GiveAdvice, a greeting or a question about the tool to HowAfyaWorks, and anything unclear to OutOfScope.

Six things are out of scope: diagnosing conditions, recommending medications, naming a doctor or hospital, assessing pregnant users, assessing anyone outside 35 to 65, and anything unrelated to the person's own assessment. A fixed message handles them. It lists what Ask-Afya can do and says it cannot give medical advice.

The disclaimer says Ask-Afya is a demonstration project, not a certified medical device, and has not been clinically validated. It adds that a reading of 180/120 mmHg or higher gets an urgent-care message, and that this does not replace calling emergency services.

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
