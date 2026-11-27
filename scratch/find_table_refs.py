path = "src/main/resources/templates/client/khach-hang-dat-lich.html"
with open(path, "r", encoding="utf-8") as f:
    lines = f.readlines()

print("Occurrences of loadTableData:")
for i, line in enumerate(lines):
    if "loadTableData" in line:
        print(f"Line {i+1}: {line.strip()}")

print("\nOccurrences of tableBody:")
for i, line in enumerate(lines):
    if "tableBody" in line:
        print(f"Line {i+1}: {line.strip()}")
