# Reproduction and verification

Run from the repository root:

```powershell
python benchmark/v3/generate_sgb48.py
python benchmark/v3/verify_sgb48.py
python benchmark/v3/freeze_ground_truth.py
python -m pytest tests/test_metrics.py
python analysis/score_sgb48.py experiments/v3/raw/P0.jsonl experiments/v3/raw/P1.jsonl experiments/v3/raw/P2.jsonl
python analysis/score_e1.py experiments/raw/P0.jsonl experiments/raw/P1.jsonl experiments/raw/P2.jsonl
python analysis/score_pilots.py experiments/raw/E2_P1.jsonl experiments/raw/E2_P2.jsonl experiments/raw/E3_P1.jsonl experiments/raw/E3_P2.jsonl
python submission/HCII2027/build_submission.py
```

The v3 generator creates opaque IDs, while `ground_truth_controlled.json` remains a controlled scoring artifact and must not be exposed to evaluators. Playwright Chromium archives desktop/mobile screenshots, computed properties, and verification results. The current worker runs were same-family Codex contexts with filesystem instruction isolation rather than hardened process sandboxes; this limitation must be retained in any replication report. Existing SGB-24 raw data and results are preserved unchanged, with corrected metrics written under `results/v3/original_sgb24/`.
