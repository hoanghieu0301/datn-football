with open("src/main/resources/templates/client/khach-hang-dat-lich.html", "r", encoding="utf-8") as f:
    text = f.read()

idx = 0
while True:
    idx = text.find("function requestGPSLocation", idx)
    if idx == -1:
        break
    print(f"Found requestGPSLocation at {idx}:")
    print(text[idx:idx+500])
    idx += len("function requestGPSLocation")
