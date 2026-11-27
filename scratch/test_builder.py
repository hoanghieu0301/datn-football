import re

with open("src/main/resources/templates/client/khach-hang-dat-lich.html", "r", encoding="utf-8") as f:
    text = f.read()

print("File read successfully, size:", len(text))
