path = "src/main/resources/templates/client/khach-hang-index.html"
with open(path, "r", encoding="utf-8") as f:
    text = f.read()

start_marker = '<form id="heroSearchForm" onsubmit="handleHeroSearch(event)">'
end_marker = '</form>'

p_start = text.find(start_marker)
p_end = text.find(end_marker, p_start) + len(end_marker)

print(f"p_start: {p_start}, p_end: {p_end}")
print(text[p_start:p_end])

new_form = """<form id="heroSearchForm" onsubmit="handleHeroSearch(event)">
                        <div class="row g-2 align-items-center">
                            <div class="col-lg-2 col-md-6 col-12">
                                <div class="search-field-label">Môn thể thao</div>
                                <div class="search-input-wrap">
                                    <i class="bi bi-trophy"></i>
                                    <select class="form-select form-control" id="heroSportSelect" onchange="onHeroSportChange(this.value)">
                                        <option value="1">Bóng đá</option>
                                    </select>
                                </div>
                            </div>
                            <div class="col-lg-3 col-md-6 col-12">
                                <div class="search-field-label">Tên sân hoặc địa chỉ</div>
                                <div class="search-input-wrap">
                                    <i class="bi bi-search"></i>
                                    <input type="text" class="form-control" id="heroKeywordInput" placeholder="Ví dụ: Sân Thủy Lợi, Chùa Bộc...">
                                </div>
                            </div>
                            <div class="col-lg-2 col-md-6 col-12">
                                <div class="search-field-label">Tỉnh / Thành phố</div>
                                <div class="search-input-wrap">
                                    <i class="bi bi-geo-alt"></i>
                                    <select class="form-select form-control" id="heroProvinceSelect" onchange="onHeroProvinceChange(this.value)">
                                        <option value="">-- Đang tải tỉnh thành... --</option>
                                    </select>
                                </div>
                            </div>
                            <div class="col-lg-3 col-md-6 col-12">
                                <div class="search-field-label">Xã / Phường</div>
                                <div class="search-input-wrap">
                                    <i class="bi bi-pin-map"></i>
                                    <select class="form-select form-control" id="heroWardSelect" onchange="onHeroWardChange(this.value)" disabled>
                                        <option value="">-- Tất cả Xã / Phường --</option>
                                    </select>
                                </div>
                            </div>
                            <div class="col-lg-2 col-md-12 col-12">
                                <div class="search-field-label d-none d-lg-block">&nbsp;</div>
                                <button type="submit" class="btn-search-hero w-100" id="btnHeroSearch">
                                    <i class="bi bi-search"></i> Tìm kiếm
                                </button>
                            </div>
                        </div>
                    </form>"""

new_text = text[:p_start] + new_form + text[p_end:]
with open(path, "w", encoding="utf-8") as f:
    f.write(new_text)

print(f"Replaced hero search form in {path} successfully!")
