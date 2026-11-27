import urllib.request, json

req = urllib.request.Request('http://localhost:8080/san-ca/for-customer-profile/13')
with urllib.request.urlopen(req) as resp:
    data = json.loads(resp.read().decode('utf-8'))
    items = data.get('response', []) or []
    print(f'Count: {len(items)}')
    for it in items:
        print(f"maHD: {it.get('maHoaDon')}, idHdct: {it.get('idHdct')}, idHD: {it.get('idHoaDon')}, ngayDat: {it.get('ngayDat')}, ngayDenSan: {it.get('ngayDenSan')}, batDau: {it.get('thoiGianBatDau')}, ketThuc: {it.get('thoiGianKetThuc')}, giaCa: {it.get('giaCa')}, tienCocCa: {it.get('tienCocCa')}")
