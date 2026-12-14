"""Compute initial/final coverage and unresolved handling from observed artifacts."""
from __future__ import annotations

import argparse
from pathlib import Path

from v4_common import INITIAL_PATH, final_stage_rows, load_final, load_initial, terminal_outcome, write_json


def summarize(rows: list[dict], stage: str, denominator_n: int | None = None) -> dict:
    n = len(rows)
    denominator_n = n if denominator_n is None else denominator_n
    terminal = sum(terminal_outcome(r) in {"correct_terminal", "false_positive", "false_negative"} for r in rows)
    accept = sum(r.get("decision") in {"accept", "flag_for_remediation"} for r in rows)
    return {
        "stage": stage,
        "n_total": n,
        "n_accept_or_flag": accept,
        "n_terminal_abstention": sum(terminal_outcome(r) == "abstention" for r in rows),
        "n_acquisition_requests": sum(terminal_outcome(r) == "acquisition" for r in rows),
        "n_unresolved": sum(terminal_outcome(r) == "unresolved" for r in rows),
        "n_terminal_classifications": terminal,
        "coverage": accept / denominator_n if denominator_n else None,
        "coverage_denominator_n": denominator_n,
        "coverage_definition": "(accept + flag_for_remediation) / total",
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--final", type=Path, default=None, help="optional continuation final_decisions.jsonl")
    parser.add_argument("--out", type=Path, default=Path("results/v4/decision_coverage.json"))
    args = parser.parse_args()
    initial = load_initial()
    final = load_final(args.final)
    resolved, unresolved = final_stage_rows(initial, final)
    result = {
        "inputs": {"initial": str(INITIAL_PATH), "final": str(args.final or "experiments/followup/final_decisions.jsonl")},
        "initial": summarize(initial, "initial"),
        "final": summarize(resolved, "final_observed", denominator_n=len(initial)) if resolved else {"stage": "final_observed", "n_total": 0, "coverage_denominator_n": len(initial), "coverage": None, "status": "no final decision artifact"},
        "unresolved_after_initial_acquisition": len(unresolved),
        "unresolved_case_keys": [{"prompt": r.get("prompt"), "website_id": r.get("website_id")} for r in unresolved],
        "unresolved_policy": "unresolved cases are excluded from final denominators and reported separately; no missing decision is treated as a successful classification",
    }
    write_json(args.out, result)
    print(result)


if __name__ == "__main__":
    main()
