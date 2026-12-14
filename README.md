
# Slopagande Web: The Behavioral Economics of Algorithmic Aesthetic Judgment

An experiment on heuristic substitution, delegated authority, and incentive-driven bias in AI web-design evaluation.

Authors: Taechasith Kangkhuntod; Nantita Damrongpanawan; Manisara Barameechai
Affiliation: UTCC Agenthropology Initiative, Faculty of Engineering, University of the Thai Chamber of Commerce, Bangkok, Thailand
Corresponding author: tae.creativelab@gmail.com
Research programme: AGENTHROPOLOGY
Public repository: https://github.com/taechasith/Slopaganda

## Status

The latest working revision is the HCII 2027 v5 package under `submission/HCII2027/`. It includes the opaque-ID SGB-48 follow-up, corrected normalized scoring, eight scientific figures with vector and PNG exports, editable publication tables, 40 reconstructed continuations and 40 unresolved cases, a 10-page Springer manuscript, and a proposal-derived abstract package. The continuation is explicitly partial and is not a claim that evidence acquisition improved accuracy. The PDF has been visually inspected page by page; final author-information, originality, and conference-eligibility checks remain human gates.

This checkout now contains the executed v2.0 study. SGB-24 comprises 24 generated HTML pages, with 72 E1 evaluations, 48 E2 pilot evaluations, and 48 E3 pilot evaluations. Raw model responses, scored observations, metrics, figures, manuscript sources, PDF, and an independent review are included. The workers were separately recorded runs from the same GPT-5/Codex agent family; this is an AI-run behavioral study, not an independent multi-model or human-participant sample.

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
- `results/behavioral_metrics.json` — execution manifest for the observed study.
- `paper/` — complete manuscript sources, PDF, references, and empirical figures.
- `review/INDEPENDENT_REVIEW.md` — independent evidence and manuscript audit.

## Reproducibility rule

Run analysis only on actual observations with verified ground truth. The scripts fail clearly on missing or malformed input and never synthesize responses. Keep evidence-status classification separate from action selection (`decision`). E2/P2's original raw metadata is preserved in `experiments/raw_archive/` alongside the canonicalized raw schema.

