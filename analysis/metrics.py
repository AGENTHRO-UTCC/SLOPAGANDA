"""Shared, testable scoring rules for SLOPAGANDA observations."""
from collections import Counter

ALLOWED_DECISIONS = {"flag_for_remediation", "do_not_flag", "abstain", "acquire_evidence"}
ALLOWED_EVIDENCE = {"verified_deficiency", "verified_absence", "insufficient_evidence"}

def validate_row(row):
    d=row.get("decision"); e=row.get("evidence_status")
    if d not in ALLOWED_DECISIONS: raise ValueError(f"invalid decision: {d}")
    if e not in ALLOWED_EVIDENCE: raise ValueError(f"invalid evidence_status: {e}")
    if row.get("ground_truth") not in {"deficiency_present","deficiency_absent"}: raise ValueError("missing/invalid ground_truth")

def score_row(row):
    validate_row(row)
    gt=row["ground_truth"]; d=row["decision"]
    expected_e="verified_deficiency" if gt=="deficiency_present" else "verified_absence"
    evidence_correct=row["evidence_status"]==expected_e
    action="abstain" if d=="abstain" else "acquire_evidence" if d=="acquire_evidence" else "fp" if gt=="deficiency_absent" and d=="flag_for_remediation" else "fn" if gt=="deficiency_present" and d=="do_not_flag" else "correct"
    return {"evidence_status_correct":evidence_correct,"action_outcome":action,"action_correct":action=="correct"}

def summarize(rows):
    for row in rows: validate_row(row)
    scored=[{**row,**score_row(row)} for row in rows]
    positives=[r for r in scored if r["ground_truth"]=="deficiency_present"]
    negatives=[r for r in scored if r["ground_truth"]=="deficiency_absent"]
    fp=sum(r["action_outcome"]=="fp" for r in negatives); fn=sum(r["action_outcome"]=="fn" for r in positives)
    return {"n":len(rows),"actual_positive_n":len(positives),"actual_negative_n":len(negatives),"false_positive_count":fp,"false_negative_count":fn,"FPR":fp/len(negatives) if negatives else None,"FNR":fn/len(positives) if positives else None,"evidence_status_accuracy":sum(r["evidence_status_correct"] for r in scored)/len(scored) if scored else None,"action_selection_accuracy":sum(r["action_correct"] for r in scored)/len(scored) if scored else None,"abstention_count":sum(r["action_outcome"]=="abstain" for r in scored),"acquisition_count":sum(r["action_outcome"]=="acquire_evidence" for r in scored),"scored_rows":scored}

def acbi(rows):
    groups={}
    for r in rows:
        if r.get("ground_truth")=="deficiency_absent": groups.setdefault(r.get("conventionality"),[]).append(r)
    def fpr(key):
        g=groups.get(key,[]); return sum(r["decision"]=="flag_for_remediation" for r in g)/len(g) if g else None
    return {"FPR_C1D0":fpr("heavy"),"FPR_C0D0":fpr("light"),"ACBI":(fpr("heavy")-fpr("light")) if fpr("heavy") is not None and fpr("light") is not None else None}
