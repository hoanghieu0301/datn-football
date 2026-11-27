with open("src/main/resources/templates/client/khach-hang-dat-lich.html", "r", encoding="utf-8") as f:
    text = f.read()

idx = text.find("function tryGPSAuto")
print(text[idx:idx+1500])
