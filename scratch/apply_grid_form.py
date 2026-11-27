import re

path = "src/main/resources/templates/client/khach-hang-index.html"
with open(path, "r", encoding="utf-8") as f:
    text = f.read()

# 1. Update container to container-fluid with max-width 1360px
text = text.replace(
    '<section class="portal-hero">\n    <div class="container">',
    '<section class="portal-hero">\n    <div class="container-fluid px-3 px-md-4 px-xl-5" style="max-width: 1360px;">'
)

# 2. Add CSS Grid styling for .search-grid-row
grid_css = """
        /* Wide Responsive Search Grid */
        .search-grid-row {
            display: grid;
            grid-template-columns: 1.15fr 1.6fr 1.35fr 1.55fr 1fr;
            gap: 14px;
            align-items: flex-end;
        }
        @media (max-width: 1100px) {
            .search-grid-row {
                grid-template-columns: 1fr 1fr;
            }
            .search-grid-item-btn {
                grid-column: span 2;
            }
        }
        @media (max-width: 600px) {
            .search-grid-row {
                grid-template-columns: 1fr;
            }
            .search-grid-item-btn {
                grid-column: span 1;
            }
        }
"""

if ".search-grid-row" not in text:
    text = text.replace("    </style>", grid_css + "\n    </style>")

# 3. Replace the form with .search-grid-row
old_form_start = text.find('<form id="heroSearchForm"')
old_form_end = text.find('</form>', old_form_start) + len('</form>')

new_form_markup = """<form id="heroSearchForm" onsubmit="handleHeroSearch(event)">
                        <div class="search-grid-row">
                            <!-- 1. MÔN THỂ THAO -->
                            <div class="search-grid-item">
                                <div class="search-field-label">Môn thể thao</div>
                                <div class="search-input-wrap">
                                    <i class="bi bi-trophy"></i>
                                    <select class="form-select form-control" id="heroSportSelect" onchange="onHeroSportChange(this.value)">
                                        <option value="1">Bóng đá</option>
                                    </select>
                                </div>
                            </div>

                            <!-- 2. TÊN SÂN HOẶC ĐỊA CHỈ -->
                            <div class="search-grid-item">
                                <div class="search-field-label">Tên sân hoặc địa chỉ</div>
                                <div class="search-input-wrap">
                                    <i class="bi bi-search"></i>
                                    <input type="text" class="form-control" id="heroKeywordInput" placeholder="Ví dụ: Sân Thủy Lợi, Chùa Bộc...">
                                </div>
                            </div>

                            <!-- 3. TỈNH / THÀNH PHỐ -->
                            <div class="search-grid-item">
                                <div class="search-field-label">Tỉnh / Thành phố</div>
                                <div class="search-input-wrap">
                                    <i class="bi bi-geo-alt"></i>
                                    <select class="form-select form-control" id="heroProvinceSelect" onchange="onHeroProvinceChange(this.value)">
                                        <option value="">-- Đang tải tỉnh thành... --</option>
                                    </select>
                                </div>
                            </div>

                            <!-- 4. XÃ / PHƯỜNG -->
                            <div class="search-grid-item">
                                <div class="search-field-label">Xã / Phường</div>
                                <div class="search-input-wrap">
                                    <i class="bi bi-pin-map"></i>
                                    <select class="form-select form-control" id="heroWardSelect" onchange="onHeroWardChange(this.value)">
                                        <option value="">-- Tất cả Xã / Phường --</option>
                                    </select>
                                </div>
                            </div>

                            <!-- 5. NÚT TÌM KIẾM -->
                            <div class="search-grid-item search-grid-item-btn">
                                <div class="search-field-label d-none d-lg-block">&nbsp;</div>
                                <button type="submit" class="btn-search-hero w-100" id="btnHeroSearch">
                                    <i class="bi bi-search"></i> Tìm kiếm
                                </button>
                            </div>
                        </div>
                    </form>"""

text = text[:old_form_start] + new_form_markup + text[old_form_end:]

with open(path, "w", encoding="utf-8") as f:
    f.write(text)

print(f"Applied CSS Grid wide form to {path} successfully!")
