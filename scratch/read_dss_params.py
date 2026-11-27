with open("src/main/resources/templates/client/danh-sach-san.html", "r", encoding="utf-8") as f:
    lines = f.readlines()

for i in range(600, 660):
    print(f"{i+1}: {lines[i]}", end="")
