import urllib.request

try:
    req = urllib.request.urlopen("http://localhost:8080/hoa-don-chi-tiet/kiem-tra-dat?idSanCa=1&ngayDenSan=18/11/2026", timeout=3)
    content = req.read().decode('utf-8')
    print("Raw response from kiem-tra-dat:", repr(content))
except Exception as e:
    print("Error:", e)
