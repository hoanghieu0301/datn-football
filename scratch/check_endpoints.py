with open('src/main/resources/templates/client/khach-hang-dat-lich.html', 'r', encoding='utf-8') as f:
    text = f.read()

import re
calls = re.findall(r"(?:fetch|\$.ajax)\s*\(\s*[`'\"]([^`'\"?]+)", text)
for c in sorted(set(calls)):
    print('Endpoint:', c)
