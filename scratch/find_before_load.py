with open("scratch/test_out.html", "r", encoding="utf-8") as f:
    text = f.read()

idx_page = text.find("// Weekly pagination")
idx_load = text.find("async function loadTableData(idLoaiSan)")

print("Between weekly pagination and loadTableData:")
print(text[idx_page:idx_load])
