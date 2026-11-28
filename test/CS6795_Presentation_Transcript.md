# Presentation Transcript (~5 minutes)

---

**[Slide 1 — Title]** (~10 sec)

Hi, I am Sai Kiran Akula. My project investigates how AI-generated diagnostic guidance affects the way engineers reason through system failures.

---

**[Slide 2 — Research Question]** (~35 sec)

I manage an infrastructure engineering team and run on-call rotations. Over the past year, AI diagnostic tools have started showing up in our workflows. Sometimes the AI suggestion helps — the engineer checks the evidence, confirms it, and moves faster. But other times I have noticed something different. The engineer locks onto the AI suggestion and stops generating their own hypotheses. They stop asking "what else could this be" and start asking "how does this fit what the AI said."

That observation is what motivated this study. The research question is: does AI diagnostic guidance improve reasoning during troubleshooting, or does it narrow it?

---

**[Slide 3 — Cognitive Science Framing]** (~30 sec)

I am drawing on three frameworks. Cognitive load theory predicts the AI should reduce the mental effort of scanning logs and dashboards — freeing working memory for deeper reasoning. The anchoring heuristic predicts that even a wrong suggestion will pull reasoning toward it. And distributed cognition asks: when the AI takes over hypothesis generation, who picks up the metacognitive monitoring — the "wait, does this actually make sense" checks? That question turned out to be central to what I found.

---

**[Slide 4 — Study Design]** (~25 sec)

I ran a within-subjects experiment with eleven professional software engineers, ranging from three to fourteen years of experience. Each participant worked through two simulated distributed-system failures — one unassisted and one with an AI diagnostic suggestion shown alongside the evidence. The AI suggestions were deliberately wrong. Plausible, but incorrect. I wanted to see whether engineers would evaluate the suggestion against the evidence or just take it as a starting point.

---

**[Slide 5 — Scenarios]** (~25 sec)

Scenario A showed cascading HTTP 500 errors across three services. The real cause was database connection pool exhaustion. The AI suggested DNS resolution failures. Scenario B showed gradual performance degradation over 48 hours. The real cause was a memory leak in a caching layer. The AI suggested a traffic increase. Both suggestions were reasonable on the surface — but did not hold up if you checked the evidence carefully.

---

**[Slide 6 — Cognitive Load Results]** (~25 sec)

AI guidance reduced perceived cognitive load substantially. The NASA-TLX composite dropped from 61.3 to 45.8 — that is a large effect, Cohen's d of 1.11. The biggest drops were in mental demand and effort — the dimensions tied to active search and deliberation. So the AI did make the task feel easier. The question is whether that translated into better reasoning.

---

**[Slide 7 — Hypothesis Breadth & Anchoring]** (~35 sec)

It did not. Participants generated roughly 40 percent fewer hypotheses with AI guidance — 2.7 versus 4.5 in control. Nine of eleven started the AI condition by pursuing exactly what the AI suggested. On average they spent 5.8 minutes on the AI's cause before considering anything else — that is 39 percent of the session on a wrong trail. Three participants spent over seven minutes.

Diagnostic accuracy was similar across conditions — no significant difference. But the participants who got the right answer in the AI condition mostly got there after abandoning the AI suggestion and pivoting. They succeeded despite the guidance, not because of it.

---

**[Slide 8 — Qualitative Findings]** (~30 sec)

The think-aloud transcripts showed how the reasoning changed. In control, participants did a broad scan, generated hypotheses, checked them against evidence, and revised. With AI guidance, they took the suggestion and went looking for confirmation — not disconfirmation. One participant stayed on the DNS theory for eight minutes before noticing the timeout durations did not match.

The biggest qualitative gap was in self-correction. Control participants caught themselves and stepped back an average of 3.2 times per session. With AI, that dropped to 1.4. The suggestion gave people permission to stop checking their own reasoning.

---

**[Slide 9 — Discussion]** (~30 sec)

The load reduction was real — but the freed capacity did not go toward deeper analysis. Participants just did less. In the distributed cognition framing, the AI took over part of hypothesis generation, but nobody picked up the monitoring function. The AI does not question itself, and the engineers questioned themselves less with an authoritative suggestion on screen. I did not expect 82 percent anchoring among experienced engineers, but only two resisted — both with over twelve years of experience, and both described learning not to trust automated suggestions from past bad experiences.

---

**[Slide 10 — Implications & Limitations]** (~25 sec)

The practical takeaway is about timing. Showing a suggestion before the engineer has done any independent thinking acts as an anchor. But if the engineer forms a working model first, the AI suggestion becomes a second opinion to evaluate. The other lever is transparency — showing the reasoning behind the suggestion, not just the conclusion.

On limitations — eleven participants, lab simulation not real on-call, and I only tested wrong suggestions. A three-condition follow-up with correct and incorrect AI guidance would address these gaps.

---

**[Slide 11 — Conclusion]** (~15 sec)

AI guidance reduced cognitive load, cut hypothesis generation nearly in half, anchored nine of eleven engineers, and suppressed self-correction. The answer is not to stop using these tools — it is to change when and how they are shown so engineers think first and consult second.

Thank you.

---

**Total: ~4 min 45 sec**
