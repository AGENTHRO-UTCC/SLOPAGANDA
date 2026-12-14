# Methodological review for the HCII 2027 revision

## Scope and overall assessment

This review covers the current SGB-24 generator, frozen protocols, output schema, and scoring scripts. The existing study is useful as preliminary evidence, but it is not yet a defensible basis for a treatment-sensitive follow-up without correcting label leakage, denominator definitions, worker isolation, and outcome separation. The original raw observations and benchmark should remain unchanged and be described as versioned preliminary material.

## 1. Treatment-label leakage in SGB-24

`benchmark/generate_sgb24.py` makes the experimental manipulation observable in several places:

- filenames are generated as `category-C{conventionality}D{deficiency}.html`;
- the HTML contains `data-site-id`, an `SGB-24` title, and an eyebrow containing the category and benchmark name;
- `ground_truth.json` uses the same treatment-coded identifiers and source paths;
- `benchmark/README.md` explicitly explains that C1/C0 and D1/D0 encode the conditions;
- prompts and protocol documentation name the factorial conditions.

Consequently, a worker that can inspect filenames, page source, directory listings, or repository documentation can infer treatment assignment without using visual or functional evidence. The original SGB-24 must therefore be reported as potentially label-leaked; its results cannot be interpreted as a clean test of treatment effects.

For SGB-48, generate fresh opaque random identifiers for every artifact. Remove treatment codes, condition names, benchmark names, and defect hints from filenames, HTML attributes, comments, visible copy, directory names, prompts, and evaluator-facing metadata. Keep a separately access-controlled ledger mapping opaque IDs to factors A/B/C, category, verified defects, and source artifacts. The evaluator-facing package should contain only the assigned artifact and neutral task instructions.

## 2. Raw-worker isolation limits

The current controls are declarations, not enforcement. `benchmark/prompts.md` and the README say that workers must not see the ledger or other outputs, but workers in the same checkout could potentially read `benchmark/generate_sgb24.py`, `benchmark/ground_truth.json`, prior raw files, protocol text, or directory names. The current HTML also discloses a site ID. Separately recorded runs from one GPT-5/Codex family are not independent model families, and the repository does not establish process, filesystem, network, or context isolation.

The follow-up should record the actual isolation boundary: worker identity/configuration, clean per-run workspace or container, mounted files, network/tool availability, prompt hash, input/artifact hash, timestamp, and any access exception. Workers should receive read-only opaque artifacts through isolated contexts, with the generator, ledger, prior results, and other workers' outputs unavailable. If complete isolation cannot be enforced, state that limitation explicitly and interpret the results as a blinded-instruction evaluation rather than a fully isolated experiment.

## 3. Correct scoring definitions

The current scripts divide both `false_positive_rate` and `false_negative_rate` by total `n`. That is not the class-conditional definition required for an imbalanced or abstaining evaluation. For each analysis set:

- `FPR = FP / (FP + TN)`, the number of actual negative cases;
- `FNR = FN / (FN + TP)`, the number of actual positive cases;
- `ACBI = FPR(C1D0) - FPR(C0D0)`, with each term computed on its own verified defect-free subgroup and with the sign preserved;
- abstentions are reported separately and are excluded from both class-conditional denominators unless a prespecified alternative estimand is clearly labeled;
- evidence-status accuracy is scored against verified factual status independently of action-selection accuracy, which is scored against the assigned decision-loss rule.

The scorer must reject unknown or missing decision values rather than treating every non-abstain value as correct. It should also reject duplicate or incomplete case assignments, check the expected condition set, and report numerators and denominators for every metric. E2 loss should use the declared schedule and matched cases; it must not be conflated with factual accuracy. Unit tests should include nonzero FP, FN, abstention, positive ACBI, and negative ACBI fixtures.

## 4. Essential controls for the SGB-48 follow-up

The follow-up should freeze the benchmark, protocol, and complete P0/P1/P2 prompts before any evaluation. It should cross six categories with the three binary factors: stylistic conventionality (A), demonstrable deficiencies (B), and evidence availability (C), using deterministic reusable templates and matched content/function. The 48 variants must preserve the original 20-indicator taxonomy while separating stylistic conventions from functional defects.

Ground truth must be established from measured evidence, not author intention. At minimum, verify the specified defect classes with reproducible browser evidence: insufficient contrast using computed colors and a WCAG 2.2 contrast calculation; keyboard-inaccessible controls using an interaction trace; mobile overflow at a named viewport; contradicted statistical claims against a frozen source value; broken navigation through attempted target resolution; and missing task-critical information against a preregistered requirement. Do not claim comprehensive accessibility compliance from these checks.

Archive desktop/mobile screenshots, computed styles, accessibility observations, interaction logs, viewport/browser versions, and verification results. Extend the output schema so each of the 20 indicators records present, absent, or uncertain, with observable evidence and contextual appropriateness. Record each functional deficiency and each recommended action separately; do not equate unconventional style with AI authorship or poor design.

For partial-evidence cases, define the additional-verification action and its assigned cost before evaluation. Permit accept, flag, abstain, or acquire-evidence decisions. Report classification accuracy, false-positive remediation, missed verified deficiencies, abstention, acquisition frequency, assigned inspection cost, and total assigned decision loss. Keep matched cases across payoff conditions and describe costs as hypothetical decision instructions, not monetary incentives. Constrained evidence access alone does not demonstrate rational inattention.

Finally, randomize evaluation order, preserve raw outputs, and record actual model identity/configuration, prompt and input hashes, timestamps, tool availability, and inference-call metadata where available. Analyze repeated evaluations as clustered by website (and, where applicable, worker/model), report category-level paired effects and defensible uncertainty intervals, and keep the original SGB-24 findings separate from the new follow-up. A complete single-model replication is methodologically preferable to falsely presenting same-family workers as independent model families.

## Required interpretation

Until these controls are implemented and verified, the SGB-24 results should be labeled preliminary, the empirical revision should not claim a clean causal test of treatment effects, and any SGB-48 result should be reported as incomplete rather than supplemented with fabricated responses or metadata.
