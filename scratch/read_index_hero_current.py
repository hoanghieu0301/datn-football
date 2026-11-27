with open("src/main/resources/templates/client/khach-hang-index.html", "r", encoding="utf-8") as f:
    lines = f.readlines()

for i in range(325, 385):
    print(f"{i+1}: {lines[i]}", end="")
