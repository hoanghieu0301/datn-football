path = "src/main/resources/templates/client/khach-hang-dat-lich.html"
with open(path, "r", encoding="utf-8") as f:
    text = f.read()

idx = text.find("function selectVenue")
if idx != -1:
    print(text[idx+500:idx+1500])
