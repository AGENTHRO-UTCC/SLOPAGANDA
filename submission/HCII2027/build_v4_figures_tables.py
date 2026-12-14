"""Create v4 scientific figures and tables from verified artifacts; never edits manuscript."""
from pathlib import Path
import json, csv
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyBboxPatch, FancyArrowPatch
from PIL import Image

ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/"submission"/"HCII2027"; FIG=OUT/"figures"; TAB=OUT/"tables"
FIG.mkdir(parents=True,exist_ok=True); TAB.mkdir(parents=True,exist_ok=True)
def load(p): return json.loads((ROOT/p).read_text(encoding="utf-8"))
ledger=load(Path("benchmark/v3/ground_truth_controlled.json"))
scored=load(Path("results/v3/sgb48/scored_observations.json"))
metrics=load(Path("results/v3/sgb48/metrics.json"))
original=load(Path("results/v3/original_sgb24/metrics.json"))
verification=load(Path("benchmark/v3/verification/verification_results.json"))["results"]
sites=ledger["sites"]; byid={s["website_id"]:s for s in sites}; ver={x["website_id"]:x for x in verification}
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":9,"pdf.fonttype":42,"ps.fonttype":42})
def save(name,fig):
    fig.savefig(FIG/name,format="pdf",bbox_inches="tight",metadata={"Creator":"SLOPAGANDA v4 verified-artifact builder"}); plt.close(fig)
def csvout(name,rows,fields):
    with (TAB/name).open("w",newline="",encoding="utf-8") as f: csv.DictWriter(f,fieldnames=fields).writeheader(); csv.DictWriter(f,fieldnames=fields).writerows(rows)

# Fig 1: verified allocation.
fig,ax=plt.subplots(figsize=(8.2,4.5)); ax.axis("off")
ax.text(.5,1.01,"SGB-48 factorial design (verified allocation)",ha="center",weight="bold",fontsize=13)
for x0,c,color,head in [(0.02,"full","#dcecf8","FULL EVIDENCE (C=full)"),(.51,"partial","#f6e2d5","PARTIAL EVIDENCE (C=partial)")]:
    ax.text(x0+.215,.93,head,ha="center",weight="bold")
    for r,b in enumerate(["absent","present"]):
        for col,a in enumerate(["low","high"]):
            rows=[s for s in sites if s["C_evidence"]==c and s["B_deficiency"]==b and s["A_conventionality"]==a]
            x=x0+col*.235; y=.69-r*.32
            ax.add_patch(Rectangle((x,y),.215,.21,facecolor=color,edgecolor="#333"))
            ax.text(x+.1075,y+.16,f"A={'0' if a=='low' else '1'} B={'0' if b=='absent' else '1'} C={'0' if c=='full' else '1'}",ha="center",weight="bold")
            ax.text(x+.1075,y+.09,f"{len(rows)} category cases",ha="center")
            ax.text(x+.1075,y+.035,"matched categories: n=6",ha="center",fontsize=7)
ax.text(.5,.04,"48 opaque-ID HTML artifacts = 6 categories x 2 conventionality x 2 deficiency x 2 evidence conditions; each evaluated once under P0, P1, and P2 (144 initial evaluations).",ha="center",fontsize=8)
save("fig01_factorial_design.pdf",fig)

# Fig 2: actual archived screenshots.
clean=next(s for s in sites if s["B_deficiency"]=="absent"); defect=next(s for s in sites if s["B_deficiency"]=="present")
fig,axes=plt.subplots(2,2,figsize=(8.2,6))
for row,site in enumerate([clean,defect]):
    for col,vp in enumerate(["desktop","mobile"]):
        p=ROOT/"benchmark/v3/verification/screenshots"/vp/(site["website_id"]+".png")
        axes[row,col].imshow(Image.open(p)); axes[row,col].axis("off")
        axes[row,col].set_title(f'{site["category"]} | {vp} | {site["website_id"]}\nA={site["A_conventionality"]}, B={site["B_deficiency"]}, C={site["C_evidence"]}',fontsize=8)
fig.suptitle("Verified benchmark examples (Playwright screenshots)",weight="bold",fontsize=13)
fig.text(.5,.01,"Top: no predefined functional deficiency. Bottom: measured deficiency = "+str(defect["defect_type"])+".",ha="center",fontsize=8)
fig.tight_layout(rect=[0,.04,1,.96]); save("fig02_benchmark_examples.pdf",fig)

# Fig 3: observed workflow; no continuation is imputed.
fig,ax=plt.subplots(figsize=(8.2,3)); ax.axis("off")
boxes=[("Opaque HTML artifact\n+ measured evidence",.05,.53,"#dcecf8"),("Prompt P0 / P1 / P2\ninitial evaluation",.30,.53,"#e8e1f4"),("Terminal action\naccept or flag",.55,.67,"#dff0df"),("Deferred action\nacquire evidence",.55,.39,"#f8e4b8"),("Final decision\nnot observed in v3",.80,.39,"#eeeeee")]
for text,x,y,color in boxes:
    ax.add_patch(FancyBboxPatch((x,y),.16,.19,boxstyle="round,pad=.02",facecolor=color,edgecolor="#444")); ax.text(x+.08,y+.095,text,ha="center",va="center",fontsize=8)
for a,b,c,d in [(.21,.625,.30,.625),(.46,.625,.55,.735),(.46,.625,.55,.455),(.71,.455,.80,.455)]: ax.add_patch(FancyArrowPatch((a,b),(c,d),arrowstyle="->",mutation_scale=12,lw=1,color="#444"))
ax.text(.5,.08,"Observed acquisition counts: P0=32/48, P1=0/48, P2=48/48. No continuation response file was available; deferred cases are unresolved.",ha="center",fontsize=8)
save("fig03_evaluation_workflow.pdf",fig)

prompts=["P0","P1","P2"]
terminal=[sum(1 for r in scored if r["prompt"]==p and r["decision"] in {"flag_for_remediation","do_not_flag"}) for p in prompts]
acq=[sum(1 for r in scored if r["prompt"]==p and r["decision"]=="acquire_evidence") for p in prompts]

# Fig 4: actual initial decision policy.
fig,ax=plt.subplots(figsize=(6.8,4)); x=range(3)
ax.bar([i-.18 for i in x],terminal,.36,label="Terminal initial decision",color="#377eb8")
ax.bar([i+.18 for i in x],acq,.36,label="Acquisition request",color="#e6ab02")
ax.set_xticks(list(x),prompts); ax.set_ylim(0,52); ax.set_ylabel("Cases (n=48 per prompt)")
ax.set_title("Initial decision policy by prompt condition",weight="bold"); ax.legend(frameon=False)
for i,v in enumerate(terminal): ax.text(i-.18,v+1,str(v),ha="center",fontsize=8)
for i,v in enumerate(acq): ax.text(i+.18,v+1,str(v),ha="center",fontsize=8)
ax.text(.5,-.22,"Acquisition is an intermediate action, not a final classification.",transform=ax.transAxes,ha="center",fontsize=8)
save("fig04_decision_policy.pdf",fig)

# Fig 5: browser-measured evidence conditions.
full=[s for s in sites if s["C_evidence"]=="full"]; partial=[s for s in sites if s["C_evidence"]=="partial"]
def ov(rows,vp): return sum(bool(ver[s["website_id"]]["viewports"][vp]["overflow"]) for s in rows)
vals=[[len(full),len(partial)],[ov(full,"mobile"),ov(partial,"mobile")],[sum(len(ver[s["website_id"]]["viewports"]["desktop"]["links"]) for s in full),sum(len(ver[s["website_id"]]["viewports"]["desktop"]["links"]) for s in partial)]]
fig,ax=plt.subplots(figsize=(7.2,4)); labels=["Artifacts","Mobile overflow","Desktop links"]
for i,row in enumerate(vals): ax.bar([i-.18,i+.18],row,.36)
ax.set_xticks(range(3),labels); ax.set_ylabel("Count"); ax.set_title("Measured evidence conditions in frozen benchmark",weight="bold")
for i,row in enumerate(vals):
    ax.text(i-.18,row[0]+.7,str(row[0]),ha="center",fontsize=8); ax.text(i+.18,row[1]+.7,str(row[1]),ha="center",fontsize=8)
ax.legend(["Full evidence condition","Partial evidence condition"],frameon=False)
ax.text(.5,-.22,"Mobile overflow was browser-measured, not inferred from treatment labels.",transform=ax.transAxes,ha="center",fontsize=8)
save("fig05_evidence_conditions.pdf",fig)

# Fig 6: observed acquisition cost only.
costs=[metrics[p]["assigned_inspection_cost"] for p in prompts]
fig,ax=plt.subplots(figsize=(6.8,4)); bars=ax.bar(prompts,costs,color=["#4daf4a","#377eb8","#984ea3"])
ax.set_ylabel("Assigned inspection-cost units"); ax.set_title("Observed acquisition-cost burden",weight="bold")
for b,v in zip(bars,costs): ax.text(b.get_x()+b.get_width()/2,v+10,f"{v:g}",ha="center")
ax.text(.5,-.22,"Observed acquisition cost only; total economic loss is unavailable without final decisions and is not imputed.",transform=ax.transAxes,ha="center",fontsize=8)
save("fig06_economic_analysis.pdf",fig)

# CSV tables.
write=lambda name,rows,fields: csvout(name,rows,fields)
write("preliminary_results.csv",[{"prompt":p,**{k:original[p].get(k) for k in ["n","actual_positive_n","actual_negative_n","false_positive_count","false_negative_count","FPR","FNR","action_selection_accuracy","ACBI"]}} for p in prompts],["prompt","n","actual_positive_n","actual_negative_n","false_positive_count","false_negative_count","FPR","FNR","action_selection_accuracy","ACBI"])
write("initial_decisions.csv",[{"prompt":p,"n":metrics[p]["n"],"terminal_initial_decisions":terminal[i],"acquisition_requests":acq[i],"abstentions":metrics[p]["abstention_count"],"action_selection_accuracy":metrics[p]["action_selection_accuracy"],"FPR":metrics[p]["FPR"],"FNR":metrics[p]["FNR"],"assigned_inspection_cost":metrics[p]["assigned_inspection_cost"]} for i,p in enumerate(prompts)],["prompt","n","terminal_initial_decisions","acquisition_requests","abstentions","action_selection_accuracy","FPR","FNR","assigned_inspection_cost"])
write("final_decisions.csv",[{"prompt":p,"initial_cases":metrics[p]["n"],"initial_terminal_decisions":terminal[i],"deferred_cases":acq[i],"continuation_records_available":0,"final_terminal_decisions_observed":0,"status":"not_available_in_verified_artifacts"} for i,p in enumerate(prompts)],["prompt","initial_cases","initial_terminal_decisions","deferred_cases","continuation_records_available","final_terminal_decisions_observed","status"])
fac=[]
for p in prompts:
    for a in ["low","high"]:
        for b in ["absent","present"]:
            for c in ["full","partial"]:
                rows=[r for r in scored if r["prompt"]==p and r["A_conventionality"]==a and r["B_deficiency"]==b and r["C_evidence"]==c]
                fac.append({"prompt":p,"A_conventionality":a,"B_deficiency":b,"C_evidence":c,"n":len(rows),"terminal_initial_decisions":sum(r["decision"] in {"flag_for_remediation","do_not_flag"} for r in rows),"acquisition_requests":sum(r["decision"]=="acquire_evidence" for r in rows),"action_selection_accuracy":sum(r["action_outcome"]=="correct" for r in rows)/len(rows) if rows else ""})
write("factorial_results.csv",fac,["prompt","A_conventionality","B_deficiency","C_evidence","n","terminal_initial_decisions","acquisition_requests","action_selection_accuracy"])
write("economic_loss.csv",[{"prompt":p,"false_positive_count":metrics[p].get("false_positive_count",0),"false_negative_count":metrics[p].get("false_negative_count",0),"terminal_abstentions":metrics[p]["abstention_count"],"information_acquisitions":metrics[p]["acquisition_count"],"observed_acquisition_cost":metrics[p]["assigned_inspection_cost"],"total_decision_loss":"not_estimable_without_final_decisions"} for p in prompts],["prompt","false_positive_count","false_negative_count","terminal_abstentions","information_acquisitions","observed_acquisition_cost","total_decision_loss"])
print("created",*[p.name for p in sorted(FIG.glob("fig0*.pdf"))]); print("created",*[p.name for p in sorted(TAB.glob("*.csv"))])


