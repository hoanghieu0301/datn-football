path = "src/main/resources/templates/client/khach-hang-dat-lich.html"
with open(path, "r", encoding="utf-8") as f:
    lines = f.readlines()

for i in range(1080, 1270):
    print(f"{i+1}: {lines[i]}", end="")
