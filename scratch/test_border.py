import docx
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

doc = docx.Document()
sec = doc.sections[0]

titlePg = parse_xml(f'<w:titlePg {nsdecls("w")}/>')
sec._sectPr.append(titlePg)

xml_borders = f"""<w:pgBorders {nsdecls("w")} w:display="firstPage">
<w:top w:val="twistedLines1" w:sz="18" w:space="1" w:color="002060"/>
<w:left w:val="twistedLines1" w:sz="18" w:space="4" w:color="002060"/>
<w:bottom w:val="twistedLines1" w:sz="18" w:space="0" w:color="002060"/>
<w:right w:val="twistedLines1" w:sz="18" w:space="4" w:color="002060"/>
</w:pgBorders>"""

pgBorders = parse_xml(xml_borders)
sec._sectPr.append(pgBorders)

doc.add_paragraph('TRANG BIA')
doc.add_page_break()
doc.add_paragraph('TRANG 2')
doc.save('scratch/test_border.docx')
print('Saved test_border.docx successfully!')
