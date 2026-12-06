from pathlib import Path
import csv
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from pptx import Presentation
from pptx.util import Inches, Pt

ROOT = Path(__file__).resolve().parents[1]
SUB = ROOT / "submission"
SUB.mkdir(exist_ok=True)

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="TitleK", parent=styles["Title"], fontSize=22, leading=26, textColor=colors.HexColor("#111827")))
styles.add(ParagraphStyle(name="H2K", parent=styles["Heading2"], fontSize=14, leading=18, textColor=colors.HexColor("#9a5b00")))
styles.add(ParagraphStyle(name="BodyK", parent=styles["BodyText"], fontSize=9, leading=13))

def header_footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.grey)
    canvas.drawRightString(A4[0]-18*mm, 10*mm, f"TSIS #01 — Gridassov Vilen — {doc.page}")
    canvas.restoreState()

def pdf(path, title, sections):
    doc = SimpleDocTemplate(str(path), pagesize=A4, rightMargin=18*mm, leftMargin=18*mm, topMargin=18*mm, bottomMargin=18*mm)
    story = [Paragraph(title, styles["TitleK"]), Spacer(1, 5*mm)]
    for heading, body in sections:
        story += [Paragraph(heading, styles["H2K"]), Spacer(1, 2*mm)]
        if isinstance(body, list):
            for item in body:
                story += [Paragraph(item, styles["BodyK"]), Spacer(1, 1.5*mm)]
        else:
            story += [Paragraph(body, styles["BodyK"]), Spacer(1, 3*mm)]
    doc.build(story, onFirstPage=header_footer, onLaterPages=header_footer)

requirements = []
with (ROOT / "docs/requirements.csv").open(encoding="utf-8") as f:
    requirements = list(csv.DictReader(f))
fr = [r for r in requirements if r["type"] == "FR"]
nfr = [r for r in requirements if r["type"] == "NFR"]
us = [r for r in requirements if r["type"] == "US"]
ac = [r for r in requirements if r["type"] == "AC"]

report_sections = [
    ("Student and project", "Gridassov Vilen · Student ID 24B030292 · Group Tue, 16 - 19 · Software Engineering · Kazakh-British Technical University"),
    ("1. Requirements baseline", f"The backlog contains {len(fr)} functional requirements, {len(nfr)} non-functional requirements, {len(us)} user stories and {len(ac)} acceptance criteria. Work is divided into two iterations."),
    ("2. Target audience and goals", "Audience: teachers, classmates, prospective employers and visitors interested in the student's education and technical profile. Goals: read the profile, navigate portfolio sections and switch between Kazakh, Russian and English."),
    ("3. Content, privacy and ethics", "Public details are limited to name, student ID, university, major, general learning areas and public GitHub profile. Private addresses, phone numbers, grades, documents and private photographs are omitted. No analytics or authentication is used."),
    ("4. Design and architecture", "The deployed unit uses semantic HTML, maintainable CSS and vanilla JavaScript. A three-language dictionary updates visible text and html lang. localStorage stores only the selected language. Mermaid sources include a use-case, component diagram, sitemap and desktop/mobile wireframes."),
    ("5. Vibe-coded implementation", "GitHub Copilot produced and reviewed the implementation. Generated code was inspected for placeholders, unused dependencies and privacy risks. The public repository is https://github.com/vilenshakur/tsis01-24B030292 and the HTTPS site is https://vilenshakur.github.io/tsis01-24B030292/."),
    ("6. Traceability and testing", "The tests.csv working table contains navigation, language, persistence, responsive, accessibility, markup, security, link, deployment and cross-browser scenarios. Verified browser checks include Kazakh/Russian/English switching and 375 px overflow; scrollWidth was 360 px against 375 px innerWidth."),
    ("7. Agentic review", "Accepted findings include semantic HTML and data-section markers, a JavaScript dictionary, mobile stacking and placeholder correction. Rejected findings included fabricated biographies and unnecessary authentication. Evidence is stored in docs/05_ai_review.md."),
    ("8. Deployment and launch", "The site is deployed with GitHub Actions to GitHub Pages over HTTPS. Final release tag v1.0 points to commit 43244604912f556638848e39eb5ad01c2f007cfd. Remaining real-world evidence: second-person manual testing and final screenshots."),
    ("9. Reflection", (ROOT / "docs/07_reflection.md").read_text(encoding="utf-8")),
]
pdf(SUB / "01_Report.pdf", "TSIS #01 — Engineering Report", report_sections)

ai_sections = []
for p in sorted((ROOT / "ai").glob("exchange-*.md")):
    ai_sections.append((p.stem, p.read_text(encoding="utf-8").replace("\n", "<br/>")))
ai_sections.append(("Agentic review summary", (ROOT / "docs/05_ai_review.md").read_text(encoding="utf-8").replace("\n", "<br/>")))
pdf(SUB / "03_AI_Evidence.pdf", "TSIS #01 — AI Workflow Evidence", ai_sections)

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
slides = [
    ("TSIS #01", "Gridassov Vilen · 24B030292 · Tue, 16 - 19", "Personal multilingual portfolio"),
    ("Requirements", f"{len(fr)} FR · {len(nfr)} NFR · {len(us)} user stories", "Two iterations and stable acceptance IDs"),
    ("Design", "Static architecture", "HTML + CSS + vanilla JavaScript · UML and wireframes"),
    ("Three languages", "Kazakh · Russian · English", "Stable test IDs, html lang updates and localStorage"),
    ("Quality", "Browser verification", "375 px: no horizontal overflow · 8 data-section markers"),
    ("Deployment", "HTTPS on GitHub Pages", "https://vilenshakur.github.io/tsis01-24B030292/"),
    ("Challenges", "Privacy and evidence", "No fabricated achievements · no secrets · real tests only"),
    ("Result", "Public repository and release", "v1.0 · commit 43244604912f556638848e39eb5ad01c2f007cfd"),
]
for i,(title,subtitle,body) in enumerate(slides):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    bg = slide.background.fill
    bg.solid(); bg.fore_color.rgb = __import__('pptx').dml.color.RGBColor(247,245,239)
    box = slide.shapes.add_textbox(Inches(.8), Inches(.8), Inches(11.7), Inches(5.8))
    tf = box.text_frame
    p=tf.paragraphs[0]; p.text=title; p.font.size=Pt(28); p.font.bold=True; p.font.color.rgb=__import__('pptx').dml.color.RGBColor(17,24,39)
    p=tf.add_paragraph(); p.text=subtitle; p.font.size=Pt(20); p.font.bold=True; p.font.color.rgb=__import__('pptx').dml.color.RGBColor(154,91,0)
    p=tf.add_paragraph(); p.text=body; p.font.size=Pt(16); p.font.color.rgb=__import__('pptx').dml.color.RGBColor(100,116,139)
    p=tf.add_paragraph(); p.text=f"{i+1} / {len(slides)}"; p.font.size=Pt(10)
prs.save(str(SUB / "05_presentation.pptx"))
