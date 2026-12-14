# SGB-48 v3 follow-up

SGB-48 is the follow-up to preliminary SGB-24. The original SGB-24 files and raw responses are preserved and retain their potential C0/C1/D0/D1 treatment-label leakage; they are not overwritten.

The v3 benchmark has 48 opaque evaluator-facing filenames and no treatment-bearing HTML attributes, comments, or directory names. The A/B/C assignment and measured ground truth are stored only in `ground_truth_controlled.json`. Playwright Chromium verified all pages at desktop and mobile viewports and archived screenshots, computed properties, controls, links, input-label relations, and interaction logs. This is evidence for the constructed artifact, not a comprehensive WCAG conformance audit.

Workers were instructed to read only `evaluator/` and the opaque HTML pages. The current environment does not provide a hardened per-worker filesystem sandbox, so instruction isolation is a limitation. Pre-fix outputs from the shared navigation-target defect are archived under `experiments/v3/raw_pre_fix/` and excluded from final scoring.
