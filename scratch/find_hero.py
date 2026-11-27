import os

templates_dir = "src/main/resources/templates"
matches = []

for root, dirs, files in os.walk(templates_dir):
    for f in files:
        if f.endswith('.html'):
            filepath = os.path.join(root, f)
            try:
                with open(filepath, 'r', encoding='utf-8') as file:
                    content = file.read()
                    if 'Tìm và đặt sân thể thao nhanh chóng' in content:
                        matches.append(filepath)
            except Exception as e:
                pass

print("Matches:", matches)
