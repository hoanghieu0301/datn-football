with open("src/main/resources/templates/client/khach-hang-dat-lich.html", "r", encoding="utf-8") as f:
    text = f.read()

for kw in ["tryGPSAuto", "requestGPSLocation", "initApp"]:
    idx = text.find(kw)
    print(f"Found '{kw}' at {idx}:")
    if idx != -1:
        print(text[idx:idx+250])
        print("---")
