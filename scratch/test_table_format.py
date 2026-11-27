import docx
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import nsdecls, qn
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

doc = docx.Document()
section = doc.sections[0]
section.page_width = Inches(8.27)
section.page_height = Inches(11.69)
section.top_margin = Inches(0.984)    # 2.5 cm
section.bottom_margin = Inches(0.787) # 2.0 cm
section.left_margin = Inches(1.378)   # 3.5 cm
section.right_margin = Inches(0.787)  # 2.0 cm

CONTENT_WIDTH_DXA = 8788
CONTENT_WIDTH_INCHES = 6.10

def create_perfect_table(doc, caption_text, headers, rows, col_weights=None):
    # Caption ABOVE table (HaUI: centered, bold, 12pt)
    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_before = Pt(10)
    p_cap.paragraph_format.space_after = Pt(4)
    p_cap.paragraph_format.keep_with_next = True
    run_cap = p_cap.add_run(caption_text)
    run_cap.font.name = "Times New Roman"
    run_cap.font.size = Pt(12)
    run_cap.bold = True

    table = doc.add_table(rows=len(rows) + 1, cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False

    # Calculate exact column widths in dxa
    num_cols = len(headers)
    if col_weights is None or len(col_weights) != num_cols:
        col_weights = [1.0] * num_cols
    total_weight = sum(col_weights)
    
    col_dxas = [int(w / total_weight * CONTENT_WIDTH_DXA) for w in col_weights]
    # Adjust remainder to last column so sum is exactly CONTENT_WIDTH_DXA
    col_dxas[-1] += (CONTENT_WIDTH_DXA - sum(col_dxas))

    # tblPr: explicit width, full borders, fixed layout, center alignment
    tblPr = table._tbl.tblPr
    tblW = parse_xml(f'<w:tblW {nsdecls("w")} w:w="{CONTENT_WIDTH_DXA}" w:type="dxa"/>')
    tblPr.append(tblW)
    
    tblLayout = parse_xml(f'<w:tblLayout {nsdecls("w")} w:type="fixed"/>')
    tblPr.append(tblLayout)

    tblBorders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="6" w:space="0" w:color="000000"/>'
        f'<w:left w:val="single" w:sz="6" w:space="0" w:color="000000"/>'
        f'<w:bottom w:val="single" w:sz="6" w:space="0" w:color="000000"/>'
        f'<w:right w:val="single" w:sz="6" w:space="0" w:color="000000"/>'
        f'<w:insideH w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        f'<w:insideV w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        f'</w:tblBorders>'
    )
    tblPr.append(tblBorders)

    # Style Header Row
    hdr_row = table.rows[0]
    trPr = hdr_row._tr.get_or_add_trPr()
    trPr.append(parse_xml(f'<w:tblHeader {nsdecls("w")}/>'))
    trPr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))

    for c_idx, title in enumerate(headers):
        cell = hdr_row.cells[c_idx]
        cell.text = title
        tcPr = cell._tc.get_or_add_tcPr()
        tcW = parse_xml(f'<w:tcW {nsdecls("w")} w:w="{col_dxas[c_idx]}" w:type="dxa"/>')
        tcPr.append(tcW)
        
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(3)
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.line_spacing = 1.15
        run = p.runs[0]
        run.font.name = "Times New Roman"
        run.font.size = Pt(11)
        run.bold = True

    # Style Data Rows
    for r_idx, row_data in enumerate(rows):
        row = table.rows[r_idx + 1]
        trPr = row._tr.get_or_add_trPr()
        trPr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))
        
        for c_idx, val in enumerate(row_data):
            cell = row.cells[c_idx]
            cell.text = str(val)
            tcPr = cell._tc.get_or_add_tcPr()
            tcW = parse_xml(f'<w:tcW {nsdecls("w")} w:w="{col_dxas[c_idx]}" w:type="dxa"/>')
            tcPr.append(tcW)
            
            p = cell.paragraphs[0]
            # Center alignment for short codes / numbers / status
            if c_idx == 0 or len(str(val)) <= 8:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            else:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.line_spacing = 1.15
            if p.runs:
                run = p.runs[0]
                run.font.name = "Times New Roman"
                run.font.size = Pt(11)
                run.bold = False

    p_after = doc.add_paragraph()
    p_after.paragraph_format.space_before = Pt(2)
    p_after.paragraph_format.space_after = Pt(6)
    return table

# Add sample paragraph
p_sample = doc.add_paragraph("Đoạn văn bản mẫu kiểm tra căn lề trái và lề phải của tài liệu. Chiều rộng đoạn văn là 6.10 inches (15.5 cm = 8788 dxa). Bảng bên dưới phải thẳng hàng 100% với mép trái và mép phải của đoạn văn này, không được lẹm ra ngoài và không bị mất biên.")
p_sample.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

headers = ["STT", "Chữ viết tắt", "Tên tiếng Anh đầy đủ", "Ý nghĩa chuyên môn"]
rows = [
    ["1", "API", "Application Programming Interface", "Giao diện lập trình ứng dụng"],
    ["2", "BCE", "Boundary - Control - Entity", "Mô hình kiến trúc phân tầng trong phân tích hướng đối tượng"],
    ["3", "CRUD", "Create, Read, Update, Delete", "Bốn thao tác dữ liệu cơ bản"],
    ["4", "CSS", "Cascading Style Sheets", "Ngôn ngữ định dạng trang web"]
]

create_perfect_table(doc, "Bảng tra cứu các từ viết tắt chuyên ngành trong đồ án", headers, rows, [0.6, 1.2, 2.5, 2.5])

doc.save("scratch/test_table_out.docx")
print("Saved scratch/test_table_out.docx successfully!")
