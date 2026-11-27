import os

path = "src/main/resources/templates/client/khach-hang-dat-lich.html"
with open(path, "r", encoding="utf-8") as f:
    lines = f.readlines()

print(f"Total lines: {len(lines)}")
# Look for major sections
keywords = ["<body", "filter", "card", "table", "btnDatLich", "<script", "fetchSanCa", "render", "getSelectedBookings"]
for idx, line in enumerate(lines):
    for kw in keywords:
        if kw.lower() in line.lower() and ("class=" in line or "id=" in line or "function" in line or "<table" in line):
            print(f"Line {idx+1}: {line.strip()[:100]}")
            break
