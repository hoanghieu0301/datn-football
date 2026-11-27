import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

def create_sample_cover(doc):
    sec = doc.sections[0]
    sec.top_margin = Inches(0.984)    # 2.5 cm
    sec.bottom_margin = Inches(0.787) # 2.0 cm
    sec.left_margin = Inches(1.378)   # 3.5 cm
    sec.right_margin = Inches(0.787)  # 2.0 cm
    
    # Add page border
    xml_borders = f"""<w:pgBorders {nsdecls("w")} w:display="all">
    <w:top w:val="twistedLines1" w:sz="18" w:space="1" w:color="002060"/>
    <w:left w:val="twistedLines1" w:sz="18" w:space="4" w:color="002060"/>
    <w:bottom w:val="twistedLines1" w:sz="18" w:space="0" w:color="002060"/>
    <w:right w:val="twistedLines1" w:sz="18" w:space="4" w:color="002060"/>
    </w:pgBorders>"""
    sec._sectPr.append(parse_xml(xml_borders))
    
    # Header: BO CONG THUONG...
    p1 = doc.add_paragraph()
    p1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p1.paragraph_format.space_before = Pt(12)
    p1.paragraph_format.space_after = Pt(2)
    r1 = p1.add_run("BỘ CÔNG THƯƠNG\nTRƯỜNG ĐẠI HỌC CÔNG NGHIỆP HÀ NỘI")
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(14)
    r1.bold = True
    
    p_line = doc.add_paragraph()
    p_line.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_line.paragraph_format.space_before = Pt(0)
    p_line.paragraph_format.space_after = Pt(72)
    r_line = p_line.add_run("---------------------------------------")
    r_line.font.name = "Times New Roman"
    r_line.font.size = Pt(14)
    r_line.bold = True
    
    # Title
    p_title1 = doc.add_paragraph()
    p_title1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title1.paragraph_format.space_before = Pt(0)
    p_title1.paragraph_format.space_after = Pt(4)
    r_t1 = p_title1.add_run("ĐỒ ÁN TỐT NGHIỆP ĐẠI HỌC\nNGÀNH KỸ THUẬT PHẦN MỀM")
    r_t1.font.name = "Times New Roman"
    r_t1.font.size = Pt(15)
    r_t1.bold = True
    
    p_sp1 = doc.add_paragraph()
    p_sp1.paragraph_format.space_before = Pt(0)
    p_sp1.paragraph_format.space_after = Pt(36)
    
    p_proj = doc.add_paragraph()
    p_proj.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_proj.paragraph_format.space_before = Pt(0)
    p_proj.paragraph_format.space_after = Pt(90)
    r_proj = p_proj.add_run("THIẾT KẾ VÀ XÂY DỰNG WEBSITE\nĐẶT LỊCH SÂN THỂ THAO LOCKPITCH")
    r_proj.font.name = "Times New Roman"
    r_proj.font.size = Pt(16)
    r_proj.bold = True
    
    # Metadata table (borderless, centered)
    tbl = doc.add_table(rows=3, cols=2)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    
    meta_data = [
        ("GVHD:", "Th.S Nguyễn Đức Lưu"),
        ("Sinh viên:", "Nguyễn Quang Sơn"),
        ("Mã số sinh viên:", "2022604279")
    ]
    for row_idx, (k, v) in enumerate(meta_data):
        row = tbl.rows[row_idx]
        cell_k, cell_v = row.cells[0], row.cells[1]
        cell_k.width = Inches(1.8)
        cell_v.width = Inches(2.8)
        
        pk = cell_k.paragraphs[0]
        pk.paragraph_format.space_before = Pt(2)
        pk.paragraph_format.space_after = Pt(2)
        rk = pk.add_run(k)
        rk.font.name = "Times New Roman"
        rk.font.size = Pt(14)
        rk.bold = True
        
        pv = cell_v.paragraphs[0]
        pv.paragraph_format.space_before = Pt(2)
        pv.paragraph_format.space_after = Pt(2)
        rv = pv.add_run(v)
        rv.font.name = "Times New Roman"
        rv.font.size = Pt(14)
        rv.bold = True

    p_sp2 = doc.add_paragraph()
    p_sp2.paragraph_format.space_before = Pt(0)
    p_sp2.paragraph_format.space_after = Pt(90)
    
    p_bottom = doc.add_paragraph()
    p_bottom.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_bottom.paragraph_format.space_before = Pt(0)
    p_bottom.paragraph_format.space_after = Pt(0)
    r_bot = p_bottom.add_run("Hà Nội, Năm 2026")
    r_bot.font.name = "Times New Roman"
    r_bot.font.size = Pt(14)
    r_bot.bold = True

doc = docx.Document()
create_sample_cover(doc)
doc.save('scratch/test_cover_page.docx')
print('Created scratch/test_cover_page.docx!')
