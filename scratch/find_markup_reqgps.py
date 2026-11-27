with open("src/main/resources/templates/client/khach-hang-dat-lich.html", "r", encoding="utf-8") as f:
    text = f.read()

idx = 0
while True:
    idx = text.find("requestGPSLocation", idx)
    if idx == -1:
        break
    print(f"Found requestGPSLocation at {idx}:")
    print(text[max(0, idx-50):idx+100])
    idx += len("requestGPSLocation")
