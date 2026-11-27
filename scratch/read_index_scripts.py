with open("src/main/resources/templates/client/khach-hang-index.html", "r", encoding="utf-8") as f:
    lines = f.readlines()

for i, line in enumerate(lines[:50]):
    print(f"{i+1}: {line}", end="")

print("--- End scripts ---")
for i, line in enumerate(lines[-30:]):
    print(f"{len(lines)-30+i+1}: {line}", end="")
