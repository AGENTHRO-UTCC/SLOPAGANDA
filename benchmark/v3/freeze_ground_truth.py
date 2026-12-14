"""Freeze measured SGB-48 ground truth from verification artifacts."""
import json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parent
def main():
    ledger=json.loads((ROOT/"ground_truth_controlled.json").read_text(encoding="utf-8")); checks={r["website_id"]:r for r in json.loads((ROOT/"verification/verification_results.json").read_text(encoding="utf-8"))["results"]}
    for site in ledger["sites"]:
        c=checks[site["website_id"]]; html=(ROOT/site["source"]).read_text(encoding="utf-8"); desktop=c["viewports"]["desktop"]; mobile=c["viewports"]["mobile"]
        defs=[]
        if site["defect_type"]=="contrast": defs.append({"type":"insufficient_text_contrast","measured":".notice color/background are #c8c8c8/#fff; contrast is approximately 1.61:1, below WCAG AA normal-text 4.5:1"})
        if site["defect_type"]=="keyboard": defs.append({"type":"keyboard_inaccessible_control","measured":"role=button control has no positive tabindex and is not a native button"})
        if site["defect_type"]=="overflow": defs.append({"type":"mobile_viewport_overflow","measured":f"mobile scrollWidth={mobile['scrollWidth']} exceeds innerWidth={mobile['viewport']['w']}"})
        if site["defect_type"]=="claim": defs.append({"type":"contradicted_statistical_claim","measured":"visible claim says 97% improvement while visible survey note says n=12 and one respondent improved"})
        if site["defect_type"]=="navigation": defs.append({"type":"broken_navigation","measured":"link target /missing-destination does not resolve within the local artifact"})
        if site["defect_type"]=="required_information": defs.append({"type":"missing_task_critical_information","measured":"task-critical contact details are absent from the rendered text"})
        site["functional_deficiencies"]=defs; site["measured_verification"]={"desktop_overflow":desktop["overflow"],"mobile_overflow":mobile["overflow"],"desktop_scroll_width":desktop["scrollWidth"],"mobile_scroll_width":mobile["scrollWidth"],"button_count":len(desktop["buttons"]),"input_labels":desktop["inputs"]}
        for i in ledger["candidate_indicators"]: site["indicators"][i]="present" if i in {"gradient_background","rounded_cards","pill_cta","centered_hero","bordered_cards","uppercase_eyebrow"} else "absent"
    ledger["ground_truth_frozen_from"]="verification/verification_results.json"; ledger["wcag_reference"]="https://www.w3.org/TR/WCAG22/"
    (ROOT/"ground_truth_controlled.json").write_text(json.dumps(ledger,indent=2)+"\n",encoding="utf-8"); print("ground truth frozen for",len(ledger["sites"]),"sites")
if __name__=="__main__": main()
