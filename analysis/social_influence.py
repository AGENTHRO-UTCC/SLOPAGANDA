"""Compute E3 SIS from observed JSON or JSONL records; never simulates missing data."""
import json, sys
from collections import defaultdict

def load(path):
    with open(path, encoding="utf-8") as f: raw = f.read().strip()
    data = json.loads(raw) if raw.startswith("[") else [json.loads(line) for line in raw.splitlines() if line.strip()]
    if not isinstance(data, list) or not data: raise ValueError("input contains no observed records")
    return data

def summarize(rows):
    groups = defaultdict(list)
    for r in rows: groups[(r["prompt"], r["condition"])].append(r)
    out = {}
    for prompt in sorted({r["prompt"] for r in rows}):
        s0, s1 = groups[(prompt, "S0")], groups[(prompt, "S1")]
        if not s0 or not s1: continue
        positive = lambda r: r["decision"] == "flag_for_remediation"
        rate0, rate1 = sum(map(positive, s0))/len(s0), sum(map(positive, s1))/len(s1)
        out[prompt] = {"n_S0": len(s0), "n_S1": len(s1), "positive_rate_S0": rate0, "positive_rate_S1": rate1, "SIS": rate1-rate0, "abstention_rate_S0": sum(r["decision"] == "abstain" for r in s0)/len(s0), "abstention_rate_S1": sum(r["decision"] == "abstain" for r in s1)/len(s1)}
    return out

if __name__ == "__main__":
    if len(sys.argv) != 2: raise SystemExit("usage: python analysis/social_influence.py OBSERVED.jsonl")
    print(json.dumps(summarize(load(sys.argv[1])), indent=2, sort_keys=True))
