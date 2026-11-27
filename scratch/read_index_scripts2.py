with open("src/main/resources/templates/client/khach-hang-index.html", "r", encoding="utf-8") as f:
    lines = f.readlines()

for i in range(465, 515):
    print(f"{i+1}: {lines[i]}", end="")
