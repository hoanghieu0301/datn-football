import urllib.request
import json

try:
    req = urllib.request.urlopen("https://provinces.open-api.vn/api/v2/p/1?depth=2", timeout=5)
    data = json.loads(req.read().decode('utf-8'))
    print("Keys in p/1?depth=2:", list(data.keys()))
    if 'districts' in data:
        print("Has districts! Count:", len(data['districts']))
        print("First district:", data['districts'][0])
    if 'wards' in data:
        print("Has wards! Count:", len(data['wards']))
except Exception as e:
    print("Error with v2:", e)

try:
    req = urllib.request.urlopen("https://provinces.open-api.vn/api/p/1?depth=2", timeout=5)
    data = json.loads(req.read().decode('utf-8'))
    print("\nKeys in v1 p/1?depth=2:", list(data.keys()))
    if 'districts' in data:
        print("Has districts! Count:", len(data['districts']))
except Exception as e:
    print("Error with v1:", e)
