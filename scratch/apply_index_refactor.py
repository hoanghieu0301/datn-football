import re

path = "src/main/resources/templates/client/khach-hang-index.html"
with open(path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Replace the hero form columns
old_form_pattern = r'<form class="hero-search-form" onsubmit="handleHeroSearch\(event\)">[\s\S]*?</form>'

new_form = """<form class="hero-search-form" onsubmit="handleHeroSearch(event)">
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
                                        <option value="">-- Tỉnh / Thành phố --</option>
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

content = re.sub(old_form_pattern, new_form, content)

# 2. Check and update the script block in khach-hang-index.html
# Replace $(document).ready block and GPS functions
old_script_start = "let currentSportId = 1;"
p_start = content.find(old_script_start)

new_script_code = """let currentSportId = 1; // Default: Bóng đá
    let userLat = 21.028511; // Default Cau Giay
    let userLng = 105.789230;
    let hasUserLocation = false;
    let sportsList = [];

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
                    $('#gpsBtnText').text('GPS đã bật');
                }
            } catch(e){}
        } else {
            $('#currentAreaName').text('Hà Nội');
        }

        // Tuyệt đối không tự động định vị ngầm khi mới tải trang
        // Chỉ khi người dùng bấm "Định vị GPS", hệ thống mới hiển thị thông báo hỏi xác nhận

        let debounceTimer;
        $('#heroKeywordInput').on('input', function() {
            clearTimeout(debounceTimer);
            debounceTimer = setTimeout(function() {
                loadNearbyVenues();
            }, 400);
        });
    });

    // === TỈNH / THÀNH PHỐ VÀ XÃ / PHƯỜNG API MỚI ===
    function loadHeroProvincesApi(callback) {
        if (cachedHeroProvinces && cachedHeroProvinces.length > 0) {
            renderHeroProvinceSelect();
            if (typeof callback === 'function') callback();
            return;
        }

        $('#heroProvinceSelect').html('<option value="">Đang tải tỉnh thành...</option>');

        $.ajax({
            url: 'https://provinces.open-api.vn/api/v2/p/',
            type: 'GET',
            timeout: 10000,
            success: function (data) {
                cachedHeroProvinces = data || [];
                renderHeroProvinceSelect();
                if (typeof callback === 'function') callback();
            },
            error: function () {
                console.warn('Không thể tải API v2 tỉnh/thành từ provinces.open-api.vn');
                cachedHeroProvinces = [
                    { code: 1, name: 'Thành phố Hà Nội' },
                    { code: 79, name: 'Thành phố Hồ Chí Minh' },
                    { code: 31, name: 'Thành phố Hải Phòng' },
                    { code: 48, name: 'Thành phố Đà Nẵng' },
                    { code: 46, name: 'Thành phố Huế' },
                    { code: 92, name: 'Thành phố Cần Thơ' }
                ];
                renderHeroProvinceSelect();
                if (typeof callback === 'function') callback();
            }
        });
    }

    function renderHeroProvinceSelect() {
        const select = $('#heroProvinceSelect');
        select.empty();
        select.append('<option value="">-- Tất cả Tỉnh / TP --</option>');
        cachedHeroProvinces.forEach(p => {
            select.append(`<option value="${p.code}" data-name="${p.name}">${p.name}</option>`);
        });

        const savedProvCode = localStorage.getItem('userSelectedProvinceCode') || '1';
        if (select.find(`option[value="${savedProvCode}"]`).length > 0) {
            select.val(savedProvCode);
            loadHeroWardsByProvince(savedProvCode);
        }
    }

    function loadHeroWardsByProvince(provinceCode, selectedWardCode, callback) {
        const wardSelect = $('#heroWardSelect');
        if (!provinceCode) {
            wardSelect.empty().append('<option value="">-- Tất cả Xã / Phường --</option>');
            wardSelect.prop('disabled', true);
            if (typeof callback === 'function') callback();
            return;
        }

        wardSelect.prop('disabled', false);

        if (cachedHeroWardsMap[provinceCode]) {
            renderHeroWardSelect(cachedHeroWardsMap[provinceCode], selectedWardCode);
            if (typeof callback === 'function') callback();
            return;
        }

        wardSelect.empty().append('<option value="">Đang tải xã/phường...</option>');
        wardSelect.prop('disabled', true);

        $.ajax({
            url: `https://provinces.open-api.vn/api/v2/p/${provinceCode}?depth=2`,
            type: 'GET',
            timeout: 10000,
            success: function (res) {
                wardSelect.prop('disabled', false);
                const wards = (res && res.wards) ? res.wards : [];
                cachedHeroWardsMap[provinceCode] = wards;
                renderHeroWardSelect(wards, selectedWardCode);
                if (typeof callback === 'function') callback();
            },
            error: function () {
                wardSelect.prop('disabled', false);
                wardSelect.empty().append('<option value="">-- Không thể tải xã/phường --</option>');
                if (typeof callback === 'function') callback();
            }
        });
    }

    function renderHeroWardSelect(wards, selectedWardCode) {
        const wardSelect = $('#heroWardSelect');
        wardSelect.empty();
        wardSelect.append('<option value="">-- Tất cả Xã / Phường --</option>');
        wards.forEach(w => {
            wardSelect.append(`<option value="${w.code}" data-name="${w.name}">${w.name}</option>`);
        });
        if (selectedWardCode) {
            wardSelect.val(selectedWardCode);
        }
    }

    function onHeroProvinceChange(provinceCode) {
        localStorage.setItem('userSelectedProvinceCode', provinceCode || '');
        const provinceName = $('#heroProvinceSelect option:selected').data('name') || '';

        if (provinceCode) {
            loadHeroWardsByProvince(provinceCode);
            if (provinceCoordinates[provinceCode]) {
                userLat = provinceCoordinates[provinceCode].lat;
                userLng = provinceCoordinates[provinceCode].lng;
                $('#currentAreaName').text(provinceName);
                localStorage.setItem('userLocation', JSON.stringify({ lat: userLat, lng: userLng, name: provinceName }));
            } else {
                $('#currentAreaName').text(provinceName);
            }
        } else {
            $('#heroWardSelect').empty().append('<option value="">-- Tất cả Xã / Phường --</option>').prop('disabled', true);
            $('#currentAreaName').text('Toàn quốc');
        }
        loadNearbyVenues();
    }

    function onHeroWardChange(wardCode) {
        const provinceName = $('#heroProvinceSelect option:selected').data('name') || '';
        const wardName = $('#heroWardSelect option:selected').data('name') || '';
        if (wardName && provinceName) {
            $('#currentAreaName').text(`${wardName}, ${provinceName}`);
        } else if (provinceName) {
            $('#currentAreaName').text(provinceName);
        }
        loadNearbyVenues();
    }

    function handleHeroSearch(e) {
        if (e) e.preventDefault();
        const sportId = $('#heroSportSelect').val() || currentSportId || '';
        const keyword = $('#heroKeywordInput').val().trim();
        const provinceCode = $('#heroProvinceSelect').val();
        const provinceName = $('#heroProvinceSelect option:selected').data('name') || '';
        const wardCode = $('#heroWardSelect').val();
        const wardName = $('#heroWardSelect option:selected').data('name') || '';

        const params = new URLSearchParams();
        if (sportId) params.append('sportId', sportId);
        if (keyword) params.append('keyword', keyword);
        if (provinceName) params.append('province', provinceName);
        if (wardName) params.append('ward', wardName);
        if (provinceCode) params.append('provinceCode', provinceCode);
        if (wardCode) params.append('wardCode', wardCode);

        let area = '';
        if (wardName && provinceName) area = `${wardName}, ${provinceName}`;
        else if (provinceName) area = provinceName;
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
        // 1. Nominatim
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

        // 2. BigDataCloud fallback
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
        const provinceName = $('#heroProvinceSelect option:selected').data('name') || '';
        const wardName = $('#heroWardSelect option:selected').data('name') || '';

        let area = '';
        if (wardName && provinceName) area = `${wardName}, ${provinceName}`;
        else if (provinceName) area = provinceName;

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

p_end = content.find("</script>\n\n</body>")
if p_end == -1:
    p_end = content.find("</script>\r\n\r\n</body>")
if p_end == -1:
    p_end = content.rfind("</script>")

final_content = content[:p_start] + new_script_code + content[p_end:]

with open(path, "w", encoding="utf-8") as f:
    f.write(final_content)

print(f"Updated {path} successfully! Size: {len(final_content)}")
