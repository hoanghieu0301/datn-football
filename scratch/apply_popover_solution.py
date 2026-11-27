import re

path = "src/main/resources/templates/client/khach-hang-index.html"
with open(path, "r", encoding="utf-8") as f:
    text = f.read()

# 1. Add CSS for popover
css_addition = """
        /* Location Popover Panel */
        .location-popover-panel {
            position: absolute;
            top: calc(100% + 8px);
            left: 0;
            width: 380px;
            max-width: calc(100vw - 32px);
            background: #ffffff;
            z-index: 1050;
            box-shadow: 0 16px 36px rgba(0, 0, 0, 0.18), 0 2px 8px rgba(0, 0, 0, 0.08) !important;
            animation: fadeInPopover 0.15s ease-out;
        }
        @keyframes fadeInPopover {
            from { opacity: 0; transform: translateY(-6px); }
            to { opacity: 1; transform: translateY(0); }
        }
        .popover-ward-item {
            display: flex;
            align-items: center;
            justify-content: space-between;
            width: 100%;
            text-align: left;
            padding: 7px 12px;
            border-radius: 6px;
            border: none;
            background: transparent;
            font-size: 13px;
            color: #334155;
            transition: all 0.12s ease;
            cursor: pointer;
            margin-bottom: 2px;
        }
        .popover-ward-item:hover {
            background: #f0fdf4;
            color: #16a34a;
            font-weight: 600;
        }
        .popover-ward-item.active {
            background: #16a34a !important;
            color: #ffffff !important;
            font-weight: 600;
        }
"""

if ".location-popover-panel" not in text:
    text = text.replace("    </style>", css_addition + "\n    </style>")

# 2. Replace the heroSearchForm
start_marker = '<form id="heroSearchForm" onsubmit="handleHeroSearch(event)">'
end_marker = '</form>'

p_start = text.find(start_marker)
p_end = text.find(end_marker, p_start) + len(end_marker)

new_form = """<form id="heroSearchForm" onsubmit="handleHeroSearch(event)">
                        <div class="row g-3 align-items-center">
                            <!-- 1. MÔN THỂ THAO -->
                            <div class="col-lg-3 col-md-6 col-12">
                                <div class="search-field-label">Môn thể thao</div>
                                <div class="search-input-wrap">
                                    <i class="bi bi-trophy"></i>
                                    <select class="form-select form-control" id="heroSportSelect" onchange="onHeroSportChange(this.value)">
                                        <option value="1">Bóng đá</option>
                                    </select>
                                </div>
                            </div>

                            <!-- 2. TÊN SÂN HOẶC ĐỊA CHỈ -->
                            <div class="col-lg-4 col-md-6 col-12">
                                <div class="search-field-label">Tên sân hoặc địa chỉ</div>
                                <div class="search-input-wrap">
                                    <i class="bi bi-search"></i>
                                    <input type="text" class="form-control" id="heroKeywordInput" placeholder="Ví dụ: Sân Thủy Lợi, Chùa Bộc...">
                                </div>
                            </div>

                            <!-- 3. KHU VỰC (TỈNH / XÃ) RỘNG RÃI VÀ POPUP CHỌN TIỆN LỢI -->
                            <div class="col-lg-3 col-md-6 col-12">
                                <div class="search-field-label">Khu vực (Tỉnh, Xã)</div>
                                <div class="search-input-wrap position-relative" id="locationInputWrapper">
                                    <i class="bi bi-geo-alt text-success"></i>
                                    <input type="text" class="form-control" id="heroLocationDisplay" 
                                           readonly placeholder="Chọn Tỉnh, Xã..." value="Thành phố Hà Nội" 
                                           onclick="toggleLocationPopover(event)" 
                                           style="cursor: pointer; background: #fff; text-overflow: ellipsis; padding-right: 32px;">
                                    <i class="bi bi-chevron-down" style="left: auto; right: 14px; pointer-events: none; font-size: 12px; color: #94a3b8;"></i>

                                    <!-- POPOVER CHỌN TỈNH VÀ XÃ PHƯỜNG -->
                                    <div class="location-popover-panel shadow-lg rounded-3 border bg-white" id="locationPopoverPanel" style="display: none;" onclick="event.stopPropagation()">
                                        <div class="p-3 border-bottom d-flex justify-content-between align-items-center bg-light rounded-top-3">
                                            <span class="fw-bold small text-dark"><i class="bi bi-pin-map-fill text-success me-1"></i> Chọn Khu vực sân</span>
                                            <button type="button" class="btn-close btn-sm" onclick="closeLocationPopover()"></button>
                                        </div>
                                        <div class="p-3">
                                            <!-- TỈNH / THÀNH PHỐ -->
                                            <div class="mb-3">
                                                <label class="form-label small fw-bold text-muted text-uppercase mb-1">
                                                    1. Tỉnh / Thành phố
                                                </label>
                                                <select class="form-select form-control" id="popoverProvinceSelect" onchange="onPopoverProvinceChange(this.value)" style="height: 40px !important; padding-left: 12px !important;">
                                                    <option value="">-- Đang tải tỉnh thành... --</option>
                                                </select>
                                            </div>

                                            <!-- XÃ / PHƯỜNG -->
                                            <div class="mb-3">
                                                <div class="d-flex justify-content-between align-items-center mb-1">
                                                    <label class="form-label small fw-bold text-muted text-uppercase mb-0">
                                                        2. Xã / Phường
                                                    </label>
                                                    <span class="badge bg-light text-muted border" id="popoverWardCount">0 xã/phường</span>
                                                </div>
                                                <div class="input-group input-group-sm mb-2">
                                                    <span class="input-group-text bg-white"><i class="bi bi-search text-muted"></i></span>
                                                    <input type="text" class="form-control" id="popoverWardSearch" placeholder="Lọc nhanh xã/phường..." oninput="filterPopoverWards(this.value)">
                                                </div>
                                                <div class="popover-wards-container border rounded-2 p-2 bg-light-subtle" id="popoverWardsList" style="max-height: 180px; overflow-y: auto;">
                                                    <div class="text-center text-muted small py-3">Đang tải danh sách xã/phường...</div>
                                                </div>
                                            </div>

                                            <!-- ACTIONS -->
                                            <div class="d-flex justify-content-between align-items-center pt-2 border-top">
                                                <button type="button" class="btn btn-sm btn-outline-secondary" onclick="resetToAllNation()">
                                                    Tất cả khu vực
                                                </button>
                                                <button type="button" class="btn btn-sm btn-success fw-semibold px-3" onclick="applyLocationPopover()">
                                                    <i class="bi bi-check-lg me-1"></i> Xong
                                                </button>
                                            </div>
                                        </div>
                                    </div>
                                </div>
                            </div>

                            <!-- 4. NÚT TÌM KIẾM -->
                            <div class="col-lg-2 col-md-6 col-12">
                                <div class="search-field-label d-none d-lg-block">&nbsp;</div>
                                <button type="submit" class="btn-search-hero w-100" id="btnHeroSearch">
                                    <i class="bi bi-search"></i> Tìm kiếm
                                </button>
                            </div>
                        </div>
                    </form>"""

text = text[:p_start] + new_form + text[p_end:]

# 3. Replace script section
old_script_start = "let currentSportId = 1;"
p_sc_start = text.find(old_script_start)
p_sc_end = text.rfind("</script>")

new_script = """let currentSportId = 1; // Default: Bóng đá
    let userLat = 21.028511; // Default Cau Giay
    let userLng = 105.789230;
    let hasUserLocation = false;
    let sportsList = [];

    // Location State
    let selectedProvinceCode = '1';
    let selectedProvinceName = 'Thành phố Hà Nội';
    let selectedWardCode = '';
    let selectedWardName = '';

    let cachedHeroProvinces = [];
    let cachedHeroWardsMap = {};

    const provinceCoordinates = {
        1: { lat: 21.028511, lng: 105.789230, name: 'Thành phố Hà Nội' },
        79: { lat: 10.776889, lng: 106.700806, name: 'Thành phố Hồ Chí Minh' },
        31: { lat: 20.844912, lng: 106.688084, name: 'Thành phố Hải Phòng' },
        48: { lat: 16.054407, lng: 108.202167, name: 'Thành phố Đà Nẵng' },
        46: { lat: 16.463713, lng: 107.590866, name: 'Thành phố Huế' },
        92: { lat: 10.045162, lng: 105.746857, name: 'Thành phố Cần Thơ' }
    };

    $(document).ready(function () {
        loadHeroProvincesApi();
        loadSports();

        const savedLoc = localStorage.getItem('userLocation');
        if (savedLoc) {
            try {
                const parsed = JSON.parse(savedLoc);
                userLat = parsed.lat;
                userLng = parsed.lng;
                hasUserLocation = true;
                if (parsed.name && parsed.name !== 'GPS của bạn') {
                    $('#currentAreaName').text(parsed.name).attr('title', parsed.name);
                    $('#heroLocationDisplay').val(parsed.name);
                    $('#gpsBtnText').text('GPS đã bật');
                }
            } catch(e){}
        } else {
            $('#currentAreaName').text('Hà Nội');
            $('#heroLocationDisplay').val('Thành phố Hà Nội');
        }

        // Close popover when clicking outside
        $(document).on('click', function (e) {
            if (!$(e.target).closest('#locationInputWrapper').length) {
                $('#locationPopoverPanel').hide();
            }
        });

        let debounceTimer;
        $('#heroKeywordInput').on('input', function() {
            clearTimeout(debounceTimer);
            debounceTimer = setTimeout(function() {
                loadNearbyVenues();
            }, 400);
        });
    });

    // === LOCATION POPOVER CONTROLLER ===
    function toggleLocationPopover(e) {
        if (e) e.stopPropagation();
        $('#locationPopoverPanel').toggle();
    }

    function closeLocationPopover() {
        $('#locationPopoverPanel').hide();
    }

    function loadHeroProvincesApi(callback) {
        if (cachedHeroProvinces && cachedHeroProvinces.length > 0) {
            renderPopoverProvinceSelect();
            if (typeof callback === 'function') callback();
            return;
        }

        $('#popoverProvinceSelect').html('<option value="">Đang tải tỉnh thành...</option>');

        $.ajax({
            url: 'https://provinces.open-api.vn/api/v2/p/',
            type: 'GET',
            timeout: 10000,
            success: function (data) {
                cachedHeroProvinces = data || [];
                renderPopoverProvinceSelect();
                if (typeof callback === 'function') callback();
            },
            error: function () {
                cachedHeroProvinces = [
                    { code: 1, name: 'Thành phố Hà Nội' },
                    { code: 79, name: 'Thành phố Hồ Chí Minh' },
                    { code: 31, name: 'Thành phố Hải Phòng' },
                    { code: 48, name: 'Thành phố Đà Nẵng' },
                    { code: 46, name: 'Thành phố Huế' },
                    { code: 92, name: 'Thành phố Cần Thơ' }
                ];
                renderPopoverProvinceSelect();
                if (typeof callback === 'function') callback();
            }
        });
    }

    function renderPopoverProvinceSelect() {
        const select = $('#popoverProvinceSelect');
        select.empty();
        select.append('<option value="">-- Chọn Tỉnh / Thành phố --</option>');
        cachedHeroProvinces.forEach(p => {
            select.append(`<option value="${p.code}" data-name="${p.name}">${p.name}</option>`);
        });

        const savedProvCode = localStorage.getItem('userSelectedProvinceCode') || selectedProvinceCode || '1';
        if (select.find(`option[value="${savedProvCode}"]`).length > 0) {
            select.val(savedProvCode);
            selectedProvinceCode = savedProvCode;
            selectedProvinceName = select.find(`option[value="${savedProvCode}"]`).data('name');
            loadPopoverWardsByProvince(savedProvCode);
        }
    }

    function onPopoverProvinceChange(provCode) {
        selectedProvinceCode = provCode;
        selectedProvinceName = $('#popoverProvinceSelect option:selected').data('name') || '';
        selectedWardCode = '';
        selectedWardName = '';

        localStorage.setItem('userSelectedProvinceCode', provCode || '');

        if (provCode) {
            loadPopoverWardsByProvince(provCode);
            if (provinceCoordinates[provCode]) {
                userLat = provinceCoordinates[provCode].lat;
                userLng = provinceCoordinates[provCode].lng;
                localStorage.setItem('userLocation', JSON.stringify({ lat: userLat, lng: userLng, name: selectedProvinceName }));
            }
            updateLocationDisplay();
        } else {
            $('#popoverWardsList').html('<div class="text-center text-muted small py-3">Vui lòng chọn Tỉnh/Thành phố ở trên</div>');
            $('#popoverWardCount').text('0 xã/phường');
            updateLocationDisplay();
        }
    }

    function loadPopoverWardsByProvince(provCode, callback) {
        const container = $('#popoverWardsList');
        if (!provCode) {
            container.html('<div class="text-center text-muted small py-3">Vui lòng chọn Tỉnh/Thành phố ở trên</div>');
            $('#popoverWardCount').text('0 xã/phường');
            return;
        }

        if (cachedHeroWardsMap[provCode]) {
            renderPopoverWardsList(cachedHeroWardsMap[provCode]);
            if (typeof callback === 'function') callback();
            return;
        }

        container.html('<div class="text-center text-muted small py-3"><span class="spinner-border spinner-border-sm text-success me-1"></span> Đang tải xã/phường...</div>');

        $.ajax({
            url: `https://provinces.open-api.vn/api/v2/p/${provCode}?depth=2`,
            type: 'GET',
            timeout: 10000,
            success: function (res) {
                const wards = (res && res.wards) ? res.wards : [];
                cachedHeroWardsMap[provCode] = wards;
                renderPopoverWardsList(wards);
                if (typeof callback === 'function') callback();
            },
            error: function () {
                container.html('<div class="text-center text-danger small py-3">Không thể tải danh sách xã/phường</div>');
                if (typeof callback === 'function') callback();
            }
        });
    }

    function renderPopoverWardsList(wards) {
        const container = $('#popoverWardsList');
        container.empty();
        $('#popoverWardCount').text(`${wards.length} xã/phường`);

        // Option: Tất cả Xã / Phường
        const allItem = $(`
            <div class="popover-ward-item ${!selectedWardCode ? 'active' : ''}" onclick="selectPopoverWard('', 'Tất cả Xã / Phường')">
                <span><i class="bi bi-grid-fill me-1"></i> Tất cả Xã / Phường</span>
                <i class="bi bi-check-lg" style="display: ${!selectedWardCode ? 'inline-block' : 'none'};"></i>
            </div>
        `);
        container.append(allItem);

        wards.forEach(w => {
            const isSel = (String(selectedWardCode) === String(w.code));
            const item = $(`
                <div class="popover-ward-item ${isSel ? 'active' : ''}" data-name="${w.name}" onclick="selectPopoverWard('${w.code}', '${w.name}')">
                    <span>${w.name}</span>
                    <i class="bi bi-check-lg" style="display: ${isSel ? 'inline-block' : 'none'};"></i>
                </div>
            `);
            container.append(item);
        });
    }

    function filterPopoverWards(query) {
        const q = (query || '').toLowerCase().trim();
        $('#popoverWardsList .popover-ward-item').each(function () {
            const name = $(this).text().toLowerCase();
            if (!q || name.includes(q)) {
                $(this).show();
            } else {
                $(this).hide();
            }
        });
    }

    function selectPopoverWard(wardCode, wardName) {
        selectedWardCode = wardCode;
        selectedWardName = (wardCode ? wardName : '');

        $('#popoverWardsList .popover-ward-item').removeClass('active').find('i.bi-check-lg').hide();
        const activeElem = event.currentTarget;
        if (activeElem) {
            $(activeElem).addClass('active').find('i.bi-check-lg').show();
        }

        updateLocationDisplay();
        closeLocationPopover();
        loadNearbyVenues();
    }

    function updateLocationDisplay() {
        let displayText = '';
        if (selectedWardName && selectedProvinceName) {
            displayText = `${selectedWardName}, ${selectedProvinceName}`;
        } else if (selectedProvinceName) {
            displayText = selectedProvinceName;
        } else {
            displayText = 'Toàn quốc';
        }

        $('#heroLocationDisplay').val(displayText);
        $('#currentAreaName').text(displayText);
    }

    function applyLocationPopover() {
        updateLocationDisplay();
        closeLocationPopover();
        loadNearbyVenues();
    }

    function resetToAllNation() {
        selectedProvinceCode = '';
        selectedProvinceName = '';
        selectedWardCode = '';
        selectedWardName = '';
        $('#popoverProvinceSelect').val('');
        $('#popoverWardsList').html('<div class="text-center text-muted small py-3">Vui lòng chọn Tỉnh/Thành phố ở trên</div>');
        $('#popoverWardCount').text('0');
        updateLocationDisplay();
        closeLocationPopover();
        loadNearbyVenues();
    }

    function handleHeroSearch(e) {
        if (e) e.preventDefault();
        const sportId = $('#heroSportSelect').val() || currentSportId || '';
        const keyword = $('#heroKeywordInput').val().trim();

        const params = new URLSearchParams();
        if (sportId) params.append('sportId', sportId);
        if (keyword) params.append('keyword', keyword);
        if (selectedProvinceName) params.append('province', selectedProvinceName);
        if (selectedWardName) params.append('ward', selectedWardName);
        if (selectedProvinceCode) params.append('provinceCode', selectedProvinceCode);
        if (selectedWardCode) params.append('wardCode', selectedWardCode);

        let area = '';
        if (selectedWardName && selectedProvinceName) area = `${selectedWardName}, ${selectedProvinceName}`;
        else if (selectedProvinceName) area = selectedProvinceName;
        if (area) params.append('area', area);

        window.location.href = `/khach-hang/danh-sach-san?` + params.toString();
    }

    function onHeroSportChange(sportId) {
        currentSportId = parseInt(sportId);
        $('.sport-pill').removeClass('active');
        $(`.sport-pill[data-sport-id="${currentSportId}"]`).addClass('active');

        const selectedSport = sportsList.find(s => s.id === currentSportId);
        if (selectedSport) {
            $('#nearbyTitle').html(`<i class="bi bi-geo-alt-fill text-success me-2"></i>Sân <strong>${selectedSport.name}</strong> gần bạn`);
        }
        loadNearbyVenues();
    }

    // === ĐỊNH VỊ GPS VỚI HỘP THOẠI XÁC NHẬN (KHÔNG TỰ ĐỘNG ĐỊNH VỊ) ===
    function requestUserLocation(isUserClick) {
        Swal.fire({
            title: 'Xác nhận định vị GPS?',
            text: 'Hệ thống sẽ lấy tọa độ GPS của thiết bị để tìm kiếm các sân thể thao gần nhất.',
            icon: 'question',
            showCancelButton: true,
            confirmButtonColor: '#16a34a',
            cancelButtonColor: '#6c757d',
            confirmButtonText: '<i class="bi bi-geo-alt-fill me-1"></i> Đồng ý định vị',
            cancelButtonText: 'Để sau',
            reverseButtons: true
        }).then((result) => {
            if (result.isConfirmed) {
                executeGPSLocation();
            }
        });
    }

    function executeGPSLocation() {
        if (!navigator.geolocation) {
            Swal.fire({
                icon: 'warning',
                title: 'Không hỗ trợ GPS',
                text: 'Trình duyệt hoặc thiết bị của bạn không hỗ trợ định vị GPS.'
            });
            return;
        }

        $('#gpsBtnText').text('Đang định vị...');
        navigator.geolocation.getCurrentPosition(
            async function (position) {
                userLat = position.coords.latitude;
                userLng = position.coords.longitude;
                hasUserLocation = true;

                let resolvedAddress = await reverseGeocodeUserAddress(userLat, userLng);
                if (!resolvedAddress) {
                    resolvedAddress = 'Vị trí GPS của bạn';
                }

                $('#currentAreaName').text(resolvedAddress).attr('title', resolvedAddress);
                $('#heroLocationDisplay').val(resolvedAddress);
                $('#gpsBtnText').text('GPS đã bật');

                localStorage.setItem('userLocation', JSON.stringify({
                    lat: userLat,
                    lng: userLng,
                    name: resolvedAddress,
                    address: resolvedAddress
                }));

                loadNearbyVenues();

                Swal.fire({
                    icon: 'success',
                    title: 'Đã cập nhật vị trí GPS!',
                    text: resolvedAddress,
                    timer: 2500,
                    showConfirmButton: false
                });
            },
            function (error) {
                $('#gpsBtnText').text('Định vị GPS');
                let errMsg = 'Vui lòng cấp quyền truy cập vị trí trên trình duyệt hoặc chọn Tỉnh/Xã ở thanh tìm kiếm.';
                if (error && error.code === 1) {
                    errMsg = 'Bạn đã từ chối cấp quyền vị trí. Vui lòng cho phép quyền trong cài đặt trình duyệt hoặc chọn Tỉnh/Xã trực tiếp.';
                }
                Swal.fire({
                    icon: 'info',
                    title: 'Chưa thể lấy vị trí GPS',
                    text: errMsg
                });
            },
            { timeout: 10000, maximumAge: 60000, enableHighAccuracy: true }
        );
    }

    async function reverseGeocodeUserAddress(lat, lng) {
        try {
            const controller = new AbortController();
            const timeoutId = setTimeout(() => controller.abort(), 4000);
            const res = await fetch(`https://nominatim.openstreetmap.org/reverse?format=json&lat=${lat}&lon=${lng}&zoom=18&addressdetails=1&accept-language=vi`, {
                signal: controller.signal,
                headers: { 'Accept-Language': 'vi' }
            });
            clearTimeout(timeoutId);
            if (res.ok) {
                const data = await res.json();
                if (data && data.address) {
                    const a = data.address;
                    const road = a.road || a.pedestrian || a.street || '';
                    const ward = a.suburb || a.quarter || a.neighbourhood || a.village || a.town || '';
                    const district = a.city_district || a.district || a.county || '';
                    const city = a.city || a.state || a.province || '';

                    const parts = [road, ward, district, city].filter(Boolean);
                    if (parts.length >= 2) {
                        return parts.slice(0, 3).join(', ');
                    }
                    if (data.display_name) {
                        return data.display_name.split(',').slice(0, 3).join(', ').trim();
                    }
                }
            }
        } catch (e) {}

        try {
            const controller = new AbortController();
            const timeoutId = setTimeout(() => controller.abort(), 3500);
            const res = await fetch(`https://api.bigdatacloud.net/data/reverse-geocode-client?latitude=${lat}&longitude=${lng}&localityLanguage=vi`, {
                signal: controller.signal
            });
            clearTimeout(timeoutId);
            if (res.ok) {
                const bdc = await res.json();
                const ward = bdc.locality || '';
                const district = bdc.city || '';
                const province = bdc.principalSubdivision || '';
                const parts = [ward, district, province].filter(Boolean);
                if (parts.length > 0) {
                    return parts.join(', ');
                }
            }
        } catch (e) {}

        return null;
    }

    function loadSports() {
        $.ajax({
            url: '/api/sports',
            type: 'GET',
            success: function (data) {
                sportsList = data || [];
                renderSportsSelector(sportsList);
            },
            error: function () {
                console.error('Không thể tải danh sách môn thể thao.');
            }
        });
    }

    function renderSportsSelector(sports) {
        const container = $('#sportsContainer');
        const sportSelect = $('#heroSportSelect');
        container.empty();
        sportSelect.empty();
        sportSelect.append('<option value="">Tất cả môn thể thao</option>');

        sports.forEach((s, idx) => {
            const isSelected = (s.id === currentSportId);
            if (isSelected) currentSportId = s.id;

            const iconHtml = s.icon && s.icon.trim() !== '' ? s.icon : '<i class="bi bi-circle text-success"></i>';

            const pill = `
                <div class="col">
                    <div class="sport-pill ${isSelected ? 'active' : ''}" data-sport-id="${s.id}" onclick="selectSport(${s.id}, this)">
                        <span class="sport-icon">${iconHtml}</span>
                        <div class="sport-name">${s.name}</div>
                    </div>
                </div>
            `;
            container.append(pill);

            sportSelect.append(`<option value="${s.id}" ${isSelected ? 'selected' : ''}>${s.name}</option>`);
        });

        loadNearbyVenues();
    }

    function selectSport(sportId, elem) {
        currentSportId = sportId;
        $('.sport-pill').removeClass('active');
        $(elem).addClass('active');
        $('#heroSportSelect').val(sportId);

        const selectedSport = sportsList.find(s => s.id === sportId);
        if (selectedSport) {
            $('#nearbyTitle').html(`<i class="bi bi-geo-alt-fill text-success me-2"></i>Sân <strong>${selectedSport.name}</strong> gần bạn`);
        }

        loadNearbyVenues();
    }

    function loadNearbyVenues() {
        const container = $('#nearbyVenuesContainer');
        container.html(`
            <div class="col-12 text-center py-5">
                <div class="spinner-border text-success" role="status">
                    <span class="visually-hidden">Đang tìm sân gần bạn...</span>
                </div>
                <div class="mt-2 text-muted fw-semibold">Đang tìm kiếm cơ sở thể thao phù hợp...</div>
            </div>
        `);

        const keyword = $('#heroKeywordInput').val() ? $('#heroKeywordInput').val().trim() : '';

        let area = '';
        if (selectedWardName && selectedProvinceName) area = `${selectedWardName}, ${selectedProvinceName}`;
        else if (selectedProvinceName) area = selectedProvinceName;

        let searchUrl = `/api/venues/search?latitude=${userLat}&longitude=${userLng}&sportId=${currentSportId}`;
        if (keyword) searchUrl += `&keyword=${encodeURIComponent(keyword)}`;
        if (area) searchUrl += `&area=${encodeURIComponent(area)}`;

        $.ajax({
            url: searchUrl,
            type: 'GET',
            success: function (venues) {
                renderVenues(venues);
            },
            error: function () {
                $.ajax({
                    url: `/api/venues/nearby?latitude=${userLat}&longitude=${userLng}&sportId=${currentSportId}`,
                    type: 'GET',
                    success: function (venues) {
                        renderVenues(venues);
                    },
                    error: function () {
                        container.html(`
                            <div class="col-12 text-center py-5">
                                <p class="text-muted">Không thể tải dữ liệu sân thể thao.</p>
                            </div>
                        `);
                    }
                });
            }
        });
    }

    function renderVenues(venues) {
        const container = $('#nearbyVenuesContainer');
        container.empty();

        if (!venues || venues.length === 0) {
            container.html(`
                <div class="col-12 text-center py-5">
                    <i class="bi bi-geo-alt text-muted" style="font-size: 40px;"></i>
                    <h6 class="mt-3 text-dark fw-bold">Không tìm thấy sân phù hợp trong khu vực này</h6>
                    <p class="text-muted small">Bạn có thể thử chọn môn thể thao khác hoặc mở rộng khu vực tìm kiếm.</p>
                </div>
            `);
            return;
        }

        venues.forEach(v => {
            const distanceText = v.distanceKm !== null ? `${v.distanceKm} km` : 'Gần bạn';
            const rating = v.avgRating ? v.avgRating.toFixed(1) : '4.8';
            const priceFormatted = v.minPrice ? formatCurrencyVND(v.minPrice) : '200.000 đ';
            const avatarUrl = v.avatarUrl || 'https://images.unsplash.com/photo-1529900748604-07564a03e7a6?w=600&q=80';
            const openTimeStr = v.openingTime ? v.openingTime.substring(0, 5) : '07:00';
            const closeTimeStr = v.closingTime ? v.closingTime.substring(0, 5) : '22:00';

            const card = `
                <div class="col-lg-4 col-md-6 mb-4">
                    <div class="venue-card shadow-sm h-100 d-flex flex-column">
                        <div class="venue-card-img-wrap">
                            <img src="${avatarUrl}" alt="${v.name}" class="venue-card-img" onerror="this.src='https://images.unsplash.com/photo-1529900748604-07564a03e7a6?w=600&q=80'">
                            <span class="venue-card-badge"><i class="bi bi-star-fill text-warning me-1"></i>${rating}</span>
                            <span class="venue-distance-badge"><i class="bi bi-geo-alt me-1"></i>${distanceText}</span>
                        </div>
                        <div class="p-3 d-flex flex-column flex-grow-1">
                            <h6 class="fw-bold text-dark mb-1 text-truncate" title="${v.name}">${v.name}</h6>
                            <p class="text-muted small mb-2 text-truncate" title="${v.address}">
                                <i class="bi bi-geo-alt me-1 text-secondary"></i>${v.address}
                            </p>
                            <div class="text-muted small mb-3">
                                <span><i class="bi bi-clock me-1"></i>${openTimeStr} - ${closeTimeStr}</span>
                            </div>
                            <div class="mt-auto pt-2 border-top d-flex justify-content-between align-items-center">
                                <div>
                                    <div class="text-muted small" style="font-size: 11px;">Giá từ</div>
                                    <div class="text-success fw-bold fs-6">${priceFormatted} <small class="text-muted fw-normal">/ ca</small></div>
                                </div>
                                <a href="/khach-hang/dat-san?sportId=${currentSportId}&venueId=${v.id}" class="btn btn-success btn-sm px-3 py-1 fw-semibold rounded-2">
                                    <i class="bi bi-calendar2-check me-1"></i> Đặt sân
                                </a>
                            </div>
                        </div>
                    </div>
                </div>
            `;
            container.append(card);
        });
    }

    function formatCurrencyVND(amount) {
        return new Intl.NumberFormat('vi-VN', { style: 'currency', currency: 'VND' }).format(amount);
    }
"""

text = text[:p_sc_start] + new_script + text[p_sc_end:]

with open(path, "w", encoding="utf-8") as f:
    f.write(text)

print(f"Applied popover solution to {path} successfully! New size: {len(text)}")
