import re

path = 'src/main/resources/templates/list/quan-ly-dia-chi-khach-hang.html'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Update Add Address form HTML (remove district col, make 2 col-md-6)
old_add_form_pattern = re.compile(
    r'<div class="form-row">\s*<div class="form-group col-md-4">\s*<label for="city">.*?</select>\s*</div>\s*<div class="form-group col-md-4">\s*<label for="district">.*?</select>\s*</div>\s*<div class="form-group col-md-4">\s*<label for="ward">.*?</select>\s*</div>\s*</div>',
    re.DOTALL
)

new_add_form = '''<div class="form-row">
                                                                <div class="form-group col-md-6">
                                                                    <label for="city">Tỉnh / Thành phố <span style="color: red;">*</span></label>
                                                                    <select id="city" class="form-control" name="thanhPho" required>
                                                                        <option value="" selected>-- Chọn Tỉnh / Thành phố --</option>
                                                                    </select>
                                                                </div>
                                                                <div class="form-group col-md-6">
                                                                    <label for="ward">Phường / Xã <span style="color: red;">*</span></label>
                                                                    <select id="ward" class="form-control" name="phuongXa" required disabled>
                                                                        <option value="" selected>-- Chọn Phường / Xã --</option>
                                                                    </select>
                                                                </div>
                                                                <input type="hidden" id="district" name="quanHuyen" value="">
                                                            </div>'''

content, count1 = old_add_form_pattern.subn(new_add_form, content, count=1)
print('Replaced Add Address Form:', count1)

# 2. Update Edit Address form HTML (remove district-select, make 2 col-md-6)
old_edit_form_pattern = re.compile(
    r'<div class="form-row">\s*<div class="form-group col-md-4">\s*<label>Tỉnh thành</label>.*?<select class="form-control city-select".*?</select>\s*</div>\s*<div class="form-group col-md-4">\s*<label>Quận huyện</label>.*?<select class="form-control district-select".*?</select>\s*</div>\s*<div class="form-group col-md-4">\s*<label>Phường xã</label>.*?<select class="form-control ward-select".*?</select>\s*</div>\s*</div>',
    re.DOTALL
)

new_edit_form = '''<div class="form-row">
                                        <div class="form-group col-md-6">
                                            <label>Tỉnh / Thành phố <span style="color: red;">*</span></label>
                                            <select class="form-control city-select" name="thanhPho" data-index="${actualIndex}" onchange="onCityChangeForIndex(this, ${actualIndex})" required>
                                                <option value="">-- Chọn Tỉnh / Thành phố --</option>
                                            </select>
                                        </div>
                                        <div class="form-group col-md-6">
                                            <label>Phường / Xã <span style="color: red;">*</span></label>
                                            <select class="form-control ward-select" name="phuongXa" data-index="${actualIndex}" required>
                                                <option value="">-- Chọn Phường / Xã --</option>
                                            </select>
                                        </div>
                                        <input type="hidden" name="quanHuyen" value="">
                                    </div>'''

content, count2 = old_edit_form_pattern.subn(new_edit_form, content, count=1)
print('Replaced Edit Address Form:', count2)

# 3. Update call in renderAddresses:
content = content.replace(
    'await fetchProvinces(actualIndex, address.thanhPho, address.quanHuyen, address.phuongXa);',
    'await fetchProvinces(actualIndex, address.thanhPho, address.phuongXa);'
)

# 4. Replace JS functions for location data
old_js_pattern = re.compile(
    r'let locationData = \[\];\s*// Lưu trữ dữ liệu địa phương.*?function toggleAccordion',
    re.DOTALL
)

new_js = '''let locationData = [];
        let cachedWardsMap = {};

        async function fetchLocationData() {
            if (locationData.length > 0) return;
            try {
                const response = await fetch("https://provinces.open-api.vn/api/v2/p/");
                locationData = await response.json();
            } catch (error) {
                console.error("Lỗi khi tải dữ liệu tỉnh thành:", error);
                locationData = [
                    { code: 1, name: "Thành phố Hà Nội" },
                    { code: 79, name: "Thành phố Hồ Chí Minh" },
                    { code: 48, name: "Thành phố Đà Nẵng" }
                ];
            }
        }

        async function loadWardsForProvinceCode(provCode) {
            if (!provCode) return [];
            if (cachedWardsMap[provCode]) return cachedWardsMap[provCode];
            try {
                const res = await fetch(`https://provinces.open-api.vn/api/v2/p/${provCode}?depth=2`);
                const data = await res.json();
                const wards = (data && data.wards) ? data.wards : [];
                cachedWardsMap[provCode] = wards;
                return wards;
            } catch (e) {
                console.error("Lỗi khi tải xã/phường:", e);
                return [];
            }
        }

        async function fetchProvinces(index, selectedProvince, selectedWard) {
            try {
                if (!locationData.length) await fetchLocationData();

                const citySelect = document.querySelector(`.city-select[data-index="${index}"]`);
                const wardSelect = document.querySelector(`.ward-select[data-index="${index}"]`);

                if (!citySelect || !wardSelect) return;

                citySelect.innerHTML = `<option value="">-- Chọn Tỉnh / Thành phố --</option>`;
                locationData.forEach((city) => {
                    const isSelected = (city.name === selectedProvince || city.code == selectedProvince);
                    const opt = document.createElement("option");
                    opt.value = city.name;
                    opt.dataset.code = city.code;
                    opt.textContent = city.name;
                    if (isSelected) opt.selected = true;
                    citySelect.appendChild(opt);
                });

                let matchedProv = locationData.find(c => c.name === selectedProvince || c.code == selectedProvince);
                if (!matchedProv && selectedProvince) {
                    const clean = selectedProvince.toLowerCase().replace(/thành phố |tỉnh /g, '').trim();
                    matchedProv = locationData.find(c => c.name.toLowerCase().includes(clean));
                }

                if (matchedProv) {
                    citySelect.value = matchedProv.name;
                    const wards = await loadWardsForProvinceCode(matchedProv.code);
                    wardSelect.innerHTML = `<option value="">-- Chọn Phường / Xã --</option>`;
                    wards.forEach(w => {
                        const isWardSelected = (w.name === selectedWard || w.code == selectedWard);
                        const opt = document.createElement("option");
                        opt.value = w.name;
                        opt.textContent = w.name;
                        if (isWardSelected) opt.selected = true;
                        wardSelect.appendChild(opt);
                    });
                } else {
                    wardSelect.innerHTML = `<option value="">-- Chọn Phường / Xã --</option>`;
                }
            } catch (error) {
                console.error("Lỗi khi tải tỉnh/thành phố:", error);
            }
        }

        async function onCityChangeForIndex(citySelect, index) {
            const wardSelect = document.querySelector(`.ward-select[data-index="${index}"]`);
            if (!wardSelect) return;

            wardSelect.innerHTML = `<option value="">-- Đang tải Phường / Xã... --</option>`;
            wardSelect.disabled = true;

            const selectedOption = citySelect.options[citySelect.selectedIndex];
            const provCode = selectedOption ? selectedOption.dataset.code : null;

            if (!provCode) {
                wardSelect.innerHTML = `<option value="">-- Chọn Phường / Xã --</option>`;
                wardSelect.disabled = false;
                return;
            }

            const wards = await loadWardsForProvinceCode(provCode);
            wardSelect.innerHTML = `<option value="">-- Chọn Phường / Xã --</option>`;
            wards.forEach(w => {
                const opt = document.createElement("option");
                opt.value = w.name;
                opt.textContent = w.name;
                wardSelect.appendChild(opt);
            });
            wardSelect.disabled = false;
        }

        function toggleAccordion'''

content, count3 = old_js_pattern.subn(new_js, content, count=1)
print('Replaced JS Functions:', count3)

# 5. Replace Add Address Form script
old_add_js_pattern = re.compile(
    r'const citySelect = document\.getElementById\("city"\);.*?// Khởi chạy\s*fetchData\(\);',
    re.DOTALL
)

new_add_js = '''const citySelect = document.getElementById("city");
            const wardSelect = document.getElementById("ward");

            async function initAddAddressForm() {
                await fetchLocationData();
                citySelect.innerHTML = `<option value="">-- Chọn Tỉnh / Thành phố --</option>`;
                locationData.forEach((city) => {
                    const opt = document.createElement("option");
                    opt.value = city.name;
                    opt.dataset.code = city.code;
                    opt.textContent = city.name;
                    citySelect.appendChild(opt);
                });
            }

            citySelect.addEventListener("change", async function () {
                const selectedOption = this.options[this.selectedIndex];
                const provCode = selectedOption ? selectedOption.dataset.code : null;
                if (!provCode) {
                    wardSelect.innerHTML = `<option value="">-- Chọn Phường / Xã --</option>`;
                    wardSelect.disabled = true;
                    return;
                }

                wardSelect.innerHTML = `<option value="">-- Đang tải Phường / Xã... --</option>`;
                wardSelect.disabled = true;
                const wards = await loadWardsForProvinceCode(provCode);
                wardSelect.innerHTML = `<option value="">-- Chọn Phường / Xã --</option>`;
                wards.forEach(w => {
                    const opt = document.createElement("option");
                    opt.value = w.name;
                    opt.textContent = w.name;
                    wardSelect.appendChild(opt);
                });
                wardSelect.disabled = false;
            });

            initAddAddressForm();'''

content, count4 = old_add_js_pattern.subn(new_add_js, content, count=1)
print('Replaced Add Address Form JS:', count4)

# 6. Clean up resetSelect district in submit reset
content = content.replace('resetSelect(districtSelect, "Chọn Quận Huyện");', '')
content = content.replace('resetSelect(wardSelect, "Chọn Phường Xã");', 'if (wardSelect) { wardSelect.innerHTML = "<option value=\'\'>-- Chọn Phường / Xã --</option>"; wardSelect.disabled = true; }')

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)
print('Successfully updated quan-ly-dia-chi-khach-hang.html')
