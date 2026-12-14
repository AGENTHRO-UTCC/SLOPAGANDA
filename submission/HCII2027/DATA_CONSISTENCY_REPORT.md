# V5 data consistency report

Generated from `results/v5/publication_metrics.json` by `build_v5_figures.py`.

| Quantity | Verified value |
|---|---:|
| Initial evaluations | 144 |
| Initial terminal decisions | 64 |
| Initial acquisition requests | 80 |
| Reconstructed continuations | 40 |
| Unresolved cases | 40 |
| Final observed terminal decisions | 104 |
| Final observed coverage | 104/144 (72.2%) |
| Final selective accuracy | 72/104 (69.2%) |

Prompt-specific initial outcomes are P0: 16 terminal and 32 acquisition; P1: 48 terminal (40 correct, 8 incorrect); P2: 48 acquisition and no terminal decision. The v5 builder imports `normalize_decision` and `terminal_outcome` from `analysis/v4_common.py`, so `do_not_flag` is normalized to `accept` before counting. Raw JSONL observations and the controlled ledger were read but not modified.

The continuation records remain separated from initial sessions. Unresolved cases are not included in terminal accuracy denominators. Economic values are retrospective hypothetical assigned-loss calculations and do not demonstrate rational inattention or an optimal policy.

