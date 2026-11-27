import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

CONTENT_WIDTH_DXA = 8788      # 6.10 inches (usable text width)
CONTENT_WIDTH_INCHES = 6.102

def setup_page_margins(section):
    section.page_width = Inches(8.27)     # A4: 21.0 cm
    section.page_height = Inches(11.69)   # A4: 29.7 cm
    section.top_margin = Inches(0.984)    # 2.5 cm
    section.bottom_margin = Inches(0.787) # 2.0 cm
    section.left_margin = Inches(1.378)   # 3.5 cm (HaUI standard)
    section.right_margin = Inches(0.787)  # 2.0 cm
    section.header_distance = Inches(0.5)
    section.footer_distance = Inches(0.5)

def add_cover_page_border(section):
    # Only display border on firstPage
    xml_borders = f"""<w:pgBorders {nsdecls("w")} w:display="firstPage">
    <w:top w:val="twistedLines1" w:sz="18" w:space="1" w:color="002060"/>
    <w:left w:val="twistedLines1" w:sz="18" w:space="4" w:color="002060"/>
    <w:bottom w:val="twistedLines1" w:sz="18" w:space="0" w:color="002060"/>
    <w:right w:val="twistedLines1" w:sz="18" w:space="4" w:color="002060"/>
    </w:pgBorders>"""
    sectPr = section._sectPr
    # Ensure titlePg exists so first page is distinguished
    if sectPr.find(qn('w:titlePg')) is None:
        sectPr.append(parse_xml(f'<w:titlePg {nsdecls("w")}/>'))
    sectPr.append(parse_xml(xml_borders))

def remove_section_borders(section):
    b = section._sectPr.find(qn('w:pgBorders'))
    if b is not None:
        section._sectPr.remove(b)

def add_header_page_number(header, align=WD_ALIGN_PARAGRAPH.CENTER):
    p = header.paragraphs[0]
    p.alignment = align
    p.text = ""
    run = p.add_run()
    run.font.name = "Times New Roman"
    run.font.size = Pt(12)
    fldSimple = OxmlElement('w:fldSimple')
    fldSimple.set(qn('w:instr'), 'PAGE')
    run._r.append(fldSimple)

def set_page_number_type(section, fmt="decimal", start=None):
    sectPr = section._sectPr
    pgNumType = sectPr.find(qn('w:pgNumType'))
    if pgNumType is None:
        pgNumType = OxmlElement('w:pgNumType')
        sectPr.append(pgNumType)
    pgNumType.set(qn('w:fmt'), fmt)
    if start is not None:
        pgNumType.set(qn('w:start'), str(start))

def add_h1(doc, text):
    p = doc.add_paragraph(style='Heading 1')
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(18)
    p.paragraph_format.space_after = Pt(8)
    p.paragraph_format.left_indent = Inches(0)
    p.paragraph_format.first_line_indent = Inches(0)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    run.font.name = "Times New Roman"
    run.font.size = Pt(16)
    run.bold = True
    run.font.color.rgb = RGBColor(0, 0, 0)
    return p

def add_h2(doc, text):
    p = doc.add_paragraph(style='Heading 2')
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.left_indent = Inches(0)
    p.paragraph_format.first_line_indent = Inches(0)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    run.font.name = "Times New Roman"
    run.font.size = Pt(14)
    run.bold = True
    run.font.color.rgb = RGBColor(0, 0, 0)
    return p

def add_h3(doc, text):
    p = doc.add_paragraph(style='Heading 3')
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.left_indent = Inches(0)
    p.paragraph_format.first_line_indent = Inches(0)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    run.font.name = "Times New Roman"
    run.font.size = Pt(13)
    run.bold = True
    run.font.color.rgb = RGBColor(0, 0, 0)
    return p

def add_h4(doc, text):
    p = doc.add_paragraph(style='Heading 4')
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.left_indent = Inches(0)
    p.paragraph_format.first_line_indent = Inches(0)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    run.font.name = "Times New Roman"
    run.font.size = Pt(13)
    run.bold = True
    run.italic = True
    run.font.color.rgb = RGBColor(0, 0, 0)
    return p

def add_body_p(doc, text, bold_prefix=None, indent=True):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.space_before = Pt(0)
    if indent:
        p.paragraph_format.first_line_indent = Inches(0.4)
    
    # Strictly NO arbitrary bolding in body text (only headings are bold)
    full_text = (bold_prefix + " " + text) if bold_prefix else text
    run = p.add_run(full_text)
    run.font.name = "Times New Roman"
    run.font.size = Pt(13)
    run.bold = False
    return p

def add_bullet(doc, text, bold_prefix=None):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.left_indent = Inches(0.4)
    p.paragraph_format.first_line_indent = Inches(-0.2)
    
    # Bullet symbol
    r_bullet = p.add_run("- ")
    r_bullet.font.name = "Times New Roman"
    r_bullet.font.size = Pt(13)
    r_bullet.bold = False
    
    # Strictly NO arbitrary bolding in bullets
    full_text = (bold_prefix + " " + text) if bold_prefix else text
    run = p.add_run(full_text)
    run.font.name = "Times New Roman"
    run.font.size = Pt(13)
    run.bold = False
    return p

def add_figure(doc, image_path, caption_text, width_inches=5.8):
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(8)
    p_img.paragraph_format.space_after = Pt(3)
    p_img.paragraph_format.keep_with_next = True
    run = p_img.add_run()
    run.add_picture(image_path, width=Inches(min(width_inches, 5.8)))

    # Caption BELOW figure (HaUI standard: centered, italic regular, 12pt)
    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_before = Pt(2)
    p_cap.paragraph_format.space_after = Pt(10)
    run_cap = p_cap.add_run(caption_text)
    run_cap.font.name = "Times New Roman"
    run_cap.font.size = Pt(12)
    run_cap.italic = True
    run_cap.bold = False
    return p_img

def add_styled_table(doc, caption_text, headers, rows, col_weights=None):
    """
    Creates a strictly black & white, full-bordered table aligned perfectly
    with text margins (exact width = 8788 dxa = 6.10 inches).
    No background color shading (pure B&W).
    All borders top, bottom, left, right, insideH, insideV solid black.
    """
    # Caption ABOVE table (HaUI standard: centered, bold, 12pt)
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

    num_cols = len(headers)
    if col_weights is None or len(col_weights) != num_cols:
        col_weights = [1.0] * num_cols
    total_weight = sum(col_weights)
    col_dxas = [int(w / total_weight * CONTENT_WIDTH_DXA) for w in col_weights]
    col_dxas[-1] += (CONTENT_WIDTH_DXA - sum(col_dxas))

    # tblPr: set exact width, fixed layout, and solid black borders
    tblPr = table._tbl.tblPr
    tblPr.append(parse_xml(f'<w:tblW {nsdecls("w")} w:w="{CONTENT_WIDTH_DXA}" w:type="dxa"/>'))
    tblPr.append(parse_xml(f'<w:tblLayout {nsdecls("w")} w:type="fixed"/>'))
    
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="6" w:space="0" w:color="000000"/>'
        f'<w:left w:val="single" w:sz="6" w:space="0" w:color="000000"/>'
        f'<w:bottom w:val="single" w:sz="6" w:space="0" w:color="000000"/>'
        f'<w:right w:val="single" w:sz="6" w:space="0" w:color="000000"/>'
        f'<w:insideH w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        f'<w:insideV w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        f'</w:tblBorders>'
    )
    tblPr.append(borders)

    # Style Header Row (tblHeader, cantSplit, B&W NO shading)
    hdr_row = table.rows[0]
    trPr = hdr_row._tr.get_or_add_trPr()
    trPr.append(parse_xml(f'<w:tblHeader {nsdecls("w")}/>'))
    trPr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))

    for c_idx, title in enumerate(headers):
        cell = hdr_row.cells[c_idx]
        cell.text = title
        tcPr = cell._tc.get_or_add_tcPr()
        tcPr.append(parse_xml(f'<w:tcW {nsdecls("w")} w:w="{col_dxas[c_idx]}" w:type="dxa"/>'))
        
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(3)
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.line_spacing = 1.15
        run = p.runs[0]
        run.font.name = "Times New Roman"
        run.font.size = Pt(11)
        run.bold = True

    # Style Data Rows (cantSplit, clean padding)
    for r_idx, row_data in enumerate(rows):
        row = table.rows[r_idx + 1]
        trPr = row._tr.get_or_add_trPr()
        trPr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))
        
        for c_idx, val in enumerate(row_data):
            cell = row.cells[c_idx]
            cell.text = str(val)
            tcPr = cell._tc.get_or_add_tcPr()
            tcPr.append(parse_xml(f'<w:tcW {nsdecls("w")} w:w="{col_dxas[c_idx]}" w:type="dxa"/>'))
            
            p = cell.paragraphs[0]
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

def add_toc_entry(doc, title, page_str, is_major=False, indent_in=0):
    """
    Adds a table of contents / list entry with right tab stop and dot leader.
    Guarantees that page numbers align perfectly flush with the right margin (8788 dxa).
    """
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.25
    p.paragraph_format.space_before = Pt(1)
    p.paragraph_format.space_after = Pt(1)
    if indent_in > 0:
        p.paragraph_format.left_indent = Inches(indent_in)

    # Right-aligned tab stop with dot leader at exact margin width
    tab_xml = f'<w:tabs {nsdecls("w")}><w:tab w:val="right" w:leader="dot" w:pos="{CONTENT_WIDTH_DXA}"/></w:tabs>'
    p._p.get_or_add_pPr().append(parse_xml(tab_xml))

    r1 = p.add_run(title)
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(12)
    r1.bold = is_major

    r2 = p.add_run(f"\t{page_str}")
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(12)
    r2.bold = is_major
    return p
