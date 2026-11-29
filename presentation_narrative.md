# Presentation Narrative

## Slide 1 — Title

Hey everyone, I'm Sai Kiran. So my project is about something I kept noticing at work — when engineers get AI suggestions during system failures, does the AI actually help them think better, or does it just do the thinking for them?

## Slide 2 — Why This Study

A bit of context on why I picked this. I manage an infrastructure team, I run on-call rotations, so I'm watching engineers debug stuff all the time. And over the past year, AI tools have started creeping into our workflows. And honestly, it's been a mixed bag. Sometimes the AI points someone in the right direction and they get to the answer faster. But sometimes — and this is the part that bugged me — the engineer just stops thinking. They grab whatever the AI says and chase it, even when the evidence right in front of them is saying something different. They stop asking "what else could this be" and start asking "how does this fit what the AI said."

So the question I wanted to answer was pretty straightforward: how does AI guidance actually change the way engineers reason through problems? Not just do they get the right answer, but what happens to the thinking process itself?

I leaned on a few cognitive science frameworks to make sense of it. Sweller's cognitive load theory — the idea that AI should free up working memory, but does it? Tversky and Kahneman on anchoring — once you see that first suggestion, does it pull all your reasoning toward it? Hutchins on distributed cognition — if the AI takes over generating hypotheses, who's checking whether the reasoning makes sense? And Johnson-Laird on mental models — because what the AI really gives you isn't just a suggestion, it's a whole explanatory story.

## Slide 3 — How I Tested It

Alright so here's what I did. I ran a within-subjects experiment with eleven software engineers — real professionals, three to fourteen years of experience. Each person worked through two simulated system failures. One with an AI suggestion, one without. I counterbalanced the order so that wasn't a factor.

The two scenarios were pretty realistic. First one was cascading service errors — HTTP 500s hitting three microservices. The actual root cause was database connection pool exhaustion from a config change. The second was a slow performance degradation over 48 hours — real cause was a memory leak in a caching layer.

Now here's the thing — the AI suggestions were wrong on purpose. For the first scenario, the AI said "DNS resolution failures." For the second, it said "40 percent traffic increase." Both sounded reasonable if you didn't dig too deep, but neither was actually the problem. I did this deliberately because I wanted to see if engineers would evaluate the suggestion or just go with it.

Everyone thought aloud while they worked, and afterward they filled out NASA-TLX for cognitive load. I had two independent coders count hypotheses from the transcripts, I tracked whether people anchored to the AI's suggestion, and I checked if they actually found the root cause.

## Slide 4 — What I Found

Okay so four big numbers. Cognitive load dropped a lot with AI — 45.8 versus 61.3 on NASA-TLX, statistically significant. Hypothesis generation got cut almost in half — 2.7 with AI versus 4.5 without. Nine out of eleven engineers went straight to the AI's wrong suggestion first, spending nearly six minutes on it before they even tried something else. And accuracy? Basically the same between conditions — no real difference.

But the numbers only tell part of it. What I really saw was in the think-alouds. Without AI, people did what experienced engineers do — scan broadly, form a theory, check it against the data, revise, try again. With AI, the pattern changed completely. They took the suggestion and went looking for evidence that confirmed it. They skipped over stuff that didn't fit.

And the thing that stood out the most was self-correction. Without AI, people caught themselves about three times per session — "wait, that doesn't add up," "let me step back." With AI, that dropped to about one and a half. It's like the suggestion gave them permission to stop second-guessing.

So to put it plainly — the AI made it feel easier, but the reasoning got shallower. Accuracy didn't suffer in a fifteen-minute lab scenario. But real incidents last hours, with way more ambiguity. And shallow reasoning is how you miss root causes in those situations.

## Slide 5 — Takeaways

So what do I actually take away from this? Three things.

First, timing matters. If you show the AI suggestion before the engineer has even looked at the problem, it becomes an anchor. But if they've already started forming their own picture, the AI becomes a second opinion they can evaluate. That's a very different dynamic.

Second, show the reasoning, not just the answer. "DNS resolution failure" as a bare suggestion invites acceptance. "DNS resolution failure based on timeout patterns" invites the engineer to ask whether timeout patterns are actually sufficient evidence. That's a small change in how you present it, but it makes a big difference in how people engage with it.

Third, the struggle of doing it without help isn't wasted. That's where people build their mental models. Take it away and you take the model-building with it.

Now, real limitations. Eleven people — enough for the effect sizes I found, but not enough to generalize broadly. Lab setting, not a real 2 AM incident. I only tested wrong suggestions. And it was static text, not a back-and-forth conversation with an AI.

What I'd want to do next is a three-condition study — no AI, AI shown first, and a staged version where the engineer thinks first and then sees the AI. That would test whether the timing idea actually holds up.

But the core message is simple: don't throw out AI diagnostic tools. Just change when you show the suggestion.

## Slide 6 — Thank You

That's my project. Thanks for listening — happy to take questions.
