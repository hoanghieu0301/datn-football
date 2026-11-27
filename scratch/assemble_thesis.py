import os, sys
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

# Ensure scratch is in path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from docx_utils import (
    setup_page_margins, add_cover_page_border, remove_section_borders,
    add_header_page_number, set_page_number_type
)
from content_front_matter import build_cover_page, build_front_matter_content
from content_chapter1 import build_chapter1
from content_chapter2 import build_chapter2
from content_chapter3 import build_chapter3

def assemble_thesis(page_map=None, output_filename="2022604279_NguyenQuangSon_DATN_LockPitch.docx"):
    print(f"Assembling complete graduation thesis document (output: {output_filename})...")
    doc = docx.Document()

    # Base Normal Style setup
    styles = doc.styles
    normal_style = styles['Normal']
    normal_style.font.name = 'Times New Roman'
    normal_style.font.size = Pt(13)
    normal_style.paragraph_format.line_spacing = 1.5
    normal_style.paragraph_format.space_after = Pt(4)
    normal_style.paragraph_format.space_before = Pt(0)
    normal_style.font.color.rgb = RGBColor(0, 0, 0)

    # -------------------------------------------------------------
    # SECTION 0: Cover Page (twistedLines1 blue border, no page number)
    # -------------------------------------------------------------
    sec0 = doc.sections[0]
    setup_page_margins(sec0)
    add_cover_page_border(sec0)
    sec0.header.is_linked_to_previous = False
    sec0.footer.is_linked_to_previous = False
    sec0.header.paragraphs[0].text = ""

    build_cover_page(doc)

    # -------------------------------------------------------------
    # SECTION 1: Front Matter (Roman numerals i, ii, iii... centered in header)
    # -------------------------------------------------------------
    sec1 = doc.add_section()
    remove_section_borders(sec1)
    setup_page_margins(sec1)
    sec1.header.is_linked_to_previous = False
    sec1.footer.is_linked_to_previous = False
    add_header_page_number(sec1.header)
    set_page_number_type(sec1, fmt="romanLower", start=1)

    build_front_matter_content(doc, page_map=page_map)

    # -------------------------------------------------------------
    # SECTION 2: Main Body (Arabic numerals 1, 2, 3... centered in header)
    # -------------------------------------------------------------
    sec2 = doc.add_section()
    remove_section_borders(sec2)
    setup_page_margins(sec2)
    sec2.header.is_linked_to_previous = False
    sec2.footer.is_linked_to_previous = False
    add_header_page_number(sec2.header)
    set_page_number_type(sec2, fmt="decimal", start=1)

    # Build Chapters
    build_chapter1(doc, img_dir="scratch/generated_diagrams")
    build_chapter2(doc, img_dir="scratch/generated_diagrams")
    build_chapter3(doc, img_dir="scratch/generated_diagrams")

    # Save to target document
    target_path = os.path.abspath(output_filename)
    doc.save(target_path)
    print(f"Successfully assembled and saved to: {target_path}")
    return target_path

if __name__ == "__main__":
    assemble_thesis()
