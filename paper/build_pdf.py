"""Render the generated manuscript into a self-contained PDF using ReportLab."""
from pathlib import Path
from xml.sax.saxutils import escape
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.platypus import Image

ROOT=Path(__file__).resolve().parents[1]
def main():
    md=(ROOT/"paper/manuscript.md").read_text(encoding="utf-8")
    styles=getSampleStyleSheet(); styles.add(ParagraphStyle(name="Title2", parent=styles["Title"], alignment=TA_CENTER, fontSize=17, leading=21, spaceAfter=14)); styles.add(ParagraphStyle(name="H2x", parent=styles["Heading2"], textColor=colors.HexColor("#315c72"))); styles.add(ParagraphStyle(name="Bodyx", parent=styles["BodyText"], fontSize=9, leading=12, spaceAfter=7))
    story=[]
    for line in md.splitlines():
        if line.startswith("# "): story.append(Paragraph(escape(line[2:]),styles["Title2"])); continue
        if line.startswith("## "): story.append(Paragraph(escape(line[3:]),styles["H2x"])); continue
        if line.startswith("### "): story.append(Paragraph(escape(line[4:]),styles["Heading3"])); continue
        if line.startswith("!["):
            image_path=line.split("](",1)[1].rstrip(")")
            story.append(Image(str(ROOT/"paper"/image_path), width=6.5*inch, height=3.43*inch)); story.append(Spacer(1,8)); continue
        if not line.strip(): story.append(Spacer(1,5)); continue
        if line.startswith("|"): story.append(Paragraph(escape(line.replace("|","   ")),styles["Bodyx"])); continue
        text=line.replace("**","<b>",1).replace("**","</b>",1).replace("`","")
        story.append(Paragraph(escape(text).replace("&lt;b&gt;","<b>").replace("&lt;/b&gt;","</b>"),styles["Bodyx"]))
    doc=SimpleDocTemplate(str(ROOT/"paper/manuscript.pdf"),pagesize=letter,rightMargin=.72*inch,leftMargin=.72*inch,topMargin=.65*inch,bottomMargin=.65*inch,title="Slopaganda")
    doc.build(story)
    print(ROOT/"paper/manuscript.pdf")
if __name__=="__main__": main()
