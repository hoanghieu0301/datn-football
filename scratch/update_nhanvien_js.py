import re

path = 'src/main/resources/static/js/nhanvien.js'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

# Top helper functions
helpers = '''// Dữ liệu hành chính 2 cấp (Tỉnh / Xã) cho Quản lý nhân viên
let nvProvinces = [];
let nvWardsMap = {};

function loadNvProvinces(selectId, selectedProvName, callback) {
    const $select = $(selectId);
    $select.empty().append(new Option('Chọn Tỉnh/Thành phố', ''));

    function populate(provinces) {
        provinces.forEach(p => {
            const opt = new Option(p.name, p.code);
            $(opt).attr('data-name', p.name);
            $select.append(opt);
        });
        if (selectedProvName) {
            const clean = selectedProvName.toLowerCase().replace(/thành phố |tỉnh /g, '').trim();
            const found = provinces.find(p => p.name.toLowerCase().includes(clean) || clean.includes(p.name.toLowerCase()));
            if (found) {
                $select.val(found.code);
            }
        }
        if (typeof callback === 'function') callback();
    }

    if (nvProvinces && nvProvinces.length > 0) {
        populate(nvProvinces);
    } else {
        $.getJSON('https://provinces.open-api.vn/api/v2/p/', function (data) {
            nvProvinces = data || [];
            populate(nvProvinces);
        }).fail(function () {
            nvProvinces = [
                { code: 1, name: "Thành phố Hà Nội" },
                { code: 79, name: "Thành phố Hồ Chí Minh" },
                { code: 48, name: "Thành phố Đà Nẵng" }
            ];
            populate(nvProvinces);
        });
    }
}

function loadNvWards(provinceCode, wardSelectId, selectedWardName) {
    const $wardSelect = $(wardSelectId);
    $wardSelect.empty().append(new Option('Chọn Phường/Xã', '')).prop('disabled', true);
    if (!provinceCode) return;

    function populateWards(wards) {
        wards.forEach(w => {
            const opt = new Option(w.name, w.name);
            $(opt).attr('data-code', w.code);
            $wardSelect.append(opt);
        });
        if (selectedWardName) {
            const clean = selectedWardName.toLowerCase().replace(/phường |xã |thị trấn /g, '').trim();
            const found = wards.find(w => w.name.toLowerCase().includes(clean) || clean.includes(w.name.toLowerCase()));
            if (found) {
                $wardSelect.val(found.name);
            }
        }
        $wardSelect.prop('disabled', false);
    }

    if (nvWardsMap[provinceCode]) {
        populateWards(nvWardsMap[provinceCode]);
    } else {
        $.getJSON(`https://provinces.open-api.vn/api/v2/p/${provinceCode}?depth=2`, function (res) {
            const wards = (res && res.wards) ? res.wards : [];
            nvWardsMap[provinceCode] = wards;
            populateWards(wards);
        }).fail(function () {
            $wardSelect.prop('disabled', false);
        });
    }
}
'''

content = helpers + '\n' + content

# 1. QR scan section (around line 142)
old_qr_pattern = re.compile(
    r'let diaChi = dataParts\[5\];\s*let addressParts = diaChi\.split\(", "\);.*?html5QrCode\.stop\(\)',
    re.DOTALL
)

new_qr = '''let diaChi = dataParts[5];
                let addressParts = diaChi.split(",").map(p => p.trim());
                let specificAddress = addressParts[0] || '';
                $(`#diaChi`).val(specificAddress);

                let tinh = addressParts[addressParts.length - 1] || '';
                let xa = addressParts.length > 2 ? addressParts[addressParts.length - 2] : (addressParts[1] || '');

                loadNvProvinces('#tinh', tinh, function () {
                    let provCode = $('#tinh').val();
                    if (provCode) {
                        loadNvWards(provCode, '#xa', xa);
                    }
                });

                html5QrCode.stop()'''

content, c1 = old_qr_pattern.subn(new_qr, content, count=1)
print('Replaced QR scan address:', c1)

# 2. Add Staff location init (around lines 420-460)
old_add_init_pattern = re.compile(
    r"\$\.getJSON\('https://raw\.githubusercontent\.com/kenzouno1/DiaGioiHanhChinhVN/master/data\.json', function \(data\) \{.*?//Hàm xử lý sự kiện click btn btnSubmitAdd",
    re.DOTALL
)

new_add_init = '''// Load tỉnh thành 2 cấp
        loadNvProvinces('#tinh', '', function () {});

        $('#tinh').off('change').on('change', function () {
            let selectedProvinceCode = $(this).val();
            loadNvWards(selectedProvinceCode, '#xa', '');
        });

        //Hàm xử lý sự kiện click btn btnSubmitAdd'''

content, c2 = old_add_init_pattern.subn(new_add_init, content, count=1)
print('Replaced Add Staff init:', c2)

# 3. Add Staff submit diaChi and remove huyen validation
content = content.replace("let huyen = $('#huyen option:selected').text();\n", "")
content = content.replace("let diaChi = `${diaChiCT}, ${xa}, ${huyen}, ${tinh}`", "let diaChi = `${diaChiCT}, ${xa}, ${tinh}`")

old_add_valid_huyen = re.compile(
    r"if \(huyen === 'Chọn Quận/Huyện'\) \{.*?return false;\s*\}",
    re.DOTALL
)
content, c3 = old_add_valid_huyen.subn("", content, count=1)
print('Removed Add Staff huyen validation:', c3)

# 4. Edit Staff location init (around lines 708-760)
old_edit_init_pattern = re.compile(
    r"\$\.getJSON\('https://raw\.githubusercontent\.com/kenzouno1/DiaGioiHanhChinhVN/master/data\.json', function \(data\) \{.*?$('#tinhU')\.find\('option'\)\.filter.*?\}\)\.prop\('selected', true\);\s*\}\);",
    re.DOTALL
)

new_edit_init = '''let addressParts = diaChi.split(',').map(p => p.trim());
        let tinhName = addressParts[addressParts.length - 1] || '';
        let xaName = addressParts.length > 2 ? addressParts[addressParts.length - 2] : (addressParts[1] || '');

        loadNvProvinces('#tinhU', tinhName, function () {
            let selectedCode = $('#tinhU').val();
            if (selectedCode) {
                loadNvWards(selectedCode, '#xaU', xaName);
            }
        });

        $('#tinhU').off('change').on('change', function () {
            let selectedCode = $(this).val();
            loadNvWards(selectedCode, '#xaU', '');
        });'''

content, c4 = old_edit_init_pattern.subn(new_edit_init, content, count=1)
print('Replaced Edit Staff init:', c4)

# 5. Edit Staff submit diaChi and remove huyenU validation
content = content.replace("const huyen = $('#huyenU option:selected').text();\n", "")
content = content.replace("const diaChi = `${$('#diaChiU').val()}, ${xa}, ${huyen}, ${tinh}`;", "const diaChi = `${$('#diaChiU').val()}, ${xa}, ${tinh}`;")

old_edit_valid_huyen = re.compile(
    r"if \(huyen === 'Chọn Quận/Huyện'\) \{.*?return false;\s*\}",
    re.DOTALL
)
content, c5 = old_edit_valid_huyen.subn("", content, count=1)
print('Removed Edit Staff huyen validation:', c5)

# Also remove '#huyenU' from disabled list
content = content.replace("$('#huyenU').prop('disabled', true);", "")
content = content.replace("$('#huyenU').prop('disabled', false);", "")

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)
print('Successfully updated nhanvien.js')
