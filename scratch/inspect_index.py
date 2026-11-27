with open("src/main/resources/templates/client/khach-hang-index.html", "r", encoding="utf-8") as f:
    lines = f.readlines()

print(f"Total lines in khach-hang-index.html: {len(lines)}")
for i, line in enumerate(lines):
    if any(k in line.lower() for k in ["khu vực", "định vị", "gps", "province", "district", "ward", "quận", "huyện", "xã", "tỉnh", "open-api"]):
        print(f"Line {i+1}: {line.strip()[:100]}")
