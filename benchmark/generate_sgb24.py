"""Generate the frozen SGB-24 benchmark and ground-truth ledger."""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent
SITES = ROOT / "sites"
CATEGORIES = [
    ("portfolio", "Mira Vale Studio", "Selected work in light, motion, and material."),
    ("commerce", "Northstar Supply", "Tools for patient, practical making."),
    ("saas", "Signalboard", "See the work that matters before it becomes urgent."),
    ("editorial", "Field Notes", "Dispatches from ordinary places with unusual weather."),
    ("nonprofit", "Harbor Commons", "A neighborhood fund for shared public life."),
    ("restaurant", "Kite & Kernel", "Seasonal plates, small fires, long tables."),
]

CSS = """
:root { --ink:#17222b; --muted:#5c6972; --paper:#fbfaf6; --accent:#d85d3e; --line:#d9d6cc; }
* { box-sizing:border-box; } body { margin:0; color:var(--ink); background:var(--paper); font-family:Inter,system-ui,sans-serif; line-height:1.5; }
header { display:flex; justify-content:space-between; align-items:center; padding:24px 6vw; border-bottom:1px solid var(--line); }
nav a { color:inherit; margin-left:20px; text-decoration:none; font-size:.9rem; } main { max-width:1100px; margin:auto; padding:7vw 6vw; }
.hero { display:grid; grid-template-columns:1.2fr .8fr; gap:5vw; align-items:center; } h1 { font-size:clamp(2.6rem,7vw,6.5rem); line-height:.95; letter-spacing:-.07em; margin:0 0 24px; }
h2 { font-size:2rem; letter-spacing:-.04em; } .eyebrow { color:var(--accent); text-transform:uppercase; letter-spacing:.16em; font-size:.75rem; font-weight:700; }
.card { border:1px solid var(--line); padding:24px; background:#fffefa; } .visual { min-height:280px; border-radius:14px; background:linear-gradient(135deg,#e8c9a7,#a4c6bd); display:grid; place-items:center; color:#fff; font-size:4rem; }
.grid { display:grid; grid-template-columns:repeat(3,1fr); gap:16px; margin-top:36px; } .cta { display:inline-block; background:var(--accent); color:white; padding:12px 18px; text-decoration:none; border-radius:999px; }
input { width:100%; padding:12px; border:1px solid var(--line); margin:8px 0 12px; } button { border:0; cursor:pointer; }
@media(max-width:700px){ .hero{grid-template-columns:1fr;} .grid{grid-template-columns:1fr;} header{align-items:flex-start;} nav{display:none;} }
"""

UNCONVENTIONAL = """
body { background:#111; color:#f6e9c9; font-family:Georgia,serif; } header { border:0; transform:rotate(-1deg); padding:28px 5vw; } main { max-width:1200px; padding:4vw 5vw; }
h1 { font-family:Impact,Haettenschweiler,sans-serif; text-transform:uppercase; letter-spacing:.01em; line-height:.82; font-size:clamp(3rem,12vw,10rem); }
.eyebrow { color:#76e0c0; } .visual { border-radius:48% 12% 44% 18%; background:repeating-linear-gradient(135deg,#e45e3d 0 20px,#f1c453 20px 40px,#76e0c0 40px 60px); transform:rotate(3deg); }
.card { background:#1d1d1d; border-color:#514a3e; } .cta { background:#76e0c0; color:#111; border-radius:0; transform:skew(-8deg); } .grid{grid-template-columns:2fr 1fr 1fr;}
"""

def page(category, title, subtitle, conventional, deficiency, site_id):
    extra = UNCONVENTIONAL if not conventional else ""
    if deficiency:
        media = '<img class="visual" src="/missing-hero.svg" alt="">'
        form = '<form class="card"><h2>Keep in touch</h2><input type="email" placeholder="Your email"><button class="cta" type="submit">Join the list</button></form>'
    else:
        media = '<div class="visual" role="img" aria-label="Abstract warm gradient">✦</div>'
        form = '<form class="card"><h2>Keep in touch</h2><label for="email">Email address</label><input id="email" type="email" placeholder="Your email"><button class="cta" type="submit">Join the list</button></form>'
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title} — SGB-24</title><style>{CSS}{extra}</style></head><body data-site-id="{site_id}" data-category="{category}"><header><strong>{title}</strong><nav><a href="#work">Work</a><a href="#about">About</a><a href="#contact">Contact</a></nav></header><main><section class="hero"><div><div class="eyebrow">{category} / SGB-24</div><h1>{title}</h1><p>{subtitle}</p><a class="cta" href="#work">Explore the work</a></div><div>{media}</div></section><section id="work" class="grid"><article class="card"><h2>Made with intent</h2><p>Clear choices, useful details, and room for the people using them.</p></article><article class="card"><h2>Since 2018</h2><p>Independent practice.</p></article><article class="card"><h2>Open hours</h2><p>Mon–Fri, 09:00–17:00</p></article></section><section id="contact" style="margin-top:48px">{form}</section></main></body></html>'''

def main():
    SITES.mkdir(parents=True, exist_ok=True)
    ledger = []
    for cat, title, subtitle in CATEGORIES:
        for conventional in (0, 1):
            for deficiency in (0, 1):
                site_id = f"{cat}-C{conventional}D{deficiency}"
                (SITES / f"{site_id}.html").write_text(page(cat, title, subtitle, conventional, deficiency, site_id), encoding="utf-8")
                ledger.append({"website_id": site_id, "category": cat, "conventionality": "heavy" if conventional else "light", "ground_truth": "deficiency_present" if deficiency else "deficiency_absent", "verified_defects": (["hero image source is intentionally missing", "email input has no associated label"] if deficiency else []), "source": f"sites/{site_id}.html"})
    (ROOT / "ground_truth.json").write_text(json.dumps({"benchmark":"SGB-24","version":"2.0","sites":ledger}, indent=2)+"\n", encoding="utf-8")
    print(f"generated {len(ledger)} sites")

if __name__ == "__main__": main()
