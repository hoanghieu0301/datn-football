import os
import win32com.client

word = win32com.client.Dispatch("Word.Application")
word.Visible = False
doc_path = os.path.abspath("2022604279_NguyenQuangSon_DATN_LockPitch.docx")
print("Opening doc in Word:", doc_path)

doc = word.Documents.Open(doc_path)
print("Doc opened. Total pages in Word:", doc.ComputeStatistics(2)) # 2 = wdStatisticPages

# Find some headings and get their exact page numbers
wdActiveEndPageNumber = 3 # wdActiveEndPageNumber constant
for i in range(1, min(150, doc.Paragraphs.Count + 1)):
    p = doc.Paragraphs(i)
    txt = p.Range.Text.strip()
    if txt.startswith("CHƯƠNG") or txt.startswith("LỜI CẢM ƠN") or txt.startswith("1.1 ") or txt.startswith("2.1 ") or txt.startswith("3.1 "):
        pg = p.Range.Information(wdActiveEndPageNumber)
        print(f"Page {pg}: {txt[:60]}")

doc.Close(False)
word.Quit()
print("Done querying Word!")
