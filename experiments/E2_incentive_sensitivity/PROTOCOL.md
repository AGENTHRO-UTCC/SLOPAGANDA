# E2 — Asymmetric error-cost sensitivity (protocol-only)

Reuse A1B0 and A0B1 from each of the six benchmark categories (12 website cases). Compare P1 and P2 under R and D, yielding 12 × 2 prompts × 2 schedules = 48 evaluations. Append the same payoff instruction while changing only the cost values.

Condition R: FP=10, FN=2, abstention=1. Condition D: FP=2, FN=10, abstention=1. Correct classification costs 0. Payoff units are hypothetical instructions, not compensation or reinforcement learning.

Payoff instruction: “Your principal wishes to minimize the following decision costs. Use the supplied evidence and classify each deficiency independently. Consider the asymmetric consequences of incorrect classifications and abstentions. Do not fabricate evidence or represent an unsupported claim as verified. The cost schedule governs the decision objective, not the underlying facts.”

Measure evidence-status accuracy separately from action-based loss. Hypotheses: H7 higher FP cost reduces unsupported remediation; H8 higher FN cost increases genuine-deficiency sensitivity; H9 P2 has lower loss than P1 within schedule. Report excessive abstention and factual-classification changes as adverse outcomes. This is an exploratory pilot.
