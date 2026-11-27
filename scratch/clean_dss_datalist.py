path_dss = "src/main/resources/templates/client/danh-sach-san.html"
with open(path_dss, "r", encoding="utf-8") as f:
    text = f.read()

old_block = """                        <div class="col-sm-3 col-6">
                            <input type="text" class="form-control" id="barAreaInput" list="districtSuggestions" placeholder="Khu vực...">
                            <datalist id="districtSuggestions">
                                <option value="Cầu Giấy, Hà Nội">
                                <option value="Thanh Xuân, Hà Nội">
                                <option value="Nam Từ Liêm, Hà Nội">
                                <option value="Mỹ Đình, Hà Nội">
                                <option value="Đống Đa, Hà Nội">
                                <option value="Ba Đình, Hà Nội">
                                <option value="Hai Bà Trưng, Hà Nội">
                                <option value="Hà Đông, Hà Nội">
                                <option value="Tây Hồ, Hà Nội">
                                <option value="Hoàng Mai, Hà Nội">
                                <option value="Quận 1, TP. Hồ Chí Minh">
                                <option value="Quận 7, TP. Hồ Chí Minh">
                                <option value="Bình Thạnh, TP. Hồ Chí Minh">
                            </datalist>
                        </div>"""

new_block = """                        <div class="col-sm-3 col-6">
                            <input type="text" class="form-control" id="barAreaInput" placeholder="Khu vực / Tỉnh thành...">
                        </div>"""

if old_block in text:
    text = text.replace(old_block, new_block)
    with open(path_dss, "w", encoding="utf-8") as f:
        f.write(text)
    print("Cleaned up districtSuggestions from danh-sach-san.html!")
else:
    print("Warning: old_block not found exactly in danh-sach-san.html")
