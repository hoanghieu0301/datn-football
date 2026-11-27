import urllib.request
import json

try:
    req = urllib.request.urlopen("http://localhost:8080/ca/hien-thi", timeout=3)
    data = json.loads(req.read().decode('utf-8'))
    print(f"Server is RUNNING! /ca/hien-thi returned {len(data)} slots:")
    for d in data[:4]:
        print(d)
except Exception as e:
    print(f"Server not accessible on 8080 or error: {e}")
