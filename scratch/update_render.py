with open('src/main/resources/templates/invoiceTemplate.html', 'r', encoding='utf-8') as f:
    c = f.read()

import re
c = re.sub(r'th:text="[^"]*"', '', c)
c = re.sub(r'th:each="[^"]*"', '', c)

sample_tbody = """
    <tr>
        <td style="padding: 6px 4px; text-align: center; color: #4b5563; border: 1px solid #d1d5db; width: 28px;">1</td>
        <td style="padding: 6px 8px; font-weight: 600; color: #111827; border: 1px solid #d1d5db; min-width: 140px;">Sân Bóng Đá Cầu Giấy 1</td>
        <td style="padding: 6px 4px; text-align: center; color: #374151; white-space: nowrap; border: 1px solid #d1d5db;">19/11/2026</td>
        <td style="padding: 6px 4px; text-align: center; color: #111827; font-weight: 500; white-space: nowrap; border: 1px solid #d1d5db;">07:00 - 08:00</td>
        <td style="padding: 6px 6px; text-align: right; color: #374151; white-space: nowrap; border: 1px solid #d1d5db;">330,000 VND</td>
        <td style="padding: 6px 6px; text-align: right; font-weight: 600; color: #15803d; white-space: nowrap; border: 1px solid #d1d5db;">165,000 VND</td>
    </tr>
"""
c = re.sub(r'<tbody>.*?</tbody>', f'<tbody>{sample_tbody}</tbody>', c, flags=re.DOTALL)
# add min-width: 140px on Sân bóng header
c = c.replace('<th style="padding: 6px 8px; text-align: left; border: 1px solid #d1d5db;">Sân bóng</th>', '<th style="padding: 6px 8px; text-align: left; border: 1px solid #d1d5db; min-width: 140px;">Sân bóng</th>')
c = c.replace('width="32%"', 'width="28%"')

with open('scratch/rendered_receipt.html', 'w', encoding='utf-8') as f:
    f.write(c)

from playwright.sync_api import sync_playwright
import os
with sync_playwright() as p:
    browser = p.chromium.launch(headless=True, channel='chrome')
    page = browser.new_page(viewport={'width': 900, 'height': 1200})
    abs_path = os.path.abspath('scratch/rendered_receipt.html')
    page.goto(f'file:///{abs_path}')
    page.wait_for_timeout(500)
    page.screenshot(path='C:/Users/hoang/.gemini/antigravity/brain/d02250d8-a4de-4b66-839e-f2f984144444/receipt_email_fixed_accurate.png', full_page=True)
    browser.close()
print('Accurate receipt screenshot updated!')
