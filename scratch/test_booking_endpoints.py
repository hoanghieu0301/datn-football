import urllib.request
import json

def fetch_json(url):
    try:
        req = urllib.request.urlopen(url, timeout=3)
        return json.loads(req.read().decode('utf-8'))
    except Exception as e:
        return f"Error: {e}"

# Check ngay trong tuan
print("Ngay trong tuan Thu 2:", fetch_json("http://localhost:8080/ngay-trong-tuan/tim-kiem-ngay-trong-tuan?thuTrongTuan=Th%E1%BB%A9%202"))

# Check san-ca for san 1, ngay 1, ca 1
print("San-ca 1/1/1:", fetch_json("http://localhost:8080/san-ca/danh-sach-san-ca/1/1/1"))
print("San-ca 1/1/2:", fetch_json("http://localhost:8080/san-ca/danh-sach-san-ca/1/1/2"))

# Check kiem tra dat for san ca id 1, date 18/11/2026
print("Kiem tra dat:", fetch_json("http://localhost:8080/hoa-don-chi-tiet/kiem-tra-dat?idSanCa=1&ngayDenSan=18/11/2026"))
