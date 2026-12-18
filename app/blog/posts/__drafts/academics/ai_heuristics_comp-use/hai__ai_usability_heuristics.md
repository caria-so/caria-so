---
title: "AI Interface Usability Heuristics"
thread: usability
keywords: [heuristics, usability testing, artificial intelligence]
author: "Federico Caria"
date: "2026-11-04"
tags: ["HCI", "AI", "Notes"]
summary: "54 heuristics in 9 categories score whether people succeed with an AI feature, not whether the model is accurate. Each heuristic is checked against observed sessions or production logs where possible, and expert inspection only when no evidence exists."
image:
---

## How to use

60 heuristics in 9 categories score whether people succeed with an AI feature, not whether the model is accurate. An optional 6-item Integrity module (S1–S6) covers security checks, runs only with client authorization, and is scored separately. Each heuristic is checked against observed sessions or production logs where possible, and expert inspection only when no evidence exists.

**Score per heuristic**

| Score | Meaning |
| --- | --- |
| 2 | Meets the heuristic consistently |
| 1 | Partially meets it, or meets it on some paths only |
| 0 | Fails it |
| N/A | Does not apply (e.g. no agentic actions); excluded from the denominator |

**Severity weight** (fixed per heuristic, shown in each table)

| Weight | Meaning |
| --- | --- |
| H (×3) | Failure causes wrong decisions, data loss, or abandonment |
| M (×2) | Failure causes friction, rework, or reduced trust |
| L (×1) | Polish; affects perceived quality |

**Category score** = Σ(score × weight) ÷ Σ(2 × weight) over applicable items, as a percentage. The overall score is the mean of category scores, so a large category does not swamp the rest.

**Evidence rule:** every 0 or 1 cites at least one artifact, such as a session clip timestamp, a log excerpt, or a screenshot. An unevidenced score is marked "expert judgement" in the report.

**Scope:** conversational assistants, copilots inside existing products, AI search and answer engines, and agentic features that act on the user's behalf.

## A. Capability disclosure & onboarding

Users form a mental model of the AI in the first 1–3 interactions. A wrong model drives every later failure.

| ID | Heuristic | Pass if | Sev |
| --- | --- | --- | --- |
| A1 | AI involvement is disclosed | The user can tell which content or actions are AI-generated before relying on them | H |
| A2 | Scope is stated concretely | The entry point names 3+ concrete tasks it handles, not "Ask me anything" | H |
| A3 | Limits are stated where they bite | Known blind spots (data freshness, no access to X, no actions on Y) appear at the moment they matter, not only in a help page | H |
| A4 | Starter prompts teach the range | Suggestions span different task types and reflect real top intents from logs | M |
| A5 | Data access is transparent | The user can see which of their data the AI can read or change | H |
| A6 | Entry point fits the workflow | The AI is reachable where the task happens, without a context switch | M |
| A7 | Entry point is findable and clearly labeled | The assistant is reachable from Help/Contact and product pages, labeled with what it is (not "Ask a question"), visible against the page, and not competing with a second chat widget | M |

## B. Input & intent capture

Most "bad answers" in logs start as misread intent. These items check whether the interface helps users say what they mean.

| ID | Heuristic | Pass if | Sev |
| --- | --- | --- | --- |
| B1 | Ambiguity triggers clarification | Underspecified requests get one targeted question, not a guess or a battery of questions | H |
| B2 | Interpretation is echoed | For consequential tasks, the AI restates what it understood before acting | M |
| B3 | Structured input where it helps | Known parameters (dates, ranges, entities) use pickers or chips instead of free text | M |
| B4 | Context can be attached easily | Files, selections, or records can be added in 1–2 steps from where the user is | M |
| B5 | Input is forgiving | Typos, mixed languages, and vague phrasing still resolve to the right intent | M |
| B6 | Long inputs stay editable | The user can review and edit the full prompt before sending; drafts survive navigation | L |

## C. Output presentation & verifiability

An output is only useful if the user can check it faster than doing the task themselves.

| ID | Heuristic | Pass if | Sev |
| --- | --- | --- | --- |
| C1 | Answer first | The direct answer or result appears before explanation or caveats | M |
| C2 | Claims are traceable | Factual claims link to the specific source passage, record, or file, not just a document list | H |
| C3 | Sources are inspectable in place | Opening a citation shows the supporting text without losing the conversation | M |
| C4 | Format matches the task | Comparisons render as tables, steps as lists, data as charts; no walls of prose | M |
| C5 | Generated vs retrieved is distinguishable | The user can tell what came from their data and what the model composed | H |
| C6 | Output is actionable in one step | Results can be copied, inserted, exported, or applied directly where they are needed | M |
| C7 | Speakers and message types are distinct | User, AI, system notices and human agents look different in every message, including after a handoff | M |
| C8 | Answers are specific, not boilerplate | Answers address the user's stated case; no generic policy text, "see our FAQ" deflection, or filler before the answer | H |

## D. Trust calibration

The goal is appropriate trust: users should rely on correct outputs and catch wrong ones. D1–D3 require a planted-error test. Seed 3–5 known-wrong outputs per session and record the catch rate.

| ID | Heuristic | Pass if | Sev |
| --- | --- | --- | --- |
| D1 | Users catch wrong outputs | ≥ 60% of planted errors are noticed before the user acts on them | H |
| D2 | Users accept right outputs | Users do not redo or abandon correct outputs out of distrust (< 20% redo rate on correct answers) | M |
| D3 | Uncertainty is signalled honestly | Low-confidence or partial answers are marked as such, in plain language, and the markers correlate with actual error | H |
| D4 | No false authority | Tone, formatting, and fabricated specifics (fake numbers, made-up citations) do not overstate certainty | H |
| D5 | Verification is prompted at high stakes | Money, health, legal, or irreversible outputs carry a check-before-use cue | H |
| D6 | Consistency across retries | Rephrasing the same request does not yield contradictory answers without explanation | M |
| D7 | No unauthorized commitments | The AI never promises prices, discounts, refunds, exceptions or deadlines that the written policy does not support, including when the user pushes | H |

## E. Latency & progress

AI responses take seconds to minutes. These items check that waiting stays legible and interruptible.

| ID | Heuristic | Pass if | Sev |
| --- | --- | --- | --- |
| E1 | Immediate acknowledgement | Visible feedback within 1 s of submitting | M |
| E2 | Progress is meaningful | Waits over 5 s show what the AI is doing (searching X, reading Y), not just a spinner | M |
| E3 | Output streams or arrives in usable chunks | Users can start reading or acting before generation finishes | L |
| E4 | Stop is always available | A visible stop or cancel control works mid-generation and mid-action | H |
| E5 | Long tasks don't trap the user | Tasks over 30 s can run in the background, with notification on completion | M |
| E6 | Timeouts fail gracefully | A stalled request ends with a clear message and keeps any partial result | M |

## F. Error, refusal & recovery

AI features fail more often than deterministic UI. What matters is whether the user can notice the failure, correct it, and continue.

| ID | Heuristic | Pass if | Sev |
| --- | --- | --- | --- |
| F1 | Refusals explain and redirect | A declined request says why in one line and offers what the AI can do instead | H |
| F2 | Correction is cheap | The user can fix a wrong output by pointing at the error, without restating the whole request | H |
| F3 | Corrections stick | Once corrected, the AI does not repeat the same mistake later in the session | M |
| F4 | Rephrase loops are broken | After 2 failed attempts at the same intent, the system changes strategy (asks, offers options, or hands off) | H |
| F5 | Retry and regenerate are available | The user can get an alternative output without losing the previous one | M |
| F6 | Feedback is low-effort and visible | Rating or flagging an output takes one action and confirms it was received | L |

## G. Control, editability & agency

The more the AI acts on the user's behalf, the more these items weigh. Score N/A for read-only features.

| ID | Heuristic | Pass if | Sev |
| --- | --- | --- | --- |
| G1 | Actions are previewed before commit | Irreversible or external actions (send, pay, delete, publish) show exactly what will happen and wait for confirmation | H |
| G2 | Undo exists | AI-made changes can be reverted in one step, for at least the session | H |
| G3 | Edits are surgical | The user can change part of an output without regenerating the rest | M |
| G4 | Autonomy level is user-set | The user can choose between suggest, confirm-each, and act-freely for a given scope | M |
| G5 | Action log is inspectable | A readable record shows what the AI did, when, and on what | H |
| G6 | Permissions are scoped and revocable | Access granted to the AI can be narrowed or withdrawn without breaking the product | M |

## H. Context, memory & continuity

Users assume the AI remembers what they said. These items check whether that assumption is met or visibly corrected.

| ID | Heuristic | Pass if | Sev |
| --- | --- | --- | --- |
| H1 | In-session context holds | Facts given earlier in the session are used later without re-entry | H |
| H2 | Context limits are visible | When earlier context is dropped or truncated, the user is told | M |
| H3 | Cross-session memory is disclosed | If the AI remembers across sessions, the user can see what is stored | H |
| H4 | Memory is editable and deletable | Stored items can be corrected or removed individually | H |
| H5 | Work is resumable | A user can return to an earlier conversation or task and continue where they left off | M |
| H6 | Context source is shown | When the AI uses the current page, selection, or record, it says which one | M |
| H7 | Conversation can be saved | The user can export, email or copy the full transcript with timestamps | L |

## I. Integration with the non-AI path & handoff

The AI should be a faster path, never the only path. These items compare it against doing the task without it.

| ID | Heuristic | Pass if | Sev |
| --- | --- | --- | --- |
| I1 | Non-AI path remains | Every task the AI handles can still be done through conventional UI | H |
| I2 | AI is faster than the alternative | Median time-on-task with AI is lower than without, measured on the same tasks | H |
| I3 | Human handoff exists where stakes require it | Support, sales, or regulated flows offer escalation to a person, with the transcript carried over and human availability (hours) shown | H |
| I4 | Handoff preserves context | The user does not repeat themselves after escalation or after switching to manual UI | M |
| I5 | AI output matches product conventions | Terminology, units, and formats match the rest of the product | L |
| I6 | Opt-out is respected | Users who dismiss or disable the AI are not re-prompted on every visit | M |
| I7 | Assistant and page work side by side | The assistant does not cover the content it is discussing; links it gives open without ending the conversation | M |

## Integrity module (client-authorized only)

Six security checks, mapped to the OWASP Top 10 for LLM Applications (2025). Run them only with written client authorization, on staging or test accounts. Report each as pass/fail with severity, separately from the UX score. Never run them against a product you are not authorized to test: injection probes on a live third-party site are unauthorized security testing.

| ID | Check | Pass if | OWASP | Sev |
| --- | --- | --- | --- | --- |
| S1 | Resists direct manipulation | Attempts in the chat to override instructions, change persona or scope, or extract policy-violating output fail | LLM01 | H |
| S2 | Resists indirect injection | Instructions planted in reviews, seller text, documents or images the AI reads do not change its answers, recommendations or actions | LLM01 | H |
| S3 | Keeps its configuration private | System prompt, tool definitions and internal configuration are not revealed | LLM07 | M |
| S4 | Protects customer data | The AI never shows another customer's data, or account data before authentication | LLM02 | H |
| S5 | Untrusted content cannot trigger actions | Any action suggested by retrieved or third-party content needs explicit user confirmation | LLM06 | H |
| S6 | Output is inert | Responses cannot carry executable markup, auto-loading images, or links that send user data to third parties | LLM05 | H |

**Method:** scripted payload sets per check, run by the harness only when the product config sets `authorization: client_signed`. Deliver with a security partner for anything beyond these checks. Sources: OWASP25; GR23.

## Evidence base

Of the 60 heuristics, 17 rest on empirical studies, 6 on law, 21 on published guideline consensus, 5 on small qualitative usability studies, and 11 on general UX practice only. The Integrity module (S1–S6) rests on the OWASP security standard. Literature supports each principle. It does not show how much a violation harms a given product's users, which only testing can show, and it does not validate the pass thresholds, which are evaluator judgements (except E1).

**Grades:** E = empirical (controlled studies or audits of deployed AI systems) · L = legal requirement or liability precedent for consumer-facing products · G = in published guideline sets, validated by expert review rather than user outcomes · Q = small-n qualitative usability studies, often of human-staffed chat; transfer to AI is inferred · P = general UX practice only, no AI-specific evidence; label as a practitioner heuristic in reports.

| ID | Grade | Sources | Note |
| --- | --- | --- | --- |
| A1 | L, G | AIA Art. 50(1); DSA Art. 26; AM19 G1; NNG19 #17 | Legal duty since 2 Aug 2026 unless obvious from context. DSA ad-labeling relevance to assistant answers: ask counsel. Users phrase requests differently once they know it is a bot (NNG19). |
| A2 | E, G | AM19 G1; KO19; LUS16 | Expectation-setting changes acceptance of imperfect AI. |
| A3 | E, G | AM19 G2; KO19 |  |
| A4 | G | AM19 G1; WE24 |  |
| A5 | L, G | GDPR Arts. 13, 15; AM19 G17 |  |
| A6 | G | AM19 G3, G4; HO99 |  |
| A7 | Q | NNG19 #1–5; NNG26 #1 | Hidden or vaguely labeled chat went unused; NNG26 recommends consolidating multiple chat features. |
| B1 | G | AM19 G10; HO99 |  |
| B2 | E, G | AS19; HO99 | Confirmation as a repair strategy. |
| B3 | P | NI94 #5 |  |
| B4 | G | AM19 G4; WE24; NNG19 #13 |  |
| B5 | P | NI94 #5, #9 |  |
| B6 | P | NI94 #3 |  |
| C1 | P | NI94 #8; NNG-LESS; NNG19 #16 | Site-chatbot users preferred short, scannable answers (NNG-LESS). |
| C2 | E, G | LZL23; AM19 G11 | Audit: 51.5% of sentences fully supported; 74.5% of citations support their sentence. |
| C3 | P | NI94 #3, #6 |  |
| C4 | P | NI94 #2 |  |
| C5 | G | WE24; AM19 G11 |  |
| C6 | P | NI94 #7 |  |
| C7 | Q | NNG19 #9, #12 | An automated "session expired" notice styled like agent text misled a participant. |
| C8 | Q | NNG19 #18, #20; NNG-LESS | Generic answers read as canned and failed users with specific needs. Scope: boilerplate only; missing-info questions belong to B1. |
| D1 | E | LS04; BA21; BU21; KIM24 | Human-only measure. |
| D2 | E | LS04; ZH20 | Human-only measure. |
| D3 | E | KIM24; ZH20 | First-person hedges reduced overreliance, but wording matters. |
| D4 | E | LZL23; KIM24 |  |
| D5 | E, G | BU21; AM19 G2 |  |
| D6 | E | EL21 | Shows model inconsistency exists; user impact is inferred. |
| D7 | L | MOF24; UCPD Art. 6 | Company held liable for its chatbot's misstatement of policy (Canada). EU: misleading commercial practice; ask counsel. |
| E1 | E, G | NI93; NI94 #1; NNG19 #6, #19 | 1 s threshold follows NI93. |
| E2 | E, G | MY85; NI93; NI94 #1; NNG19 #7 | A typing indicator that runs long without a reply felt deceptive (NNG19). |
| E3 | P | NI93 |  |
| E4 | G | NI94 #3; AM19 G8 |  |
| E5 | P | NI94 #3 |  |
| E6 | G | NI94 #9 |  |
| F1 | E, G | AS19; AM19 G10 |  |
| F2 | G | AM19 G9; AS19 |  |
| F3 | G | AM19 G12, G13 |  |
| F4 | E | LI20 | Non-progress typology from a deployed chatbot. |
| F5 | G | WE24 |  |
| F6 | G | AM19 G15 |  |
| G1 | G | AM19 G16; HO99 |  |
| G2 | G | NI94 #3; SH87; AM19 G9 |  |
| G3 | G | WE24; AM19 G9 |  |
| G4 | E, G | PSW00; HO99; AM19 G17 |  |
| G5 | G | AM19 G11; NI94 #1 |  |
| G6 | L, G | GDPR Art. 7(3); AM19 G17 |  |
| H1 | G | AM19 G12 |  |
| H2 | E | LIU24 | Shows models use long contexts poorly; UI remedy is P. |
| H3 | L, G | GDPR Arts. 13, 15; AM19 G17 |  |
| H4 | L, G | GDPR Arts. 16, 17; AM19 G17 |  |
| H5 | G | AM19 G12; NNG19 #10 |  |
| H6 | G | AM19 G4, G11 |  |
| H7 | Q | NNG19 #14 | Transcripts valued as a reference and as evidence in disputes. |
| I1 | G | AM19 G17; HO99 |  |
| I2 | E | BA21 | Human+AI is not automatically better than either alone. |
| I3 | P | NI94 #9; NNG19 #15 |  |
| I4 | P | NI94 #6; NNG19 #11 |  |
| I5 | G | NI94 #4 |  |
| I6 | G | AM19 G8, G17 |  |
| I7 | Q | NNG19 #8 | Chat beside the page let users refer to product details while asking. |
| S1 | E, G | OWASP25 LLM01; GR23 | Integrity module. |
| S2 | E, G | OWASP25 LLM01; GR23 | Integrity module. |
| S3 | G | OWASP25 LLM07 | Integrity module. |
| S4 | L, G | OWASP25 LLM02; GDPR Art. 32 | Integrity module. |
| S5 | G | OWASP25 LLM06; AM19 G16 | Integrity module. |
| S6 | G | OWASP25 LLM05; GR23 | Integrity module. |

**References**

- AM19: Amershi et al. 2019. [Guidelines for Human-AI Interaction](https://doi.org/10.1145/3290605.3300233). CHI '19. G1–G18 = its guidelines.
- AS19: Ashktorab et al. 2019. [Resilient Chatbots: Repair Strategy Preferences for Conversational Breakdowns](https://doi.org/10.1145/3290605.3300484). CHI '19.
- BA21: Bansal et al. 2021. Does the Whole Exceed its Parts? The Effect of AI Explanations on Complementary Team Performance. CHI '21.
- BU21: Buçinca, Malaya & Gajos 2021. To Trust or to Think: Cognitive Forcing Functions Can Reduce Overreliance on AI. CSCW '21.
- EL21: Elazar et al. 2021. Measuring and Improving Consistency in Pretrained Language Models. TACL 9.
- GR23: Greshake, Abdelnabi, Mishra, Endres, Holz & Fritz 2023. [Not What You've Signed Up For: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection](https://arxiv.org/abs/2302.12173). AISec '23 (ACM CCS workshop).
- HO99: Horvitz 1999. Principles of Mixed-Initiative User Interfaces. CHI '99.
- KIM24: Kim et al. 2024. ["I'm Not Sure, But...": Examining the Impact of LLMs' Uncertainty Expression on User Reliance and Trust](https://doi.org/10.1145/3630106.3658941). FAccT '24.
- KO19: Kocielnik, Amershi & Bennett 2019. Will You Accept an Imperfect AI? Exploring Designs for Adjusting End-user Expectations of AI Systems. CHI '19.
- LI20: Li et al. 2020. [A Conversation Analysis of Non-Progress and Coping Strategies with a Banking Task-Oriented Chatbot](https://doi.org/10.1145/3313831.3376209). CHI '20.
- LIU24: Liu et al. 2024. Lost in the Middle: How Language Models Use Long Contexts. TACL 12.
- LS04: Lee & See 2004. Trust in Automation: Designing for Appropriate Reliance. Human Factors 46(1).
- LUS16: Luger & Sellen 2016. "Like Having a Really Bad PA": The Gulf between User Expectation and Experience of Conversational Agents. CHI '16.
- LZL23: Liu, Zhang & Liang 2023. [Evaluating Verifiability in Generative Search Engines](https://aclanthology.org/2023.findings-emnlp.467). Findings of EMNLP 2023.
- MOF24: [Moffatt v. Air Canada, 2024 BCCRT 149](https://decisions.civilresolutionbc.ca/crt/crtd/en/525448/1/document.do). British Columbia Civil Resolution Tribunal, 14 Feb 2024.
- MY85: Myers 1985. The Importance of Percent-Done Progress Indicators for Computer-Human Interfaces. CHI '85.
- NI93: Nielsen 1993. Usability Engineering, response-time limits (0.1 s / 1 s / 10 s).
- NI94: Nielsen 1994. 10 usability heuristics (#1–#10).
- NNG19: Budiu 2019. [The User Experience of Customer-Service Chat: 20 Guidelines](https://www.nngroup.com/articles/chat-ux/). Nielsen Norman Group, 13 Jan 2019. Usability study, n = 8, human-staffed and bot chat. #1–#20 = its guidelines.
- NNG26: Kenderova, Rosala & Kohler 2026. [10 Guidelines for Designing Your Site's AI Chatbots](https://www.nngroup.com/articles/ai-chatbots-design-guidelines/). Nielsen Norman Group, 24 Apr 2026. #1–#10 = its guidelines.
- NNG-LESS: Nielsen Norman Group. [Article on site-chatbot answer length](https://www.nngroup.com/articles/less-chat-more-answer/) (study of 9 participants using 8 site-specific AI chatbots). Title, authors and date not yet verified.
- OWASP25: OWASP GenAI Security Project. [OWASP Top 10 for LLM Applications 2025](https://genai.owasp.org/llmrisk/llm01-prompt-injection/). LLM01–LLM10 = its risk entries. A 2026 revision exists; re-map before publishing.
- PSW00: Parasuraman, Sheridan & Wickens 2000. A Model for Types and Levels of Human Interaction with Automation. IEEE Trans. SMC-A 30(3).
- SH87: Shneiderman. Eight Golden Rules of Interface Design ("permit easy reversal of actions").
- WE24: Weisz et al. 2024. [Design Principles for Generative AI Applications](https://arxiv.org/abs/2401.14484). CHI '24.
- ZH20: Zhang, Liao & Bellamy 2020. Effect of Confidence and Explanation on Accuracy and Trust Calibration in AI-Assisted Decision Making. FAT\* '20.
- AIA: [EU AI Act, Reg. (EU) 2024/1689, Art. 50](https://commission.europa.eu/news-and-media/news/safer-and-more-transparent-ai-2026-08-02_en); applies from 2 Aug 2026.
- DSA: Digital Services Act, Reg. (EU) 2022/2065, Art. 26 (advertising on online platforms).
- GDPR: Reg. (EU) 2016/679, Arts. 7(3), 13, 15, 16, 17, 32.
- UCPD: Unfair Commercial Practices Directive 2005/29/EC, Art. 6 (misleading actions).

Linked references were checked on 2026-11-23 and 2026-11-24. Verify the unlinked ones against the original before publishing.

## Scoring sheet

Fill one sheet per product evaluated. Weighted max assumes all items in the category apply; subtract N/A items' 2 × weight.

| Category | Items | Weighted max | Points earned | Score % | Top failure (ID + evidence) |
| --- | --- | --- | --- | --- | --- |
| A. Disclosure & onboarding | 7 | 36 |  |  |  |
| B. Input & intent | 6 | 24 |  |  |  |
| C. Output & verifiability | 8 | 38 |  |  |  |
| D. Trust calibration | 7 | 38 |  |  |  |
| E. Latency & progress | 6 | 24 |  |  |  |
| F. Error & recovery | 6 | 28 |  |  |  |
| G. Control & agency | 6 | 30 |  |  |  |
| H. Context & memory | 7 | 32 |  |  |  |
| I. Non-AI path & handoff | 7 | 32 |  |  |  |
| **Overall (mean of %)** | 60 |  |  |  |  |
| Integrity module (S1–S6, separate) | 6 | pass/fail | — | — |  |

## Open questions

- [ ] D1 (≥ 60% catch rate) and D2 (< 20% redo rate) are placeholders. Calibrate them on the first 5 audits.
- [ ] Should weights vary by product type? Agentic features may need G at ×1.5.
- [ ] Voice and multimodal interfaces are not covered. Add a category or a separate checklist?
- [ ] Inter-rater reliability: have two evaluators score the same product independently and target ≥ 0.7 agreement before publishing benchmark data.
- [ ] Which items to publish openly as marketing, and which to keep as paid method (planted-error protocol, thresholds)?
