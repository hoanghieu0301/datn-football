path = "src/main/resources/templates/client/khach-hang-dat-lich.html"
with open(path, "r", encoding="utf-8") as f:
    text = f.read()

idx = text.find("function initApp")
if idx != -1:
    print(text[idx:idx+1000])
else:
    print("Not found")
