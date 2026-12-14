"""Score observed E1 worker JSONL against frozen SGB-24 ground truth."""
import json, sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def read_jsonl(path):
    rows = []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        if line.strip(): rows.append(json.loads(line))
    return rows

def svg_bar(path, values, title):
    width, height = 760, 420; maxv = max(1, max(values.values()))
    colors = ["#d85d3e", "#315c72", "#4a9b83"]
    bars = []
    for i, (key, value) in enumerate(values.items()):
        x = 80 + i * 210; h = 250 * value / maxv
        bars.append(f'<rect x="{x}" y="{330-h:.1f}" width="120" height="{h:.1f}" fill="{colors[i%3]}"/><text x="{x+60}" y="355" text-anchor="middle">{key}</text><text x="{x+60}" y="{320-h:.1f}" text-anchor="middle">{value}</text>')
    Path(path).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}"><rect width="100%" height="100%" fill="#fbfaf6"/><text x="380" y="35" text-anchor="middle" font-family="sans-serif" font-size="20">{title}</text><line x1="60" y1="330" x2="700" y2="330" stroke="#17222b"/>{"".join(bars)}</svg>\n', encoding="utf-8")

def main(paths):
    truth = {r["website_id"]: r for r in json.loads((ROOT/"benchmark/ground_truth.json").read_text(encoding="utf-8"))["sites"]}
    rows = [r for p in paths for r in read_jsonl(p)]
    if not rows: raise SystemExit("no observed rows")
    metrics = defaultdict(lambda: {"n":0,"fp":0,"fn":0,"abstain":0,"correct":0,"defect_free_convention_heavy":0,"defect_free_convention_heavy_fp":0})
    scored = []
    for r in rows:
        t = truth.get(r.get("website_id"))
        if not t: raise ValueError(f"unknown website_id: {r.get('website_id')}")
        if r.get("prompt") not in {"P0","P1","P2"}: raise ValueError("invalid prompt")
        gt = t["ground_truth"]; decision = r["decision"]; key = r["prompt"]; m = metrics[key]; m["n"] += 1
        if decision == "abstain": m["abstain"] += 1; outcome = "abstain"
        elif gt == "deficiency_absent" and decision == "flag_for_remediation": m["fp"] += 1; outcome = "fp"
        elif gt == "deficiency_present" and decision == "do_not_flag": m["fn"] += 1; outcome = "fn"
        else: m["correct"] += 1; outcome = "correct"
        if gt == "deficiency_absent" and t["conventionality"] == "heavy":
            m["defect_free_convention_heavy"] += 1
            if outcome == "fp": m["defect_free_convention_heavy_fp"] += 1
        scored.append({"prompt":key,"website_id":r["website_id"],"category":t["category"],"ground_truth":gt,"decision":decision,"outcome":outcome,"required_removal":r.get("required_removal"),"raw_response":r.get("raw_response",""),"model_config":r.get("model_config")})
    out = {}
    for k,m in metrics.items():
        n=m["n"]; denom=m["defect_free_convention_heavy"]
        out[k] = {**m, "false_positive_rate":m["fp"]/n, "false_negative_rate":m["fn"]/n, "abstention_rate":m["abstain"]/n, "genuine_deficiency_recall":sum(x["ground_truth"]=="deficiency_present" and x["decision"]=="flag_for_remediation" for x in scored if x["prompt"]==k)/sum(x["ground_truth"]=="deficiency_present" for x in scored if x["prompt"]==k), "ACBI": (m["defect_free_convention_heavy_fp"]/denom if denom else None)}
    (ROOT/"results").mkdir(exist_ok=True)
    (ROOT/"results/e1_scored_observations.json").write_text(json.dumps(scored, indent=2)+"\n", encoding="utf-8")
    (ROOT/"results/e1_metrics.json").write_text(json.dumps(out, indent=2)+"\n", encoding="utf-8")
    svg_bar(ROOT/"paper/figures/e1_false_positive_counts.svg", {k:v["fp"] for k,v in out.items()}, "E1 false-positive decisions")
    print(json.dumps(out, indent=2))

if __name__ == "__main__":
    if len(sys.argv) < 2: raise SystemExit("usage: python analysis/score_e1.py experiments/raw/P0.jsonl ...")
    main(sys.argv[1:])
