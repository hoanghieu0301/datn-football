import docx
from docx.oxml.ns import qn

doc = docx.Document('HTTT_2022604407_NguyenDangHaiQuan_Baocao.docx')

rel_map = {}
for rel in doc.part.rels.values():
    if 'image' in rel.target_ref:
        rel_map[rel.rId] = rel.target_ref

for i, p in enumerate(doc.paragraphs[130:], start=130):
    blips = p._element.xpath('.//a:blip')
    if blips:
        imgs = [rel_map.get(b.get(qn('r:embed')), b.get(qn('r:embed'))) for b in blips]
        next_text = doc.paragraphs[i+1].text.strip() if i+1 < len(doc.paragraphs) else ''
        prev_text = doc.paragraphs[i-1].text.strip() if i > 0 else ''
        print(f"P{i}: imgs={imgs} | prev='{prev_text}' | next='{next_text}'")
