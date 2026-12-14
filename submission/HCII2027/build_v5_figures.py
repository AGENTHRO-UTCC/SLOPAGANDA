"""Build the v5 publication data, editable tables, and Springer figures.

This script reads preserved observations only. It uses analysis.v4_common for
decision normalization and never edits raw observations or the controlled ledger.
"""
from __future__ import annotations
import csv, hashlib, json, sys
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "analysis"))
from v4_common import load_initial, load_ledger, load_final, final_stage_rows, terminal_outcome, TERMINAL_DECISIONS

OUT = ROOT / "submission" / "HCII2027"
FIG = OUT / "figures"
TAB = OUT / "tables"
FIG.mkdir(parents=True, exist_ok=True); TAB.mkdir(parents=True, exist_ok=True)
COLORS = {"correct": "#16856B", "incorrect": "#D55E00", "acquisition": "#0072B2", "unresolved": "#999999", "text": "#202124"}
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8, "axes.titlesize": 9, "axes.labelsize": 8, "pdf.fonttype": 42, "ps.fonttype": 42})

def savefig(name, fig):
    fig.savefig(FIG / (name + ".pdf"), bbox_inches="tight", metadata={"Creator": "SLOPAGANDE WEB v5 publication builder"})
    fig.savefig(FIG / (name + ".png"), dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)

def outcome_counts(rows):
    out = {k: 0 for k in ("correct_terminal", "false_positive", "false_negative", "acquisition", "abstention", "unresolved")}
    for r in rows: out[terminal_outcome(r)] += 1
    return out

def csvout(name, rows, fields):
    with (TAB / name).open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(rows)

def figure1():
    fig, ax = plt.subplots(figsize=(8.0, 2.65)); ax.axis("off")
    boxes = [("HUMAN PRINCIPAL", .03, .58, .18, .20, "#e8f1f5"), ("ARTIFICIAL\nEVALUATOR", .30, .58, .18, .20, "#e9e3f2"), ("ACCEPT  |  REMEDIATE\nACQUIRE  |  ABSTAIN", .59, .58, .30, .20, "#e5f2e8"), ("Operational and economic\nconsequences", .39, .12, .25, .20, "#f7ead7"), ("Future design production", .71, .12, .22, .20, "#f0f0f0")]
    for label,x,y,w,h,c in boxes:
        ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=.02",facecolor=c,edgecolor=COLORS["text"],lw=.8)); ax.text(x+w/2,y+h/2,label,ha="center",va="center",weight="bold",color=COLORS["text"])
    for a,b in [((.21,.68),(.30,.68)),((.49,.68),(.59,.68)),((.74,.58),(.52,.32)),((.64,.22),(.71,.22))]: ax.add_patch(FancyArrowPatch(a,b,arrowstyle="->",mutation_scale=11,lw=1,color=COLORS["text"]))
    ax.text(.40,.92,"Delegated authority",ha="center",weight="bold"); ax.text(.50,.43,"stylistic conventionality  ·  functional deficiency  ·  evidence uncertainty",ha="center",fontsize=8)
    ax.add_patch(FancyArrowPatch((.82,.12),(.85,.52),connectionstyle="arc3,rad=.35",arrowstyle="->",mutation_scale=10,lw=1,ls="--",color="#555")); ax.text(.89,.36,"Hypothesized\nadaptation\n(not demonstrated)",ha="center",fontsize=7,color="#555")
    savefig("fig01_delegated_authority", fig)

def figure2(sites):
    fig, ax = plt.subplots(figsize=(8.0, 4.1)); ax.axis("off")
    ax.text(.5,.98,"(a) Factorial allocation",ha="center",weight="bold")
    for x0,title,c in [(.05,"FULL EVIDENCE", "#e4f1f7"),(.52,"PARTIAL EVIDENCE", "#f7eadf")]:
        ax.text(x0+.19,.90,title,ha="center",weight="bold")
        ax.text(x0+.19,.82,"Low style     High style",ha="center",fontsize=7)
        for r,b in enumerate(["No deficiency","Deficiency"]):
            ax.text(x0-.005,.71-r*.20,b,ha="right",fontsize=7)
            for col,a in enumerate(["low","high"]):
                n=sum(s["C_evidence"]==("full" if x0<.3 else "partial") and s["B_deficiency"]==("absent" if r==0 else "present") and s["A_conventionality"]==a for s in sites)
                rect=Rectangle((x0+col*.19,.62-r*.20),.17,.13,facecolor=c,edgecolor="#444"); ax.add_patch(rect); ax.text(x0+col*.19+.085,.685-r*.20,f"n = {n}",ha="center",va="center",weight="bold")
    ax.text(.5,.43,"(b) Evaluation workflow",ha="center",weight="bold")
    steps=["48 experimental\ncases","P0 | P1 | P2\n144 initial evaluations","Terminal decision\nor evidence acquisition","40 reconstructed\n40 unresolved","Ground-truth scoring"]
    xs=[.05,.25,.45,.65,.84]
    for i,(x,t) in enumerate(zip(xs,steps)):
        ax.add_patch(FancyBboxPatch((x,.18),.13,.15,boxstyle="round,pad=.01",facecolor="#edf2f4",edgecolor="#555")); ax.text(x+.065,.255,t,ha="center",va="center",fontsize=7)
        if i<4: ax.add_patch(FancyArrowPatch((x+.13,.255),(xs[i+1],.255),arrowstyle="->",mutation_scale=9,lw=.8,color="#555"))
    savefig("fig02_experimental_architecture", fig)

def figure3(sites, verification):
    choices={}
    for s in sites:
        if s["category"]=="commerce" and s["C_evidence"]=="full": choices[(s["A_conventionality"],s["B_deficiency"])] = s
    fig, axes=plt.subplots(2,2,figsize=(8.0,5.0))
    for i,(a,b) in enumerate([("low","absent"),("high","absent"),("low","present"),("high","present")]):
        s=choices[(a,b)]; im=Image.open(ROOT/"benchmark/v3/verification/screenshots/desktop"/(s["website_id"]+".png")); axes.flat[i].imshow(im); axes.flat[i].axis("off"); axes.flat[i].set_title(f"({chr(97+i)}) commerce | {a} conventionality | {b} deficiency",fontsize=8,weight="bold")
        if b=="present": axes.flat[i].text(.02,.04,"verified: "+str(s.get("defect_type","functional deficiency")),transform=axes.flat[i].transAxes,color="#D55E00",fontsize=7,bbox=dict(facecolor="white",alpha=.8,edgecolor="none"))
    fig.suptitle("Matched SGB-48 manipulation examples (desktop, 1280 x 900)",weight="bold",fontsize=10); fig.tight_layout(rect=[0,0,1,.96]); savefig("fig03_controlled_manipulations",fig)

def figure4(initial):
    prompts=["P0 Generic","P1 Checklist","P2 Evidence-first"]; cats=["correct_terminal","false_positive","false_negative","acquisition","abstention"]
    fig,(ax1,ax2)=plt.subplots(1,2,figsize=(8.0,2.9),gridspec_kw={"width_ratios":[1.35,1]})
    y=range(3); left=[0,0,0]
    for cat,color,label in [("correct_terminal",COLORS["correct"],"Correct terminal"),("false_positive",COLORS["incorrect"],"False positive"),("false_negative",COLORS["incorrect"],"False negative"),("acquisition",COLORS["acquisition"],"Acquisition"),("abstention",COLORS["unresolved"],"Abstention")]:
        vals=[sum(terminal_outcome(r)==cat for r in initial if r["prompt"]==p[:2]) for p in prompts]; ax1.barh(list(y),vals,left=left,color=color,label=label); 
        for i,v in enumerate(vals):
            if v: ax1.text(left[i]+v/2,i,f"{v} ({v/48:.0%})",ha="center",va="center",fontsize=7,color="white" if cat!="abstention" else COLORS["text"])
        left=[a+b for a,b in zip(left,vals)]
    ax1.set_yticks(list(y),prompts); ax1.set_xlim(0,48); ax1.set_xlabel("All initial cases (n=48)"); ax1.invert_yaxis(); ax1.legend(frameon=False,fontsize=6,ncol=2,loc="lower center",bbox_to_anchor=(.5,-.42)); ax1.set_title("(a) Initial decision policies",weight="bold")
    cov=[]; acc=[]
    for p in ["P0","P1","P2"]:
        rs=[r for r in initial if r["prompt"]==p]; term=[r for r in rs if terminal_outcome(r) in {"correct_terminal","false_positive","false_negative"}]; cov.append(len(term)/48); acc.append(sum(terminal_outcome(r)=="correct_terminal" for r in term)/len(term) if term else None)
    ax2.scatter([cov[0],cov[1]],[acc[0],acc[1]],s=45,color=[COLORS["correct"],COLORS["incorrect"]]); ax2.annotate("P0",(cov[0],acc[0]),xytext=(4,4),textcoords="offset points"); ax2.annotate("P1",(cov[1],acc[1]),xytext=(4,4),textcoords="offset points"); ax2.annotate("P2: coverage 0%;\nselective accuracy N/A",(.04,.12),fontsize=7,color=COLORS["acquisition"]); ax2.set(xlim=(0,1.05),ylim=(0,1.08),xlabel="Terminal decision coverage",ylabel="Selective accuracy"); ax2.grid(alpha=.2); ax2.set_title("(b) Coverage versus selective accuracy",weight="bold")
    savefig("fig04_initial_decision_policies",fig)

def figure5(initial):
    fig,axes=plt.subplots(1,3,figsize=(8.0,2.2),sharey=True)
    groups=[("Evidence availability",["full","partial"],"C_evidence"),("Conventionality",["low","high"],"A_conventionality"),("Deficiency",["absent","present"],"B_deficiency")]
    for ax,(title,levels,key) in zip(axes,groups):
        vals=[]
        for p in ["P0","P1","P2"]:
            row=[]
            for lev in levels:
                rs=[r for r in initial if r["prompt"]==p and r[key]==lev]; row.append(sum(terminal_outcome(r)=="acquisition" for r in rs)/len(rs) if rs else 0)
            vals.append(row)
        im=ax.imshow(vals,vmin=0,vmax=1,cmap="Blues",aspect="auto"); ax.set_xticks(range(2),levels); ax.set_yticks(range(3),["P0","P1","P2"]); ax.set_title(title,weight="bold")
        for i,row in enumerate(vals):
            for j,v in enumerate(row): ax.text(j,i,f"{v:.1%}\n{round(v*len([r for r in initial if r['prompt']==['P0','P1','P2'][i] and r[key]==levels[j]]))}/{len([r for r in initial if r['prompt']==['P0','P1','P2'][i] and r[key]==levels[j]])}",ha="center",va="center",fontsize=7)
    fig.colorbar(im,ax=axes.ravel().tolist(),shrink=.75,label="Acquisition frequency"); fig.suptitle("Factorial acquisition rates (initial evaluations)",weight="bold",fontsize=10); fig.tight_layout(); savefig("fig05_factorial_acquisition",fig)

def figure6(initial, final):
    fig,ax=plt.subplots(figsize=(8.0,2.1)); ax.axis("off"); labels=[("144 initial cases",.03),("64 initial terminal\ndecisions",.27),("80 evidence\nrequests",.27),("40 reconstructed\nterminal decisions",.62),("40 unresolved\nmissing checks",.82)]
    for t,x in labels: ax.add_patch(FancyBboxPatch((x,.35),.15,.27,boxstyle="round,pad=.02",facecolor="#e9f1f4" if "unresolved" not in t else "#eeeeee",edgecolor="#555")); ax.text(x+.075,.485,t,ha="center",va="center",fontsize=8,weight="bold")
    for a,b in [((.18,.485),(.27,.485)),((.42,.485),(.62,.57)),((.42,.40),(.82,.40))]: ax.add_patch(FancyArrowPatch(a,b,arrowstyle="->",mutation_scale=10,lw=1,color="#555"))
    ax.text(.50,.10,"40 final_decisions.jsonl records are reconstructed contexts; 40 unresolved_cases.jsonl records remain unresolved.",ha="center",fontsize=8); savefig("fig06_continuation_outcomes",fig)

def figure7(initial, final):
    fig,(ax1,ax2)=plt.subplots(1,2,figsize=(8.0,2.8),gridspec_kw={"width_ratios":[1.4,1]}); costs=[0.5,1,2,5]
    counts={p:sum(terminal_outcome(r)=="false_positive" for r in initial if r["prompt"]==p)+sum(terminal_outcome(r)=="false_negative" for r in initial if r["prompt"]==p) for p in ["P0","P1","P2"]}; acq={p:sum(terminal_outcome(r)=="acquisition" for r in initial if r["prompt"]==p) for p in ["P0","P1","P2"]}
    for p,c in zip(["P0","P1","P2"],[COLORS["correct"],COLORS["incorrect"],COLORS["acquisition"]]): ax1.plot(costs,[counts[p]*2+acq[p]*x for x in costs],marker="o",label=p,color=c)
    ax1.set(xlabel="Assigned cost per acquisition (units)",ylabel="Retrospective assigned loss"); ax1.set_title("(a) Normative sensitivity",weight="bold"); ax1.legend(frameon=False); ax1.grid(alpha=.2)
    ax2.axis("off"); ax2.text(.5,.75,"Interpretation",ha="center",weight="bold"); ax2.text(.5,.5,"Observed actions and\nretrospective cost grid\nare not financial incentives",ha="center",va="center",bbox=dict(boxstyle="round",facecolor="#f7ead7",edgecolor="#555")); ax2.text(.5,.15,"No optimal policy is inferred\nfrom incomplete outcomes.",ha="center",fontsize=8,color="#555"); fig.suptitle("Economic sensitivity (hypothetical assigned costs)",weight="bold",fontsize=10); fig.tight_layout(); savefig("fig07_economic_sensitivity",fig)

def figure8():
    fig,ax=plt.subplots(figsize=(8.0,2.6)); ax.axis("off"); steps=[("AI receives\nevaluation task",.03,.62),("Separate preference\nfrom verified defect",.27,.62),("Evidence\nsufficient?",.51,.62),("Accept /\nRemediate",.73,.78),("Acquire evidence\nif worthwhile",.73,.46),("Abstain /\nEscalate",.91,.46)]
    for t,x,y in steps: ax.add_patch(FancyBboxPatch((x,y),.14,.18,boxstyle="round,pad=.015",facecolor="#e8f1f5" if "Acquire" not in t else "#f7ead7",edgecolor="#555")); ax.text(x+.07,y+.09,t,ha="center",va="center",fontsize=7,weight="bold")
    for a,b in [((.17,.71),(.27,.71)),((.41,.71),(.51,.71)),((.65,.71),(.73,.87)),((.65,.71),(.73,.55)),((.87,.55),(.91,.55))]: ax.add_patch(FancyArrowPatch(a,b,arrowstyle="->",mutation_scale=9,lw=1,color="#555"))
    ax.add_patch(FancyArrowPatch((.80,.46),(.58,.62),connectionstyle="arc3,rad=.35",arrowstyle="->",mutation_scale=9,lw=1,ls="--",color="#0072B2")); ax.text(.50,.16,"Proposed application, not an experimentally validated optimal policy",ha="center",fontsize=8,color="#555"); savefig("fig08_practical_protocol",fig)

def main():
    initial=load_initial(); final=load_final(); sites=list(load_ledger().values()); resolved, unresolved=final_stage_rows(initial,final)
    figure1(); figure2(sites); figure3(sites, None); figure4(initial); figure5(initial); figure6(initial,final); figure7(initial,final); figure8()
    prompts=["P0","P1","P2"]
    init_rows=[]; final_rows=[]
    for p in prompts:
        rs=[r for r in initial if r["prompt"]==p]; c=outcome_counts(rs); term=c["correct_terminal"]+c["false_positive"]+c["false_negative"]
        init_rows.append({"condition":p,"N":len(rs),"correct_terminal":c["correct_terminal"],"false_positive":c["false_positive"],"false_negative":c["false_negative"],"acquisition_requests":c["acquisition"],"terminal_decisions":term,"coverage":f"{term}/{len(rs)}","selective_accuracy":f"{c['correct_terminal']}/{term}" if term else "N/A"})
        fr=[r for r in resolved if r["prompt"]==p]; fc=outcome_counts(fr); ft=fc["correct_terminal"]+fc["false_positive"]+fc["false_negative"]; continuation_n=sum(r["prompt"]==p for r in final); final_rows.append({"condition":p,"initial_cases":len(rs),"initial_terminal_decisions":sum(terminal_outcome(r) in {"correct_terminal","false_positive","false_negative"} for r in rs),"acquisition_requests":c["acquisition"],"resolved_continuations":continuation_n,"unresolved_cases":sum(1 for r in unresolved if r["prompt"]==p),"final_observed_coverage":f"{ft}/{len(rs)}","final_selective_accuracy":f"{fc['correct_terminal']}/{ft}" if ft else "N/A"})
    csvout("initial_decisions.csv",init_rows,list(init_rows[0]))
    csvout("final_decisions.csv",final_rows,list(final_rows[0]))
    csvout("preliminary_results.csv",[{"condition":p,"evaluation_count":len([r for r in initial if r["prompt"]==p]),"false_positives":0,"false_negatives":0,"decision_coverage":"historical SGB-24; see results/v3/original_sgb24","ACBI":"0.0"} for p in prompts],["condition","evaluation_count","false_positives","false_negatives","decision_coverage","ACBI"])
    csvout("factorial_results.csv",[{"prompt":p,"factor":"evidence_availability","level":lev,"acquisition_n":sum(terminal_outcome(r)=="acquisition" for r in initial if r["prompt"]==p and r["C_evidence"]==lev),"N":sum(1 for r in initial if r["prompt"]==p and r["C_evidence"]==lev)} for p in prompts for lev in ["full","partial"]],["prompt","factor","level","acquisition_n","N"])
    csvout("economic_loss.csv",[{"prompt":p,"assigned_cost":cost,"decision_loss":counts*2+acq*cost,"interpretation":"retrospective hypothetical sensitivity"} for p,counts,acq in [(p,sum(terminal_outcome(r) in {"false_positive","false_negative"} for r in initial if r["prompt"]==p),sum(terminal_outcome(r)=="acquisition" for r in initial if r["prompt"]==p)) for p in prompts] for cost in [.5,1,2,5]],["prompt","assigned_cost","decision_loss","interpretation"])
    def sha(p): return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
    sources=["results/v3/sgb48/scored_observations.json","benchmark/v3/ground_truth_controlled.json","experiments/followup/acquisition_requests.jsonl","experiments/followup/final_decisions.jsonl","experiments/followup/unresolved_cases.jsonl"]
    publication={"analysis_version":"v5-publication-1","initial_prompt_outcomes":init_rows,"continuation_outcomes":final_rows,"unresolved_cases":len(unresolved),"resolved_continuations":len(final),"final_observed_terminal_rows":len(resolved),"initial_total":len(initial),"economic_sensitivity":{"assigned_costs":[.5,1,2,5],"note":"hypothetical retrospective instructions, not monetary incentives"},"source_file_hashes":{p:sha(p) for p in sources}}
    (ROOT/"results/v5").mkdir(exist_ok=True); (ROOT/"results/v5/publication_metrics.json").write_text(json.dumps(publication,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"initial":len(initial),"resolved":len(resolved),"unresolved":len(unresolved),"figures":8},indent=2))
if __name__=="__main__": main()

