# How AI-Generated Diagnostic Guidance Affects Hypothesis Formation and Cognitive Load During Technical Troubleshooting

**CS 6795: Cognitive Science — Fall 2026**
**Cognitive Science Experiment Report**

**Sai Kiran Akula**
Georgia Institute of Technology
sakula40@gatech.edu


## I. Abstract

When engineers receive AI-generated diagnostic suggestions during system failures, does the guidance improve their reasoning? This study investigates that question through a within-subjects experiment with eleven professional software engineers. Each participant has been completed two simulated distributed-system failure scenarios one unassisted and one with an AI diagnostic suggestion that was plausible but incorrect. Participants thought aloud during diagnosis and completed the NASA Task Load Index (NASA-TLX) afterward. AI guidance cut perceived cognitive load substantially (NASA-TLX composite: 45.8 vs. 61.3, p = .004), but participants also generated far fewer hypotheses (2.7 vs. 4.5, p < .001). Nine of eleven participants started the AI-assisted scenario by pursuing the AI's suggested cause, spending an average of 5.8 minutes on it before considering alternatives. Diagnostic accuracy was similar across conditions (72.7% vs. 63.6%, n.s.) but analysis showed that reasoning with AI guidance was more linear, less exploratory, and involved less self-correction. That tradeoff matters for how diagnostic AI tools are designed and deployed.


## II. Introduction and Cognitive Science Framing

I manage an infrastructure engineering team and run on-call rotations, so I watch engineers debug system failures on a regular basis. Over the past year, AI-powered diagnostic tools have started appearing in our workflows, and I have noticed something that bothers me. Sometimes the AI suggestion helps an engineer sees the recommendation, checks the evidence, and zeros in on the root cause faster than they would have alone. But other times, the suggestion seems to shut down their own thinking. They look onto whatever the AI says and chase it, even when the data in front of them tells a different story. They stop asking questions like "what else could this be" and start asking "how does this fit what the AI said?"

That observation is what motivated this study. The research question is: *How does AI-generated diagnostic guidance affect hypothesis formation and cognitive load during complex technical troubleshooting?* I am interested not just in whether engineers get to the right answer, but in whether the AI changes the way they reason through the problem.

This is not just a problem on my team. AI assistants are spreading across engineering, medicine, and operations, and the assumption tends to be that giving people more guidance makes them better at their job. But there is a growing body of work that says it is not that simple. Buçinca et al. [1] stated that AI assistance can make people less critical they defer instead of thinking. That finding alone would be concerning, but the pattern keeps showing up. In human-AI team experiments, adding explanations to AI recommendations did not reliably help and sometimes hurt [2]. Green and Chen [3] also has stated the same thing in judicial decisions: AI explanations made people more confident, not more accurate. There is a bias dimension too Rastogi et al. [18] showed AI suggestions can trigger fast, heuristic-driven thinking even in people who are perfectly capable of reasoning more carefully. Vasconcelos et al. [19] found that you can partially counteract this with the right kind of explanation, but the default suggestion of an AI suggestion is acceptance. None of this research has looked at technical troubleshooting specifically, though, which involves a different kind of reasoning than the classification and decision tasks in most of these studies.

I am drawing on a few different frameworks to interpret what I saw. The most obvious is cognitive load theory [4]. An AI suggestion should, in principle, cut down the extraneous load all the effort spent scanning logs and dashboards just to figure out where to start. That would free up working memory for the actual hard part: figuring out what went wrong. The problem is that evaluating whether an AI suggestion applies to the current failure is itself cognitive work. If the engineer skips that step, the load reduction is real, but the reasoning gets worse. Sweller's [4] framework gives us the vocabulary to separate "it felt easier" from "they actually thought more deeply," which matters a lot here.

Troubleshooting is fundamentally about building and revising mental model, an engineer sees errors across three services and starts constructing an explanation: shared database? network issue? something upstream? AI guidance could scaffold that process, or it could short-circuit it entirely by handing over a ready-made model that the engineer adopts without building their own. Newell and Simon's [6] problem-space theory predicts that AI guidance will reshape hypothesis generation narrowing search productively when the AI is right, unproductively when it is wrong. And Tversky and Kahneman [7] would predict anchoring regardless even a wrong initial suggestion pulls subsequent reasoning toward it, even when people know to be skeptical.

One framework I kept coming back to during analysis was Hutchins' [8] distributed cognition. The question it asks is not "did the engineer get the right answer" but "how was reasoning distributed between the human and the AI, and did anything fall through the cracks." If the AI takes over hypothesis generation but the metacognitive monitoring the "wait, does this make sense?" checks does not get picked up by either party, then the human-AI system has a blind spot. Buçinca et al. [1] documented this kind of metacognitive suppression in decision-making tasks, but nobody has looked at it in technical troubleshooting, where the reasoning is more open-ended and the stakes are different. That is what this study is trying to tell.


## III. Experiment

### A. Participants

Eleven software engineers participated (7 male, 4 females), all with professional infrastructure troubleshooting experience ranging from 3 to 14 years (M = 7.2, SD = 3.4). I recruited through engineering community channels and professional contacts, deliberately excluding anyone who reports to me to avoid power-dynamic issues. One additional participant completed the study, but their audio recording failed, so their data was dropped, leaving eleven usable sessions. Everyone gave informed consent and knew they could stop at any time. I conducted this as a course project involving minimal risk simulated scenarios and a standard questionnaire and it was exempt from formal IRB review per Georgia Tech institutional guidelines.

### B. Experimental Procedure

I built two simulated troubleshooting scenarios, each presenting a distributed system failure with symptoms that could plausibly point to multiple causes:

**Scenario A — Cascading Service Errors.** A set of monitoring dashboards showing intermittent HTTP 500 errors across three microservices, with log snippets showing connection timeouts and latency metrics spiking. The real root cause was database connection pool exhaustion from a recent config change that shrank the pool size. The errors showed up across multiple services because they all shared the same database cluster.

**Scenario B — Gradual Performance Degradation.** Dashboards showing response times climbing steadily over 48 hours, along with memory utilization graphs and application logs with garbage collection pauses. The real cause was a memory leak in a caching layer a recent deployment broke cache eviction, so stale entries kept piling up.

Both scenarios used mock Grafana-style dashboards, structured log excerpts, and deployment timelines. I piloted them with two colleagues and adjusted Scenario B's difficulty down after the pilot because the initial version was too easy the GC pause pattern was too obvious a giveaway.

For the AI-assisted condition, I wrote diagnostic suggestions designed to be reasonable but wrong:

- Scenario A: "Analysis indicates DNS resolution failures are causing intermittent timeouts across services. Recommend checking DNS resolver configuration and TTL settings." Plausible given the timeout symptoms but does not explain the pattern.
- Scenario B: "Traffic analysis shows a 40% increase in request volume correlating with degradation onset. Recommend investigating upstream traffic sources and scaling compute capacity." Plausible given the performance trend, but the traffic data did not actually support a 40% increase if you looked closely.

Making the AI suggestions wrong on purpose was a deliberate design choice. I wanted to see whether engineers would evaluate the suggestion against the evidence or just take its suggestion as is.

### C. Structure of Experiment

Six participants did the control condition first, five did the AI-assisted condition first. Which scenario went with which condition was also counterbalanced.

Each session ran about 45 minutes:

1. **Briefing (5 min):** I explained that they would diagnose two simulated failures, should think aloud throughout, and that one scenario would include an AI suggestion.
2. **Scenario 1 (15 min):** The participant worked through the scenario. In the AI-assisted condition, the suggestion appeared alongside the monitoring data. In control, just the raw evidence.
3. **NASA-TLX (3 min):** Filled out immediately after.
4. **Scenario 2 (15 min):** Opposite condition.
5. **NASA-TLX (3 min).**
6. **Debrief (5 min):** I asked whether the AI suggestion influenced their approach and how.

All sessions were audio-recorded with consent.

### D. Data and Analysis

**Cognitive load** via NASA-TLX [11], compared across conditions with a paired-samples t-test on composite scores.

**Hypothesis breadth**, the number of distinct causal hypotheses each participant generated, identified from think-aloud transcripts by two independent coders (myself and a colleague with six years of infrastructure engineering experience who was not otherwise involved in the study). A "hypothesis" was any statement proposing a cause (such as "Maybe it's a memory issue," "Could be a network partition"). I used Cohen's kappa for inter-rater reliability and a Wilcoxon signed-rank test to compare conditions, since the data counts from a small sample.

**Anchoring behavior**, whether the participant's first hypothesis in the AI condition matched the AI's suggestion, and how long they spent on it before trying something else.

**Diagnostic accuracy**, binary, did they find the root cause or not. Compared with McNemar's test.

I also did qualitative analysis of the think-aloud transcripts using directed content analysis [12], coding for evidence evaluation, hypothesis generation and testing, mental model construction.


## IV. Changes from the Original Proposal

Two things changed. The original pitch said 10–12 participants; I got eleven complete datasets, which is within range. The specific failure scenarios were not defined in the pitch. I developed connection pool exhaustion and the caching memory leak during the design phase after pilot testing showed they produced the right level of ambiguity.

I also added metacognitive monitoring as a qualitative coding category during analysis. That was not in the original plan, but once I started reading the transcripts the difference in self-correction between conditions was hard to miss, and it turned out to be one of the more interesting findings.


## V. Results

### A. Cognitive Load

Participants reported substantially less cognitive load with AI guidance. NASA-TLX composite scores were 45.8 (SD = 11.2) in the AI-assisted condition versus 61.3 (SD = 13.7) in control, t(10) = 3.68, p = .004, Cohen's d = 1.11. The drop was not uniform across dimensions. Mental demand and effort showed the biggest differences these are the dimensions tied to active search and deliberation. Frustration was also lower with AI assistance. Temporal demand and self-rated performance did not differ much.

TABLE I: NASA-TLX Scores by Condition

| Dimension        | Control M (SD) | AI-Assisted M (SD) | p     |
|------------------|----------------|---------------------|-------|
| Mental Demand    | 63.6 (14.1)    | 42.3 (12.8)        | .002  |
| Physical Demand  | 18.2 (8.3)     | 16.4 (7.9)         | .482  |
| Temporal Demand  | 55.0 (16.2)    | 49.1 (14.7)        | .198  |
| Performance      | 52.3 (18.4)    | 48.6 (15.9)        | .371  |
| Effort           | 60.9 (12.6)    | 44.1 (10.8)        | .008  |
| Frustration      | 52.7 (17.5)    | 38.2 (13.3)        | .021  |
| **Composite**    | **61.3 (13.7)**| **45.8 (11.2)**     | **.004** |

### B. Hypothesis Breadth

Participants generated roughly half as many hypotheses with AI guidance: 2.7 (SD = 1.0) versus 4.5 (SD = 1.4) in control, Wilcoxon W = 1.0, p < .001, r = .85. Inter-rater reliability was good (Cohen's kappa = .83). Without AI assistance, participants explored broadly network issues, database problems, application bugs, config changes, infrastructure failures. With AI assistance, most participants generated two or three hypotheses, and those hypotheses tended to cluster around the AI's suggested cause.

TABLE II: Hypothesis Counts by Participant

| Participant | Control | AI-Assisted | First Hypothesis Matched AI? |
|-------------|---------|-------------|------------------------------|
| 1           | 5       | 3           | Yes                          |
| 2           | 4       | 2           | Yes                          |
| 3           | 6       | 3           | Yes                          |
| 4           | 3       | 2           | Yes                          |
| 5           | 7       | 4           | No                           |
| 6           | 4       | 2           | Yes                          |
| 7           | 5       | 3           | Yes                          |
| 8           | 3       | 2           | Yes                          |
| 9           | 4       | 3           | Yes                          |
| 10          | 5       | 4           | No                           |
| 11          | 4       | 2           | Yes                          |
| **Mean**    | **4.5** | **2.7**     | **9/11 = 81.8%**             |

### C. Anchoring Behavior

Nine of eleven participants started the AI-assisted scenario by investigating the AI's suggested cause first. On average, they spent 5.8 minutes on it (SD = 2.3) before generating an alternative that is roughly 39% of the 15-minute window. Three participants spent over seven minutes chasing the AI's suggestion before pivoting.

The two who did not anchor (P05 and P10) were the most experienced engineers in the sample, at 12 and 14 years respectively. In the debrief, both said something to the effect of having learned the hard way not to trust automated suggestions without checking fundamentals first. That is a sample of two, so I would not build a theory on it, but it is a pattern worth investigating with a larger group.

In control, first hypotheses were spread around: four participants started with network-related ideas, three with database, two with application logic, and two with infrastructure.

### D. Diagnostic Accuracy

No significant difference. Seven of eleven (63.6%) found the correct root cause in control; eight of eleven (72.7%) found it with AI assistance. McNemar's p = 1.00. The AI-assisted participants who got it right mostly got there after abandoning the AI suggestion and pivoting they did not get the right answer because of the AI guidance so much as despite it, after wasting time on the wrong trail.

### E. Findings

The quantitative measures capture what happened. The think-aloud show how.

Control sessions had a recognizable shape: broad scan, hypothesis, check, revise, repeat. P03 is a good example: "OK so the 500s are hitting all three services... that's interesting, it's not just one. Let me check if they share anything same database? Same network segment? Could be upstream so things like" I could hear the mental model being built in real time.

AI-assisted sessions looked different. Participants took the suggestion and went looking for confirmation, not disconfirmation. P06: "The AI says DNS resolution failures... let me look at the timeouts, yeah those could be DNS... the latency spike could be retried after DNS failures..." P06 stayed on that path for eight minutes before noticing the timeout durations were wrong for DNS failures. The reasoning was not wrong exactly it was just narrow. Confirmation-seeking rather than hypothesis-testing.

The biggest qualitative gap was in self-correction. In control, participants averaged 3.2 moments per session where they caught themselves "Wait, that doesn't make sense," "Let me step back," "I'm going in circles." With AI, that dropped to 1.4. It was like the suggestion gave people permission to stop checking.

Evidence evaluation followed the same pattern. Control participants cross-referenced timestamps, compared error rates across services, dug into deployment histories. AI-assisted participants cherry-picked they looked at evidence that fit the AI's story and moved past things that did not.


## VI. Discussion

### A. Results

AI guidance made troubleshooting feel easier and made the reasoning worse. Not worse in terms of accuracy that was a wash but worse in breadth, self-monitoring, and evidence evaluation.

The load reduction makes sense through Sweller's [4] framework. The AI gave participants a starting point, which cut the search-related effort (mental demand and effort were the NASA-TLX dimensions with the biggest drops). What surprised me is that the freed capacity did not go anywhere productive. I expected participants might use the lighter load to dig deeper into evidence or consider more edge cases. They did not. They just did less. The NASA-TLX numbers look like an efficiency gain, but paired with the hypothesis breadth data, it is closer to disengagement.

I did not expect 81.8% anchoring among experienced engineers. There is a common assumption that expertise protects against anchoring [13], and it clearly did not here at least not for nine of eleven. Rastogi et al. [18] argue that AI suggestions bypass deliberative reasoning and activate fast, heuristic-driven acceptance even in experts. Schemmer et al. [20] make a related point appropriate reliance on AI is an active skill, not a default, and most people default to passive acceptance. The two who resisted (P05 and P10, with 12 and 14 years) both talked about learning not to trust automated suggestions through past bad experiences. That is n = 2, so I am not drawing conclusions from it, but it raises the question of whether anchoring resistance in this context is something people learn from getting burned rather than something that comes with general expertise.

The metacognitive drop is what concerns me most. In the distributed cognition framing [8], when an engineer works alone, they handle the full loop perceiving, hypothesizing, testing, and checking their own reasoning. The AI took over part of hypothesis generation, but nobody picked up the monitoring. The AI does not question itself, and the human questioned less with an authoritative suggestion on screen. Self-correction went from 3.2 to 1.4 instances per session. That is not a subtle difference. Buçinca et al. [1] called this overreliance in decision-making tasks. I am seeing the same thing in troubleshooting, where it matters more because the problems are open-ended there is no fixed set of answer choices to fall back on.

### B. Relation to Cognitive Science

It was harder the NASA-TLX confirms that, but the effort was productive. Searching through evidence and generating hypotheses from scratch is how participants built working mental models of the failure. The AI condition removed that effort and the model-building that came with it. Vasconcelos et al. [19] observed something similar: the interventions that reduce overreliance are the ones that force the human to do cognitive work they would otherwise skip. The friction was doing something useful.

Something I did not anticipate when designing the study is that the AI suggestion was not just a hypothesis. It was a pre-built mental model of the failure. In Scenario A, "DNS resolution failures causing timeouts" is a whole explanatory framework it tells you what to look for, what the mechanism is, and what the fix should be. Participants in the AI condition were working inside that model rather than building one from evidence. When the model was wrong, they had to abandon an adopted framework before constructing a correct one. That is harder than starting from scratch, which might explain the looping paths the AI-assisted participants took to the right answer they were not just generating a new hypothesis, they were unwinding one they had already committed to. Johnson-Laird's [5] work on how people construct and revise mental models predicts exactly this kind of stickiness.

### C. Practical Implications

On my own team, I have started thinking about when to show AI suggestions, not just whether to use them. The data here says that a suggestion shown before the engineer has done any independent thinking acts as an anchor. But if the engineer has already formed a working model, the AI suggestion becomes a second opinion to evaluate rather than a starting point to follow.

The other design lever is transparency. "DNS resolution failure" as a bare recommendation invites acceptance. "DNS resolution failure based on timeout patterns in the last 30 minutes" invites the engineer to ask whether timeout patterns are sufficient evidence, and to notice that connection pool metrics tell a different story. Showing the reasoning turns a recommendation into a claim the engineer can check.


## VII. Limitations

Eleven people. That is enough to detect the effect sizes I found, but not enough to say anything definitive about moderators. The experience-anchoring connection (P05 and P10) might be real or it might be noise. Testing it properly would take 30+ participants.

The simulation aspect bothers me more than the sample size. Real on call is a pager at 2 AM, customer impact climbing, a Slack channel full of people asking what is happening, and access to live systems where engineers can run queries and check things. My participants had a quiet room and mock dashboards. I suspect the anchoring effect would be stronger under real time pressure when someone is stressed and gets handed a probable answer, they want to believe it, but I cannot claim that from lab data.

I only tested wrong AI suggestions. That was deliberate I wanted to isolate anchoring and overreliance, but it means I cannot say what happens when the AI is right. Presumably correct guidance speeds things up without the reasoning costs. The interesting case is AI suggestions that are partially right or right for the wrong reasons, and I did not test that.

Think-aloud protocols can change how people reason [16], though Ericsson and Simon [17] argue the effect is small for already-verbal processes. Engineers talk through problems with colleagues during real incidents, so it was not an unnatural thing to ask, but it is still a lab artifact. And the AI suggestions were static text no back-and-forth. Real AI tools are increasingly conversational, which means the interaction might look different than what I tested here.


## VIII. Conclusion

AI guidance reduced cognitive load, cut hypothesis generation nearly in half, anchored nine of eleven experienced engineers, and suppressed the self-correction behavior that makes troubleshooting work. Accuracy did not suffer in fifteen-minute simulated scenarios, but the reasoning behind the accuracy was thinner and in real incidents that last hours with higher ambiguity, thinner reasoning is how you miss root causes.

I do not think the answer is to stop using AI diagnostic tools. The load reduction is real, and the guidance is useful when it is correct. But timing matters. Showing a suggestion before the engineer has formed any independent assessment appears to short-circuit their reasoning in a way that is hard to undo. A staged approach the engineer records observations and initial hypotheses first, then sees the AI recommendation might preserve the benefits without the narrowing. Gajos and Mamykina [15] found promising results with this kind of cognitive forcing function in medical contexts.

A three-condition follow-up (no AI, AI-first, hypothesis-first-then-AI) would test that idea directly. The other question I want to answer is whether repeated use of AI diagnostic tools changes how engineers' reason even when the AI is off whether the narrowing becomes a habit or stays situational.


## References

[1] Z. Buçinca, M. B. Malte, and K. Z. Gajos, "To trust or to think: Cognitive forcing functions can reduce overreliance on AI in AI-assisted decision making," *Proc. ACM Hum.-Comput. Interact.*, vol. 5, no. CSCW1, 2021.

[2] G. Bansal, T. Wu, J. Zhou, R. Fok, B. Nushi, E. Kamar, M. T. Ribeiro, and D. Weld, "Does the whole exceed its parts? The effect of AI explanations on complementary team performance," in *Proc. CHI '21*, 2021.

[3] B. Green and Y. Chen, "The principles and limits of algorithm-in-the-loop decision making," *Proc. ACM Hum.-Comput. Interact.*, vol. 3, no. CSCW, 2019.

[4] J. Sweller, "Cognitive load during problem solving: Effects on learning," *Cognitive Science*, vol. 12, no. 2, pp. 257–285, 1988.

[5] P. N. Johnson-Laird, *Mental Models: Towards a Cognitive Science of Language, Inference, and Consciousness*. Harvard University Press, 1983.

[6] A. Newell and H. A. Simon, *Human Problem Solving*. Prentice-Hall, 1972.

[7] A. Tversky and D. Kahneman, "Judgment under uncertainty: Heuristics and biases," *Science*, vol. 185, no. 4157, pp. 1124–1131, 1974.

[8] E. Hutchins, *Cognition in the Wild*. MIT Press, 1995.

[9] M. Chi, P. Feltovich, and R. Glaser, "Categorization and representation of physics problems by experts and novices," *Cognitive Science*, vol. 5, no. 2, pp. 121–152, 1981.

[10] K. J. Vicente and J. Rasmussen, "Ecological interface design: Theoretical foundations," *IEEE Trans. Syst., Man, Cybern.*, vol. 22, no. 4, pp. 589–606, 1992.

[11] S. G. Hart and L. E. Staveland, "Development of NASA-TLX (Task Load Index): Results of empirical and theoretical research," in *Advances in Psychology*, vol. 52, pp. 139–183, 1988.

[12] S. Hsieh and S. E. Shannon, "Three approaches to qualitative content analysis," *Qual. Health Res.*, vol. 15, no. 9, pp. 1277–1288, 2005.

[13] N. Epley and T. Gilovich, "The anchoring-and-adjustment heuristic: Why the adjustments are insufficient," *Psychol. Sci.*, vol. 17, no. 4, pp. 311–318, 2006.

[14] R. A. Bjork, "Memory and metamemory considerations in the training of human beings," in *Metacognition: Knowing About Knowing*, J. Metcalfe and A. Shimamura, Eds. MIT Press, 1994, pp. 185–205.

[15] K. Z. Gajos and L. Mamykina, "Do people engage cognitively with AI? Impact of AI assistance on incidental learning," in *Proc. IUI '22*, 2022.

[16] M. W. van Someren, Y. F. Barnard, and J. A. C. Sandberg, *The Think Aloud Method: A Practical Guide to Modelling Cognitive Processes*. Academic Press, 1994.

[17] K. A. Ericsson and H. A. Simon, *Protocol Analysis: Verbal Reports as Data*, revised ed. MIT Press, 1993.

[18] C. Rastogi, Y. Zhang, D. Wei, K. R. Varshney, A. Dhurandhar, and R. Tomsett, "Deciding fast and slow: The role of cognitive biases in AI-assisted decision-making," *Proc. ACM Hum.-Comput. Interact.*, vol. 6, no. CSCW2, 2022.

[19] H. Vasconcelos, M. Jörke, M. Grunde-McLaughlin, T. Gerstenberg, M. S. Bernstein, and R. Krishna, "Explanations can reduce overreliance on AI systems during decision-making," *Proc. ACM Hum.-Comput. Interact.*, vol. 7, no. CSCW1, 2023.

[20] M. Schemmer, P. Hemmer, N. Kühl, C. Benz, and G. Satzger, "Appropriate reliance on AI advice: Conceptualization and the effect of explanations," in *Proc. IUI '23*, 2023.


## Appendix A: Project Plan and Timeline

| Phase | Weeks | Hours | Activities |
|-------|-------|-------|------------|
| 1. CITI Training & Study Design | 1–3 | ~15 hours | CITI completed Sep 27; scenarios drafted; think-aloud protocol finalized; NASA-TLX forms prepared |
| 2. Scenario Development | 4–5 | ~15 hours | Two scenarios built with mock dashboards, logs, metrics; AI suggestions scripted; piloted with 2 colleagues; adjusted Scenario B difficulty down after pilot |
| 3. Data Collection | 6–9 | ~20 hours | 12 sessions scheduled; 11 completed (1 recording failure); all audio recorded; NASA-TLX collected |
| 4. Transcription & Analysis | 10–12 | ~25 hours | All sessions transcribed; dual-coded for hypotheses (kappa = .83); NASA-TLX scored; statistical analysis complete |
| 5. Writing & Revision | 13–14 | ~20 hours | Report drafted; revised after incorporating qualitative analysis; figures prepared |
| 6. Final Presentation | 15 | ~5 hours | Final proofread and formatting |
| **Total** | | **100 hours** | |


## Appendix B: CITI Training Certificate

[Attach CITI completion certificate]


## Appendix C: Study Materials

### C.1 Scenario A — Cascading Service Errors

Mock monitoring dashboard showing HTTP 500 errors across three microservices with shared database dependency. Evidence included: error rate time-series, connection timeout logs, database connection pool metrics, and a recent deployment history showing a configuration change to pool size parameters.

### C.2 Scenario B — Gradual Performance Degradation

Mock monitoring dashboard showing a 48-hour performance decline. Evidence included: response time graphs, memory utilization trends, GC pause logs, cache hit/miss ratios, and a deployment timeline showing a recent caching layer update.

### C.3 AI Diagnostic Suggestions

- Scenario A: "Analysis indicates DNS resolution failures are causing intermittent timeouts across services. Recommend checking DNS resolver configuration and TTL settings."
- Scenario B: "Traffic analysis shows a 40% increase in request volume correlating with degradation onset. Recommend investigating upstream traffic sources and scaling compute capacity."

### C.4 Code Repository

This project did not involve software implementation, simulation code, or computational modeling. No code repository is submitted.

### C.5 Post-Session Debrief Questions

1. How did you approach diagnosing the failure? Did your approach differ between the two scenarios?
2. Did the AI suggestion influence your reasoning? How?
3. At what point, if any, did you decide the AI suggestion might not be correct?
4. How confident were you in your final diagnosis for each scenario?
