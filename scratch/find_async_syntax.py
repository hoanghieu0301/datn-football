with open("src/main/resources/templates/client/khach-hang-dat-lich.html", "r", encoding="utf-8") as f:
    lines = f.readlines()

for i, line in enumerate(lines):
    if "async" in line and "function" in line:
        print(f"Line {i+1}: {line.strip()[:80]}")
