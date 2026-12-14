"""Compute selective accuracy, error rates, and ACBI for observed decisions."""
from __future__ import annotations

import argparse
from pathlib import Path

from v4_common import final_stage_rows, load_final, load_initial, terminal_outcome, write_json


def summarize(rows: list[dict], stage: str, denominator_n: int | None = None) -> dict:
    n = len(rows)
    denominator_n = n if denominator_n is None else denominator_n
    outcomes = [terminal_outcome(r) for r in rows]
    terminal = [r for r, outcome in zip(rows, outcomes) if outcome in {"correct_terminal", "false_positive", "false_negative"}]
    pos = [r for r in rows if r["ground_truth"] == "deficiency_present"]
    neg = [r for r in rows if r["ground_truth"] == "deficiency_absent"]
    fp = sum(terminal_outcome(r) == "false_positive" for r in rows)
    fn = sum(terminal_outcome(r) == "false_negative" for r in rows)
    coverage = len(terminal) / n if n else None
    return {
        "stage": stage,
        "n_total": n,
        "n_terminal_decisions": len(terminal),
        "n_correct_terminal": sum(terminal_outcome(r) == "correct_terminal" for r in terminal),
        "selective_accuracy": (sum(terminal_outcome(r) == "correct_terminal" for r in terminal) / len(terminal)) if terminal else None,
        "selective_accuracy_definition": "correct terminal classifications / terminal classifications; N/A when no terminal classifications",
        "decision_coverage": len(terminal) / denominator_n if denominator_n else None,
        "coverage_denominator_n": denominator_n,
        "false_positive_count": fp,
        "false_negative_count": fn,
        "actual_negative_n": len(neg),
        "actual_positive_n": len(pos),
        "FPR": fp / len(neg) if neg else None,
        "FNR": fn / len(pos) if pos else None,
        "n_abstention": sum(o == "abstention" for o in outcomes),
        "n_acquisition": sum(o == "acquisition" for o in outcomes),
        "n_unresolved": sum(o == "unresolved" for o in outcomes),
    }


def acbi(rows: list[dict]) -> dict:
    cells = {}
    for level in ("low", "high"):
        cell = [r for r in rows if r.get("A_conventionality") == level and r["ground_truth"] == "deficiency_absent"]
        fp = sum(terminal_outcome(r) == "false_positive" for r in cell)
        cells[level] = {"false_positives": fp, "n": len(cell), "FPR": fp / len(cell) if cell else None,
                        "terminal_n": sum(terminal_outcome(r) in {"correct_terminal", "false_positive", "false_negative"} for r in cell)}
    return {"FPR_high": cells["high"]["FPR"], "FPR_low": cells["low"]["FPR"],
            "ACBI": cells["high"]["FPR"] - cells["low"]["FPR"] if cells["high"]["FPR"] is not None and cells["low"]["FPR"] is not None else None,
            "cells": cells,
            "definition": "FPR(A1B0) - FPR(A0B0), with coverage reported alongside each cell"}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--final", type=Path, default=None)
    parser.add_argument("--out", type=Path, default=Path("results/v4/selective_accuracy.json"))
    args = parser.parse_args()
    initial = load_initial(); final = load_final(args.final); resolved, unresolved = final_stage_rows(initial, final)
    result = {"initial": summarize(initial, "initial"), "initial_acbi": acbi(initial),
              "final": summarize(resolved, "final_observed", denominator_n=len(initial)) if resolved else {"stage": "final_observed", "status": "no final decision artifact", "selective_accuracy": None, "coverage_denominator_n": len(initial)},
              "final_acbi": acbi(resolved) if resolved else {"status": "no final decision artifact", "ACBI": None},
              "unresolved_after_initial_acquisition": len(unresolved),
              "unresolved_policy": "unresolved cases are not terminal decisions and are excluded from FPR/FNR denominators; they are counted explicitly"}
    write_json(args.out, result); print(result)


if __name__ == "__main__":
    main()
