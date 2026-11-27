# Update khach-hang-dat-lich.html
path_dl = "src/main/resources/templates/client/khach-hang-dat-lich.html"
with open(path_dl, "r", encoding="utf-8") as f:
    dl_text = f.read()

# 1. Update initApp in khach-hang-dat-lich.html
old_init = """function initApp() {
        showLoading('Đang tải dữ liệu hệ thống...');
        loadProvincesApi();
        await loadSportsNavigation();
        tryGPSAuto();
        updateWeekDays();
        hideLoading();
    }"""

new_init = """async function initApp() {
        showLoading('Đang tải dữ liệu hệ thống...');
        loadProvincesApi();
        await loadSportsNavigation();
        loadVenuesList(); // Tải danh sách sân theo vị trí mặc định / đã lưu, KHÔNG tự ý kích hoạt GPS
        updateWeekDays();
        hideLoading();
    }"""

if old_init in dl_text:
    dl_text = dl_text.replace(old_init, new_init)
    print("Updated initApp in khach-hang-dat-lich.html")
else:
    print("Warning: old_init not found exactly")

# 2. Update requestGPSLocation in khach-hang-dat-lich.html
old_gps_dl = """    function tryGPSAuto() {
        if (navigator.geolocation) {
            navigator.geolocation.getCurrentPosition(
                function (pos) {
                    userLat = pos.coords.latitude;
                    userLng = pos.coords.longitude;
                    hasLocation = true;
                    $('#gpsButtonLabel').text('GPS Đã Bật');
                    localStorage.setItem('userLocation', JSON.stringify({ lat: userLat, lng: userLng, name: 'GPS của bạn' }));
                    loadVenuesList();
                },
                function () {
                    loadVenuesList();
                },
                { timeout: 6000, maximumAge: 60000, enableHighAccuracy: false }
            );
        } else {
            loadVenuesList();
        }
    }

    function requestGPSLocation() {
        if (navigator.geolocation) {
            $('#gpsButtonLabel').text('Đang định vị...');
            navigator.geolocation.getCurrentPosition(
                function (pos) {
                    userLat = pos.coords.latitude;
                    userLng = pos.coords.longitude;
                    hasLocation = true;
                    showSuccessToast('Đã định vị thành công vị trí hiện tại!');
                    $('#gpsButtonLabel').text('GPS Đã Bật');
                    localStorage.setItem('userLocation', JSON.stringify({ lat: userLat, lng: userLng, name: 'GPS của bạn' }));
                    loadVenuesList();
                },
                function (err) {
                    $('#gpsButtonLabel').text('Định vị GPS');
                    showErrorToast('Đang dùng vị trí mặc định (Hà Nội). Bạn có thể chọn quận ở menu bên trái.');
                    loadVenuesList();
                },
                { timeout: 8000, maximumAge: 60000, enableHighAccuracy: false }
            );
        }
    }"""

new_gps_dl = """    function requestGPSLocation() {
        Swal.fire({
            title: 'Xác nhận định vị GPS?',
            text: 'Hệ thống sẽ lấy tọa độ GPS của thiết bị để tìm kiếm các sân thể thao gần bạn nhất.',
            icon: 'question',
            showCancelButton: true,
            confirmButtonColor: '#16a34a',
            cancelButtonColor: '#6c757d',
            confirmButtonText: '<i class="bi bi-geo-alt-fill me-1"></i> Đồng ý định vị',
            cancelButtonText: 'Để sau',
            reverseButtons: true
        }).then((result) => {
            if (result.isConfirmed) {
                executeBookingGPSLocation();
            }
        });
    }

    function executeBookingGPSLocation() {
        if (navigator.geolocation) {
            $('#gpsButtonLabel').text('Đang định vị...');
            navigator.geolocation.getCurrentPosition(
                function (pos) {
                    userLat = pos.coords.latitude;
                    userLng = pos.coords.longitude;
                    hasLocation = true;
                    showSuccessToast('Đã định vị thành công vị trí hiện tại!');
                    $('#gpsButtonLabel').text('GPS Đã Bật');
                    localStorage.setItem('userLocation', JSON.stringify({ lat: userLat, lng: userLng, name: 'GPS của bạn' }));
                    loadVenuesList();
                },
                function (err) {
                    $('#gpsButtonLabel').text('Định vị GPS');
                    showErrorToast('Chưa lấy được vị trí GPS. Đang sử dụng vị trí mặc định.');
                    loadVenuesList();
                },
                { timeout: 8000, maximumAge: 60000, enableHighAccuracy: true }
            );
        } else {
            showErrorToast('Trình duyệt không hỗ trợ GPS');
        }
    }"""

if old_gps_dl in dl_text:
    dl_text = dl_text.replace(old_gps_dl, new_gps_dl)
    print("Updated requestGPSLocation in khach-hang-dat-lich.html")
else:
    print("Warning: old_gps_dl not found exactly")

with open(path_dl, "w", encoding="utf-8") as f:
    f.write(dl_text)

print(f"Saved {path_dl}!")

# Update danh-sach-san.html
path_dss = "src/main/resources/templates/client/danh-sach-san.html"
with open(path_dss, "r", encoding="utf-8") as f:
    dss_text = f.read()

old_gps_dss = """    function requestGpsOnList() {
        if (navigator.geolocation) {
            $('#gpsListBtnText').text('Đang định vị...');
            navigator.geolocation.getCurrentPosition(
                async function (position) {
                    userLat = position.coords.latitude;
                    userLng = position.coords.longitude;
                    hasUserLocation = true;
                    $('#gpsListBtnText').text('Đang tìm địa chỉ...');

                    let resolvedAddress = await reverseGeocodeUserAddress(userLat, userLng);
                    if (!resolvedAddress) {
                        resolvedAddress = 'Vị trí GPS của bạn';
                    }

                    $('#gpsListBtnText').text(resolvedAddress.length > 24 ? resolvedAddress.substring(0, 24) + '...' : resolvedAddress);
                    $('#barAreaInput').val(resolvedAddress);
                    currentAreaFilter = resolvedAddress;

                    localStorage.setItem('userLocation', JSON.stringify({
                        lat: userLat,
                        lng: userLng,
                        name: resolvedAddress,
                        address: resolvedAddress
                    }));

                    Swal.fire({
                        icon: 'success',
                        title: 'Đã xác định vị trí của bạn!',
                        html: `Vị trí hiện tại:<br><strong class="text-success fs-6">${resolvedAddress}</strong><br><small class="text-muted mt-2 d-inline-block">Danh sách sân đã tự động sắp xếp theo khoảng cách gần bạn nhất.</small>`,
                        timer: 3000,
                        showConfirmButton: false
                    });
                    loadVenuesFromServer();
                },
                function () {
                    $('#gpsListBtnText').text('Định vị GPS vị trí của bạn');
                    Swal.fire({
                        icon: 'info',
                        title: 'Chưa lấy được GPS',
                        text: 'Trình duyệt chưa được cấp quyền vị trí. Bạn có thể chọn nhanh khu vực ở danh sách bên dưới.'
                    });
                },
                { timeout: 8000, maximumAge: 60000, enableHighAccuracy: true }
            );
        }
    }"""

new_gps_dss = """    function requestGpsOnList() {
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
                executeGpsOnList();
            }
        });
    }

    function executeGpsOnList() {
        if (navigator.geolocation) {
            $('#gpsListBtnText').text('Đang định vị...');
            navigator.geolocation.getCurrentPosition(
                async function (position) {
                    userLat = position.coords.latitude;
                    userLng = position.coords.longitude;
                    hasUserLocation = true;
                    $('#gpsListBtnText').text('Đang tìm địa chỉ...');

                    let resolvedAddress = await reverseGeocodeUserAddress(userLat, userLng);
                    if (!resolvedAddress) {
                        resolvedAddress = 'Vị trí GPS của bạn';
                    }

                    $('#gpsListBtnText').text(resolvedAddress.length > 24 ? resolvedAddress.substring(0, 24) + '...' : resolvedAddress);
                    $('#barAreaInput').val(resolvedAddress);
                    currentAreaFilter = resolvedAddress;

                    localStorage.setItem('userLocation', JSON.stringify({
                        lat: userLat,
                        lng: userLng,
                        name: resolvedAddress,
                        address: resolvedAddress
                    }));

                    Swal.fire({
                        icon: 'success',
                        title: 'Đã xác định vị trí của bạn!',
                        html: `Vị trí hiện tại:<br><strong class="text-success fs-6">${resolvedAddress}</strong><br><small class="text-muted mt-2 d-inline-block">Danh sách sân đã tự động sắp xếp theo khoảng cách gần bạn nhất.</small>`,
                        timer: 3000,
                        showConfirmButton: false
                    });
                    loadVenuesFromServer();
                },
                function () {
                    $('#gpsListBtnText').text('Định vị GPS vị trí của bạn');
                    Swal.fire({
                        icon: 'info',
                        title: 'Chưa lấy được GPS',
                        text: 'Trình duyệt chưa được cấp quyền vị trí. Bạn có thể chọn nhanh khu vực ở danh sách bên dưới.'
                    });
                },
                { timeout: 8000, maximumAge: 60000, enableHighAccuracy: true }
            );
        }
    }"""

if old_gps_dss in dss_text:
    dss_text = dss_text.replace(old_gps_dss, new_gps_dss)
    print("Updated requestGpsOnList in danh-sach-san.html")
else:
    print("Warning: old_gps_dss not found exactly")

with open(path_dss, "w", encoding="utf-8") as f:
    f.write(dss_text)

print(f"Saved {path_dss}!")
