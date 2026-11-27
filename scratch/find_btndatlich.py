with open('src/main/resources/templates/client/khach-hang-dat-lich.html', 'r', encoding='utf-8') as f:
    text = f.read()

import re
matches = [m.start() for m in re.finditer(r'btnDatLich', text)]
for pos in matches:
    print('Found btnDatLich at', pos)
    print(text[pos-50:pos+350])
    print('---'*10)
