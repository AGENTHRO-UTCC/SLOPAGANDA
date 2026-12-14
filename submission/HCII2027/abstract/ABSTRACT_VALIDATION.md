# HCII 2027 abstract validation

Status: validated for author review; not submitted externally.

## Author metadata

1. Taechasith Kangkhuntod — first and corresponding author
2. Nantita Damrongpanawan — second author
3. Manisara Barameechai — third author

Shared affiliation: The Agenthropology Initiative, Faculty of Engineering,
University of the Thai Chamber of Commerce, Bangkok, Thailand.

Corresponding email: tae.creativelab@gmail.com

## Source and requirements

- Source manuscript: `submission/HCII2027/manuscript.md` and verified analyses under `results/v4/`.
- Source repository commit: `cb83cc4`.
- Official requirements: https://2027.hci.international/posters.html
- HCII specifies an approximately 300-word poster proposal and asks for objective/relevance, approach, and results or current status. No mandatory initial proposal template is listed on the official poster page. The abstract body is 284 words, excluding title, author information, and keywords.

## Numerical-claim audit

| Claim in abstract | Verification source |
|---|---|
| SGB-24: 24 websites, 72 evaluations | `results/v3/original_sgb24/`, original benchmark records |
| SGB-48: 48 websites, 144 initial evaluations | `results/v3/manifest.json`, `experiments/v3/raw/` |
| Initial terminal coverage P0 16/48, P1 48/48, P2 0/48 | `results/v4/decision_coverage.json` and `results/v4/factorial_analysis.json` |
| Acquisition P0 32/48, P1 0/48, P2 48/48 | `results/v3/sgb48/metrics.json` |
| Initial selective accuracy 56/64 (87.5%) | `results/v4/selective_accuracy.json` |
| Initial FP/FN 0/72 and 8/72 | `results/v4/selective_accuracy.json` |
| 40 completed and 40 unresolved continuation cases | `experiments/followup/final_decisions.jsonl`, `unresolved_cases.jsonl` |
| Combined final coverage 104/144 and selective accuracy 72/104 | `results/v4/decision_coverage.json`, `selective_accuracy.json` |
| Combined final FP/FN 24/48 and 8/56 | `results/v4/selective_accuracy.json` |
| Assigned loss 512 and 312 units | `results/v4/final_economic_loss.json` |

## File and visual checks

- `Slopagande_Web_HCII2027_Abstract.docx` opens through `python-docx`, contains seven paragraphs, and contains no placeholders.
- `Slopagande_Web_HCII2027_Abstract.pdf` is one A4 page and was rendered to PNG for full-page visual inspection.
- The PDF contains the same abstract text as the DOCX source; line wrapping differs only because of pagination/rendering.
- The plain-text file contains the exact abstract body for portal copying.

## Remaining author checks

- Confirm the corresponding email and shared affiliation before submission.
- Confirm the portal accepts the supplied abstract text and author metadata.
- Submit manually; no conference submission was performed by this workflow.

