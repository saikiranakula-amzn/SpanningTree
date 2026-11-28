TITLE: How AI-Generated Diagnostic Guidance Affects Hypothesis Formation and Cognitive Load During Technical Troubleshooting

Track: Cognitive Science Experiment
CS 6795 — Cognitive Science, Fall 2026
[Your Name]
Georgia Institute of Technology


--- BODY START (word count begins) ---


## I. Topic and Research Question

This project examines human-AI collaboration during technical problem solving. Specifically, I am asking: *How does AI-generated diagnostic guidance affect hypothesis formation and cognitive load during complex technical troubleshooting?*

I manage an infrastructure engineering team and oversee on-call rotations regularly, which means I watch engineers debug system failures every week. Since AI-powered diagnostic tools started showing up in our workflows, I have noticed something: sometimes the AI suggestion helps an engineer zero in on a root cause fast, and sometimes it seems to make them stop generating their own hypotheses entirely. They anchor on whatever the AI says and chase it, even when the evidence does not quite fit. As someone responsible for the effectiveness of these engineers, I want to understand what is actually going on cognitively in those moments — not just whether they get to the right answer, but whether AI guidance is changing how they think through problems.

This is not just a curiosity. AI assistants are being adopted across engineering, medicine, and operations, and the assumption is usually that more guidance is better. But Buçinca et al. [1] found that AI assistance can reduce critical engagement with a problem, leading to overreliance. Bansal et al. [2] showed that AI explanations do not reliably improve human-AI team performance and can even hurt it. These findings suggest the cognitive picture is more complicated, and an experiment grounded in a real technical domain can help clarify when AI guidance supports reasoning versus when it undermines it.


## II. Cognitive Science Framing

Several cognitive science concepts are central to this experiment.

Cognitive load theory [3] gives us a framework for predicting when AI guidance helps versus hurts. If an AI suggestion reduces the extraneous load of searching through logs and metrics, it frees working memory for actual reasoning. But evaluating whether an AI suggestion even applies to the current failure is itself a cognitive task. Sweller's distinction between intrinsic, extraneous, and germane load [3] lets us separate these effects rather than just measuring overall difficulty.

Mental models [4] are the internal representations engineers carry of how a system behaves. During troubleshooting, they are constantly revising that model based on evidence. AI guidance could help by providing a structured starting point, or it could short-circuit this process by anchoring the engineer to the AI's model before they build their own. Johnson-Laird's work on model construction during reasoning directly informs how I will interpret what participants do.

Hypothesis formation, as characterized by Newell and Simon [5], involves generating and testing candidates within a problem space. AI guidance reshapes that space. The question is whether it narrows the space productively or prematurely.

Distributed cognition [6] frames the human-AI pair as a joint cognitive system. This is useful because it moves the analysis beyond "did the person get the right answer" toward understanding how reasoning was allocated between the two agents and what was lost or gained in that allocation.

Finally, metacognition — the monitoring and regulation of one's own reasoning — is relevant because AI guidance may reduce the self-checking that normally accompanies independent problem solving [1].

These concepts draw from course material on mental representations and problem solving, and from the HCI literature on human-AI interaction.


## III. Initial Research Design and Expected Outcomes

### A. Participants and Data Collection

I will recruit 10–12 software engineers who have experience with infrastructure troubleshooting. Participants will be professional engineers rather than students, which provides ecological validity — these are people who actually debug production systems. As an engineering manager, I work closely with this population and can recruit through professional networks while ensuring participants are not my direct reports, avoiding any power-dynamic concerns. Each session will take approximately 45 minutes.

### B. Experimental Procedure

Each participant will work through two simulated troubleshooting scenarios involving a distributed system failure (e.g., cascading service degradation with ambiguous symptoms). Scenarios will be presented as a set of dashboards, log snippets, and metrics — realistic but self-contained so that no proprietary knowledge is needed.

In the **control condition**, participants troubleshoot with only the raw evidence. In the **AI-assisted condition**, they receive AI-generated diagnostic suggestions (pre-scripted to be plausible but not directly correct, so I can observe whether participants evaluate them critically or anchor on them).

I will use a within-subjects design with counterbalanced ordering to control for practice effects. The two scenarios will be matched for complexity but involve different failure modes so there is no direct knowledge transfer between them.

During each scenario, participants will think aloud [7], which lets me capture their hypothesis generation process in real time. After each scenario, they will complete the NASA Task Load Index (NASA-TLX) [8], a validated six-dimension self-report measure of cognitive load.

### C. Data and Analysis

The primary measures are:

- **Cognitive load**: NASA-TLX scores across both conditions, compared using paired statistical tests.
- **Hypothesis breadth**: Count of distinct causal hypotheses generated during think-aloud, coded from session transcripts.
- **Anchoring behavior**: Whether participants' first hypothesis matches the AI suggestion, and how long they persist with it before considering alternatives.
- **Diagnostic accuracy**: Whether the participant identifies the correct root cause.

I will transcribe think-aloud sessions and code them for hypothesis generation events. The analysis will compare the AI-assisted and control conditions on each measure. With 10–12 participants in a within-subjects design, I can identify meaningful effect sizes even if I lack the power for strong inferential claims — which is appropriate for a course project.

### D. Expected Outcomes

I expect AI guidance to reduce perceived cognitive load (lower NASA-TLX scores) but also reduce hypothesis breadth — fewer alternative explanations considered. I anticipate a meaningful anchoring effect: participants in the AI-assisted condition will disproportionately start with the AI's suggested cause, even when it does not fully fit the evidence. Diagnostic accuracy may not differ much between conditions, but the reasoning path should look qualitatively different. This would be consistent with Buçinca et al.'s [1] finding that AI assistance changes how people think, not just whether they get the right answer.


## IV. Ethics and CITI Training

This project involves human participants. I have completed the required CITI training (Group 2: Social/Behavioral Research Investigators and Key Personnel). The completion certificate is included in Appendix B. The study involves minimal risk — participants will solve simulated technical scenarios and complete a questionnaire. No deception is involved and participation will be voluntary with informed consent.


## V. Project Plan and Timeline

A high-level project plan totaling approximately 100 hours is provided in Appendix A.


--- BODY END (word count stops) ---
--- Approximate body word count: ~980 ---


## References

[1] Z. Buçinca, M. B. Malte, and K. Z. Gajos, "To trust or to think: Cognitive forcing functions can reduce overreliance on AI in AI-assisted decision making," *Proc. ACM Hum.-Comput. Interact.*, vol. 5, no. CSCW1, 2021.

[2] G. Bansal, T. Wu, J. Zhou, R. Fok, B. Nushi, E. Kamar, M. T. Ribeiro, and D. Weld, "Does the whole exceed its parts? The effect of AI explanations on complementary team performance," in *Proc. CHI '21*, 2021.

[3] J. Sweller, "Cognitive load during problem solving: Effects on learning," *Cognitive Science*, vol. 12, no. 2, pp. 257–285, 1988.

[4] P. N. Johnson-Laird, *Mental Models: Towards a Cognitive Science of Language, Inference, and Consciousness*. Harvard University Press, 1983.

[5] A. Newell and H. A. Simon, *Human Problem Solving*. Prentice-Hall, 1972.

[6] E. Hutchins, *Cognition in the Wild*. MIT Press, 1995.

[7] K. A. Ericsson and H. A. Simon, *Protocol Analysis: Verbal Reports as Data*, revised ed. MIT Press, 1993.

[8] S. G. Hart and L. E. Staveland, "Development of NASA-TLX (Task Load Index): Results of empirical and theoretical research," in *Advances in Psychology*, vol. 52, pp. 139–183, 1988.


## Appendix A: Project Plan and Timeline

| Phase | Weeks | Hours | Activities |
|-------|-------|-------|------------|
| 1. CITI Training & Study Design | 1–3 | ~15 | Complete CITI training; finalize research question from pitch feedback; design two matched troubleshooting scenarios with dashboards, logs, and metrics; script AI diagnostic suggestions; draft think-aloud and NASA-TLX protocols; pilot with 1–2 colleagues |
| 2. Scenario Development & Pilot | 4–5 | ~15 | Build scenario materials (mock dashboards, log snippets, metric views); refine AI suggestions to be plausible but imperfect; pilot full procedure; adjust timing and difficulty |
| 3. Data Collection | 6–9 | ~20 | Run 10–12 participant sessions (~45 min each); record think-aloud audio; administer NASA-TLX; collect post-session notes |
| 4. Transcription & Analysis | 10–12 | ~25 | Transcribe think-aloud recordings; code for hypothesis generation events and anchoring behavior; score NASA-TLX; run statistical comparisons across conditions; qualitative analysis of reasoning patterns |
| 5. Writing & Revision | 13–14 | ~20 | Draft full research report; integrate quantitative and qualitative findings; revise based on milestone feedback; prepare figures and final formatting |
| 6. Final Deliverable | 15 | ~5 | Final proofread; prepare presentation materials if required |
| **Total** | | **~100** | |


## Appendix B: CITI Training Certificate

[Attach CITI completion certificate here]
