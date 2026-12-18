---
title: "Ease of what?"
thread: hai
keywords: [HCI, usability, information seeking, information behaviour, artificial intelligence]
author: "Federico Caria"
date: "2025-07-12"
tags: ["HCI", "AI", "Notes"]
summary: "Ease of use was the right target for checkout flows. For tools people use to find things out and think, I'm no longer sure what it is we are supposed to make easy."
image:
---

Jakob Nielsen published this interesting piece [76 open research questions in AI usability](https://jakobnielsenphd.substack.com/p/ai-ux-research). I searched the page for *easiness*. Zero hits. For a list written by the person most associated with the word. That absence says something, and I have been turning it over since.

## Where ease came from

Ease of use is older than the web. It grew out of office systems and ergonomics in the 1980s, and Davis's Technology Acceptance Model made "perceived ease of use" one of the two things that predict whether people adopt a system [1]. E-commerce did not invent it. What e-commerce did was make it nearly the only value, for a good reason: in a checkout, every extra second and every extra field costs sales. I spent years measuring that, and I still think it was the right thing to measure there. The user knows what they want. The job is to get out of the way.

## Mumbling the different kind of users

I remember walking down Rambla de Cataluña back in 2018. I had just joined the [Baymard Institute](https://baymard.com/) after four years of research focused on measugin usability of scientific publishing tools. I was pondering, in light of ecommerce guidelines, how different the model of person I was about to work with was. Not to get philosophical, but where one person's satisfaction depends on how quickly they complete a journey, another's satisfaction is tied to the quality of the journey itself. A *quality of use* that I believed was to be found less in the basic functions—access, search, comparison, etc.—that most people already took for granted at the time, but in serendipitous events, chaining, and the reuse of that information. Consumers vs Scientists different beasts, I could postpone writing this complicated piece until nowwadays.

### Information consumer

Looks like those personas are converging in nowadays landscape, while the shoes buyer role it is believed to be outsourced to perosnal agents. 

- **They often can't say what they need.** Taylor described needs that start as a vague unease long before they become a question you could type [2]. Belkin called it an anomalous state of knowledge: you are asked to specify exactly the thing you don't know [3].
- **Their question changes as they go.** Bates called it berrypicking: you gather a bit here, a bit there, and each piece shifts what you look for next [4]. There is no single query and no single answer.
- **Feeling lost is part of it.** Kuhlthau followed people through real searches and found uncertainty and discomfort early on in almost all of them. It eased only once they had formed a focus of their own [5].
- **Feeling lost is part of it.** .

Marchionini's distinction helps keep this in proportion. Some searches are lookups: a fact, a date, a syntax. Others are for learning or investigating [6]. For a lookup, easy and fast is exactly right. Everything I say below is about the other two.

## What an answer machine does to this

A chat tool collapses the path into an answer. That is its appeal, and often it's a gift. But the path was where the question got better.

One experiment makes this concrete. Stadler and colleagues gave 91 students a science question to research, half with ChatGPT and half with Google. The ChatGPT group reported less mental effort. Their recommendations were also less well argued [7]. Easier and worse, in the same study. It is one study, with students, on one topic, so I take it as a signal and not a law. A survey of 319 knowledge workers points the same way: the more people trusted the tool, the less critical thinking they reported doing [8]. That one is self-report, with the usual limits.

## The complication

It would be easy to conclude that these tools should be harder to use. I don't believe that, and the same literature says why. People take the path of least effort, even when they know a better source exists [9]. That isn't laziness. It is how everyone behaves under time pressure, me included. Adding friction to protect users from themselves is how you get a tool nobody opens.

So the question is narrower than "easy or hard". The interface should be easy. Whether the *thinking* should be made easy is another matter, and our methods don't separate the two. Time on task, completion rate and satisfaction scores all go up when the tool does the thinking for you.

## What I don't know

If not ease, then what do we measure? Some candidates: whether the person can defend the conclusion afterwards, whether they could check it if they wanted to, whether their question at the end is better than the one they started with. I can't yet say which of these holds up, or how to measure any of them cheaply enough for a product team to bother. I suspect the people who studied libraries forty years ago are closer to the answer than we are, and that we stopped reading them when the checkout took over.

That is where I'd like to work next. If you are measuring something along these lines, I would like to hear how.

## References

1. Davis, F. D. (1989). Perceived usefulness, perceived ease of use, and user acceptance of information technology. *MIS Quarterly*, 13(3), 319–340.
2. Taylor, R. S. (1968). Question-negotiation and information seeking in libraries. *College & Research Libraries*, 29(3), 178–194.
3. Belkin, N. J. (1980). Anomalous states of knowledge as a basis for information retrieval. *Canadian Journal of Information Science*, 5, 133–143.
4. Bates, M. J. (1989). The design of browsing and berrypicking techniques for the online search interface. *Online Review*, 13(5), 407–424.
5. Kuhlthau, C. C. (1991). Inside the search process: information seeking from the user's perspective. *Journal of the American Society for Information Science*, 42(5), 361–371.
6. Marchionini, G. (2006). Exploratory search: from finding to understanding. *Communications of the ACM*, 49(4), 41–46.
7. Stadler, M., Bannert, M., & Sailer, M. (2024). Cognitive ease at a cost: LLMs reduce mental effort but compromise depth in student scientific inquiry. *Computers in Human Behavior*, 160, 108386. <https://doi.org/10.1016/j.chb.2024.108386>
8. Lee, H.-P., Sarkar, A., Tankelevitch, L., Drosos, I., Rintel, S., Banks, R., & Wilson, N. (2025). The impact of generative AI on critical thinking. *CHI 2025*. <https://doi.org/10.1145/3706598.3713778>
9. Zipf, G. K. (1949). *Human Behavior and the Principle of Least Effort*. Addison-Wesley. For the library version, Mann, T. (1993). *Library Research Models*. Oxford University Press.