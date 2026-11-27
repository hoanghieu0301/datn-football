with open('src/main/resources/templates/client/khach-hang-dat-lich.html', 'r', encoding='utf-8') as f:
    text = f.read()

import re
matches = re.findall(r'<div[^>]*id="([^"]+)"[^>]*class="[^"]*modal', text)
print('Modals:', matches)

# Check what happens when clicking #btnDatLich
idx = text.find('btnDatLich')
if idx != -1:
    print('btnDatLich snippet:')
    print(text[idx-100:idx+400])
