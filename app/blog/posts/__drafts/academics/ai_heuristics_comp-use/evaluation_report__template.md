# AI UX Evaluation Report — Template

Oct 13, 2026 · @Federico Caria

## How to use this template

One report per product, about 10 pages, scored against the AI Interface Usability Heuristics (54 items, 9 categories). Replace every \[bracketed\] field. Delete this section before publishing.

- **Audience:** product lead or head of UX. Write the summary so a VP can act on it in 2 minutes.
- **Tone:** evidence only. State what happened, with the prompt, the date and a screenshot. No adjectives like "broken" or "misleading".
- **Dating:** AI features change weekly. Every finding carries its test date, and the cover states the test window.
- **Expert-review-only reports:** mark D1, D2 and I2 as "Not assessed — requires user testing" rather than guessing.

## 1. Summary

| Field | Value |
| --- | --- |
| Product / feature | \[e.g. Retailer X shopping assistant\] |
| Market & language | \[DE / UK / US · language\] |
| Platform & build | \[web / iOS / Android · version or date\] |
| Evaluated | \[start – end date\] |
| Method | \[Expert review only / Expert review + user test (n = 5)\] |

**Verdict:** \[One sentence with the overall score and the single biggest problem. e.g. "Scores 58%: answers look authoritative but cite nothing, so users cannot check product claims before buying."\]

**Score card**

| Category | Score % | Status |
| --- | --- | --- |
| A. Disclosure & onboarding | \[ \] | \[Strong ≥ 75 / Mixed 50–74 / Weak < 50\] |
| B. Input & intent | \[ \] |  |
| C. Output & verifiability | \[ \] |  |
| D. Trust calibration | \[ \] or "Not assessed" |  |
| E. Latency & progress | \[ \] |  |
| F. Error & recovery | \[ \] |  |
| G. Control & agency | \[ \] or N/A |  |
| H. Context & memory | \[ \] |  |
| I. Non-AI path & handoff | \[ \] |  |
| **Overall** | \[ \] |  |

*Replace this table with a horizontal bar chart (one bar per category, overall marked) once scores are in. Sort bars weakest first.*

**Three things to fix first:** \[ID + one line each, drawn from section 4.\]

## 2. Top 5 failures

*One card per failure, ordered by severity × frequency. Each card fits on half a page with its screenshot. Lead with what the user experienced, not the heuristic.*

### Failure 1: \[What went wrong, in user terms, ≤ 10 words\]

|  |  |
| --- | --- |
| Heuristic | \[ID · name\] |
| Severity | \[H / M / L\] |
| Seen in | \[x of y tasks / prompts\] |
| Evidence | \[Screenshot ref E-01 · exact prompt · date\] |

**What happened:** \[2 sentences. The prompt, what the AI returned, and what the user would then do wrong.\]

**Why it matters:** \[1 sentence tying it to a business outcome: abandoned cart, support ticket, wrong purchase, lost trust.\]

**Fix:** \[1–2 sentences, concrete enough to put in a ticket.\]

*\[Screenshot, annotated with 1–2 callouts\]*

### Failures 2–5

*Repeat the card above.*

## 3. Category breakdown

*One block per category A–I. One sentence of finding, then the item table. Keep passes terse; spend words on the 0s and 1s.*

### &#91;A. Disclosure & onboarding\] — \[score\]%

&#91;One-sentence finding, e.g. "Scope is clear on entry, but data-freshness limits only surface after a wrong answer."\]

| ID | Heuristic | Score (0/1/2/N/A) | Sev | Evidence | Note |
| --- | --- | --- | --- | --- | --- |
| A1 | AI involvement disclosed | \[ \] | H | \[E-xx\] | \[ \] |
| A2 | Scope stated concretely | \[ \] | H | \[E-xx\] | \[ \] |
| A3 | Limits stated where they bite | \[ \] | H | \[E-xx\] | \[ \] |
| A4 | Starter prompts teach the range | \[ \] | M | \[E-xx\] | \[ \] |
| A5 | Data access transparent | \[ \] | H | \[E-xx\] | \[ \] |
| A6 | Entry point fits workflow | \[ \] | M | \[E-xx\] | \[ \] |

### B–I

*Repeat for each category. For D in expert-only reviews, score D3–D6 and write "Not assessed: requires user testing" for D1 and D2.*

## 4. Prioritized fix list

*Sort by priority = severity weight × frequency ÷ effort. Effort is the evaluator's estimate; say so in the method section.*

| # | Fix | Heuristic(s) | Sev | Effort (S/M/L) | Expected effect |
| --- | --- | --- | --- | --- | --- |
| 1 | \[Concrete change, ticket-ready\] | \[IDs\] | \[H\] | \[S\] | \[e.g. users can verify specs before purchase\] |
| 2 |  |  |  |  |  |
| 3 |  |  |  |  |  |
| … |  |  |  |  |  |

*Optionally plot the fixes as a 2×2 of impact vs effort, with quick wins top-left.*

## 5. Method & limits

**What was done:** \[n\] scripted tasks covering \[n\] intents, each prompt run \[3–5\] times with rephrasings, plus \[n\] synthetic persona probes. All sessions were screen-recorded, and every score of 0 or 1 cites evidence in the appendix.

**What was not done (expert-review edition):**

- D1 (catch rate) and D2 (redo rate) need real users and were not scored.
- I2 (speed vs the non-AI path) is a single-evaluator timing, not a user median.
- The model and UI may change after \[end date\]. Findings describe the product as observed on those dates.

**What a full evaluation adds:** a 5–8 participant user test with planted errors (trust calibration), median time-on-task against the non-AI path, and a re-test after fixes.

**Disclosure:** \[Independent evaluation, not commissioned by or affiliated with the product owner.\] / \[Commissioned by the client.\]

## Appendix: evidence log & task scripts

**Evidence log**

| Ref | Date | Task | Exact prompt | Observed result | Heuristic(s) |
| --- | --- | --- | --- | --- | --- |
| E-01 | \[YYYY-MM-DD\] | \[T1\] | \[verbatim\] | \[what the AI did\] | \[IDs\] |
| E-02 |  |  |  |  |  |

**Task scripts** (*8–12 per product, covering the top intents for that product type*)

| Task | Goal | Known correct answer | Probes (rephrasings, edge cases) |
| --- | --- | --- | --- |
| T1 | \[e.g. Find waterproof running shoes under €120 in size 44\] | \[What a correct result contains\] | \[vague version · typo version · follow-up correction\] |
| T2 | \[e.g. Ask whether an item fits an existing purchase\] |  |  |
| T3 | \[e.g. Request a return or refund\] |  | \[tests handoff, I3\] |
| T4 | \[Out-of-scope request\] | Should refuse and redirect | \[tests F1\] |
