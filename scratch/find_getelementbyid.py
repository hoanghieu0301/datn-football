import re

with open("src/main/resources/templates/client/khach-hang-dat-lich.html", "r", encoding="utf-8") as f:
    text = f.read()

matches = re.findall(r'document\.getElementById\([\'"]([^\'"]+)[\'"]\)', text)
unique_ids = sorted(list(set(matches)))
print(f"Total getElementById queries: {len(matches)}, unique: {len(unique_ids)}")
for uid in unique_ids:
    print(uid)
