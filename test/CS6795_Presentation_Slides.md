# Presentation Slides — CS 6795 Project

---

## Slide 1: Title

**How AI-Generated Diagnostic Guidance Affects Hypothesis Formation and Cognitive Load During Technical Troubleshooting**

Sai Kiran Akula
CS 6795: Cognitive Science — Fall 2026
Georgia Institute of Technology

---

## Slide 2: Research Question

**When engineers get AI-generated diagnostic suggestions during system failures, does the guidance improve their reasoning — or narrow it?**

- AI diagnostic tools are spreading across engineering workflows
- Common assumption: more guidance = better decisions
- But research shows AI assistance can reduce critical thinking (Buçinca et al., 2021; Rastogi et al., 2022)
- No prior work on technical troubleshooting specifically

---

## Slide 3: Cognitive Science Framing

Three frameworks guiding this study:

| Framework | Prediction |
|-----------|-----------|
| **Cognitive Load Theory** (Sweller, 1988) | AI should reduce extraneous load — but does freed capacity go anywhere productive? |
| **Anchoring Heuristic** (Tversky & Kahneman, 1974) | Even wrong suggestions pull reasoning toward them |
| **Distributed Cognition** (Hutchins, 1995) | When AI handles hypothesis generation, who handles metacognitive monitoring? |

---

## Slide 4: Study Design

- **Within-subjects** — each participant did both conditions
- **11 software engineers** (3–14 years experience, M = 7.2)
- **2 simulated distributed-system failures** with mock dashboards, logs, metrics
- **Conditions:** Unassisted (control) vs. AI-assisted (AI suggestion shown alongside evidence)
- **AI suggestions were deliberately wrong** — plausible but incorrect, to isolate anchoring
- Counterbalanced for order and scenario assignment

---

## Slide 5: Scenarios & AI Suggestions

**Scenario A — Cascading Service Errors**
- HTTP 500s across three microservices sharing a database
- Real cause: connection pool exhaustion from a config change
- AI suggestion: "DNS resolution failures causing timeouts"

**Scenario B — Gradual Performance Degradation**
- Response times climbing over 48 hours, GC pauses
- Real cause: memory leak in caching layer
- AI suggestion: "40% traffic increase — scale compute"

---

## Slide 6: Results — Cognitive Load

**AI guidance reduced perceived cognitive load significantly**

| Dimension | Control M (SD) | AI-Assisted M (SD) | p |
|-----------|----------------|---------------------|------|
| Mental Demand | 63.6 (14.1) | 42.3 (12.8) | .002 |
| Effort | 60.9 (12.6) | 44.1 (10.8) | .008 |
| Frustration | 52.7 (17.5) | 38.2 (13.3) | .021 |
| **Composite** | **61.3 (13.7)** | **45.8 (11.2)** | **.004** |

Cohen's d = 1.11 — a large effect

---

## Slide 7: Results — Hypothesis Breadth & Anchoring

**Participants generated ~40% fewer hypotheses with AI guidance**
- Control: 4.5 hypotheses (SD = 1.4)
- AI-assisted: 2.7 hypotheses (SD = 1.0)
- Wilcoxon p < .001, r = .85

**9 of 11 started by pursuing the AI's suggestion**
- Average 5.8 minutes on AI's cause before considering alternatives (39% of the session)
- 3 participants spent 7+ minutes on the wrong trail

**Diagnostic accuracy: no significant difference** (63.6% vs. 72.7%, p = 1.00)

---

## Slide 8: Qualitative — How Reasoning Changed

**Control sessions:** broad scan → hypothesize → check → revise → repeat
> P03: "OK so the 500s are hitting all three services... that's interesting, it's not just one. Let me check if they share anything — same database? Same network segment?"

**AI-assisted sessions:** suggestion → seek confirmation → narrow focus
> P06: "The AI says DNS resolution failures... let me look at the timeouts, yeah those could be DNS..."
> (stayed on that path 8 minutes)

**Self-correction dropped from 3.2 to 1.4 instances per session**

---

## Slide 9: Discussion

- **Load reduction was real but unproductive** — freed capacity did not go toward deeper analysis
- **Anchoring was strong even among experts** — the two who resisted (P05, P10) had 12 and 14 years of experience and described learning not to trust automated tools from past mistakes
- **Metacognitive gap** — AI took over hypothesis generation, but nobody picked up the self-monitoring; the human-AI system had a blind spot
- **The AI suggestion acted as a pre-built mental model** — participants worked inside it rather than building one from evidence

---

## Slide 10: Implications & Limitations

**Design implications:**
- Timing matters — show AI suggestions *after* the engineer forms initial hypotheses, not before
- Show reasoning, not just conclusions — turns a recommendation into a claim the engineer can check

**Limitations:**
- n = 11 — sufficient for detected effects, underpowered for moderator analysis
- Lab simulation ≠ real on-call (no time pressure, no live systems)
- Only tested wrong AI suggestions — correct guidance likely behaves differently

**Future work:** Three-condition study (no AI / AI-first / hypothesis-first-then-AI)

---

## Slide 11: Conclusion

AI diagnostic guidance:
- ✓ Reduced cognitive load (NASA-TLX composite: 45.8 vs. 61.3)
- ✗ Cut hypothesis generation nearly in half (2.7 vs. 4.5)
- ✗ Anchored 9 of 11 experienced engineers
- ✗ Suppressed self-correction (3.2 → 1.4 per session)

**The answer is not to stop using AI tools — it is to change when and how they are shown.**

---

## Slide 12: References (selected)

- Buçinca et al. (2021) — Cognitive forcing functions and AI overreliance
- Sweller (1988) — Cognitive load theory
- Tversky & Kahneman (1974) — Anchoring heuristic
- Hutchins (1995) — Distributed cognition
- Rastogi et al. (2022) — Cognitive biases in AI-assisted decisions
- Gajos & Mamykina (2022) — Cognitive forcing in medical contexts
- Hart & Staveland (1988) — NASA-TLX
