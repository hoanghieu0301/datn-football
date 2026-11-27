with open("src/main/resources/templates/client/khach-hang-dat-lich.html", "r", encoding="utf-8") as f:
    text = f.read()

print("sweetalert in dat-lich:", "sweetalert" in text.lower())
idx = text.lower().find("sweetalert")
if idx != -1:
    print(text[idx-50:idx+100])
