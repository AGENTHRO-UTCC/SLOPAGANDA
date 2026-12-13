
# Slopaganda: The Behavioral Economics of Algorithmic Aesthetic Judgment

An Agenthropological experiment on heuristic substitution, delegated authority, and incentive-driven bias in AI web-design evaluation.

Author: Taechasith Kangkhuntod
Research programme: AGENTHROPOLOGY
Public repository: https://github.com/taechasith/Slopaganda

## Status

This checkout contains the v2.0 protocol and analysis scaffold. No benchmark, model, or worker artifacts were present when the extension was prepared; therefore E1, E2, and E3 are **protocol-only and unexecuted**. No empirical result, observation, figure, or model invocation is claimed.

The execution budget is 600 seconds. The target design is E1 (72 evaluations), E2 (48), and E3 (48), for 168 website evaluations. If resources are insufficient, run E1 first and report later experiments as incomplete or unexecuted.

## Repository map

- `theory/BEHAVIORAL_ECONOMICS.md` — constructs, safeguards, and literature.
- `theory/DECISION_LOSS_MODEL.md` — normative loss model and payoff table.
- `experiments/E1_heuristic_substitution/PROTOCOL.md` — SGB-24 factorial protocol.
- `experiments/E2_incentive_sensitivity/PROTOCOL.md` — asymmetric-cost pilot.
- `experiments/E3_social_influence/PROTOCOL.md` — synthetic prior-judgment pilot.
- `experiments/shared/OUTPUT_SCHEMA.json` — raw observation contract.
- `experiments/shared/P2_PROMPT_EXTENSION.md` — frozen v2 P2 addition.
- `analysis/economic_loss.py` — E2 metrics from observed JSONL/JSON data.
- `analysis/social_influence.py` — E3 metrics from observed JSONL/JSON data.
- `results/behavioral_metrics.json` — execution manifest; currently protocol-only.
- `paper/` — manuscript outline and figure specifications; no empirical figures are populated.

## Reproducibility rule

Run analysis only on actual observations with verified ground truth. The scripts fail clearly on missing or malformed input and never synthesize responses. Keep evidence-status classification separate from action selection (`decision`).
