import os

templates_dir = "src/main/resources/templates"
for root, dirs, files in os.walk(templates_dir):
    for f in files:
        if f.endswith('.html'):
            filepath = os.path.join(root, f)
            with open(filepath, 'r', encoding='utf-8', errors='ignore') as file:
                content = file.read()
                if 'getCurrentPosition' in content:
                    print(f"File with getCurrentPosition: {filepath}")
