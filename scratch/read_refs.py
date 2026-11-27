path = "src/main/resources/templates/client/khach-hang-dat-lich.html"
with open(path, "r", encoding="utf-8") as f:
    lines = f.readlines()

for line_num in [817, 895, 937]:
    start = max(0, line_num - 5)
    end = min(len(lines), line_num + 5)
    print(f"=== Around line {line_num} ===")
    for i in range(start, end):
        print(f"{i+1}: {lines[i]}", end="")
