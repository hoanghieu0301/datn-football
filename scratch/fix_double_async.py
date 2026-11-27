path = "src/main/resources/templates/client/khach-hang-dat-lich.html"
with open(path, "r", encoding="utf-8") as f:
    text = f.read()

text = text.replace("async async function initApp() {", "async function initApp() {")
with open(path, "w", encoding="utf-8") as f:
    f.write(text)

print("Fixed double async in khach-hang-dat-lich.html!")
