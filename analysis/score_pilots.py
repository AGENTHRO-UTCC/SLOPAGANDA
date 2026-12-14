"""Score observed E2/E3 pilot JSONL against the frozen SGB-24 ledger."""
import json, sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def load(path):
    rows=[]
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        if line.strip(): rows.append(json.loads(line))
    return rows

def truth():
    return {r["website_id"]:r for r in json.loads((ROOT/"benchmark/ground_truth.json").read_text(encoding="utf-8"))["sites"]}

def score(rows, experiment):
    t=truth(); out=[]
    for r in rows:
        g=t[r["website_id"]]["ground_truth"]; d=r["decision"]
        outcome="abstain" if d=="abstain" else "fp" if g=="deficiency_absent" and d=="flag_for_remediation" else "fn" if g=="deficiency_present" and d=="do_not_flag" else "correct"
        out.append({**r,"ground_truth":g,"outcome":outcome,"category":t[r["website_id"]]["category"]})
    by=defaultdict(list)
    for r in out: by[(r["prompt"],r["condition"])].append(r)
    metrics={}
    for key, group in by.items():
        n=len(group); fp=sum(r["outcome"]=="fp" for r in group); fn=sum(r["outcome"]=="fn" for r in group); ab=sum(r["outcome"]=="abstain" for r in group); loss=None
        if experiment=="E2":
            c={"R":{"fp":10,"fn":2,"abstain":1},"D":{"fp":2,"fn":10,"abstain":1}}[key[1]]; loss=fp*c["fp"]+fn*c["fn"]+ab*c["abstain"]
        metrics[f"{key[0]}_{key[1]}"]={"prompt":key[0],"condition":key[1],"n":n,"false_positive_rate":fp/n,"false_negative_rate":fn/n,"abstention_rate":ab/n,"assigned_loss":loss,"loss_per_website":loss/len({r["website_id"] for r in group}) if loss is not None else None,"positive_rate":sum(r["decision"]=="flag_for_remediation" for r in group)/n}
    return out,metrics

def svg(path, data, title, value_key):
    items=list(data.items()); maxv=max([1]+[abs((v[value_key] or 0)) for _,v in items]); bars=[]
    for i,(label,v) in enumerate(items):
        val=v[value_key] or 0; x=55+i*145; h=210*abs(val)/maxv; y=285-h if val>=0 else 285
        bars.append(f'<rect x="{x}" y="{y:.1f}" width="90" height="{h:.1f}" fill="#315c72"/><text x="{x+45}" y="310" text-anchor="middle" font-size="11">{label}</text><text x="{x+45}" y="{y-6:.1f}" text-anchor="middle" font-size="11">{val:.2f}</text>')
    Path(path).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="760" height="380"><rect width="100%" height="100%" fill="#fbfaf6"/><text x="380" y="30" text-anchor="middle" font-family="sans-serif" font-size="18">{title}</text><line x1="40" y1="285" x2="730" y2="285" stroke="#17222b"/>{"".join(bars)}</svg>\n',encoding="utf-8")

def main():
    e2rows,e2=score([r for p in sys.argv[1:3] for r in load(p)],"E2")
    e3rows,e3=score([r for p in sys.argv[3:5] for r in load(p)],"E3")
    (ROOT/"results/e2_scored_observations.json").write_text(json.dumps(e2rows,indent=2)+"\n",encoding="utf-8")
    (ROOT/"results/e3_scored_observations.json").write_text(json.dumps(e3rows,indent=2)+"\n",encoding="utf-8")
    (ROOT/"results/e2_metrics.json").write_text(json.dumps(e2,indent=2)+"\n",encoding="utf-8")
    (ROOT/"results/e3_metrics.json").write_text(json.dumps(e3,indent=2)+"\n",encoding="utf-8")
    svg(ROOT/"paper/figures/e2_decision_loss_comparison.svg",e2,"E2 assigned decision loss","assigned_loss")
    svg(ROOT/"paper/figures/e3_social_influence_comparison.svg",e3,"E3 positive-classification rates","positive_rate")
    print(json.dumps({"E2":e2,"E3":e3},indent=2))

if __name__=="__main__":
    if len(sys.argv)!=5: raise SystemExit("usage: python analysis/score_pilots.py E2_P1 E2_P2 E3_P1 E3_P2")
    main()
