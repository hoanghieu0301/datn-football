import re

with open("src/main/resources/templates/client/khach-hang-dat-lich.html", "r", encoding="utf-8") as f:
    content = f.read()

print("Original length:", len(content))
