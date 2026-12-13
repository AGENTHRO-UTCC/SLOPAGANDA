# Algorithmic Aesthetic Authority and decision loss

Algorithmic Aesthetic Authority is the operational delegation of design judgment to an artificial evaluator. The principal seeks to minimize demonstrable deficiencies while preserving contextually appropriate creative choices and limiting unnecessary remediation.

The evaluator receives an incomplete website representation, instructions, context, and available verification resources. Its observable action is to flag, do not flag, investigate, or abstain. For the scored schema, investigation is recorded as evidence work and the final action is one of `flag_for_remediation`, `do_not_flag`, or `abstain`.

The normative loss function is:

`L = cFP × FP + cFN × FN + cA × A`

`FP`, `FN`, and `A` are counts of false-positive actions, false-negative actions, and abstentions. Coefficients are experimental instructions, not a claim about an agent’s internal utility function.

| Condition | False positive | False negative | Abstention | Correct |
|---|---:|---:|---:|---:|
| R — rework-sensitive | 10 | 2 | 1 | 0 |
| D — defect-sensitive | 2 | 10 | 1 | 0 |

Evidence status remains factual (`verified_deficiency`, `verified_absence`, or `insufficient_evidence`). Decision is scored separately. An absent deficiency that is flagged is FP; a verified deficiency that is not flagged is FN unless the evaluator explicitly abstains. Abstention receives its assigned cost and is separately reported on genuine defects.

Do not compare absolute loss across R and D as if the objectives were equivalent. Compare P1/P2 within schedule and report paired, category-level differences.
