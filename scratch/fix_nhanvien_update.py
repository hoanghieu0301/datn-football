import re

path = 'src/main/resources/static/js/nhanvien.js'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

# Normalize CRLF to LF for reliable regex matching
c_lf = content.replace('\r\n', '\n')

# 1. Remove huyen error removes & inputs
c_lf = re.sub(r"\s*\$\('#huyenError'\)\.remove\(\);", "", c_lf)
c_lf = re.sub(r"\s*\$\('#huyenUError'\)\.remove\(\);", "", c_lf)
c_lf = re.sub(r"\s*\$\('#huyen'\)\.on\('input'[\s\S]*?\}\);\n", "\n", c_lf)
c_lf = re.sub(r"\s*\$\('#huyenU'\)\.on\('input'[\s\S]*?\}\);\n", "\n", c_lf)

# 2. Pattern to replace the update form address block
update_block_pattern = r"let listDCGoc = nhanV\.diaChi\.split\(\", \"\);[\s\S]*?\$\.getJSON\('https://raw\.githubusercontent\.com/kenzouno1/DiaGioiHanhChinhVN/master/data\.json'[\s\S]*?\}\);\s*\n\s*\}\);"

new_update_block = """let listDCGoc = (nhanV.diaChi || '').split(", ");
        let dcGoc = listDCGoc[0] || '';
        let xa = '';
        let tinh = '';
        if (listDCGoc.length >= 4) {
            xa = listDCGoc[1];
            tinh = listDCGoc[3];
        } else if (listDCGoc.length === 3) {
            xa = listDCGoc[1];
            tinh = listDCGoc[2];
        } else if (listDCGoc.length === 2) {
            tinh = listDCGoc[1];
        }

        // Gán địa chỉ cụ thể vào ô input
        $('#diaChiU').val(dcGoc);

        loadNvProvinces('#tinhU', tinh, function () {
            let selectedProvinceCode = $('#tinhU').val();
            if (selectedProvinceCode) {
                loadNvWards(selectedProvinceCode, '#xaU', xa);
            }
        });

        $('#tinhU').off('change').on('change', function () {
            let selectedProvinceCode = $(this).val();
            loadNvWards(selectedProvinceCode, '#xaU', '');
        });"""

match = re.search(update_block_pattern, c_lf)
if match:
    c_lf = re.sub(update_block_pattern, new_update_block, c_lf, count=1)
    print("Successfully replaced update form address block!")
else:
    print("WARNING: Could not find update_block_pattern")

with open(path, 'w', encoding='utf-8') as f:
    f.write(c_lf)
