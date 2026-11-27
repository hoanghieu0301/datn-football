import urllib.request, json

res = urllib.request.urlopen('http://localhost:8080/san-ca/for-customer-profile/13')
data = json.loads(res.read().decode())
items = data.get('response', [])
print(f'Total items: {len(items)}')
invoices = {}
for it in items:
    ma = it.get('maHoaDon')
    if ma not in invoices:
        invoices[ma] = []
    invoices[ma].append(it)

for ma, slot_list in invoices.items():
    s0 = slot_list[0]
    print(f"Invoice: {ma} | Slots: {len(slot_list)} | hd.trangThai: {s0.get('trangThaiHoaDon')} | hdc.trangThai: {s0.get('trangThaiCheckIn')} | cancel: {s0.get('cancel')} | tienCoc: {s0.get('tienCoc')} | tongTien: {s0.get('tongTien')}")
