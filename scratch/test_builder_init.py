import os, sys
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

def create_document():
    doc = docx.Document()
    
    # Configure page setup according to HaUI regulations:
    # A4: 21.0 x 29.7 cm
    # Top: 2.5 cm, Bottom: 2.0 cm, Left: 3.5 cm, Right: 2.0 cm
    for s in doc.sections:
        s.page_width = Inches(8.27)
        s.page_height = Inches(11.69)
        s.top_margin = Inches(0.984)    # 2.5 cm
        s.bottom_margin = Inches(0.787) # 2.0 cm
        s.left_margin = Inches(1.378)   # 3.5 cm
        s.right_margin = Inches(0.787)  # 2.0 cm
        s.header_distance = Inches(0.5)
        s.footer_distance = Inches(0.5)

    # Base Styles
    styles = doc.styles
    normal_style = styles['Normal']
    normal_style.font.name = 'Times New Roman'
    normal_style.font.size = Pt(13)
    normal_style.paragraph_format.line_spacing = 1.5
    normal_style.paragraph_format.space_after = Pt(4)
    normal_style.paragraph_format.space_before = Pt(0)
    normal_style.font.color.rgb = RGBColor(0, 0, 0)

    return doc

print("Document builder base initialized.")
