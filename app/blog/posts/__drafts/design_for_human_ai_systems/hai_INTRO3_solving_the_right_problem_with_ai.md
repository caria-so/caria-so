---
title: "Solving the right problem with AI"
thread: hai
keywords: [HCI, AI adoption, legacy systems, task clarification, user research, problem statements, solution-neutral, design fixation]
author: "Federico Caria"
date: "2025-07-12"
tags: ["HCI", "AI", "Notes"]
summary: "Notes from Human–Computer Interaction (HCI) for AI Systems Design by Prof Ola Kristensson, Cambridge University. What to do when a company that predates LLMs wants to adopt AI: understand the problem before choosing a solution."
image:
---

Committing to a solution before modelling the problem is an architectural failure, and in human–AI systems it is the commonest one. If time allows, force divergence first. Most shortcomings of human–AI interaction trace back to a problem that was not understood well, not to the model.

## Understanding problems
È rinomato quanto capire veramente un problema sia difficile, e che di conseguenza molte organizzazioni falliscono. Research conducted by Harward (see [To Solve a Tough Problem, Reframe It](https://hbr.org/2024/01/to-solve-a-tough-problem-reframe-it)) and others shows that leaders and their teams devote too little effort to examining and defining problems before trying to solve them. A study by Paul Nutt of Ohio State University, for example, looked at 350 decision-making processes at medium to large companies and found that more than half failed to achieve desired results, often because perceived time pressure caused people to pay insufficient attention to examining problems from all angles and exploring their complexities. By jumping immediately into problem-solving, teams limit their ability to design innovative and durable solutions.
Solving the wrong problem fails however much AI you add. A problem statement that is already shaped like a solution is the usual way to get there.

**An example of a wrong problem:**
> "Design a decision-making support system for change management in manufacturing environments. Replace the system deployed last year. It must use random forests and explain decisions to the user by plotting posterior probabilities in relation to each decision."

This formulation is not ideal. It prescribes the technique (random forests), the explanation form (posterior plots) and the shape of the answer (a replacement system). That invites design fixation and bias and blocks abstraction and exploration. Notice a quieter problem too: *"replace the system deployed last year"* is a symptom. Why did last year's system fail or go unused? That answer is worth more than the choice of algorithm.

### Solution-neutral problem statements
A useful technique is to derive a **solution-neutral problem statement** by **successive abstraction**: each new statement is more general, so it admits a wider range of solutions. La soluzione ricalca un po' i five whys, per intenderci, la regola è di astrarre sempre di piú fino a raggiungere lo statement che non da piû room to abstraction. 

For the example above:

1. *As given.* Replace last year's system with a random-forest classifier that plots posterior probabilities.
2. *Drop the technique and the explanation form.* Build a decision-support system for change management in manufacturing.
3. *Drop "system" and "replace".* Help the people who decide on changes in manufacturing make those decisions well.
4. *State the outcome.* Make changes to production processes safe and timely.

**Test for stopping.** At each level, ask whether a non-software or non-AI answer (a checklist, a process change, better data access) would still fit. When it fits, the statement is solution-neutral enough. If you drift so far that you are changing the goal rather than widening the solutions, step back down one level.

Hand-off: the neutral statement then gets constraints and becomes a requirements specification. See the companion note, *Requirements for human–AI systems*.


I'm experimenting with an autonomous academic research system (see [ip-beta]()). There's also a human in the loop programmed but the human isn't fun. From a full automation perspective, the design involves a series of metrics and a manager that consumes those values combined with graph reads in order to take decisions on next steps. Since I've set myself the challenge of relying on generative AI only when it's absolutely necessary, (see [Generative AI as raw energy]()) the project evolved as all-harness design. When should literature review end? When should experimental phase kicks in? How to figure out we are facing a bottleneck and how to recover? The first two questions are easy, the third is not. When solving a research problem, the worst unexpected things can happen. A puzzle might fail because of using a flawed theory or combination of theories, an unsuitable method, etc. In some cases, it might even be the case that a research problem needs to be reformulated. Here I want to talk about that and see if my thoughts make sense. 

# Problem statement
First off, let me tell that a look at the research problems we face only reminds us of Socrates' motto, I know that I know nothing. Anyway. Wiipedia has a list or fresearch problems to start from. 

• Progressive abstraction
• 5 whys
• Invert the problem: Turn a negative statement into a positive challenge (e.g., viewing a limitation as a creative constraint or resource).
• Apply TRIZ / Worst-Result thinking: Plan for the opposite outcome by asking, "What actions would guarantee that we fail?" and then doing the reverse.
• Shift from problem-focused to solution-focused questions: Trade questions like "Who caused this or why are we failing?" for "What resources do we have and what is the very first step?".


