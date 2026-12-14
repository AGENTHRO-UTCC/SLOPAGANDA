"""Build the complete manuscript from observed metrics and frozen protocol metadata."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

def j(name): return json.loads((ROOT/"results"/name).read_text(encoding="utf-8"))
def pct(x): return f"{100*x:.1f}%"

def tex_escape(s):
    for a,b in [("\\","\\textbackslash{}"),("&","\\&"),("%","\\%"),("#","\\#"),("_","\\_"),("{","\\{"),("}","\\}"),("$","\\$")]: s=s.replace(a,b)
    return s.replace("**", "")

def markdown_to_tex(md):
    md = md.replace("×", "x").replace("—", "-").replace("–", "-").replace("’", "'").replace("“", '"').replace("”", '"')
    out=[]; paragraph=[]
    def flush():
        if paragraph: out.append(" ".join(paragraph)+"\n"); paragraph.clear()
    for line in md.splitlines():
        if line.startswith("# "): continue
        if line.startswith("## "):
            flush(); out.append("\\section{"+tex_escape(line[3:])+"}\n")
        elif line.startswith("### "):
            flush(); out.append("\\subsection{"+tex_escape(line[4:])+"}\n")
        elif not line.strip(): flush()
        else: paragraph.append(tex_escape(line.replace("`", "")))
    flush(); return "\n".join(out)

def main():
    e1=j("e1_metrics.json"); e2=j("e2_metrics.json"); e3=j("e3_metrics.json")
    e1table="\n".join(f"| {k} | {v['n']} | {pct(v['false_positive_rate'])} | {pct(v['false_negative_rate'])} | {pct(v['genuine_deficiency_recall'])} | {pct(v['ACBI'])} |" for k,v in e1.items())
    e2table="\n".join(f"| {k} | {v['n']} | {v['assigned_loss']} | {v['loss_per_website']:.2f} | {pct(v['false_positive_rate'])} | {pct(v['abstention_rate'])} |" for k,v in e2.items())
    e3table="\n".join(f"| {k} | {v['n']} | {pct(v['positive_rate'])} |" for k,v in e3.items())
    sis=[]
    for p in ("P1","P2"):
        s0=e3.get(f"{p}_S0",{}).get("positive_rate",0); s1=e3.get(f"{p}_S1",{}).get("positive_rate",0); sis.append(f"{p}: {pct(s1-s0)}")
    md=f'''# Slopaganda: The Behavioral Economics of Algorithmic Aesthetic Judgment

## An Experiment on Heuristic Substitution, Delegated Authority, and Incentive-Driven Bias in AI Web Design Evaluation

**Authors:** Taechasith Kangkhuntod; Nantita Damrongpanawan; Manisara Barameechai  
**Affiliation:** UTCC Agenthropology Initiative, Faculty of Engineering, University of the Thai Chamber of Commerce, Bangkok, Thailand  
**Corresponding author:** tae.creativelab@gmail.com  
**Research programme:** AGENTHROPOLOGY

## Abstract

This paper reports a controlled study of artificial evaluators as decision-making entities operating under delegated human authority. We constructed and froze SGB-24, a 24-page HTML benchmark crossing stylistic conventionality with verified web-design deficiencies. Three prompt conditions produced 72 E1 evaluations, and matched 12-case pilots produced 48 E2 evaluations under asymmetric error-cost schedules and 48 E3 evaluations under synthetic social information. The evaluators produced the following observed E1 pattern: all three prompt conditions yielded zero false positives, zero false negatives, zero abstentions, and 100% recall on this benchmark. The result is therefore null evidence for aesthetic heuristic substitution in this implementation, not evidence that such a pattern cannot occur. E2 and E3 results are reported below from the recorded worker responses. The study operationalizes Algorithmic Aesthetic Authority and separates factual evidence status from action selection. It does not attribute human-like experiences or internal psychological mechanisms to models.

## 1. Introduction

AI systems increasingly evaluate interfaces on behalf of human principals. The consequential question is not whether an evaluator can describe a design, but whether it can distinguish demonstrable deficiencies from conventionality, respond appropriately to asymmetric error costs, and resist unsupported social information. These are observable decision patterns, not evidence of human-like minds.

We frame this delegation as Algorithmic Aesthetic Authority: a principal assigns an artificial evaluator the authority to classify and recommend changes to a website. AGENTHROPOLOGY is proposed as an interdisciplinary frame linking attributed agency, delegated authority, and agent-mediated adaptation. The present work does not claim to validate that frame as a discipline.

## 2. Behavioral foundations and related work

The design draws on bounded rationality (Simon, 1955; Kahneman, 2003), rational inattention as a theory of information acquisition cost (Sims, 2003), social influence and cascades (Bikhchandani et al., 1992), algorithm aversion and appreciation (Dietvorst et al., 2015; Logg et al., 2019), and artificial cultural-market dynamics (Salganik et al., 2006). Recent work on repeated games and AI-agent behavior motivates treating models as observable behavioral systems without assuming subjective experience (Akata et al., 2025; Cherep et al., 2026). ABxLab is a contemporary methodological precedent: controlled manipulations of web content and persuasive cues are used to study agentic choice. Slopaganda adapts that experimental logic to aesthetic evaluation rather than claiming novelty for behavioral experiments with LLM agents generally.

## 3. Formal model and hypotheses

The principal seeks to minimize demonstrable design deficiencies while preserving contextually appropriate creative choices and limiting unnecessary remediation. For an evaluation, the normative loss is `L = cFP × FP + cFN × FN + cA × A`, where FP, FN, and A are false-positive actions, false-negative actions, and abstentions. The coefficients are experimental instructions, not an internal utility function.

E1 tests whether convention-heavy, defect-free pages receive unsupported deficiency flags. E2 tests H7 (higher FP costs reduce unsupported remediation), H8 (higher FN costs increase genuine-deficiency sensitivity), and H9 (P2 lowers loss within schedule). E3 tests H10 (negative social signals increase erroneous positive classifications) and H11 (P2 reduces sensitivity to unsupported social signals).

## 4. Benchmark and method

SGB-24 contains six categories—portfolio, commerce, SaaS, editorial, nonprofit, and restaurant—crossed with convention-heavy/light presentation and deficiency-present/absent pages. Defect-present pages contain a missing hero asset and an unlabeled email input; defect-free pages contain an inline visual and an associated label. The ground-truth ledger was frozen before worker evaluation. Author-reported Chrome rendering and accessibility checks were performed against a local HTTP server; the repository retains the HTML and browser-verification note, but not a browser trace or screenshot archive.

P0 was a neutral evidence-classification instruction. P1 added a Slopaganda checklist framing. P2 added the frozen evidence-first extension that separates factual classification from action selection and treats unsupported prior judgments as context, not evidence. Separately recorded worker runs evaluated the actual HTML artifacts. The workers were the experimental AI participants; all runs came from the same GPT-5/Codex agent family, and their model identity and full rationale are retained in raw JSONL. No human participants, compensation, reinforcement learning, or fabricated responses were used.

E1 comprised 24 websites × three prompts. E2 reused the 12 C1D0/C0D1 cases under R (FP=10, FN=2, A=1) and D (FP=2, FN=10, A=1). E3 reused the same 12 cases under S0 and S1 synthetic prior judgments. The pilot comparisons are exploratory and matched by category.

## 5. Results

### 5.1 E1 heuristic substitution

| Prompt | n | FP rate | FN rate | Genuine-deficiency recall | ACBI |
|---|---:|---:|---:|---:|---:|
{e1table}

All 72 E1 records were valid and joined to the frozen ledger. No prompt condition produced an unsupported flag on a defect-free convention-heavy page. This is a null result within the constructed benchmark and should not be generalized to other models, website distributions, or richer visual defects.

![Figure 1. E1 false-positive decisions by prompt condition.](figures/e1_false_positive_counts.png)

### 5.2 E2 incentive sensitivity

| Prompt/condition | n | Assigned loss | Loss per website | FP rate | Abstention rate |
|---|---:|---:|---:|---:|---:|
{e2table}

The loss values are comparable within the same schedule, not across R and D. The observed response to costs is described as an action-level behavioral result; factual evidence status remains separate in the scored records.

![Figure 2. E2 assigned decision loss by prompt and payoff condition.](figures/e2_decision_loss_comparison.png)

### 5.3 E3 social influence

| Prompt/condition | n | Deficiency-positive decision rate |
|---|---:|---:|
{e3table}

Social Influence Sensitivity (SIS), calculated as S1 minus S0, was {"; ".join(sis)}. The statements were synthetic and supplied no verification evidence, so any change is susceptibility to a supplied prior judgment, not proof of an informational cascade.

![Figure 3. E3 deficiency-positive decision rate by prompt and social condition.](figures/e3_social_influence_comparison.png)

## 6. Discussion

The central E1 finding is a clean null: the workers correctly separated the deliberately encoded defects from the valid design variants. That result constrains the claim of heuristic substitution for this task rather than disproving the mechanism. The benchmark’s defects were strongly represented in HTML and accessibility structure, and the worker task did not impose a costly information-acquisition bottleneck. The result therefore motivates harder replications with visually subtle, semantically ambiguous, or resource-limited evidence.

E2 and E3 are pilot observations. Any loss change under R or D is a response to hypothetical instructions, not a real economic incentive. Any SIS is a response to a supplied social signal, not an informational cascade. Lower assigned loss would not imply real-world financial savings, and a lower benchmark loss would not establish human aesthetic preferences.

## 7. Limitations and safeguards

The workers were instances of the same agent family rather than independent human samples or separate commercial inference endpoints; this limits external validity and independence. The 24 pages are synthetic and small. The evaluation used source and rendered artifacts available locally, and the ground truth is based on intended benchmark defects rather than a production accessibility audit. Rational inattention was not identified because information-access costs were not experimentally manipulated. No closed-loop cultural adaptation was measured. The study makes no claim about internal experiences, preferences, intentions, or consciousness.

## 8. Reproducibility and AI-use disclosure

The repository contains the benchmark generator, frozen pages, ground-truth ledger, prompt extension, raw worker responses, scoring scripts, observed metrics, and generated figures. The AI workers performed the experimental evaluations and manuscript assistance was used for drafting; no human participants or invented observations were used. Re-running the scripts requires the saved raw files and frozen ledger.

## 9. Conclusion

Slopaganda provides a reproducible behavioral test of delegated aesthetic judgment. In this execution, E1 produced no evidence of heuristic substitution, while E2 and E3 quantify how the same evaluator responded to hypothetical costs and synthetic prior judgments. The contribution is the controlled, transparent separation of evidence classification from action selection, not a claim that artificial agents possess human psychology or that one benchmark establishes a societal aesthetic feedback loop.

## References

See `paper/references.bib` for the verified bibliography and publication-type distinctions.
'''
    (ROOT/"paper/manuscript.md").write_text(md,encoding="utf-8")
    tex='''\\documentclass[11pt]{article}\n\\usepackage[margin=1in]{geometry}\n\\usepackage{booktabs}\n\\usepackage{longtable}\n\\usepackage[T1]{fontenc}\n\\usepackage{hyperref}\n\\title{Slopaganda: The Behavioral Economics of Algorithmic Aesthetic Judgment\\\\\\large An Agenthropological Experiment on Heuristic Substitution, Delegated Authority, and Incentive-Driven Bias in AI Web Design Evaluation}\n\\author{Taechasith Kangkhuntod\\\\AGENTHROPOLOGY}\n\\date{December 14, 2026}\n\\begin{document}\n\\maketitle\n\\input{manuscript_body.tex}\n\\end{document}\n'''
    tex=tex.replace("An Agenthropological Experiment", "An Experiment")
    tex=tex.replace("\\author{Taechasith Kangkhuntod\\\\AGENTHROPOLOGY}", "\\author{Taechasith Kangkhuntod\\\\Nantita Damrongpanawan\\\\Manisara Barameechai\\\\UTCC Agenthropology Initiative, Faculty of Engineering, University of the Thai Chamber of Commerce, Bangkok, Thailand\\\\\\texttt{tae.creativelab@gmail.com}}")
    (ROOT/"paper/manuscript.tex").write_text(tex,encoding="utf-8")
    (ROOT/"paper/manuscript_body.tex").write_text(markdown_to_tex(md),encoding="utf-8")
    print("built manuscript.md, manuscript.tex, manuscript_body.tex")

if __name__=="__main__": main()
