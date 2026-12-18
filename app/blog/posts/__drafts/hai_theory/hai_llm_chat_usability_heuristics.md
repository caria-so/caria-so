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

Una proposta di 54 heuristics in 9 categories score whether people succeed with an AI feature, not whether the model is accurate. Each heuristic must be checked against observed sessions or production logs where possible, and expert inspection only when no evidence exists.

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

## I. Integration with the non-AI path & handoff

The AI should be a faster path, never the only path. These items compare it against doing the task without it.

| ID | Heuristic | Pass if | Sev |
| --- | --- | --- | --- |
| I1 | Non-AI path remains | Every task the AI handles can still be done through conventional UI | H |
| I2 | AI is faster than the alternative | Median time-on-task with AI is lower than without, measured on the same tasks | H |
| I3 | Human handoff exists where stakes require it | Support, sales, or regulated flows offer escalation to a person, with the transcript carried over | H |
| I4 | Handoff preserves context | The user does not repeat themselves after escalation or after switching to manual UI | M |
| I5 | AI output matches product conventions | Terminology, units, and formats match the rest of the product | L |
| I6 | Opt-out is respected | Users who dismiss or disable the AI are not re-prompted on every visit | M |

## Scoring sheet

Fill one sheet per product evaluated. Weighted max assumes all six items apply; subtract N/A items' 2 × weight.

| Category | Weighted max | Points earned | Score % | Top failure (ID + evidence) |
| --- | --- | --- | --- | --- |
| A. Disclosure & onboarding | 32 |  |  |  |
| B. Input & intent | 24 |  |  |  |
| C. Output & verifiability | 28 |  |  |  |
| D. Trust calibration | 32 |  |  |  |
| E. Latency & progress | 24 |  |  |  |
| F. Error & recovery | 28 |  |  |  |
| G. Control & agency | 30 |  |  |  |
| H. Context & memory | 30 |  |  |  |
| I. Non-AI path & handoff | 28 |  |  |  |
| **Overall (mean of %)** |  |  |  |  |

## Open questions

- [ ] D1 (≥ 60% catch rate) and D2 (< 20% redo rate) are placeholders. Calibrate them on the first 5 audits.
- [ ] Should weights vary by product type? Agentic features may need G at ×1.5.
- [ ] Voice and multimodal interfaces are not covered. Add a category or a separate checklist?
- [ ] Inter-rater reliability: have two evaluators score the same product independently and target ≥ 0.7 agreement before publishing benchmark data.
- [ ] Which items to publish openly as marketing, and which to keep as paid method (planted-error protocol, thresholds)?
