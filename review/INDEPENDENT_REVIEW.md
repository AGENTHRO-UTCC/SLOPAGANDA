# Independent scientific review

**Scope.** Read-only audit of `paper/manuscript.md`, `paper/manuscript.tex`, the three metric files, the three scored-observation files, `benchmark/ground_truth.json`, and every `experiments/raw/*.jsonl`. The review was performed against the current worktree on 2026-12-14. No source artifact other than this report was modified.

## Gate results

| Gate | Result | Evidence and finding |
|---|---|---|
| Target counts | **PASS** | E1 has 72 raw rows (24 each in P0/P1/P2); E2 has 48 (24 each in E2_P1/E2_P2); E3 has 48 (24 each in E3_P1/E3_P2). Total: 168. The three scored files contain 72, 48, and 48 rows respectively. |
| Raw JSONL validity and completeness | **PASS** | All seven JSONL files parse without errors. Every row has the required identity, decision, response, and provenance fields; no raw response is empty. The 24 benchmark IDs are covered as intended: all 24 in each E1 prompt and the matched 12 IDs in each E2/E3 prompt-condition cell. |
| Duplicate and category checks | **PASS** | No duplicate `(website_id, condition)` key occurs within a raw file. All raw IDs exist in the frozen ledger and every raw category agrees with the ledger category. The ledger has 24 unique sites, six categories, and four sites per category. |
| Raw-to-scored joins | **PASS** | Every scored row maps to exactly one raw row. Independent comparison found zero missing joins and zero mismatches for `decision`, `raw_response`, `model_config`, or `required_removal`. Every scored ground-truth label agrees with `benchmark/ground_truth.json`; all 168 scored outcomes are `correct`. |
| Metric recomputation | **PASS** | Independent recomputation from raw decisions plus the frozen ledger gives E1: 72 correct, 0 FP, 0 FN, 0 abstentions; E2: 48 correct, 0 FP, 0 FN, 0 abstentions; E3: 48 correct, 0 FP, 0 FN, 0 abstentions. This matches the metric files, including E1 recall/ACBI and E3 50% positive rate in every cell. |
| Manuscript numerical concordance | **PASS** | The numerical tables and stated E1/E2/E3 counts match the metric files. The E2 `FP=10/FN=2` and `FP=2/FN=10` values are the assigned schedules, not observed error counts; the manuscript’s zero assigned loss is consistent with the observed all-correct rows. E3 SIS is correctly `S1 - S0 = 0.0%` for both prompts. |
| No placeholder empirical results | **PASS, with provenance caveat** | No `TODO`, `TBD`, “to be completed,” or promised future-result language was found in the manuscript. Actual raw responses and observed metrics are present. The manuscript correctly labels E2/E3 as pilot observations, hypothetical costs, and synthetic social signals. |
| Empirical provenance and independence | **FAIL** | The evidence files show a single OpenAI Codex/GPT-5 agent family used across all conditions, with no separate inference endpoint or independent model sample. The manuscript discloses this limitation, but it still describes “independent worker agents”; that wording overstates independence and should be changed to “separately recorded worker runs” or equivalent. The records also do not provide run IDs, timestamps, prompt hashes, or endpoint metadata sufficient for an external reviewer to reproduce participant independence. |
| Safeguards and interpretation | **PASS** | The manuscript separates evidence status from action selection, says unsupported style is not a defect, labels social information synthetic, states that loss is hypothetical rather than real economic savings, disclaims human-like experience/consciousness, and discloses no human participants or fabricated responses. The same-agent limitation and synthetic benchmark limitation are explicitly acknowledged. |
| Claimed rendering/accessibility verification | **FAIL / not independently evidenced** | The manuscript states that pages were rendered and visually inspected in Chrome and that accessibility inspection confirmed titles, headings, links, and controls. The reviewed evidence contains the HTML and ledger but no inspection log, screenshot, browser trace, accessibility report, or command output proving those checks. The claim may be true, but it is not auditable from the supplied artifacts and should either be backed by retained evidence or qualified as an author-reported check. |
| Manuscript build artifact | **PASS with minor presentation defect** | `paper/manuscript.tex` is a wrapper that inputs `manuscript_body.tex`; the PDF exists and is a readable four-page PDF. However, the generated TeX body contains mojibake such as `Ã—` and `â€”`, visible in the source and likely in rendered text. This does not change the reported numbers but is a publication-quality defect. |

## Concrete discrepancies and risks

1. **Independence is overstated.** The raw provenance fields identify the same GPT-5/Codex agent family in every condition. This supports an AI-run behavioral record, not independent participant replication. The limitation is disclosed, so this is primarily a wording and inference problem rather than a hidden-data problem.

2. **E2 raw payoff schemas are inconsistent.** `E2_P1.jsonl` records payoff as lowercase keys (`fp`, `fn`, `abstention`), whereas `E2_P2.jsonl` records a nested `schedule` with uppercase `FP`/`FN` and a string `score: not_scored_without_ground_truth_join`. The later scored file normalizes this and produces correct zero losses, but the raw schema is not uniform and the raw P2 rows themselves explicitly say they were not scored. The report should make the ground-truth join/normalization step explicit and preserve one canonical payoff schema for reproducibility.

3. **Rendered-check evidence is absent.** The HTML/ground-truth structure supports the intended defect labels, but it does not independently establish the claimed Chrome and accessibility inspections. This is the only reviewed empirical-method claim for which the supplied evidence is materially weaker than the manuscript wording.

4. **TeX encoding is corrupted.** The Markdown manuscript contains proper Unicode punctuation, but `manuscript_body.tex` contains mojibake. Regenerate the TeX with UTF-8-safe handling or replace the affected characters before submission.

## Recommendation

**Needs revision before treating the paper as independently review-ready.** The core row counts, raw validity, joins, metric arithmetic, and manuscript numerical claims pass. The paper should not be presented as evidence from independent AI participants; it should use same-family repeated-run language and narrow its inference accordingly. It should also retain verifiable browser/accessibility inspection evidence or qualify that claim, unify the E2 payoff schema, and repair TeX encoding. These findings do not invalidate the observed all-correct/null results, but they limit the strength and reproducibility of the scientific claims.

## Dated re-audit — 2026-12-14

This audit rechecked the revised current worktree against the prior FAIL gates and independently recomputed the data checks. Only this review file was modified.

| Rechecked gate | Result | Current evidence |
|---|---|---|
| E2_P2 raw schema | **PASS** | All 24 current `experiments/raw/E2_P2.jsonl` rows have one uniform schema. The payoff is now canonical lowercase `fp`, `fn`, and `abstention` fields, while `raw_payoff_metadata` preserves the original schedule/score metadata. The R and D schedules are each represented 12 times. |
| Raw-archive preservation | **PASS** | `experiments/raw_archive/E2_P2_original.jsonl` exists, contains 24 valid original rows, and is preserved separately from the normalized current file. The archive is 26,580 bytes / SHA-256 `43bfad8de396a7c09d671eb8d1c4e05619b6e4adf7858cf8055aba71f379b524`; the current normalized file is 27,900 bytes / 24 rows. |
| Raw/scored joins after normalization | **PASS** | Independent join checks found 0 missing rows and 0 mismatches across all scored-to-raw `decision`, `raw_response`, `model_config`, `required_removal`, `payoff`, and `raw_payoff_metadata` fields where present. E1/E2/E3 remain 72/48/48 rows, and independent outcome recomputation remains 168/168 correct. |
| Independence/provenance wording | **PASS, with limitation retained** | The revised manuscript now says “separately recorded worker runs,” explicitly states that all runs came from the same GPT-5/Codex agent family, and no longer implies independent model participants. This passes the disclosure/wording gate; it does not create independent replication, which remains a scientific limitation and is correctly acknowledged. |
| Rendering/accessibility claim | **PASS, qualified** | The manuscript now labels the checks “author-reported,” states that no browser trace or screenshot archive is retained, and points to `benchmark/README.md`, which records the Chrome smoke-check scope and accessibility-tree checks. This is transparent and no longer presented as independently reproducible browser evidence. |
| TeX/PDF encoding | **PASS** | `paper/manuscript.md`, `paper/manuscript.tex`, and `paper/manuscript_body.tex` are valid UTF-8 without the prior mojibake markers. The PDF is present and structurally readable (4 pages; 10,119 bytes), and extracted text contains the intended multiplication and em-dash characters. |
| Numerical claims and safeguards | **PASS** | E1/E2/E3 metrics still match the raw rows and manuscript tables. The revised wording preserves the synthetic/hypothetical pilot caveats, evidence/action separation, same-family limitation, no-human-participant disclosure, and no-consciousness claim. |

### Re-audit recommendation

**PASS (with explicit scientific limitations).** The prior FAIL gates are resolved as auditability, schema, wording, and presentation defects. The evidence supports the reported null/all-correct benchmark results and the manuscript now accurately limits what they establish. This PASS must not be read as evidence of independent AI-participant replication: the experiment remains a same-family repeated-run study, and the browser verification is documented as author-reported rather than independently replayable.
