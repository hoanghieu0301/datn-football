with open("src/main/resources/templates/client/danh-sach-san.html", "r", encoding="utf-8") as f:
    text = f.read()

for kw in ["tryAuto", "tryGPS", "getCurrentPosition"]:
    idx = 0
    while True:
        idx = text.find(kw, idx)
        if idx == -1:
            break
        print(f"Found '{kw}' at {idx}: {text[idx-50:idx+100]}")
        idx += len(kw)
