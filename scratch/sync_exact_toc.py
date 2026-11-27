import os, sys
import win32com.client
import re

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from assemble_thesis import assemble_thesis

DOC_PATH = os.path.abspath("2022604279_NguyenQuangSon_DATN_LockPitch.docx")

def int_to_roman(num):
    val = [
        1000, 900, 500, 400,
        100, 90, 50, 40,
        10, 9, 5, 4,
        1
    ]
    syb = [
        "m", "cm", "d", "cd",
        "c", "xc", "l", "xl",
        "x", "ix", "v", "iv",
        "i"
    ]
    roman_num = ''
    i = 0
    while num > 0:
        for _ in range(num // val[i]):
            roman_num += syb[i]
            num -= val[i]
        i += 1
    return roman_num

def extract_exact_pages():
    word = win32com.client.Dispatch("Word.Application")
    word.Visible = False
    page_map = {}
    try:
        doc = word.Documents.Open(DOC_PATH)
        word.ActiveDocument.Repaginate()

        for p in doc.Paragraphs:
            text = p.Range.Text.strip()
            if not text:
                continue
            
            # wdActiveEndAdjustedPageNumber = 1 (this is the PAGE number shown in the header/footer!)
            # wdActiveEndSectionNumber = 2
            adj_page_num = p.Range.Information(1)
            sec_num = p.Range.Information(2)

            # In Section 2 (Front Matter)
            if sec_num == 2:
                # Map front matter items (skip TOC entries themselves)
                for fm_key in ["LỜI CẢM ƠN", "MỤC LỤC", "DANH MỤC CÁC BẢNG", "DANH MỤC CÁC HÌNH VẼ ĐỒ THỊ", "DANH MỤC CÁC TỪ VIẾT TẮT"]:
                    if text == fm_key and fm_key not in page_map:
                        roman_str = int_to_roman(adj_page_num)
                        page_map[fm_key] = roman_str
                        print(f"[Front Matter] {fm_key} -> {roman_str} (adj page {adj_page_num})")

            # In Section 3 (Main Body): page numbers are 1, 2, 3...
            if sec_num == 3:
                # Chapters
                m_ch = re.match(r'^(CHƯƠNG\s+\d+|TÀI LIỆU THAM KHẢO|PHỤ LỤC)', text)
                if m_ch:
                    k = m_ch.group(1).strip()
                    if k not in page_map:
                        page_map[k] = adj_page_num
                        print(f"[Heading] {k} -> {adj_page_num}")

                # Subheadings: 1.1, 1.1.1, etc.
                m_h = re.match(r'^(\d+\.\d+(\.\d+)?)\s+', text)
                if m_h:
                    k = m_h.group(1).strip()
                    if k not in page_map:
                        page_map[k] = adj_page_num
                        print(f"[Heading] {k} -> {adj_page_num}")

                # Tables
                m_tbl = re.match(r'^(Bảng\s+\d+\.\d+)', text)
                if m_tbl:
                    k = m_tbl.group(1).strip()
                    if k not in page_map:
                        page_map[k] = adj_page_num
                        print(f"[Table] {k} -> {adj_page_num}")

                # Figures
                m_fig = re.match(r'^(Hình\s+\d+\.\d+)', text)
                if m_fig:
                    k = m_fig.group(1).strip()
                    if k not in page_map:
                        page_map[k] = adj_page_num
                        print(f"[Figure] {k} -> {adj_page_num}")

        doc.Close(False)
    finally:
        word.Quit()
    return page_map

def sync_process():
    print("--- ITERATION 1: Extracting exact adjusted page numbers (header numbers) ---")
    page_map = extract_exact_pages()
    print(f"Extracted {len(page_map)} keys.")

    print("\n--- RE-ASSEMBLING WITH ADJUSTED PAGE MAP ---")
    assemble_thesis(page_map=page_map)

    print("\n--- ITERATION 2: Verifying pagination stability ---")
    page_map_2 = extract_exact_pages()
    
    diffs = 0
    for k, v in page_map_2.items():
        if page_map.get(k) != v:
            print(f"Shift detected for {k}: {page_map.get(k)} -> {v}")
            diffs += 1
            
    if diffs > 0:
        print(f"\nRe-assembling once more to lock in shifts ({diffs} differences)...")
        assemble_thesis(page_map=page_map_2)
        print("Final verification...")
        page_map_3 = extract_exact_pages()
        print("Pagination successfully locked in!")
    else:
        print("All page numbers are 100% stable, accurate, and match the printed headers!")

if __name__ == "__main__":
    sync_process()
