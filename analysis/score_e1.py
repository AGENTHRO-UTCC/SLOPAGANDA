"""Corrected E1 scoring. Raw observations are never rewritten."""
import json, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from metrics import summarize, acbi
ROOT=Path(__file__).resolve().parents[1]
def load(path): return [json.loads(x) for x in Path(path).read_text(encoding="utf-8").splitlines() if x.strip()]
def main(paths, outdir="results/v3/original_sgb24"):
    truth={r["website_id"]:r for r in json.loads((ROOT/"benchmark/ground_truth.json").read_text(encoding="utf-8"))["sites"]}
    rows=[]
    for path in paths:
        for raw in load(path):
            t=truth[raw["website_id"]]; row={**raw,"ground_truth":t["ground_truth"],"conventionality":t["conventionality"],"category":t["category"]}
            rows.append(row)
    by={}
    for prompt in sorted({r["prompt"] for r in rows}):
        subset=[r for r in rows if r["prompt"]==prompt]; m=summarize(subset); m.pop("scored_rows"); m.update(acbi(subset)); by[prompt]=m
    scored=[{**r,**{k:v for k,v in __import__("metrics").score_row(r).items()}} for r in rows]
    dest=ROOT/outdir; dest.mkdir(parents=True,exist_ok=True)
    (dest/"metrics.json").write_text(json.dumps(by,indent=2)+"\n",encoding="utf-8")
    (dest/"scored_observations.json").write_text(json.dumps(scored,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(by,indent=2))
if __name__=="__main__":
    if len(sys.argv)<2: raise SystemExit("usage: python analysis/score_e1.py RAW... [--outdir DIR]")
    args=[a for a in sys.argv[1:] if a!="--outdir"]; main(args)
