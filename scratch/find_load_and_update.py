with open("scratch/test_out.html", "r", encoding="utf-8") as f:
    text = f.read()

idx_load = text.find("async function loadTableData(idLoaiSan)")
idx_update = text.find("function updateBookingInfo()")

print(f"idx_load: {idx_load}")
print(f"idx_update: {idx_update}")

print("Between load and update:")
print(text[idx_load:idx_load+150])
print("...")
print(text[idx_update-150:idx_update+50])
