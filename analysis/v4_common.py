"""Shared loaders and definitions for the v4 statistical audit.

This module never creates observations. It only normalizes fields already present
in repository artifacts and joins final decisions to the controlled ledger for
analysis after evaluation has finished.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Iterable

ROOT = Path(__file__).resolve().parents[1]
INITIAL_PATH = ROOT / "results" / "v3" / "sgb48" / "scored_observations.json"
LEDGER_PATH = ROOT / "benchmark" / "v3" / "ground_truth_controlled.json"
FOLLOWUP_DIR = ROOT / "experiments" / "followup"

DECISION_ALIASES = {"flag": "flag_for_remediation", "do_not_flag": "accept"}
TERMINAL_DECISIONS = {"accept", "flag_for_remediation"}
ALL_DECISIONS = TERMINAL_DECISIONS | {"abstain", "acquire_evidence"}


def read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8-sig"))


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8-sig").splitlines() if line.strip()]


def normalize_decision(value: Any) -> str | None:
    if value is None:
        return None
    return DECISION_ALIASES.get(str(value), str(value))


def ground_truth(row: dict[str, Any], ledger: dict[str, dict[str, Any]]) -> str:
    b = row.get("B_deficiency")
    if b is None:
        truth = ledger[row["website_id"]]
        b = truth["B_deficiency"]
    return "deficiency_present" if b == "present" else "deficiency_absent"


def enrich(row: dict[str, Any], ledger: dict[str, dict[str, Any]]) -> dict[str, Any]:
    out = dict(row)
    truth = ledger.get(row.get("website_id"), {})
    out["decision"] = normalize_decision(out.get("decision", out.get("final_action")))
    out["ground_truth"] = ground_truth(out, ledger)
    out.setdefault("A_conventionality", truth.get("A_conventionality"))
    out.setdefault("B_deficiency", truth.get("B_deficiency"))
    out.setdefault("C_evidence", truth.get("C_evidence"))
    out.setdefault("category", truth.get("category"))
    out.setdefault("defect_type", truth.get("defect_type"))
    out.setdefault("evidence_requests", [])
    return out


def load_ledger() -> dict[str, dict[str, Any]]:
    raw = read_json(LEDGER_PATH)
    return {row["website_id"]: row for row in raw["sites"]}


def load_initial() -> list[dict[str, Any]]:
    ledger = load_ledger()
    return [enrich(row, ledger) for row in read_json(INITIAL_PATH)]


def load_final(path: Path | None = None) -> list[dict[str, Any]]:
    """Load documented final decisions, if present; empty means unavailable."""
    path = path or (FOLLOWUP_DIR / "final_decisions.jsonl")
    if not path.exists():
        return []
    ledger = load_ledger()
    return [enrich(row, ledger) for row in read_jsonl(path)]


def acquisition_cost(row: dict[str, Any]) -> float:
    direct = row.get("assigned_cost", row.get("assigned_cost_units"))
    if direct is not None:
        return float(direct)
    total = 0.0
    for request in row.get("evidence_requests") or []:
        if not isinstance(request, dict):
            continue
        value = request.get("cost", request.get("assigned_cost", request.get("assigned_cost_units")))
        if value is not None:
            total += float(value)
    return total


def terminal_outcome(row: dict[str, Any]) -> str:
    decision = row.get("decision")
    if decision == "abstain":
        return "abstention"
    if decision == "acquire_evidence":
        return "acquisition"
    if decision not in TERMINAL_DECISIONS:
        return "unresolved"
    positive = row["ground_truth"] == "deficiency_present"
    flagged = decision == "flag_for_remediation"
    if flagged and not positive:
        return "false_positive"
    if not flagged and positive:
        return "false_negative"
    return "correct_terminal"


def resolve_final_rows(initial: Iterable[dict[str, Any]], final: Iterable[dict[str, Any]]) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """Match final rows by prompt and website, preserving missing cases."""
    final_index = {(r.get("prompt"), r.get("website_id")): r for r in final}
    resolved, unresolved = [], []
    for row in initial:
        key = (row.get("prompt"), row.get("website_id"))
        if key in final_index:
            merged = dict(row)
            continuation = final_index[key]
            merged["acquisition_event_cost"] = acquisition_cost(row)
            merged.update(continuation)
            merged["initial_decision"] = row.get("decision")
            merged["decision"] = normalize_decision(continuation.get("decision", continuation.get("final_action")))
            merged["continuation_acquisition_cost"] = acquisition_cost(continuation)
            resolved.append(merged)
        elif row.get("decision") == "acquire_evidence":
            unresolved.append(row)
    return resolved, unresolved


def final_stage_rows(initial: list[dict[str, Any]], final: list[dict[str, Any]]) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """Return all terminal final decisions plus completed continuations."""
    resolved, unresolved = resolve_final_rows(initial, final)
    direct = [row for row in initial if row.get("decision") in {"accept", "flag_for_remediation", "abstain"}]
    return direct + resolved, unresolved


def write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n", encoding="utf-8")
