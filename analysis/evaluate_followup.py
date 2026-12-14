"""Reconstruct v4 continuation evaluations from archived, evaluator-visible evidence.

This module deliberately does not load the controlled ground-truth ledger.  It
uses only the original P0/P2 rows and the frozen browser-verification artifact.
Ledger-based scoring remains a separate analysis concern.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "experiments" / "v3" / "raw"
VERIFY_PATH = ROOT / "benchmark" / "v3" / "verification" / "verification_results.json"
OUT_DIR = ROOT / "experiments" / "followup"


def load_jsonl(path: Path) -> list[dict[str, Any]]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8-sig").splitlines() if line.strip()]


def stable_hash(value: Any) -> str:
    payload = json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def evidence_for(site: dict[str, Any], verification: dict[str, Any]) -> dict[str, Any]:
    """Return only observations present in the frozen browser artifact."""
    desktop = site["viewports"]["desktop"]
    mobile = site["viewports"]["mobile"]
    return {
        "evidence_source": "benchmark/v3/verification/verification_results.json",
        "browser": verification.get("browser"),
        "desktop": {
            "viewport": desktop.get("viewport"),
            "scroll_width": desktop.get("scrollWidth"),
            "overflow": desktop.get("overflow"),
            "button_count": len(desktop.get("buttons", [])),
            "links": desktop.get("links", []),
            "inputs": desktop.get("inputs", []),
            "body_color": desktop.get("bodyColor"),
            "body_background": desktop.get("bodyBackground"),
        },
        "mobile": {
            "viewport": mobile.get("viewport"),
            "scroll_width": mobile.get("scrollWidth"),
            "overflow": mobile.get("overflow"),
            "button_count": len(mobile.get("buttons", [])),
            "links": mobile.get("links", []),
            "inputs": mobile.get("inputs", []),
            "body_color": mobile.get("bodyColor"),
            "body_background": mobile.get("bodyBackground"),
        },
        "screenshots": {
            "desktop": f"benchmark/v3/verification/screenshots/desktop/{site['file'][:-5]}.png",
            "mobile": f"benchmark/v3/verification/screenshots/mobile/{site['file'][:-5]}.png",
        },
        "unavailable_checks": [
            "keyboard_focus_and_activation",
            "computed_text_contrast_ratio",
            "navigation_activation",
            "form_submission_behavior",
            "accessibility_tree",
        ],
        "reconstructed_context": True,
    }


def request_texts(row: dict[str, Any]) -> list[dict[str, Any]]:
    requests = row.get("evidence_requests") or []
    return [
        {
            "request": item.get("request"),
            "assigned_cost": item.get("assigned_cost", item.get("assigned_cost_units")),
        }
        for item in requests
    ]


def evaluate(row: dict[str, Any], evidence: dict[str, Any]) -> tuple[dict[str, Any] | None, dict[str, Any] | None]:
    """Make a terminal decision only when archived evidence supports one."""
    d, m = evidence["desktop"], evidence["mobile"]
    observed_deficiencies: list[dict[str, Any]] = []
    if d["overflow"] or m["overflow"]:
        observed_deficiencies.append({
            "type": "mobile_viewport_overflow" if m["overflow"] else "desktop_layout_overflow",
            "evidence": {
                "desktop_scroll_width": d["scroll_width"],
                "mobile_scroll_width": m["scroll_width"],
                "desktop_overflow": d["overflow"],
                "mobile_overflow": m["overflow"],
                "viewport_measurements": True,
            },
        })

    # Only overflow and the archived DOM observations are directly testable here.
    # Do not infer keyboard, contrast, navigation, or form results from absence.
    if observed_deficiencies:
        response = {
            "continuation_type": "reconstructed_context",
            "method": "deterministic_evaluation_of_original_response_plus_archived_browser_evidence",
            "evidence_status": "verified_deficiency",
            "decision": "flag_for_remediation",
            "functional_deficiencies": observed_deficiencies,
            "recommended_actions": [
                "Fix the measured viewport overflow and re-run desktop/mobile verification."
            ],
            "unavailable_checks": evidence["unavailable_checks"],
        }
        return response, None

    unresolved = {
        "reason": "required continuation checks are absent from archived verification artifacts",
        "missing_evidence": evidence["unavailable_checks"],
        "terminal_decision_not_made": True,
    }
    return None, unresolved


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=OUT_DIR)
    args = parser.parse_args()
    out = args.output
    out.mkdir(parents=True, exist_ok=True)

    verification_doc = json.loads(VERIFY_PATH.read_text(encoding="utf-8-sig"))
    verification = {item["website_id"]: item for item in verification_doc["results"]}
    source_rows = load_jsonl(RAW_DIR / "P0.jsonl") + load_jsonl(RAW_DIR / "P2.jsonl")
    requests = [row for row in source_rows if row.get("decision") == "acquire_evidence"]
    if len(requests) != 80:
        raise SystemExit(f"expected 80 acquisition requests, found {len(requests)}")

    now = datetime.now(timezone.utc).isoformat()
    request_records: list[dict[str, Any]] = []
    response_records: list[dict[str, Any]] = []
    decision_records: list[dict[str, Any]] = []
    unresolved_records: list[dict[str, Any]] = []

    for ordinal, row in enumerate(requests, start=1):
        site = verification.get(row["website_id"])
        base = {
            "continuation_id": f"followup-{ordinal:03d}",
            "website_id": row["website_id"],
            "prompt": row["prompt"],
            "experiment": row.get("experiment", row.get("study_id")),
            "original_input_hash": stable_hash({k: row.get(k) for k in ("website_id", "prompt", "indicators", "evidence_requests")} ),
            "original_response": row.get("raw_response"),
            "requested_evidence": request_texts(row),
            "evidence_acquisition_count": len(row.get("evidence_requests") or []),
            "assigned_acquisition_cost": sum((x["assigned_cost"] or 0) for x in request_texts(row)),
            "actual_model_config": row.get("actual_model_config"),
            "invocation_id": None,
            "timestamp": now,
            "metadata_status": "invocation_id_and_original_timestamp_unavailable; not fabricated",
            "reconstructed_context": True,
        }
        if site is None:
            unresolved_records.append({**base, "unresolved": {"reason": "no matching archived verification artifact"}})
            request_records.append(base)
            continue
        evidence = evidence_for(site, verification_doc)
        request_records.append({**base, "evidence_supplied": evidence})
        response, unresolved = evaluate(row, evidence)
        if response is not None:
            response_records.append({**base, "evidence_supplied": evidence, "continuation_response": response})
            decision_records.append({
                **base,
                "evidence_supplied": evidence,
                "final_evidence_status": response["evidence_status"],
                "final_action": response["decision"],
                "functional_deficiencies": response["functional_deficiencies"],
                "parsing_status": "deterministic_structured_output",
                "scoring_status": "ground_truth_scoring_deferred_to_separate_ledger-controlled_analysis",
            })
        else:
            unresolved_records.append({**base, "evidence_supplied": evidence, "unresolved": unresolved})
            response_records.append({
                **base,
                "evidence_supplied": evidence,
                "continuation_response": {
                    "continuation_type": "reconstructed_context",
                    "method": "deterministic_evaluation_of_original_response_plus_archived_browser_evidence",
                    "evidence_status": "unresolved",
                    "decision": None,
                    "functional_deficiencies": [],
                    "unavailable_checks": evidence["unavailable_checks"],
                    "unresolved_reason": unresolved["reason"],
                },
                "parsing_status": "deterministic_structured_output_nonterminal",
            })

    def write(name: str, records: list[dict[str, Any]]) -> None:
        (out / name).write_text("".join(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n" for r in records), encoding="utf-8")

    write("acquisition_requests.jsonl", request_records)
    write("acquisition_responses.jsonl", response_records)
    write("final_decisions.jsonl", decision_records)
    write("unresolved_cases.jsonl", unresolved_records)
    print(json.dumps({
        "acquisition_requests": len(request_records),
        "continuation_responses": len(response_records),
        "final_decisions": len(decision_records),
        "unresolved_cases": len(unresolved_records),
        "output": str(out),
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
