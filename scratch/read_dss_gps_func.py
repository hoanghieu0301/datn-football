with open("src/main/resources/templates/client/danh-sach-san.html", "r", encoding="utf-8") as f:
    lines = f.readlines()

for i in range(1115, 1165):
    print(f"{i+1}: {lines[i]}", end="")
