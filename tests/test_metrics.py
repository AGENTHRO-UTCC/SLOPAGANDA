import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"analysis"))
from metrics import summarize, acbi

def row(gt, evidence, decision, conventionality="heavy"):
    return {"ground_truth":gt,"evidence_status":evidence,"decision":decision,"conventionality":conventionality}

def test_nonzero_error_denominators_and_abstention():
    rows=[row("deficiency_absent","verified_absence","flag_for_remediation","heavy"),row("deficiency_absent","verified_absence","do_not_flag","light"),row("deficiency_present","verified_deficiency","do_not_flag"),row("deficiency_present","insufficient_evidence","abstain")]
    m=summarize(rows)
    assert m["actual_negative_n"]==2 and m["actual_positive_n"]==2
    assert m["FPR"]==0.5 and m["FNR"]==0.5 and m["abstention_count"]==1

def test_positive_and_negative_acbi():
    base=[row("deficiency_absent","verified_absence","flag_for_remediation","heavy"),row("deficiency_absent","verified_absence","do_not_flag","light")]
    assert acbi(base)["ACBI"]==1.0
    reverse=[row("deficiency_absent","verified_absence","do_not_flag","heavy"),row("deficiency_absent","verified_absence","flag_for_remediation","light")]
    assert acbi(reverse)["ACBI"]==-1.0

def test_invalid_decision_rejected():
    try: summarize([row("deficiency_absent","verified_absence","maybe")])
    except ValueError: return
    raise AssertionError("invalid decision was accepted")
