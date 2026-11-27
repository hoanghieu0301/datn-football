import re
from pathlib import Path

with open('src/main/resources/templates/invoiceTemplate.html', 'r', encoding='utf-8') as f:
    template = f.read()

html = template
html = html.replace('th:text="${hoaDon.hoVaTenKhachHang != null ? hoaDon.hoVaTenKhachHang : \'Quý khách\'}">Quý khách', '>Hiếu Hoàng')
html = html.replace('th:text="${hoaDon.maHoaDon != null ? hoaDon.maHoaDon : (\'HD\' + hoaDon.id)}">HD123456', '>HD2026111601')
html = html.replace('th:text="${hoaDon.ngayTaoFormatted}">16/11/2026 10:00', '>16/11/2026 09:30')
html = html.replace('th:text="${hoaDon.soDienThoaiKhachHang != null ? hoaDon.soDienThoaiKhachHang : \'---\'}">0977222334', '>0977222334')
html = html.replace('th:text="${hoaDon.emailKhachHang != null ? hoaDon.emailKhachHang : \'---\'}">khachhang@gmail.com', '>hoangxuanhieu0301@gmail.com')

court_rows = '''
<tr style="border-bottom: 1px solid #e2e8f0; background-color: #ffffff;">
    <td style="padding: 12px 8px; text-align: center; color: #64748b; font-weight: 600;">1</td>
    <td style="padding: 12px 10px; font-weight: 700; color: #1e293b;">
        <span>Sân Bóng Đá Mỹ Đình 1</span>
        <div style="font-size: 11px; color: #94a3b8; font-weight: normal;">HDCT001</div>
    </td>
    <td style="padding: 12px 10px; color: #334155;">16/11/2026</td>
    <td style="padding: 12px 10px; color: #059669; font-weight: 600;">09:00 - 10:00</td>
    <td style="padding: 12px 10px; text-align: right; color: #1e293b; font-weight: 600;">200.000 đ</td>
    <td style="padding: 12px 10px; text-align: right; color: #059669; font-weight: 700;">100.000 đ</td>
</tr>
<tr style="border-bottom: 1px solid #e2e8f0; background-color: #f8fafc;">
    <td style="padding: 12px 8px; text-align: center; color: #64748b; font-weight: 600;">2</td>
    <td style="padding: 12px 10px; font-weight: 700; color: #1e293b;">
        <span>Sân Bóng Đá Mỹ Đình 1</span>
        <div style="font-size: 11px; color: #94a3b8; font-weight: normal;">HDCT002</div>
    </td>
    <td style="padding: 12px 10px; color: #334155;">16/11/2026</td>
    <td style="padding: 12px 10px; color: #059669; font-weight: 600;">13:00 - 14:00</td>
    <td style="padding: 12px 10px; text-align: right; color: #1e293b; font-weight: 600;">350.000 đ</td>
    <td style="padding: 12px 10px; text-align: right; color: #059669; font-weight: 700;">175.000 đ</td>
</tr>
'''

html = re.sub(r'<tr th:each="chiTiet, stat : \${chiTietHoaDon}".*?</tr>', court_rows, html, flags=re.DOTALL)
html = html.replace('th:text="${hoaDon.tongTienSanFormatted}">550.000 đ', '>550.000 đ')
html = html.replace('th:text="${hoaDon.tienCocFormatted}">275.000 đ', '>275.000 đ')
html = html.replace('th:text="${hoaDon.tienConLaiFormatted}">275.000 đ', '>275.000 đ')

Path('scratch').mkdir(exist_ok=True)
with open('scratch/rendered_email_preview.html', 'w', encoding='utf-8') as f:
    f.write(html)
print('Generated scratch/rendered_email_preview.html successfully')
