import json
import re
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_COLOR_INDEX
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT = Path(__file__).resolve().parents[1]
SPEC_PATH = Path(__file__).with_name('healthEdge_resume_spec.json')
OUTPUT_PATH = ROOT / 'Output' / 'Shobhitha_Lakshmi_Resume_HealthEdge.docx'
INK = RGBColor(31, 47, 55)
TEAL = RGBColor(0, 101, 105)
MUTED = RGBColor(89, 105, 111)


def set_run_font(run, size=9, bold=None, color=INK, italic=None):
    run.font.name = 'Arial'
    run._element.rPr.rFonts.set(qn('w:eastAsia'), 'Arial')
    run.font.size = Pt(size)
    run.font.color.rgb = color
    if bold is not None:
        run.bold = bold
    if italic is not None:
        run.italic = italic


def add_rich_text(paragraph, text, size=9, color=INK, bold=False):
    pattern = re.compile(r'(==.*?==|\*\*.*?\*\*)')
    for part in pattern.split(text):
        if not part:
            continue
        highlight = part.startswith('==') and part.endswith('==')
        emphasize = part.startswith('**') and part.endswith('**')
        value = part[2:-2] if highlight or emphasize else part
        run = paragraph.add_run(value)
        set_run_font(run, size=size, bold=bold or emphasize, color=color)
        if highlight:
            run.font.highlight_color = WD_COLOR_INDEX.YELLOW


def set_paragraph(paragraph, before=0, after=3, line=1.04):
    paragraph.paragraph_format.space_before = Pt(before)
    paragraph.paragraph_format.space_after = Pt(after)
    paragraph.paragraph_format.line_spacing = line
    paragraph.paragraph_format.widow_control = True


def add_section_heading(doc, title):
    paragraph = doc.add_paragraph()
    set_paragraph(paragraph, before=8, after=3, line=1.0)
    paragraph.paragraph_format.keep_with_next = True
    run = paragraph.add_run(title.upper())
    set_run_font(run, size=10, bold=True, color=TEAL)
    p_pr = paragraph._p.get_or_add_pPr()
    borders = OxmlElement('w:pBdr')
    bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'), 'single')
    bottom.set(qn('w:sz'), '5')
    bottom.set(qn('w:space'), '2')
    bottom.set(qn('w:color'), '6AA5A3')
    borders.append(bottom)
    p_pr.append(borders)


def add_bullet(doc, text):
    paragraph = doc.add_paragraph(style='Resume Bullet')
    set_paragraph(paragraph, after=2, line=1.02)
    paragraph.paragraph_format.keep_together = True
    add_rich_text(paragraph, text)


def add_page_number(paragraph):
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = paragraph.add_run()
    set_run_font(run, size=8, color=MUTED)
    begin = OxmlElement('w:fldChar')
    begin.set(qn('w:fldCharType'), 'begin')
    instruction = OxmlElement('w:instrText')
    instruction.set(qn('xml:space'), 'preserve')
    instruction.text = ' PAGE '
    separate = OxmlElement('w:fldChar')
    separate.set(qn('w:fldCharType'), 'separate')
    value = OxmlElement('w:t')
    value.text = '1'
    end = OxmlElement('w:fldChar')
    end.set(qn('w:fldCharType'), 'end')
    for element in (begin, instruction, separate, value, end):
        run._r.append(element)


def render():
    spec = json.loads(SPEC_PATH.read_text(encoding='utf-8'))
    serialized = json.dumps(spec, ensure_ascii=True)
    if re.search(r'\[[A-Z][A-Z0-9 _-]*\]', serialized):
        raise ValueError('Unfilled candidate placeholder found; refusing to render.')

    doc = Document()
    section = doc.sections[0]
    section.top_margin = Inches(0.53)
    section.bottom_margin = Inches(0.5)
    section.left_margin = Inches(0.67)
    section.right_margin = Inches(0.67)
    section.footer_distance = Inches(0.25)

    normal = doc.styles['Normal']
    normal.font.name = 'Arial'
    normal._element.rPr.rFonts.set(qn('w:eastAsia'), 'Arial')
    normal.font.size = Pt(9)
    normal.font.color.rgb = INK
    if 'Resume Bullet' not in doc.styles:
        bullet_style = doc.styles.add_style('Resume Bullet', WD_STYLE_TYPE.PARAGRAPH)
    else:
        bullet_style = doc.styles['Resume Bullet']
    bullet_style.base_style = normal
    bullet_style.paragraph_format.left_indent = Inches(0.21)
    bullet_style.paragraph_format.first_line_indent = Inches(-0.14)
    bullet_style.paragraph_format.space_after = Pt(2)
    bullet_style.paragraph_format.line_spacing = 1.02

    paragraph = doc.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_paragraph(paragraph, after=0, line=1.0)
    name_run = paragraph.add_run(spec['name'])
    set_run_font(name_run, size=23, bold=True, color=INK)

    paragraph = doc.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_paragraph(paragraph, after=2, line=1.0)
    add_rich_text(paragraph, spec['target'], size=9, color=TEAL, bold=True)

    paragraph = doc.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_paragraph(paragraph, after=4, line=1.0)
    add_rich_text(paragraph, spec['contact'], size=8, color=MUTED)

    add_section_heading(doc, 'Professional Summary')
    paragraph = doc.add_paragraph()
    set_paragraph(paragraph, after=2, line=1.05)
    add_rich_text(paragraph, spec['summary'], size=9)

    add_section_heading(doc, 'Core Expertise')
    paragraph = doc.add_paragraph()
    set_paragraph(paragraph, after=2, line=1.1)
    for index, item in enumerate(spec['expertise']):
        if index:
            run = paragraph.add_run('  |  ')
            set_run_font(run, size=8.5, color=MUTED)
        add_rich_text(paragraph, item, size=8.5)

    add_section_heading(doc, 'Technical Skills')
    for label, value in spec['skills']:
        paragraph = doc.add_paragraph()
        set_paragraph(paragraph, after=1.5, line=1.0)
        add_rich_text(paragraph, f'**{label}:** {value}', size=8.5)

    add_section_heading(doc, 'Professional Experience')
    for role in spec['experience']:
        paragraph = doc.add_paragraph()
        set_paragraph(paragraph, before=3, after=0, line=1.0)
        paragraph.paragraph_format.keep_with_next = True
        add_rich_text(paragraph, f"**{role['title']}** | {role['company']} | {role['location']}", size=9)
        paragraph = doc.add_paragraph()
        set_paragraph(paragraph, after=2, line=1.0)
        paragraph.paragraph_format.keep_with_next = True
        date_run = paragraph.add_run(role['dates'])
        set_run_font(date_run, size=8.5, italic=True, color=MUTED)
        for bullet in role['bullets']:
            add_bullet(doc, bullet)

    add_section_heading(doc, 'Selected Projects')
    for project in spec['projects']:
        paragraph = doc.add_paragraph()
        set_paragraph(paragraph, before=3, after=0, line=1.0)
        paragraph.paragraph_format.keep_with_next = True
        project_run = paragraph.add_run(project['name'])
        set_run_font(project_run, size=9, bold=True, color=INK)
        paragraph = doc.add_paragraph()
        set_paragraph(paragraph, after=1.5, line=1.0)
        tech_run = paragraph.add_run('Technologies: ' + project['technologies'])
        set_run_font(tech_run, size=8, italic=True, color=MUTED)
        for bullet in project['bullets']:
            add_bullet(doc, bullet)

    add_section_heading(doc, 'Education & Certifications')
    for item in spec['education']:
        add_bullet(doc, item)

    add_section_heading(doc, 'Awards & Recognition')
    paragraph = doc.add_paragraph()
    set_paragraph(paragraph, after=2, line=1.03)
    add_rich_text(paragraph, spec['awards'], size=8.5)

    footer = section.footer.paragraphs[0]
    add_page_number(footer)
    doc.core_properties.title = 'Shobhitha Lakshmi - QA/SDET - HealthEdge'
    doc.core_properties.subject = 'Tailored resume working copy for HealthEdge SDET'
    doc.core_properties.author = spec['name']

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    doc.save(OUTPUT_PATH)
    saved = Document(OUTPUT_PATH)
    saved_text = '\n'.join(paragraph.text for paragraph in saved.paragraphs)
    required_text = [
        'lakshmishobitha@gmail.com',
        'nearly 99%',
        '95% to nearly 100%',
        '~50%',
        '60%+',
        '150+ validation hours annually',
    ]
    missing = [value for value in required_text if value not in saved_text]
    if missing:
        raise ValueError('Generated resume is missing expected content: ' + ', '.join(missing))
    if 'HealthEdge' not in saved.core_properties.title:
        raise ValueError('Generated resume metadata is missing the target company.')
    if re.search(r'\[[A-Z][A-Z0-9 _-]*\]', saved_text):
        raise ValueError('Generated resume contains an unfilled placeholder.')
    saved_highlights = sum(
        1
        for paragraph in saved.paragraphs
        for run in paragraph.runs
        if run.font.highlight_color == WD_COLOR_INDEX.YELLOW
    )
    highlight_count = len(re.findall(r'==.*?==', serialized))
    if saved_highlights != highlight_count:
        raise ValueError(f'Expected {highlight_count} yellow highlights, found {saved_highlights}.')
    print(f'Created: {OUTPUT_PATH}')
    print(f'Validated: target, contact, source metrics, and no placeholders')
    print(f'Yellow highlights: {saved_highlights}')
    print(f'Size: {OUTPUT_PATH.stat().st_size} bytes')


if __name__ == '__main__':
    render()
