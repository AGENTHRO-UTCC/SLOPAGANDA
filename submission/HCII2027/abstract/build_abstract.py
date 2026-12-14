from pathlib import Path
from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer

OUT = Path(__file__).parent
TITLE = "Slopagande Web: A Study of Delegated Aesthetic Authority and Behavioral Economics in AI-Mediated Web Design"
AUTHOR = "Taechasith Kangkhuntod; Nantita Damrongpanawan; Manisara Barameechai"
AFFILIATION = "The Agenthropology Initiative, Faculty of Engineering, University of the Thai Chamber of Commerce, Bangkok, Thailand"
EMAIL = "Corresponding author: tae.creativelab@gmail.com"
ABSTRACT = ("Delegating web-design evaluation to artificial agents can redirect human creative labor and remediation decisions, making aesthetic judgment an HCI problem of authority, autonomy, and economic consequence. We investigate when agents distinguish stylistic conventionality from demonstrable functional deficiency and how they act when evidence is incomplete. The study uses a proposed interdisciplinary framework connecting attributed agency, delegated aesthetic authority, information acquisition, and decision-making under uncertainty. We report a preliminary SGB-24 study and its methodologically limited follow-up. SGB-24 comprised 24 synthetic websites and 72 evaluations across three prompt conditions using one GPT-5/Codex agent family; treatment-coded artifact metadata created potential leakage. SGB-48 used 48 opaque-identifier websites crossing stylistic conventionality, verified deficiencies, and full or partial evidence, with six categories and 20 convention indicators. It produced 144 initial evaluations under generic, checklist, and evidence-first prompts. Initial terminal coverage was 16/48 for P0, 48/48 for P1, and 0/48 for P2. P0 requested additional evidence in 32/48 cases, P1 in 0/48, and P2 in 48/48, including cases with full evidence. Across initial terminal decisions, selective accuracy was 56/64 (87.5%), with 0/72 false positives and 8/72 false negatives. Reconstructed continuation evaluation completed 40 of 80 requests and left 40 unresolved; combined final-stage coverage was 104/144 (72.2%) and selective accuracy was 72/104 (69.2%), with 24/48 false positives and 8/56 false negatives. Assigned loss fell from 512 initial units to 312 final-stage units, while retrospective acquisition-cost sensitivity remained normative rather than financial. These findings separate factual evidence classification from remediation choice and caution against equating artificial capability with legitimate delegated authority in practice. The contribution is a framework for studying how artificial agents exercise aesthetic authority, not evidence that P2 is superior or that verification-seeking is rational. The benchmark is synthetic, continuation contexts were reconstructed, and all runs used one model family.")
KEYWORDS = "Human–Computer Interaction; Behavioral Economics; Artificial Agents; Delegated Aesthetic Authority; Information Acquisition; Web Design Evaluation"

# The proposal is the single narrative source for the editable abstract exports.
_proposal_lines = (OUT.parent / 'proposal.md').read_text(encoding='utf-8').splitlines()
ABSTRACT = '\n\n'.join(line for line in _proposal_lines[2:] if line.strip() and not line.startswith('Word count'))

def word_count(text):
    return len(text.split())

def set_cell_margins(cell, top=100, start=100, bottom=100, end=100):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcMar = tcPr.first_child_found_in("w:tcMar")
    if tcMar is None:
        tcMar = OxmlElement('w:tcMar')
        tcPr.append(tcMar)
    for m, v in [('top', top), ('start', start), ('bottom', bottom), ('end', end)]:
        node = tcMar.find(qn('w:' + m))
        if node is None:
            node = OxmlElement('w:' + m)
            tcMar.append(node)
        node.set(qn('w:w'), str(v))
        node.set(qn('w:type'), 'dxa')

def build_docx():
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Cm(21), Cm(29.7)
    sec.top_margin = sec.bottom_margin = sec.left_margin = sec.right_margin = Cm(2.54)
    normal = doc.styles['Normal']
    normal.font.name = 'Times New Roman'
    normal._element.rPr.rFonts.set(qn('w:eastAsia'), 'Times New Roman')
    normal.font.size = Pt(11)
    normal.paragraph_format.line_spacing = 1.15
    normal.paragraph_format.space_after = Pt(0)
    for text, size, bold in [(TITLE, 14, True), (AUTHOR, 11, False), (AFFILIATION, 10, False), (EMAIL, 10, False)]:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(3 if size == 14 else 1)
        run = p.add_run(text); run.bold = bold; run.font.name = 'Times New Roman'; run.font.size = Pt(size)
    p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(8); p.paragraph_format.space_after = Pt(2)
    r = p.add_run('Abstract'); r.bold = True; r.font.name = 'Times New Roman'; r.font.size = Pt(11)
    p = doc.add_paragraph(ABSTRACT); p.paragraph_format.line_spacing = 1.15; p.paragraph_format.space_after = Pt(5)
    p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(0)
    r = p.add_run('Keywords: '); r.bold = True; r.font.size = Pt(10)
    r = p.add_run(KEYWORDS); r.font.size = Pt(10)
    doc.save(OUT / 'Slopagande_Web_HCII2027_Abstract.docx')

def build_pdf():
    styles = getSampleStyleSheet()
    title = ParagraphStyle('title', parent=styles['Title'], fontName='Times-Bold', fontSize=14, leading=17, alignment=TA_CENTER, spaceAfter=7)
    author = ParagraphStyle('author', parent=styles['Normal'], fontName='Times-Roman', fontSize=11, leading=13, alignment=TA_CENTER, spaceAfter=1)
    small = ParagraphStyle('small', parent=styles['Normal'], fontName='Times-Roman', fontSize=10, leading=12, alignment=TA_CENTER, spaceAfter=1)
    heading = ParagraphStyle('heading', parent=styles['Normal'], fontName='Times-Bold', fontSize=11, leading=13, spaceBefore=8, spaceAfter=2)
    body = ParagraphStyle('body', parent=styles['Normal'], fontName='Times-Roman', fontSize=11, leading=12.65, alignment=0, spaceAfter=5)
    keys = ParagraphStyle('keys', parent=styles['Normal'], fontName='Times-Roman', fontSize=10, leading=12, spaceAfter=0)
    story = [Paragraph(TITLE, title), Paragraph(AUTHOR, author), Paragraph(AFFILIATION, small), Paragraph(EMAIL, small), Paragraph('Abstract', heading), Paragraph(ABSTRACT, body), Paragraph('<b>Keywords:</b> ' + KEYWORDS, keys)]
    SimpleDocTemplate(str(OUT / 'Slopagande_Web_HCII2027_Abstract.pdf'), pagesize=A4, rightMargin=2.54*cm, leftMargin=2.54*cm, topMargin=2.54*cm, bottomMargin=2.54*cm, title=TITLE, author=AUTHOR).build(story)

def main():
    build_docx(); build_pdf()
    (OUT / 'Slopagande_Web_HCII2027_Abstract.txt').write_text(ABSTRACT, encoding='utf-8')
    print(word_count(ABSTRACT))

if __name__ == '__main__': main()

