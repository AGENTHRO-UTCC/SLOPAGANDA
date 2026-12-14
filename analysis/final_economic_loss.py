"""Observed and retrospective sensitivity analysis for decision loss.

Acquisition costs are taken from observed request records. The cost grid is a
clearly labelled sensitivity analysis, not a claim about experimentally
manipulated incentives.
"""
from __future__ import annotations

import argparse
from pathlib import Path

from v4_common import acquisition_cost, final_stage_rows, load_final, load_initial, terminal_outcome, write_json


def loss(rows: list[dict], c_fp: float, c_fn: float, c_abstain: float, c_info_override: float | None = None) -> dict:
    counts = {key: 0 for key in ("false_positive", "false_negative", "abstention", "acquisition", "correct_terminal", "unresolved")}
    info_cost = 0.0
    acquisition_events = 0
    for row in rows:
        outcome = terminal_outcome(row); counts[outcome] += 1
        if "acquisition_event_cost" in row:
            acquisition_events += 1
            info_cost += c_info_override if c_info_override is not None else float(row["acquisition_event_cost"])
        elif outcome == "acquisition":
            acquisition_events += 1
            info_cost += c_info_override if c_info_override is not None else acquisition_cost(row)
    counts["acquisition"] = acquisition_events
    observed = c_fp * counts["false_positive"] + c_fn * counts["false_negative"] + c_abstain * counts["abstention"] + info_cost
    unresolved_positive = sum(r["ground_truth"] == "deficiency_present" and terminal_outcome(r) == "unresolved" for r in rows)
    return {"counts": counts, "information_cost": info_cost, "observed_assigned_loss": observed,
            "unresolved_positive_count": unresolved_positive,
            "conservative_unresolved_positive_loss": observed + c_fn * unresolved_positive,
            "costs": {"false_positive": c_fp, "false_negative": c_fn, "terminal_abstention": c_abstain,
                      "information_acquisition": c_info_override if c_info_override is not None else "observed per request"}}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--final", type=Path, default=None)
    parser.add_argument("--out", type=Path, default=Path("results/v4/final_economic_loss.json"))
    args = parser.parse_args()
    initial = load_initial(); final = load_final(args.final); resolved, unresolved = final_stage_rows(initial, final)
    # For initial observations, acquisition is an intermediate action and its recorded cost is included.
    observed = {"initial": loss(initial, 2, 2, 1),
                "final_observed": loss(resolved, 2, 2, 1) if resolved else {"status": "no final decision artifact"}}
    sensitivity = []
    for c_fp in (2, 10):
        for c_fn in (2, 10):
            for c_info in (0.5, 1, 2, 5):
                sensitivity.append(loss(initial, c_fp, c_fn, 1, c_info) | {"analysis_stage": "initial_retrospective", "retrospective": True})
    result = {"observed": observed, "retrospective_sensitivity": sensitivity,
              "unresolved_after_initial_acquisition": len(unresolved),
              "economic_interpretation_limit": "cost grid is normative retrospective sensitivity; no original incentive manipulation is inferred",
              "unresolved_policy": "unresolved cases are not charged as abstentions; conservative sensitivity reports unresolved positives as missed detections"}
    write_json(args.out, result); print(result)


if __name__ == "__main__":
    main()
