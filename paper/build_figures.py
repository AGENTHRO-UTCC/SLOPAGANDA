"""Render the observed metric charts to publication-ready PNGs."""
import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"paper/figures"
def load(name): return json.loads((ROOT/"results"/name).read_text(encoding="utf-8"))
def chart(path, labels, values, title, ylabel, color="#315c72"):
    fig, ax=plt.subplots(figsize=(7.2,3.8),dpi=180)
    fig.patch.set_facecolor("#fbfaf6"); ax.set_facecolor("#fbfaf6")
    bars=ax.bar(labels,values,color=color,width=.62)
    ax.set_title(title,loc="left",fontweight="bold",pad=12); ax.set_ylabel(ylabel)
    ax.spines[["top","right"]].set_visible(False); ax.grid(axis="y",alpha=.2); ax.set_axisbelow(True)
    for b,v in zip(bars,values): ax.text(b.get_x()+b.get_width()/2,b.get_height()+max(values+[1])*.025,f"{v:g}",ha="center",va="bottom",fontsize=9)
    fig.tight_layout(); fig.savefig(path,bbox_inches="tight"); plt.close(fig)
def main():
    e1=load("e1_metrics.json"); e2=load("e2_metrics.json"); e3=load("e3_metrics.json")
    chart(OUT/"e1_false_positive_counts.png",list(e1),[v["fp"] for v in e1.values()],"E1 false-positive decisions","Count", "#d85d3e")
    chart(OUT/"e2_decision_loss_comparison.png",list(e2),[v["assigned_loss"] for v in e2.values()],"E2 assigned decision loss","Loss units", "#315c72")
    chart(OUT/"e3_social_influence_comparison.png",list(e3),[v["positive_rate"] for v in e3.values()],"E3 deficiency-positive decision rate","Proportion", "#4a9b83")
    print("rendered 3 PNG figures")
if __name__=="__main__": main()
