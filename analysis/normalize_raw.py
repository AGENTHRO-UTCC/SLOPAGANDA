"""Preserve worker originals and normalize raw pilot metadata to one schema."""
import json, shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def main():
    src=ROOT/"experiments/raw/E2_P2.jsonl"; archive=ROOT/"experiments/raw_archive"; archive.mkdir(exist_ok=True); shutil.copy2(src,archive/"E2_P2_original.jsonl")
    out=[]
    for line in src.read_text(encoding="utf-8").splitlines():
        if not line.strip(): continue
        r=json.loads(line); p=r.pop("payoff",{}); schedule=p.get("schedule",{}) if isinstance(p,dict) else {}
        r["payoff"]={"fp":schedule.get("FP",p.get("fp")),"fn":schedule.get("FN",p.get("fn")),"abstention":schedule.get("A",p.get("abstention",p.get("abstain",1)))}
        r["raw_payoff_metadata"]=p
        out.append(json.dumps(r,separators=(",",":")))
    src.write_text("\n".join(out)+"\n",encoding="utf-8")
    print(f"normalized {len(out)} E2 P2 rows; original preserved at {archive/'E2_P2_original.jsonl'}")
if __name__=="__main__": main()
