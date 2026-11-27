import docx
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import nsdecls, qn

doc = docx.Document()

# Sec 0: Cover
sec0 = doc.sections[0]
xml_borders = f"""<w:pgBorders {nsdecls("w")} w:display="all">
<w:top w:val="twistedLines1" w:sz="18" w:space="1" w:color="002060"/>
<w:left w:val="twistedLines1" w:sz="18" w:space="4" w:color="002060"/>
<w:bottom w:val="twistedLines1" w:sz="18" w:space="0" w:color="002060"/>
<w:right w:val="twistedLines1" w:sz="18" w:space="4" w:color="002060"/>
</w:pgBorders>"""
sec0._sectPr.append(parse_xml(xml_borders))
# Sec 0 has NO page number in header
sec0.header.paragraphs[0].text = ""

doc.add_paragraph('TRANG BIA (SECTION 0)')

# Sec 1: Front matter
sec1 = doc.add_section()
b1 = sec1._sectPr.find(qn('w:pgBorders'))
if b1 is not None:
    sec1._sectPr.remove(b1)

sec1.header.is_linked_to_previous = False
# Add header page number
p_h1 = sec1.header.paragraphs[0]
p_h1.alignment = WD_ALIGN_PARAGRAPH.CENTER
r_h1 = p_h1.add_run()
fld1 = OxmlElement('w:fldSimple')
fld1.set(qn('w:instr'), 'PAGE')
r_h1._r.append(fld1)

# set roman numbering starting at 1
pgNumType1 = OxmlElement('w:pgNumType')
pgNumType1.set(qn('w:fmt'), 'roman')
pgNumType1.set(qn('w:start'), '1')
sec1._sectPr.append(pgNumType1)

doc.add_paragraph('FRONT MATTER 1 (LOI CAM ON)')
doc.add_page_break()
doc.add_paragraph('FRONT MATTER 2 (MUC LUC)')

# Sec 2: Main body
sec2 = doc.add_section()
b2 = sec2._sectPr.find(qn('w:pgBorders'))
if b2 is not None:
    sec2._sectPr.remove(b2)

sec2.header.is_linked_to_previous = False
p_h2 = sec2.header.paragraphs[0]
p_h2.alignment = WD_ALIGN_PARAGRAPH.CENTER
r_h2 = p_h2.add_run()
fld2 = OxmlElement('w:fldSimple')
fld2.set(qn('w:instr'), 'PAGE')
r_h2._r.append(fld2)

pgNumType2 = OxmlElement('w:pgNumType')
pgNumType2.set(qn('w:fmt'), 'decimal')
pgNumType2.set(qn('w:start'), '1')
sec2._sectPr.append(pgNumType2)

doc.add_paragraph('MAIN BODY PAGE 1')
doc.add_page_break()
doc.add_paragraph('MAIN BODY PAGE 2')

doc.save('scratch/test_sec_border.docx')
print('Successfully saved test_sec_border.docx!')
