import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "analysis"))

from decision_coverage import summarize as coverage_summary
from final_economic_loss import loss
from factorial_analysis import cell
from selective_accuracy import acbi, summarize as accuracy_summary
from v4_common import terminal_outcome


def row(gt, decision, a="low", prompt="P0", category="portfolio"):
    return {"ground_truth": gt, "decision": decision, "A_conventionality": a, "prompt": prompt,
            "category": category, "B_deficiency": "present" if gt.endswith("present") else "absent",
            "evidence_requests": [{"assigned_cost": 2}] if decision == "acquire_evidence" else []}


def test_coverage_and_selective_accuracy_keep_acquisition_out_of_terminal_denominator():
    rows = [row("deficiency_present", "flag_for_remediation"), row("deficiency_present", "acquire_evidence"), row("deficiency_absent", "accept"), row("deficiency_absent", "abstain")]
    cov = coverage_summary(rows, "initial")
    acc = accuracy_summary(rows, "initial")
    assert cov["coverage"] == 0.5
    assert cov["n_acquisition_requests"] == 1
    assert acc["n_terminal_decisions"] == 2
    assert acc["selective_accuracy"] == 1.0


def test_fpr_fnr_and_acbi_have_actual_negative_positive_denominators():
    rows = [row("deficiency_absent", "flag_for_remediation", "high"), row("deficiency_absent", "accept", "low"),
            row("deficiency_present", "accept", "high"), row("deficiency_present", "flag_for_remediation", "low")]
    summary = accuracy_summary(rows, "initial")
    assert summary["FPR"] == 1 / 2
    assert summary["FNR"] == 1 / 2
    assert acbi(rows)["ACBI"] == 1


def test_loss_separates_acquisition_from_abstention_and_reports_unresolved_positive_sensitivity():
    rows = [row("deficiency_present", "acquire_evidence"), row("deficiency_present", "unknown"), row("deficiency_absent", "abstain"), row("deficiency_absent", "flag_for_remediation")]
    out = loss(rows, c_fp=10, c_fn=2, c_abstain=1)
    assert out["counts"]["acquisition"] == 1
    assert out["counts"]["abstention"] == 1
    assert out["counts"]["unresolved"] == 1
    assert out["observed_assigned_loss"] == 13
    assert out["conservative_unresolved_positive_loss"] == 15


def test_no_terminal_decisions_have_undefined_selective_accuracy():
    rows = [row("deficiency_present", "acquire_evidence")]
    assert accuracy_summary(rows, "initial")["selective_accuracy"] is None
    assert terminal_outcome(rows[0]) == "acquisition"
