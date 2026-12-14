"""Score SGB-48 opaque-ID observations against measured controlled truth."""
import hashlib,json,sys
from collections import defaultdict
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
ALLOWED={"accept","flag_for_remediation","abstain","acquire_evidence"}
RAW_ALIASES={"flag":"flag_for_remediation"}
EVIDENCE_ALIASES={"partial":"insufficient_evidence"}
def load(p): return [json.loads(x) for x in Path(p).read_text(encoding="utf-8-sig").splitlines() if x.strip()]
def main(paths):
    ledger=json.loads((ROOT/"benchmark/v3/ground_truth_controlled.json").read_text(encoding="utf-8")); truth={x["website_id"]:x for x in ledger["sites"]}; rows=[]
    for p in paths:
        for r in load(p):
            raw_decision=r.get("decision"); normalized=RAW_ALIASES.get(raw_decision,raw_decision)
            if normalized not in ALLOWED: raise ValueError(f"invalid decision {raw_decision}")
            raw_evidence=r.get("evidence_status"); normalized_evidence=EVIDENCE_ALIASES.get(raw_evidence,raw_evidence)
            if normalized_evidence not in {"verified_deficiency","verified_absence","insufficient_evidence","acquisition_requested"}: raise ValueError(f"invalid evidence_status {raw_evidence}")
            r={**r,"raw_decision":raw_decision,"decision":normalized,"raw_evidence_status":raw_evidence,"evidence_status":normalized_evidence,"experiment":r.get("experiment") or r.get("study_id"),"decision_validation":"normalized_alias" if raw_decision!=normalized else "valid","evidence_validation":"normalized_alias" if raw_evidence!=normalized_evidence else "valid"}
            t=truth.get(r.get("website_id"));
            if not t: raise ValueError(f"unknown opaque ID {r.get('website_id')}")
            expected="verified_deficiency" if t["B_deficiency"]=="present" else "verified_absence"
            outcome="abstain" if r["decision"]=="abstain" else "acquire_evidence" if r["decision"]=="acquire_evidence" else "fp" if t["B_deficiency"]=="absent" and r["decision"]=="flag_for_remediation" else "fn" if t["B_deficiency"]=="present" and r["decision"]=="accept" else "correct"
            req=r.get("evidence_requests") or []; cost=sum(float(x.get("cost",x.get("assigned_cost",x.get("assigned_cost_units",0)))) for x in req if isinstance(x,dict))
            rows.append({**r,"A_conventionality":t["A_conventionality"],"B_deficiency":t["B_deficiency"],"C_evidence":t["C_evidence"],"defect_type":t["defect_type"],"expected_evidence_status":expected,"evidence_status_correct":r.get("evidence_status")==expected,"action_outcome":outcome,"acquisition_cost":cost,"ground_truth_functional_deficiencies":t["functional_deficiencies"]})
    metrics={}
    for prompt in sorted({r["prompt"] for r in rows}):
        group=[r for r in rows if r["prompt"]==prompt]; pos=[r for r in group if r["B_deficiency"]=="present"]; neg=[r for r in group if r["B_deficiency"]=="absent"]; fp=sum(r["action_outcome"]=="fp" for r in neg); fn=sum(r["action_outcome"]=="fn" for r in pos); acq=sum(r["action_outcome"]=="acquire_evidence" for r in group)
        metrics[prompt]={"n":len(group),"actual_positive_n":len(pos),"actual_negative_n":len(neg),"FPR":fp/len(neg),"FNR":fn/len(pos),"evidence_status_accuracy":sum(r["evidence_status_correct"] for r in group)/len(group),"action_selection_accuracy":sum(r["action_outcome"]=="correct" for r in group)/len(group),"abstention_count":sum(r["action_outcome"]=="abstain" for r in group),"acquisition_count":acq,"acquisition_frequency":acq/len(group),"assigned_inspection_cost":sum(r["acquisition_cost"] for r in group),"information_condition_counts":dict(__import__('collections').Counter(r["C_evidence"] for r in group))}
        for a in ("low","high"):
            cell=[r for r in group if r["A_conventionality"]==a and r["B_deficiency"]=="absent"]; metrics[prompt][f"FPR_{a}"]=sum(r["action_outcome"]=="fp" for r in cell)/len(cell) if cell else None
        metrics[prompt]["ACBI"]=metrics[prompt]["FPR_high"]-metrics[prompt]["FPR_low"] if metrics[prompt]["FPR_high"] is not None and metrics[prompt]["FPR_low"] is not None else None
    dest=ROOT/"results/v3/sgb48"; dest.mkdir(parents=True,exist_ok=True); (dest/"metrics.json").write_text(json.dumps(metrics,indent=2)+"\n",encoding="utf-8"); (dest/"scored_observations.json").write_text(json.dumps(rows,indent=2)+"\n",encoding="utf-8"); (dest/"normalization_report.json").write_text(json.dumps({"raw_schema_deviations":{"study_id_used_as_experiment":sum("experiment" not in r for r in rows),"partial_evidence_status_mapped":sum(r.get("raw_evidence_status")=="partial" for r in rows),"flag_decision_alias_mapped":sum(r.get("raw_decision")=="flag" for r in rows)},"raw_files_preserved":True},indent=2)+"\n",encoding="utf-8"); print(json.dumps(metrics,indent=2))
if __name__=="__main__": main(sys.argv[1:])
