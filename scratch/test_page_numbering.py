import docx
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.text import WD_ALIGN_PARAGRAPH

def add_page_number_to_header(header, align=WD_ALIGN_PARAGRAPH.CENTER):
    p = header.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    fldSimple = OxmlElement('w:fldSimple')
    fldSimple.set(qn('w:instr'), 'PAGE')
    run._r.append(fldSimple)

def set_section_page_numbering(section, fmt="decimal", start=None):
    sectPr = section._sectPr
    pgNumType = sectPr.find(qn('w:pgNumType'))
    if pgNumType is None:
        pgNumType = OxmlElement('w:pgNumType')
        sectPr.append(pgNumType)
    pgNumType.set(qn('w:fmt'), fmt)
    if start is not None:
        pgNumType.set(qn('w:start'), str(start))

doc = docx.Document()
s1 = doc.sections[0]
s1.header.is_linked_to_previous = False
# Front matter
set_section_page_numbering(s1, fmt="romanLower", start=1)
add_page_number_to_header(s1.header)

doc.add_paragraph("Front matter test")
doc.add_page_break()

# Main body
s2 = doc.add_section()
s2.header.is_linked_to_previous = False
set_section_page_numbering(s2, fmt="decimal", start=1)
add_page_number_to_header(s2.header)

doc.add_paragraph("Main body test")
doc.save("scratch/test_page_num.docx")
print("Page numbering test saved successfully!")
