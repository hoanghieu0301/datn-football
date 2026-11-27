import docx
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls
from docx.shared import Inches, Pt

doc = docx.Document()
section = doc.sections[0]
section.page_width = Inches(8.27)
section.page_height = Inches(11.69)
section.left_margin = Inches(1.378)
section.right_margin = Inches(0.787)

# Content width = 8.27 - 1.378 - 0.787 = 6.105 inches = 8791 dxa
TOC_TAB_POS = 8790

entries = [
    ("CHƯƠNG 1: KHẢO SÁT VÀ CƠ SỞ LÝ THUYẾT HỆ THỐNG", "1", True, 0),
    ("1.1 Lý do chọn đề tài và tính cấp thiết", "1", False, 0.2),
    ("1.1.1 Bối cảnh chuyển đổi số trong lĩnh vực thể thao phong trào", "1", False, 0.4),
    ("1.1.2 Thực trạng quản lý và đặt sân thể thao hiện nay", "2", False, 0.4),
    ("1.2 Khảo sát sơ bộ hiện trạng", "4", False, 0.2),
    ("Bảng 1.1 Kế hoạch phỏng vấn thu thập yêu cầu", "4", False, 0),
    ("Hình 2.43 Mô hình thiết kế dữ liệu vật lý (Physical ERD)", "82", False, 0),
]

for title, page, is_bold, indent_in in entries:
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.3
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(2)
    if indent_in > 0:
        p.paragraph_format.left_indent = Inches(indent_in)
    
    # Add right tab stop with dot leader
    # pos is measured from left margin!
    # If left_indent is set, pos is still measured from left margin!
    tab_xml = f'<w:tabs {nsdecls("w")}><w:tab w:val="right" w:leader="dot" w:pos="{TOC_TAB_POS}"/></w:tabs>'
    p._p.get_or_add_pPr().append(parse_xml(tab_xml))
    
    r1 = p.add_run(title)
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(13)
    r1.bold = is_bold
    
    r2 = p.add_run(f"\t{page}")
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(13)
    r2.bold = is_bold

doc.save("scratch/test_tab.docx")
print("Saved scratch/test_tab.docx successfully!")
