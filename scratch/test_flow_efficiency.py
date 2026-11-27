import urllib.request
import json

# Let's see what Ca we have
req = urllib.request.urlopen("http://localhost:8080/ca/hien-thi")
cas = json.loads(req.read().decode('utf-8'))
print(f"Total cas: {len(cas)}")

# Let's see what Courts we have for venue 1
req = urllib.request.urlopen("http://localhost:8080/san-bong/findByVenue/1")
courts = json.loads(req.read().decode('utf-8'))
print(f"Total courts for venue 1: {len(courts)}")

# Let's test checking availability for ca 1 (id=1) across these courts on Wednesday 18/11/2026
# Day 18/11/2026 is Wednesday ("Thứ 4")
req_day = urllib.request.urlopen("http://localhost:8080/ngay-trong-tuan/tim-kiem-ngay-trong-tuan?thuTrongTuan=Th%E1%BB%A9%204")
day_data = json.loads(req_day.read().decode('utf-8'))
id_day = day_data['id']
print(f"Thứ 4 id = {id_day}")

for court in courts[:5]:
    san_ca_url = f"http://localhost:8080/san-ca/danh-sach-san-ca/{court['id']}/{id_day}/1"
    try:
        req_sc = urllib.request.urlopen(san_ca_url)
        sc = json.loads(req_sc.read().decode('utf-8'))
        avail_url = f"http://localhost:8080/hoa-don-chi-tiet/kiem-tra-dat?idSanCa={sc['id']}&ngayDenSan=18/11/2026"
        avail = urllib.request.urlopen(avail_url).read().decode('utf-8')
        print(f"Court {court['tenSanBong']}: SanCa={sc['id']}, Price={sc['gia']}, Status={avail}")
    except Exception as e:
        print(f"Court {court['tenSanBong']}: No SanCa or error: {e}")
