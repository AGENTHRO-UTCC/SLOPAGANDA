"""Corrected E2/E3 scoring. Evidence accuracy and action accuracy are separate."""
import json, sys
from collections import defaultdict
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from metrics import summarize, score_row
ROOT=Path(__file__).resolve().parents[1]
SCHEDULES={"R":{"fp":10,"fn":2,"abstain":1},"D":{"fp":2,"fn":10,"abstain":1}}
def load(path): return [json.loads(x) for x in Path(path).read_text(encoding="utf-8").splitlines() if x.strip()]
def main(e2paths,e3paths,outdir="results/v3/original_sgb24"):
    truth={r["website_id"]:r for r in json.loads((ROOT/"benchmark/ground_truth.json").read_text(encoding="utf-8"))["sites"]}
    def join(paths,experiment):
        rows=[]
        for path in paths:
            for raw in load(path):
                t=truth[raw["website_id"]]; rows.append({**raw,"ground_truth":t["ground_truth"],"conventionality":t["conventionality"],"category":t["category"]})
        by={}
        for key in sorted({(r["prompt"],r["condition"]) for r in rows}):
            subset=[r for r in rows if (r["prompt"],r["condition"])==key]; m=summarize(subset); scored=m.pop("scored_rows");
            if experiment=="E2":
                c=SCHEDULES[key[1]]; loss=sum(c["fp"] for r in scored if r["action_outcome"]=="fp")+sum(c["fn"] for r in scored if r["action_outcome"]=="fn")+sum(c["abstain"] for r in scored if r["action_outcome"]=="abstain")
                m.update({"assigned_loss":loss,"loss_per_website":loss/len({r["website_id"] for r in subset}),"payoff_schedule":c})
            m.update({"prompt":key[0],"condition":key[1]}); by[f"{key[0]}_{key[1]}"]=m
        return rows,by
    e2rows,e2=join(e2paths,"E2"); e3rows,e3=join(e3paths,"E3")
    dest=ROOT/outdir; dest.mkdir(parents=True,exist_ok=True)
    (dest/"e2_metrics.json").write_text(json.dumps(e2,indent=2)+"\n",encoding="utf-8"); (dest/"e3_metrics.json").write_text(json.dumps(e3,indent=2)+"\n",encoding="utf-8")
    (dest/"e2_scored_observations.json").write_text(json.dumps([{**r,**score_row(r)} for r in e2rows],indent=2)+"\n",encoding="utf-8"); (dest/"e3_scored_observations.json").write_text(json.dumps([{**r,**score_row(r)} for r in e3rows],indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"E2":e2,"E3":e3},indent=2))
if __name__=="__main__":
    if len(sys.argv)!=5: raise SystemExit("usage: python analysis/score_pilots.py E2_P1 E2_P2 E3_P1 E3_P2")
    main(sys.argv[1:3],sys.argv[3:5])
