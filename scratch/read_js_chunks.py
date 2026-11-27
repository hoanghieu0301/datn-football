path = "src/main/resources/templates/client/khach-hang-dat-lich.html"
with open(path, "r", encoding="utf-8") as f:
    lines = f.readlines()

print(f"Total lines: {len(lines)}")
# Look at lines 1000-1350
for i in range(1000, min(len(lines), 1350), 20):
    chunk = "".join(lines[i:i+15])
    print(f"--- Line {i+1} ---")
    print(chunk[:300])
