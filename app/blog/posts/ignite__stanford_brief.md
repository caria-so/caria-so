---
title: "LLM & Human factor"
thread: ignite
keywords: [hci, xai]
author: "Federico Caria"
date: "2026-07-12"
summary: "Six recommendations by stanford HAI - Human-Centered LLM Strategy"
image:
related_posts:
  - sandbox__anti-syncophancy
  - ignite_generalist_researcher_reads_code
  - sandbox__usability_on_steroids
---
# The Stanford HAI Brief That Barely Mentions LLMs

I read on LinkedIn that the Palantir CEO took heat for admitting enterprise AI isn't really taking off yet—turns out rewriting complex workflows with maximalist "intelligence" layers can double your bill compared to the workers you replaced. Everyone is unhappy. Then this week a brief from [Stanford HAI](https://hai.stanford.edu/) landed: [*Human-Centered LLM Strategy*](https://hai.stanford.edu/industry/human-centered-large-language-models). Reading it, I kept waiting for the section on architectures, training recipes, or benchmark hacking. It never really arrives.

The paper treats model capability as a solved baseline. Technical benchmarks are mentioned only to be dismissed as converging table stakes. What fills the page instead is data provenance, interaction design, real-world evaluation, human-AI delegation, trust decay, and cross-functional accountability. It's a document nominally about language models that ends up discussing almost nothing about language models.

That's the point, apparently. The [authors](https://hai.stanford.edu/industry/human-centered-large-language-models) frame human-centered AI as an operating discipline rather than a model-selection problem. The competitive edge, they argue, has moved up the stack from what the model can do to how well it serves the people using it.

I was reminded of the old software maturity adage: first you make it work, then you make it usable, then you make it meaningful. If benchmarks represent phase one, this report acts like we've already arrived at phase two and are stumbling toward phase three. I'm not sure I buy the timeline—most enterprise AI I see is still struggling with phase one—but the direction feels right.

What lingers is the checklist. Six recommendations, and only one touches the technical pipeline (data audit). The rest are purely human factors: interaction quality, field validation, collaboration design, long-term trust monitoring, and assigned ownership across product/legal/risk teams. The implication is that the hard problems in enterprise AI right now are not technical. They are organizational, ergonomic, and regulatory.

It's a strange kind of relief. If the frontier really has shifted from training compute to human fit, then the bottleneck is no longer who can rent the most GPUs. It's who can design the better loop between a person and a system.

That seems harder, but at least it's a different game.

*Sources:* [Stanford HAI](https://hai.stanford.edu/) and their industry brief on [Human-Centered Large Language Models](https://hai.stanford.edu/industry/human-centered-large-language-models).