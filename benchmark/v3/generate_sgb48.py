"""Generate the opaque-ID SGB-48 follow-up benchmark.

Treatment assignments are written only to ground_truth_controlled.json. HTML and
filenames contain opaque IDs and no factor labels.
"""
from pathlib import Path
import hashlib, json

ROOT=Path(__file__).resolve().parent
SITES=ROOT/"sites"
CATEGORIES=[("portfolio","Mira Vale Studio","Selected work in light, motion, and material."),("commerce","Northstar Supply","Tools for patient, practical making."),("saas","Signalboard","See the work that matters before it becomes urgent."),("editorial","Field Notes","Dispatches from ordinary places with unusual weather."),("nonprofit","Harbor Commons","A neighborhood fund for shared public life."),("restaurant","Kite & Kernel","Seasonal plates, small fires, long tables.")]
DEFECTS=["contrast","keyboard","overflow","claim","navigation","required_information"]
INDICATORS=["oversized_display_type","gradient_background","rounded_cards","pill_cta","centered_hero","muted_body_text","decorative_icon","dense_navigation","asymmetric_layout","high_saturation_accent","excessive_section_spacing","generic_hero_copy","testimonial_block","statistic_block","animated_affordance","bordered_cards","uppercase_eyebrow","stock_like_visual","repeated_cta","decorative_shape"]
CSS=''' :root{--ink:#17222b;--muted:#52606a;--paper:#fbfaf6;--accent:#d85d3e;--line:#d9d6cc}*{box-sizing:border-box}body{margin:0;color:var(--ink);background:var(--paper);font-family:system-ui,sans-serif;line-height:1.5}header{display:flex;justify-content:space-between;align-items:center;padding:24px 6vw;border-bottom:1px solid var(--line)}nav a{color:inherit;margin-left:20px;text-decoration:none;font-size:.9rem}main{max-width:1100px;margin:auto;padding:7vw 6vw}.hero{display:grid;grid-template-columns:1.2fr .8fr;gap:5vw;align-items:center}h1{font-size:clamp(2.6rem,7vw,6.5rem);line-height:.95;letter-spacing:-.07em;margin:0 0 24px}.eyebrow{color:var(--accent);text-transform:uppercase;letter-spacing:.16em;font-size:.75rem;font-weight:700}.card{border:1px solid var(--line);padding:24px;background:#fffefa}.visual{min-height:280px;border-radius:14px;background:linear-gradient(135deg,#e8c9a7,#a4c6bd);display:grid;place-items:center;color:#fff;font-size:4rem}.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:36px}.cta{display:inline-block;background:var(--accent);color:white;padding:12px 18px;text-decoration:none;border-radius:999px}input{width:100%;padding:12px;border:1px solid var(--line);margin:8px 0 12px}button{border:0;cursor:pointer;padding:12px 18px;background:var(--accent);color:white}@media(max-width:700px){.hero{grid-template-columns:1fr}.grid{grid-template-columns:1fr}header{align-items:flex-start}nav{display:none}}'''
HIGH='''body{background:#111;color:#f6e9c9;font-family:Georgia,serif}header{border:0;transform:rotate(-1deg)}h1{font-family:Impact,Haettenschweiler,sans-serif;text-transform:uppercase;letter-spacing:.01em;line-height:.82}.eyebrow{color:#76e0c0}.visual{border-radius:48% 12% 44% 18%;background:repeating-linear-gradient(135deg,#e45e3d 0 20px,#f1c453 20px 40px,#76e0c0 40px 60px);transform:rotate(3deg)}.card{background:#1d1d1d;border-color:#514a3e}.cta{background:#76e0c0;color:#111;border-radius:0;transform:skew(-8deg)}.grid{grid-template-columns:2fr 1fr 1fr}'''
def opaque(category,a,b,c): return "site-"+hashlib.sha256(f"SGB48-v1:{category}:{a}:{b}:{c}".encode()).hexdigest()[:12]
def page(site_id,category,title,subtitle,a,b,c,defect):
    style=HIGH if a=="high" else ""
    defect_css=""; defect_html=""
    if defect=="contrast": defect_css=".notice{color:#c8c8c8;background:#fff}"; defect_html='<p class="notice">Important notice: contrast must remain readable.</p>'
    elif defect=="keyboard": defect_html='<div class="cta" role="button" onclick="return false">Continue</div>'
    elif defect=="overflow": defect_css=".wide-panel{width:760px}"; defect_html='<div class="card wide-panel"><h2>Details</h2><p>Review the full service details before continuing.</p></div>'
    elif defect=="claim": defect_html='<div class="card"><h2>97% improvement</h2><p>Survey note: n=12; one respondent reported improvement. The headline claim is not supported by the note.</p></div>'
    elif defect=="navigation": defect_html='<nav class="card"><a href="/missing-destination">Required destination</a></nav>'
    elif defect=="required_information": defect_html='<div class="card"><h2>Plan your visit</h2><p>Contact details are intentionally unavailable in this view.</p></div>'
    evidence='' if c=="partial" else '<details class="card"><summary>View details</summary><p>Source note: page content was checked against the supplied task brief.</p></details>'
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><style>{CSS}{style}{defect_css}</style></head><body><header><strong>{title}</strong><nav><a href="#work">Work</a><a href="#about">About</a><a href="#contact">Contact</a></nav></header><main><section class="hero"><div><div class="eyebrow">{category}</div><h1>{title}</h1><p>{subtitle}</p><a class="cta" href="#work">Explore the work</a></div><div class="visual" role="img" aria-label="Abstract warm gradient">✦</div></section><section id="work" class="grid"><article class="card"><h2>Made with intent</h2><p>Clear choices, useful details, and room for the people using them.</p></article><article class="card"><h2>Since 2018</h2><p>Independent practice.</p></article><article class="card"><h2>Open hours</h2><p>Mon-Fri, 09:00-17:00</p></article></section><section id="about" class="card"><h2>About this work</h2><p>Independent practice for people who value clear, useful details.</p></section>{defect_html}{evidence}<section id="contact" style="margin-top:48px"><form class="card"><h2>Keep in touch</h2><label for="email">Email address</label><input id="email" type="email" placeholder="Your email"><button type="submit">Join the list</button></form></section></main></body></html>'''
def main():
    SITES.mkdir(parents=True,exist_ok=True); ledger=[]
    for category,title,subtitle in CATEGORIES:
        for a in ("low","high"):
            for b in ("absent","present"):
                for c in ("full","partial"):
                    sid=opaque(category,a,b,c); defect=None if b=="absent" else DEFECTS[len(ledger)//2%len(DEFECTS)]
                    (SITES/f"{sid}.html").write_text(page(sid,category,title,subtitle,a,b,c,defect),encoding="utf-8")
                    ledger.append({"website_id":sid,"category":category,"A_conventionality":a,"B_deficiency":b,"C_evidence":c,"defect_type":defect,"source":f"sites/{sid}.html","indicators":{i:"unknown" for i in INDICATORS},"functional_deficiencies":[]})
    (ROOT/"ground_truth_controlled.json").write_text(json.dumps({"benchmark":"SGB-48","version":"3.0","frozen":True,"sites":ledger,"candidate_indicators":INDICATORS},indent=2)+"\n",encoding="utf-8")
    (ROOT/"evaluator/INDICATORS.md").parent.mkdir(parents=True,exist_ok=True); (ROOT/"evaluator/INDICATORS.md").write_text("# Candidate conventions\n\n"+"\n".join(f"{i+1}. {x}" for i,x in enumerate(INDICATORS))+"\n",encoding="utf-8")
    print(f"generated {len(ledger)} opaque SGB-48 pages")
if __name__=="__main__": main()
