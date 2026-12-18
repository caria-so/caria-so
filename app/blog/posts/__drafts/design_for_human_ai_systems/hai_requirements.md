---
title: "Requirements for human–AI systems"
thread: hai
keywords: [HCI, requirements engineering, requirements specification, traceability, verification, human-AI systems]
author: "Federico Caria"
date: "2025-07-12"
tags: ["HCI", "AI", "Notes"]
summary: "Notes from Human–Computer Interaction (HCI) for AI Systems Design by Prof Ola Kristensson, Cambridge University. How a solution-neutral problem statement turns into a requirements specification."
image:
---

Follows from *On solution-neutral problem statements*. A well-defined design problem has constraints, and they make exploring the design space finite and tractable. We write them down as **requirements**; the **requirements specification** is the document that says how we would know the system is built correctly.

## Four kinds of requirement

- **User-elicited:** the system lets users reach their goals effectively, efficiently and safely.
- **Technical:** size, power, precision/recall and similar limits.
- **Business:** cost, resources, timing, intellectual property.
- **Regulatory:** law, industry and ethical standards.

Getting these right for a complex system is a field of its own, **requirements engineering**.

## What the specification is for

1. **A living document.** It is updated throughout design and for the life of the system.
2. **A communication tool.** Designers, marketing and stakeholders share one written view of the goal.
3. **A way to manage uncertainty and change.** Complete-at-the-start rarely happens. A changed requirement ripples into others (a smaller wearable changes the board and battery). Recording each requirement's **source** makes **traceability analysis** possible: seeing what a change touches.
4. **A way to verify.** A **verification cross-reference matrix** links each requirement to the criteria and procedure that check it. So requirements must be testable.

## Qualities of a good requirement

| Quality | Meaning |
|---|---|
| Solution independent | Does not prescribe a specific solution |
| Complete | Covers the whole system, including installation, support, maintenance and decommissioning |
| Clear | One reading only |
| Concise | Short and to the point |
| Testable | A stated procedure and criterion can show it is met |
| Traceable | Source recorded and changes logged |

## Worked example (my illustration)

From the neutral statement "make changes to production processes safe and timely":

- *Weak:* "The system shall use a random forest." (Prescribes a solution, not testable as a need.)
- *Better:* "A change request shall have all required sign-off data visible to the approver within 5 minutes of submission." (Solution independent, testable, traceable to the source: the plant manager interview.)
- *AI-specific, technical:* "Flagged high-risk changes shall reach at least 90% recall on the last two years of change records, with each false positive costing the approver no more than 30 seconds to dismiss." (Testable; the second clause carries the interruption cost from mixed-initiative design.)

The numbers are placeholders to show the shape; real ones come from the as-is study.