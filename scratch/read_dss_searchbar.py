with open("src/main/resources/templates/client/danh-sach-san.html", "r", encoding="utf-8") as f:
    lines = f.readlines()

for i in range(345, 385):
    print(f"{i+1}: {lines[i]}", end="")
