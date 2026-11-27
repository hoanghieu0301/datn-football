path = "src/main/resources/templates/client/khach-hang-dat-lich.html"
with open(path, "r", encoding="utf-8") as f:
    lines = f.readlines()

for i in range(600, 750):
    if "initApp" in lines[i] or i > 680 and i < 750:
        print(f"{i+1}: {lines[i]}", end="")
