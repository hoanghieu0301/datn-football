import glob, os, re

files = glob.glob('src/**/*.java', recursive=True)
for f in files:
    with open(f, 'r', encoding='utf-8', errors='ignore') as fp:
        c = fp.read()
        matches = re.findall(r'\"(Chờ[^\"]*|Đã[^\"]*|Hoàn[^\"]*|Đang[^\"]*)\"', c)
        if matches:
            print(f, set(matches))
