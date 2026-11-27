with open("src/main/resources/templates/client/khach-hang-dat-lich.html", "r", encoding="utf-8") as f:
    lines = f.readlines()

for i in range(435, 530):
    print(f"{i+1}: {lines[i]}", end="")
