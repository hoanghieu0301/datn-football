import urllib.request, json

req = urllib.request.Request('http://localhost:8080/hoa-don/hien-thi')
with urllib.request.urlopen(req) as resp:
    data = json.loads(resp.read().decode('utf-8'))
    print(f'Total hoa-don count: {len(data)}')
    for hd in data[-5:]:
        print(f"id: {hd.get('id')}, ma: {hd.get('maHoaDon')}, idKH: {hd.get('idKhachHang')}, kh: {hd.get('hoVaTenKhachHang')}, tien: {hd.get('tongTien')}, coc: {hd.get('tienCoc')}")

last_id_kh = None
for hd in data:
    if hd.get('idKhachHang'):
        last_id_kh = hd.get('idKhachHang')

if last_id_kh:
    print(f"\nChecking /san-ca/for-customer-profile/{last_id_kh}:")
    req2 = urllib.request.Request(f'http://localhost:8080/san-ca/for-customer-profile/{last_id_kh}')
    with urllib.request.urlopen(req2) as resp2:
        res_data = json.loads(resp2.read().decode('utf-8'))
        items = res_data.get('response', []) or []
        print(f"Count: {len(items)}")
        for it in items:
            print(json.dumps(it, ensure_ascii=False, indent=2))
