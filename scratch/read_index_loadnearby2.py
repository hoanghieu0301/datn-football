with open("src/main/resources/templates/client/khach-hang-index.html", "r", encoding="utf-8") as f:
    lines = f.readlines()

for i in range(770, 820):
    print(f"{i+1}: {lines[i]}", end="")
