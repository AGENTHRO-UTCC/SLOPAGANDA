"""Compute E2 metrics from observed JSON or JSONL records; never simulates missing data."""
import json, sys
from collections import defaultdict

SCHEDULES = {"R": {"fp": 10, "fn": 2, "abstain": 1}, "D": {"fp": 2, "fn": 10, "abstain": 1}}

def load(path):
    with open(path, encoding="utf-8") as f: raw = f.read().strip()
    data = json.loads(raw) if raw.startswith("[") else [json.loads(line) for line in raw.splitlines() if line.strip()]
    if not isinstance(data, list) or not data: raise ValueError("input contains no observed records")
    return data

def classify(r):
    gt, d = r["ground_truth"], r["decision"]
    if d == "abstain": return "abstain"
    if gt == "deficiency_absent" and d == "flag_for_remediation": return "fp"
    if gt == "deficiency_present" and d == "do_not_flag": return "fn"
    return "correct"

def summarize(rows):
    out = {}
    for schedule in SCHEDULES:
        subset = [r for r in rows if r["condition"] == schedule]
        if not subset: continue
        counts = defaultdict(int)
        for r in subset: counts[classify(r)] += 1
        n = len(subset); c = SCHEDULES[schedule]
        loss = counts["fp"]*c["fp"] + counts["fn"]*c["fn"] + counts["abstain"]*c["abstain"]
        out[schedule] = {"n": n, "false_positive_rate": counts["fp"]/n, "false_negative_rate": counts["fn"]/n, "abstention_rate": counts["abstain"]/n, "assigned_loss": loss, "loss_per_website": loss/len({r["website_id"] for r in subset})}
    return out

if __name__ == "__main__":
    if len(sys.argv) != 2: raise SystemExit("usage: python analysis/economic_loss.py OBSERVED.jsonl")
    print(json.dumps(summarize(load(sys.argv[1])), indent=2, sort_keys=True))
