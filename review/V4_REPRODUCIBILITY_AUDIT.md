# V4 reproducibility audit

- Initial raw files: `experiments/v3/raw/P0.jsonl`, `P1.jsonl`, `P2.jsonl`.
- Continuation records: `experiments/followup/` (80 requests, 80 responses, 40 final decisions, 40 unresolved).
- Frozen benchmark and measured browser artifacts: `benchmark/v3/`.
- Corrected analyses: `analysis/decision_coverage.py`, `selective_accuracy.py`, `final_economic_loss.py`, `factorial_analysis.py`.
- Outputs: `results/v4/`.
- Tests: `python -m pytest tests/test_metrics.py tests/test_v4_analysis.py -q`.

The audit found no fabricated missing metadata. Model invocation identifiers and unavailable runtime evidence remain unavailable rather than being inferred. Repeated evaluations are not treated as independent website samples.
