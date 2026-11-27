import urllib.request, json

req = urllib.request.Request('http://localhost:8080/hoa-don/hien-thi')
with urllib.request.urlopen(req) as resp:
    data = json.loads(resp.read().decode('utf-8'))
    for hd in data:
        print(f"id: {hd.get('id')}, ma: {hd.get('maHoaDon')}, ngayTao: {hd.get('ngayTao')}, ngayTaoFormatted: {hd.get('ngayTaoFormatted')}")
