"""Factorial and matched-block summaries from the existing SGB-48 observations."""
from __future__ import annotations

import argparse
from collections import defaultdict
from pathlib import Path

from v4_common import final_stage_rows, load_final, load_initial, terminal_outcome, write_json


def cell(rows: list[dict]) -> dict:
    n = len(rows); positives = sum(r["ground_truth"] == "deficiency_present" for r in rows); negatives = n - positives
    fp = sum(terminal_outcome(r) == "false_positive" for r in rows); fn = sum(terminal_outcome(r) == "false_negative" for r in rows)
    terminal = sum(terminal_outcome(r) in {"correct_terminal", "false_positive", "false_negative"} for r in rows)
    return {"n": n, "positive_n": positives, "negative_n": negatives, "terminal_n": terminal,
            "accept_or_flag_n": sum(r.get("decision") in {"accept", "flag_for_remediation"} for r in rows),
            "acquisition_n": sum(terminal_outcome(r) == "acquisition" for r in rows),
            "abstention_n": sum(terminal_outcome(r) == "abstention" for r in rows),
            "unresolved_n": sum(terminal_outcome(r) == "unresolved" for r in rows),
            "FP": fp, "FN": fn, "FPR": fp / negatives if negatives else None, "FNR": fn / positives if positives else None,
            "terminal_accuracy": sum(terminal_outcome(r) == "correct_terminal" for r in rows) / terminal if terminal else None,
            "coverage": sum(r.get("decision") in {"accept", "flag_for_remediation"} for r in rows) / n if n else None}


def grouped(rows: list[dict], field: str) -> dict:
    groups = defaultdict(list)
    for row in rows: groups[str(row.get(field))].append(row)
    return {key: cell(value) for key, value in sorted(groups.items())}


def matched_category_effects(rows: list[dict]) -> list[dict]:
    by = defaultdict(list)
    for row in rows: by[(row.get("prompt"), row.get("category"), row.get("B_deficiency"), row.get("C_evidence"), row.get("A_conventionality"))].append(row)
    out = []
    for key in sorted({k[:-1] for k in by}):
        low = by.get((*key, "low"), []); high = by.get((*key, "high"), [])
        if not low or not high: continue
        l, h = cell(low), cell(high)
        out.append({"prompt": key[0], "category": key[1], "B_deficiency": key[2], "C_evidence": key[3],
                    "low_coverage": l["coverage"], "high_coverage": h["coverage"],
                    "coverage_high_minus_low": h["coverage"] - l["coverage"],
                    "low_FPR": l["FPR"] if key[2] == "absent" else None,
                    "high_FPR": h["FPR"] if key[2] == "absent" else None,
                    "ACBI_contribution": (h["FPR"] - l["FPR"]) if key[2] == "absent" and h["FPR"] is not None and l["FPR"] is not None else None})
    return out


def analyze(rows: list[dict], stage: str) -> dict:
    return {"stage": stage, "by_prompt": grouped(rows, "prompt"), "by_evidence_condition": grouped(rows, "C_evidence"),
            "by_conventionality": grouped(rows, "A_conventionality"), "by_deficiency": grouped(rows, "B_deficiency"),
            "by_category": grouped(rows, "category"), "by_defect_type": grouped([r for r in rows if r.get("defect_type")], "defect_type"),
            "matched_category_effects": matched_category_effects(rows),
            "pseudoreplication_note": "categories are matched blocks; rows are repeated evaluations and are not treated as independent website samples"}


def main() -> None:
    parser = argparse.ArgumentParser(); parser.add_argument("--final", type=Path, default=None); parser.add_argument("--out", type=Path, default=Path("results/v4/factorial_analysis.json")); args = parser.parse_args()
    initial = load_initial(); final = load_final(args.final); resolved, unresolved = final_stage_rows(initial, final)
    result = {"initial": analyze(initial, "initial"), "final_observed": analyze(resolved, "final_observed") if resolved else {"status": "no final decision artifact"},
              "unresolved_after_initial_acquisition": len(unresolved)}
    write_json(args.out, result); print(result)


if __name__ == "__main__": main()
