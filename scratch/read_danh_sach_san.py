with open("src/main/resources/templates/client/danh-sach-san.html", "r", encoding="utf-8") as f:
    lines = f.readlines()

for i, line in enumerate(lines):
    if any(k in line.lower() for k in ["districtsuggestions", "quận", "huyện", "xã", "tỉnh", "gps", "provinces"]):
        print(f"Line {i+1}: {line.strip()[:100]}")
