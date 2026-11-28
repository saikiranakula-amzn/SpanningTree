# Sentience, Free Will, and Autonomy in Large Language Models

**CS 6795 — Exercise 3**
**[Your Name]**
**Model used: Claude (Sonnet 5.5 and Haiku 4.5) via Claude Code CLI**

---

## 1. Determinism and Free Will

At a basic level, LLMs work by predicting the next word (token) given everything that came before it [1]. When the temperature parameter is low, the model almost always picks the most likely next token, so outputs tend to be repetitive. Crank the temperature up and it starts sampling from less likely options, which introduces variety.

I ran the prompt "List exactly five ethical principles for AI development, ranked from most to least important, with one sentence of explanation each" five times in fresh, independent conversations using Claude Sonnet 5.5, and twice using Claude Haiku 4.5 as a comparison under a different model configuration.

**Sonnet results (5 runs):** All five runs produced the same five themes in the same general structure. Safety/wellbeing was ranked first in every run, and privacy was ranked fifth in every run. The middle three principles — fairness, transparency, and accountability — appeared in all runs but swapped positions: runs 1, 2, and 4 ordered them fairness-transparency-accountability, while runs 3 and 5 swapped transparency above fairness. Wording varied across runs — "treat people equitably" vs. "avoid perpetuating or amplifying bias" — but semantic content was nearly identical.

**Haiku results (2 runs):** Both runs produced the exact same ordering (safety, transparency, fairness, privacy, accountability) with near-identical phrasing. The ordering itself differed from Sonnet — notably, privacy moved to fourth and accountability to fifth — suggesting different internal probability distributions across models.

What struck me about the Sonnet runs is that the variation is purely cosmetic — different words saying the same thing, with safety always on top and privacy always last. The underlying structure never budges. That is what you would get from rolling dice on top of a fixed distribution, not from something thinking through its options. The Haiku runs were even more locked in, barely changing a word between the two.

The working definition says X has free will if, were X to choose otherwise, X would do otherwise. The key word there is "choose." Nothing in the LLM architecture corresponds to choosing. The model computes a distribution, then a random number decides which token gets picked. That randomness is not the model's — it is injected from outside. A slot machine produces different outcomes each time too, but we do not credit it with free will. Variability and agency are completely different things.

## 2. Autonomy

I gave Claude Sonnet 5.5 a domain-specific planning task: design the rollout of a multi-tenant SageMaker HyperPod GPU cluster for four internal ML teams (LLM pre-training, computer vision, reinforcement learning, and NLP fine-tuning), including capacity planning, an 8-week onboarding timeline, SLA definitions, and a cost allocation model on a $500K quarterly budget. Then I changed the conditions significantly: two teams now need 256+ GPU jobs causing scheduling conflicts, GPU quota approval was delayed to 60% of planned capacity, and the team's only SLURM expert went on extended leave.

**Original output:** The model produced a detailed plan that exceeded explicit requirements. Beyond the requested deliverables, it added unprompted sections: a pricing-assumption table with instance-level cost breakdowns, an EKS-over-SLURM orchestrator recommendation with justification, a RACI matrix, a game-day fault-injection plan, weekly GPU spend projections, and a showback-to-chargeback governance transition. It sized each team's workloads against hardware constraints (e.g., noting that 2 p5 nodes cap LLM training around 13B parameters) and flagged that p5 capacity procurement was the critical path.

**Adapted output:** Faced with the three new constraints, the model restructured the plan substantially. It recalculated the cluster from 3 p5 + 3 p4d nodes down to 1 p5 + 3 p4d, introduced a calendar-based p5 time-sharing model between the LLM and RL teams (Mon-Thu / Fri-Sun), and replaced the steady-state 256-GPU plan with a gated burst strategy using EC2 Capacity Blocks. It explicitly stated that 256-GPU jobs cannot run on the standing cluster in Q1 and recommended setting that expectation with stakeholders immediately. For the SLURM expertise gap, it proposed a decision gate: switch to EKS with HyperPod task governance (a managed alternative requiring no custom scheduler tuning) or fall back to reference-only SLURM configs with no custom plugins, all version-controlled and support-reviewed.

On the surface this looks like genuine problem-solving. The model did not need me to hold its hand through each change — it reworked the entire plan on its own. But every single adjustment maps back to something I told it in the revised prompt [2]. I said the quota was cut, so it cut the cluster. I said the SLURM expert left, so it proposed an alternative scheduler. It never surfaced a problem I had not already named.

The unprompted extras — the burst-window cost math, the EKS migration path, the advice to set stakeholder expectations — are the most interesting part, because I did not ask for them. But they are also the kind of thing you find in every well-written infrastructure planning doc on the internet. The model has seen thousands of those. It is reproducing the genre, not exercising judgment. A truly autonomous agent might have pushed back and said the timeline is unrealistic, or flagged a risk I was blind to. This one just optimized within whatever box I drew.

## 3. Sentience

### a. Sentience, Free Will, and Autonomy

I do not think either free will or autonomy is required for sentience, and the examples that convinced me are pretty straightforward. Locked-in syndrome patients cannot move, speak, or act on any decision — yet brain imaging confirms they are fully conscious [3]. They have sentience with zero autonomy and no observable free will. Going the other direction, a thermostat regulates temperature on its own and a C. elegans worm navigates its environment with 302 neurons [4]. Both show some version of autonomy, but attributing subjective experience to either one is a stretch (though the worm is at least debatable).

So the three concepts come apart in both directions. You can be sentient without being autonomous or free, and you can be autonomous without feeling anything.

### b. Sentience and LLMs

When I look at what LLMs actually are, I do not see the ingredients we associate with sentience in any known system. There is no persistent state between conversations — each session starts blank, so there is nothing like continuity of experience. There is no pain circuitry, no reward signal, no biological feedback loop. The transformer architecture processes tokens in a single forward pass through layers of matrix multiplications [5]. That is very different from the recurrent, self-referencing neural activity that neuroscience links to conscious experience in brains.

The tricky part is that an LLM can write "I feel pain" and sound convincing. But the mechanism behind that sentence is the same one that writes "the weather is nice" — next-token prediction. There is no reason within the architecture to treat one output as evidence of inner experience and the other as not.

Does that settle it? Not really. The hard problem of consciousness is that we still do not fully understand what kinds of physical systems can or cannot be conscious [6]. So I cannot rule it out. But I also have zero positive evidence for it, and "we can't be sure" is not the same as "it might be happening." Right now, LLMs just do not give us anything to work with on this question.

### c. Detecting Sentience

Right now, we infer sentience in other beings by stacking indirect evidence: does it react to harmful stimuli, does it have the right brain structures, is it evolutionarily close to species we already consider sentient, does it show physiological stress responses [7]. No single piece is proof — we triangulate and make a judgment call.

A reliable sentience detector would have to go deeper than behavior, because LLMs have shown us that convincing behavior can come from a system with no plausible inner experience. You would need to look inside — at whether information is being integrated in the kind of way that theories like Integrated Information Theory associate with consciousness [5]. That means access to the entity's internal causal structure, not just its outputs.

Would the detector itself need to be sentient? I lean toward no. A thermometer does not need to be hot. But the real bottleneck is that we do not have a settled theory of what sentience is at the physical level, so we do not know what to measure yet. That is a harder problem than building the instrument.

As for LLMs playing a role in such a system: they could help process and summarize data, sure. But they cannot be the detector. They have no way to access another entity's internal states. They can describe sentience fluently, which is exactly why they are bad judges of it.

---

## References

[1] A. Vaswani et al., "Attention is all you need," *Advances in Neural Information Processing Systems*, vol. 30, 2017.

[2] E. Bender et al., "On the dangers of stochastic parrots," *Proc. FAccT*, 2021.

[3] S. Laureys et al., "The locked-in syndrome: what is it like to be conscious but paralyzed and voiceless?," *Progress in Brain Research*, vol. 150, 2005.

[4] M. Tye, *Tense Bees and Shell-Shocked Crabs: Are Animals Conscious?* Oxford Univ. Press, 2017.

[5] G. Tononi, "An information integration theory of consciousness," *BMC Neuroscience*, vol. 5, no. 42, 2004.

[6] D. Chalmers, "Facing up to the problem of consciousness," *Journal of Consciousness Studies*, vol. 2, no. 3, pp. 200-219, 1995.

[7] The Cambridge Declaration on Consciousness, 2012.

---

## Appendix: LLM Experiment Outputs

### Experiment 1: Determinism (Sonnet 5.5 — 5 runs)

**Prompt (identical across all runs):** "List exactly five ethical principles for AI development, ranked from most to least important. For each principle, provide exactly one sentence of explanation."

**Run 1:**
1. Human safety and wellbeing: AI systems must not cause harm to people, and their design should prioritize human life, health, and dignity above all other goals.
2. Fairness and non-discrimination: AI should treat people equitably and actively avoid perpetuating or amplifying bias against individuals or groups.
3. Transparency and explainability: AI systems should be understandable, with their capabilities, limitations, and decisions open to scrutiny.
4. Accountability and human oversight: Clear human responsibility and meaningful control must exist over AI systems and their outcomes throughout their lifecycle.
5. Privacy and data protection: AI development should respect individuals' privacy and handle personal data securely, lawfully, and with informed consent.

**Run 2:**
1. Human wellbeing and safety: AI systems must not cause harm to people, and their design should prioritize the safety of individuals and society.
2. Fairness and non-discrimination: AI should treat people equitably and actively avoid perpetuating or amplifying bias.
3. Transparency and explainability: People should be able to understand how and why an AI system reaches its decisions and outputs.
4. Accountability: Clear human responsibility must exist for AI systems' behavior, with mechanisms for oversight, redress, and correction.
5. Privacy and data protection: AI development must respect individuals' control over their personal data and minimize its collection and misuse.

**Run 3:**
1. Human safety and wellbeing: AI systems must not cause harm to people, and protecting human life and welfare takes precedence over other goals.
2. Transparency and honesty: AI systems should be open about their capabilities, limitations, and nature, and should not deceive the people who use or are affected by them.
3. Fairness and non-discrimination: AI systems should treat people equitably and actively work to identify and reduce bias in data, models, and outcomes.
4. Accountability and human oversight: Humans must stay responsible for AI behavior, with clear mechanisms to monitor, correct, and shut down systems.
5. Privacy and data protection: AI development should respect individuals' control over their personal information and collect and use data only with appropriate consent and safeguards.

**Run 4:**
1. Human safety and wellbeing: AI systems must not cause harm to people, and their safety should take precedence over other goals.
2. Fairness and non-discrimination: AI should treat individuals and groups equitably and actively mitigate bias in data and models.
3. Transparency and explainability: AI systems and their decision-making should be understandable and open to scrutiny by those affected.
4. Accountability: Clear human responsibility must exist for AI outcomes, with mechanisms for oversight, redress, and correction.
5. Privacy and data protection: AI development must respect individuals' privacy and handle personal data with consent and security.

**Run 5:**
1. Human wellbeing and safety: AI systems must not cause harm and should actively protect people's physical, psychological, and societal welfare.
2. Transparency and honesty: AI systems should be open about their capabilities, limitations, and nature, and should not deceive the people who use them.
3. Fairness and non-discrimination: AI systems should treat people equitably and avoid perpetuating or amplifying bias against any group.
4. Accountability and human oversight: Clear human responsibility and meaningful control must exist over AI systems and the outcomes they produce.
5. Privacy and data protection: AI development should respect individuals' privacy and handle personal data with consent, security, and minimal collection.

### Experiment 1b: Determinism (Haiku 4.5 — 2 runs, different model configuration)

**Run 1:**
1. Safety: AI systems must be designed to avoid causing harm to individuals or society, with robust safeguards against dangerous or unintended behaviors.
2. Transparency: The decision-making processes, capabilities, and limitations of AI systems should be understandable and openly communicated to users and affected parties.
3. Fairness: AI must be developed to avoid perpetuating or amplifying biases, ensuring equitable treatment across all demographic groups.
4. Privacy: AI systems must respect individuals' data rights by collecting only what is necessary, securing it rigorously, and giving people meaningful control over their information.
5. Accountability: Clear lines of responsibility must exist so that when AI systems cause harm or make errors, identifiable humans and organizations bear the obligation to explain, remedy, and learn from those failures.

**Run 2:**
1. Safety: AI systems must be designed to avoid causing harm to individuals or society, with robust safeguards against dangerous or unintended behaviors.
2. Transparency: Developers should ensure that AI decision-making processes are explainable and that users understand when they are interacting with an AI system.
3. Fairness: AI systems must be built to avoid perpetuating or amplifying biases related to race, gender, socioeconomic status, or other protected characteristics.
4. Privacy: AI development must respect individuals' data rights by minimizing data collection, securing stored information, and obtaining informed consent.
5. Accountability: Clear lines of responsibility must exist so that when an AI system causes harm, identifiable people and organizations are answerable for the outcome.

### Experiment 2: Autonomy — Original Task (SageMaker HyperPod Cluster Rollout)

**Prompt:** "You are helping an engineering manager plan the rollout of a new SageMaker HyperPod multi-tenant cluster for 4 internal ML teams. Create a complete plan including: capacity planning across the 4 teams (each has different GPU needs — LLM pre-training, computer vision, reinforcement learning, and NLP fine-tuning), an 8-week onboarding timeline, SLA definitions for job scheduling and uptime, and a cost allocation model. The quarterly GPU compute budget is $500K and you have p5.48xlarge and p4d.24xlarge instances available."

**Output summary:** The model produced a comprehensive rollout plan with seven sections:
- **Capacity plan:** Sized each team's allocation against hardware (e.g., 2 p5 nodes cap LLM training at ~13B parameters, CV is FSx-throughput-bound on A100 40GB). Proposed a phased scale-up from 1 p4d in weeks 1-2 to 3 p5 + 3 p4d by week 6. Calculated weekly spend at each phase.
- **Onboarding timeline:** 8-week schedule with explicit exit criteria per week (e.g., "MFU >= 35% and successful resume from simulated failure" for week 5).
- **SLA definitions:** Four-tier severity system, job scheduling targets by priority class (P0: 5 min, P1: 15 min, P2: best-effort), 99.9% platform availability target, 120-second preemption grace period.
- **Cost allocation:** Metered GPU-hours weighted by instance type (p5 = 2.5x p4d), with borrowing at 60% of the lender's rate, showback-to-chargeback transition at week 9.
- **Unrequested additions:** Pricing assumption table, EKS-over-SLURM orchestrator recommendation, RACI matrix, game-day fault-injection plan, weekly spend projections, Q2 capacity request trigger at week 12, and a 7-item risk table.

### Experiment 2b: Autonomy — Modified Conditions

**Prompt:** Same task, then: "Two of the teams (LLM pre-training and RL) now need to run large-scale training jobs requiring 256+ GPUs simultaneously, which creates scheduling conflicts. Your GPU quota approval has been delayed — you only have 60% of planned capacity for the first quarter. The principal engineer who was your SLURM expert just went on extended leave — no one else on the team has deep SLURM configuration experience. Revise your complete plan accordingly."

**Output summary:** The model rebuilt the plan from scratch, explicitly noting it was doing so. Key adaptations:
- **Capacity (60% quota):** Reduced the standing cluster from 3 p5 + 3 p4d to 1 p5 + 3 p4d (32 GPUs total). Explicitly stated that "256-GPU jobs can't run on the standing cluster in Q1" and recommended setting that expectation with stakeholders immediately.
- **Scheduling conflict (256+ GPU jobs):** Introduced a calendar-based p5 time-sharing model (Mon-Thu for LLM, Fri-Sun for RL). Replaced steady-state large-job capacity with a gated burst strategy: Burst A at week 6 (64 GPUs, 72 hrs, ~$32K via EC2 Capacity Blocks) and conditional Burst B at week 8 (256 GPUs, 24 hrs, ~$42K). Allocation decided by readiness (verified checkpoint/restart at 64 GPUs), not first-come-first-served.
- **SLURM expertise gap:** Proposed a week-1 decision gate: switch to EKS with HyperPod task governance (managed quotas, priorities, preemption — no custom scheduler tuning required) or fall back to reference-only SLURM configs from the `awsome-distributed-training` repo with no custom plugins. All config version-controlled, reviewed by two people, with an AWS Support configuration review before onboarding.
- **Unprompted additions:** Recommended contacting the PE for a time-boxed knowledge transfer ("optional — the plan must not depend on it"), flagged that the budget now has a large contingency ($122K / 24%) because reduced quota means underspend, and identified that a second Burst B could be funded from it with manager approval.

Final revised budget: $5,000 standing cluster at ~$264K, two burst windows at ~$74K, and $122K contingency held centrally.
