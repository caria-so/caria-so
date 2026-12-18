---
title: "Quality-checking evaluation data, and what carries over to agents"
thread: ecommerce
keywords: [ux research, heuristic evaluation, data quality, agentic ai, usability]
author: "Federico Caria"
date: "2026-11-23"
tags:
summary: "For years I quality-checked heuristic evaluations run across hundreds of sites at a time. The hard part was never the individual judgments, it was keeping the same criteria applied the same way throughout. Now that the evaluator can be an AI agent, the same problem comes back in a different form."
image:
---

For about eight years I worked on evaluating e-commerce user experience at scale, at Baymard Institute. The output is called a *benchmark*, and the method inside it, as Baymard's published methodology says plainly, is **heuristic evaluation**: experts inspecting an interface against a fixed set of criteria and recording where it falls short. Does this site let you check out as a guest? Is the error message next to the field it refers to? Thousands of small judgments, across hundreds of sites in the same niche, all scored against the same scorecard.

## Benchmarking vs Heuristic Evaluation

The distinction matters for what follows:

- **Usability benchmarking** in the strict sense measures participants attempting tasks, and the numbers come from what people actually do.
- **Heuristic evaluation** has *no participants at all*. It's purely *analytical*: an expert reads the interface and applies a criterion.[^1]

### Consistncy issues

Heuristic evaluation has a **known weakness**: evaluators working on the same interface, with the same method, produce substantially different lists of problems. This is the **evaluator effect**,[^2] and it is large: across the studies Hertzum and Jacobsen reviewed, the average agreement between any two evaluators ranged from 5% to 65%. Nielsen's own experiments had found individual evaluators catching somewhere between 20% and 51% of the problems in an interface.[^3] A standard answer is aggregation. In our initial setting, that was not possible. One reviewer sees one site, no second evaluator on site 40. 

---

### How this kind of benchmark is built

You should know this product is one of a kind. Worth a short detour for anyone who hasn't seen one of these from the inside — the shape of the dataset is what creates the problem I'm describing.

<!-- post-section: benchmark-built -->


## Introducing the QA Step 
 
Consistency has to be held down before it happens, by the protocol and by what one check afterwards. Which error dominates changes accordingly.  
Ci sono vari tipi di problemi:

**same criterion was applied the same way on site 2 as on site 61**
**same judgment in 2018 and 2020 means the same thing**
 
The first worry is no longer whether a problem on one site was missed. It's whether the same criterion was applied the same way on site 2 as on site 61, and whether whoever reviewed the data afterwards was checking the substance rather than the spelling. There's a version of this that only shows up once a team exists. For the first stretch I was reviewing on my own, so there was no disagreement between evaluators to measure: whatever variance there was sat inside one head, and I have learned that one can be at odds with oneself as many times as the personalities taking control of a human being abandoning his *center* are (between us, this is what the state of *flow* means in practice)[^5]. 


When other researchers joined the benchmark, that private drift could become disagreement between people, which is at least visible. That is when I pushed to introduce a QA step, and most of what the rest of this post describes was built in response to that moment. So the consistency of the evaluators is a large part of what the data is. I spent a long time on that problem, and I've been thinking about it again lately for a different reason, which I'll come to at the end.

**same judgment in 2018 and 2020 means the same thing**
 



### Some considerations

**Intepretation** is What that description doesn't convey is how much interpretation the review stage actually takes. A guideline is distilled from behaviour observed in a particular scenario, on a limited set of sites, with a limited set of participants. Applying it to hundreds of sites means meeting implementations the original scenario never anticipated: a layout that resolves the underlying problem by a route nobody tested, or one that technically satisfies the wording while reproducing the problem somewhere else.

**Tighting and loosening** A researcher ends up doing two things at once. Applying the criterion strictly, because any loosening of it on one site makes that site incomparable with the others. And at the same time the phenomenology working out what the original scenario actually meant for a case it didn't cover, which is a reinterpretation of the guideline, even when the score recorded at the end is a single value on a seven-point scale. Being strict and revising the criterion are not opposed; in my experience you have to do both on the same site, in the same hour.

That's where the judgment sits: whether a guideline applies at all, whether a partial implementation counts as adhered or neutral, how a site's own context and audience bear on the score. None of it is arbitrary, and none of it is mechanical. Each decision gets made hundreds of times by different people over months. That is the surface quality control has to cover, and it is much larger than the set of things anyone would call a mistake.


## 

I think it has to go this way:
here is to describe the output, judgement, images,  maybe show image, lot of datapoints using excel.



## Correcting data you cannot see

The thing that struck me first was that reviewers were working blind. Someone would read a recorded judgment about, say, a field in a checkout form, and have to decide whether it was right. But the checkout wasn't in front of them. To check it properly they had to open a browser, find the site, navigate to the right page, and get themselves into the same state the original reviewer had been in. For one judgment that's tedious. For a few thousand, it doesn't happen. People start trusting the text in the cell instead.

The fix was not clever: put the screenshot next to the judgment. Once the evidence and the claim are on the same screen, a reviewer can actually review, and the cost of checking one more row drops to almost nothing. Most of what I built after that was in service of this one idea.

I think this generalises beyond heuristic evaluation. Any time you ask someone to verify a recorded observation, the question to ask is how far they have to travel to see what the observation was about. If the answer is "open another application", the verification is mostly theoretical.

## Let the machine catch the boring mistakes

The second problem was what reviewers spent their attention on. Left alone with a large dataset, people fix what they can see easily: typos, formatting, a value in the wrong column. These are real errors, but they're the cheapest ones, and fixing them feels productive enough that the expensive errors never get looked at.

So the boring checks had to stop being a human job. Anything mechanical (a value outside its allowed range, a missing field, two records that contradict each other) can be flagged automatically, and once it's flagged the reviewer's time goes somewhere else. This isn't about speed, although it is faster. It's about what the reviewer is left looking at after the machine has had its turn.

## Inconsistency shows up as a pattern, not as a row

The third thing took me longest to understand. A single wrong judgment is usually harmless. What damages a dataset is a systematic difference: one reviewer reading a criterion slightly more strictly than another, or the same criterion being applied differently to a large shop than to a small one, or a drift between the sites evaluated in spring and those evaluated in autumn.

You can't see any of this by reading rows in order. You see it by slicing: all the judgments on one criterion across every site, or one site across every criterion, or the same criterion across different platforms and different years. Inconsistency is a shape in the aggregate, and it only becomes visible when you can group the data the way the question requires, rather than the way it happens to be stored.

That's less a tooling insight than a reminder of what quality control is for in an analytical method. It isn't there to catch mistakes one at a time. It's there to tell you whether the instrument was behaving the same way throughout.






## And now the evaluator is an agent

Which brings me to why I've been thinking about this again. In the [agentic e-commerce readiness study](https://caria.so/post/usability__ecommerce_readiness_method) I'm running, the evaluator isn't a person. An AI agent reads what retailers publish and decides whether a product meets a buyer's requirements, and I score what it returns.

The problem is the same one, wearing different clothes. In the [first agent run](https://caria.so/post/usability__ecommerce_readiness_agent_run), most of the failures were the agent's own: it recommended products of the wrong kind, said nothing fitted when something did, and didn't mention most of the constraints it was supposed to be checking. Only two failures came from a retailer's page genuinely leaving a fact out. If I'd read those results as a measurement of the retailers, I'd have been measuring my instrument instead.

Everything I'd learned about QA turned out to apply more or less directly. Record where each judgment came from, so it can be checked without leaving the result (this is why the agent has to say which part of the page a fact came from). Separate the errors the instrument makes from the ones in the data, and report the instrument's error rate alongside the results, because if it's high the rest is noise. Write down the rules before the run, so the analysis can't quietly adjust itself to what came out. And look at the results in slices, because an agent that's too strict with one kind of request will show up as a pattern long before any single answer looks wrong.

The interpretative problem transfers too, and it's the part I underestimated. A scored constraint written before the run is the same kind of object as a guideline: distilled from one buyer's request, then applied to catalogues that were never written with it in mind. When an agent meets a product that satisfies a requirement by an unexpected route, something has to decide whether that counts, and in a study that something is me, scoring afterwards. Freezing the rules before the run doesn't remove the interpretation. It just forces it into the open, where it can be written down.

The main difference is that an agent produces confident prose either way. A human reviewer who isn't sure tends to hesitate, or to ask. An agent gives you the same fluent paragraph whether it checked four constraints or two, which puts more weight on the scoring and less on reading the output. That's uncomfortable, but it's not a new kind of problem. It's the old one with the hesitation removed.

## Footnotes & References

[^1]: Nielsen, J. and Molich, R. (1990). Heuristic evaluation of user interfaces. *Proceedings of ACM CHI '90*, 249–256.
[^2]: Hertzum, M. and Jacobsen, N. E. (2001). The evaluator effect: a chilling fact about usability evaluation methods. *International Journal of Human-Computer Interaction* 13(4), 421–443. The metric usually reported is *any-2 agreement*: of the problems found by two evaluators, the share found by both.
[^3]: Nielsen and Molich (1990); see also Nielsen, J. (1992). Finding usability problems through heuristic evaluation. *Proceedings of ACM CHI '92*, 373–380.
[^4]: Nielsen recommends three to five evaluators, each inspecting the interface alone before the results are aggregated, since beyond five the added findings rarely justify the cost.
[^5]: Statistically these are different quantities: agreement between evaluators is inter-rater reliability, agreement of one evaluator with themselves over time is intra-rater reliability. Both are usually reported as a kappa coefficient, which discounts the agreement you would expect by chance.







#### Two phases, and the drift

The box describes the methodology as it stands today. It wasn't always like that, at least not while I owned the benchmark. The numbers stayed more or less the same; what changed was the reasoning behind the scoring, and the tools. That part is worth a little more detail.

##### 1. The ergonomics of the mind

When I joined Baymard, the benchmark was promising but had no owner. My boss and I agreed early on that in this kind of environment there isn't much room for creativity. Some things work the way they work for ergonomic reasons: the cognitive apparatus is no less physical than the digestive one. There is a minimum level of function that has to be respected, and below it the experience simply breaks. A knee bends in a small and finite number of ways, and the mind doesn't have many more available to it during something as dull as a financial transaction.

So the benchmark took this shape:

- **Component-based.** The unit of evaluation is the component, not the page and not the sector.
- **Content-agnostic.** How a component behaves is judged independently of what is being sold through it.
- **Minimal requirements.** A small, finite set of things that have to hold for the component to work at all.
- **Strict evaluation.** The same requirement applied the same way everywhere, with no allowance for context.

That is how I built it for the first three years or so, and it worked. Traffic grew, the company grew, other researchers joined the benchmarking thread. What management was aiming at then was a comprehensive map of interaction patterns by component: not by page, not by industry. It went differently.

##### 2. The illusion of content

Clients wanted images, and preferably images from their own sector. They asked explicitly for the material to be organised by industry, which meant giving up the principle that a dropdown works the same way whether you are selling perfume or electronics. From that point on, that principle had to be treated as a naive idea rather than as the foundation of the method.

- **Industry-based.** A smaller number of sites, grouped by sector.
- **Content-heavy.** A large share of the work goes into capturing images.
- **Multiplying requirements.** Requirements grow with the sectors, and there is no natural end to either.
- **Looser evaluation.** Scores end up side by side that no longer measure quite the same thing, because what the requirement means now depends on the industry it was written for.

I understand why it went that way. Clients recognise their own sector, and a screenshot from a competitor is easier to act on than an abstract statement about a component. But the two shapes answer different questions, and only the first one supports the claim that site 40 and site 400 were measured with the same instrument.
