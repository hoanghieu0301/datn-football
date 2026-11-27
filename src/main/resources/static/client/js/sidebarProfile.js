$(document).ready(function () {

    const content = $('#contentProfile');

    showCustomerDetails();

    $("#profileCustomer").click(function (event) {
        event.preventDefault();
        showCustomerDetails();
    });

    $("#changerPass").click(function (event) {
        event.preventDefault();
        showCustomerChangerPass();
    });

    $("#customerAddress").click(function (event) {
        event.preventDefault();
        showCustomerAddress();
    });

    async function loadCustomer() {
        const response = await fetch('/customer/get-customer');
        if (!response.ok) {
            throw new Error('Network response was not ok');
        }
        return await response.json();
    }

    async function loadCustomerAddressByEmail(email) {
        const response = await fetch(`/dia-chi/email/${email}`);
        if (!response.ok) {
            throw new Error('Network response was not ok');
        }
        return await response.json();
    }

    async function showCustomerAddress() {
        try {
            let response = await loadCustomer();
            let email = response.response.email;

            // Gọi API để lấy danh sách địa chỉ theo email
            let addressResponse = await loadCustomerAddressByEmail(email);

            // Hiển thị danh sách địa chỉ
            htmlAddressCustomer(addressResponse, email); // Truyền email vào hàm hiển thị
        } catch (error) {
            console.error("Lỗi khi tải địa chỉ khách hàng:", error);
            $('#content').html('<p>Không thể tải dữ liệu địa chỉ.</p>');
        }
    }

    function htmlAddressCustomer(addresses, email) {
        const addressContainer = $('#contentProfile');

        // Xóa nội dung hiện tại của container
        addressContainer.html('');

        // Tạo phần tiêu đề và nút thêm (chỉ một lần)
        const headerHtml = `
        <div class="d-flex justify-content-between align-items-center mb-3">
            <h4 class="card-title mb-0">Sổ địa chỉ của tôi</h4>
            <button class="btn btn-primary add-address d-inline-flex align-items-center gap-1">
                 <i class="fe fe-plus"></i> Thêm địa chỉ mới
            </button>
        </div>
        <hr class="my-3">
    `;
        addressContainer.append(headerHtml); // Giữ tiêu đề ở trên cùng

        // Kiểm tra nếu không có địa chỉ nào
        if (!addresses || addresses.length === 0) {
            addressContainer.append('<p class="text-center text-muted py-4"><i class="bi bi-geo-alt fs-3 d-block mb-1"></i>Chưa có địa chỉ nào được lưu.</p>');
        } else {
            // Đảo ngược mảng địa chỉ để hiển thị theo thứ tự mong muốn
            const reversedAddresses = addresses.reverse();

            // Duyệt qua danh sách địa chỉ đã đảo ngược và tạo phần hiển thị cho mỗi địa chỉ
            reversedAddresses.forEach(address => {
                let cityName = address.thanhPho || '';
                const foundCity = dataCache.find(c => c.code == address.thanhPho || c.name === address.thanhPho);
                if (foundCity) cityName = foundCity.name;

                const wardName = address.phuongXa || '';

                const parts = [
                    address.diaChiCuThe,
                    wardName,
                    cityName
                ].filter(Boolean);

                const addressHtml = `
                <div class="card mb-3 p-3 shadow-none border" style="border-radius: 12px; border-color: #edf2f7 !important;">
                    <div class="d-flex justify-content-between align-items-start">
                        <div>
                            <h5 class="mb-1 font-weight-bold text-dark fs-6">${address.diaChiCuThe}</h5>
                            <p class="mb-0 text-muted small"><i class="bi bi-geo-alt me-1 text-danger"></i>${parts.join(', ')}</p>
                            ${address.ghiChu ? `<small class="text-secondary d-block mt-1">Ghi chú: ${address.ghiChu}</small>` : ''}
                        </div>
                        <div class="d-flex gap-2">
                            <button class="btn btn-sm btn-outline-secondary update-address" data-id="${address.id}" data-email="${email}">
                                <i class="fe fe-edit-2 me-1"></i>Cập nhật
                            </button>
                            <button class="btn btn-sm btn-outline-danger delete-address" data-id="${address.id}" data-email="${email}">
                                <i class="fe fe-trash me-1"></i>Xóa
                            </button>
                        </div>
                    </div>
                </div>
            `;
                addressContainer.append(addressHtml); // Thêm từng địa chỉ vào container
            });
        }

        // Gán sự kiện cho nút thêm địa chỉ
        $('.add-address').off('click').on('click', function (event) {
            event.preventDefault();
            addAddress(email); // Truyền email vào đây
        });

        // Gán sự kiện cho các nút cập nhật và xóa
        $('.update-address').click(function (event) {
            event.preventDefault();
            const addressId = $(this).data('id');
            const email = $(this).data('email');
            updateAddress(addressId, email);
        });

        $('.delete-address').click(function (event) {
            event.preventDefault();
            const addressId = $(this).closest('.list-group-item').find('.update-address').data('id');
            const email = $(this).closest('.list-group-item').find('.update-address').data('email');
            deleteAddress(addressId, email); // Gọi hàm xóa
        });
    }
    let dataCache = []; // Biến lưu trữ dữ liệu tỉnh thành
    let cachedWardsMap = {}; // Lưu danh sách xã/phường theo mã tỉnh

    // Tải dữ liệu hành chính 2 cấp (Tỉnh / Xã)
    async function fetchData() {
        try {
            const response = await axios.get("https://provinces.open-api.vn/api/v2/p/");
            dataCache = response.data || [];
            renderCity(dataCache);
        } catch (error) {
            console.error("Lỗi khi tải dữ liệu tỉnh thành:", error);
            dataCache = [
                { code: 1, name: "Thành phố Hà Nội" },
                { code: 79, name: "Thành phố Hồ Chí Minh" },
                { code: 48, name: "Thành phố Đà Nẵng" },
                { code: 31, name: "Thành phố Hải Phòng" },
                { code: 92, name: "Thành phố Cần Thơ" }
            ];
            renderCity(dataCache);
        }
    }

    // Hàm render tỉnh/thành phố
    function renderCity(data) {
        const citis = document.getElementById("city");
        if (!citis) return;
        citis.innerHTML = "<option value='' disabled selected>-- Chọn Tỉnh / Thành phố --</option>";
        data.forEach(city => {
            const opt = document.createElement('option');
            opt.value = city.code;
            opt.text = city.name;
            opt.dataset.name = city.name;
            opt.dataset.code = city.code;
            citis.appendChild(opt);
        });
    }

    // Tải xã/phường theo mã tỉnh (mô hình 2 cấp mới)
    async function loadWardsForCity(cityCode, selectedWardValue) {
        const wardSelect = document.getElementById("ward");
        if (!wardSelect) return;
        wardSelect.innerHTML = "<option value='' disabled selected>-- Đang tải phường / xã --</option>";
        wardSelect.disabled = true;

        if (!cityCode) {
            wardSelect.innerHTML = "<option value='' disabled selected>-- Chọn Phường / Xã --</option>";
            return;
        }

        let wards = cachedWardsMap[cityCode];
        if (!wards) {
            try {
                const res = await axios.get(`https://provinces.open-api.vn/api/v2/p/${cityCode}?depth=2`);
                wards = (res.data && res.data.wards) ? res.data.wards : [];
                cachedWardsMap[cityCode] = wards;
            } catch (e) {
                console.error("Lỗi khi tải xã/phường:", e);
                wardSelect.innerHTML = "<option value='' disabled selected>-- Không thể tải Phường / Xã --</option>";
                return;
            }
        }

        wardSelect.innerHTML = "<option value='' disabled selected>-- Chọn Phường / Xã --</option>";
        wards.forEach(w => {
            const opt = document.createElement('option');
            opt.value = w.name;
            opt.text = w.name;
            opt.dataset.name = w.name;
            opt.dataset.code = w.code;
            if (selectedWardValue && (selectedWardValue === w.name || selectedWardValue == w.code)) {
                opt.selected = true;
            }
            wardSelect.appendChild(opt);
        });
        wardSelect.disabled = false;
    }

    $(document).ready(function () {
        // Khi chọn tỉnh/thành, tải trực tiếp xã/phường
        $('#city').on('change', function () {
            const cityCode = this.value;
            loadWardsForCity(cityCode);
        });

        fetchData();
    });

    async function addAddress(email) {
        const specificAddressInput = document.getElementById("specificAddress");
        const ghiChuInput = document.getElementById("ghiChu");
        const citySelect = document.getElementById("city");
        const wardSelect = document.getElementById("ward");

        specificAddressInput.value = '';
        ghiChuInput.value = '';
        citySelect.value = '';
        if (wardSelect) {
            wardSelect.innerHTML = "<option value='' disabled selected>-- Chọn Phường / Xã --</option>";
            wardSelect.disabled = true;
        }

        const clearErrors = () => {
            [specificAddressInput, citySelect, wardSelect].forEach(input => {
                if (!input) return;
                input.classList.remove("is-invalid");
                const errorElement = input.nextElementSibling;
                if (errorElement && errorElement.classList.contains("invalid-feedback")) {
                    errorElement.remove();
                }
            });
        };

        const showError = (input, message) => {
            input.classList.add("is-invalid");
            if (!input.nextElementSibling || !input.nextElementSibling.classList.contains("invalid-feedback")) {
                input.insertAdjacentHTML("afterend", `<div class="invalid-feedback">${message}</div>`);
            }
        };

        const validateInputs = () => {
            clearErrors();
            let isValid = true;

            if (!specificAddressInput.value.trim()) {
                showError(specificAddressInput, "Địa chỉ cụ thể không được để trống.");
                isValid = false;
            }
            if (!citySelect.value) {
                showError(citySelect, "Vui lòng chọn Tỉnh/Thành phố.");
                isValid = false;
            }
            if (!wardSelect.value) {
                showError(wardSelect, "Vui lòng chọn Phường/Xã.");
                isValid = false;
            }

            return isValid;
        };

        $('#addressModalLabel').text('Thêm địa chỉ mới');
        $('#addressModal').modal('show');

        $('#saveAddressButton').off('click').on('click', async function () {
            if (!validateInputs()) return;

            const cityName = citySelect.options[citySelect.selectedIndex].text;
            const wardName = wardSelect.options[wardSelect.selectedIndex].text;

            const newAddressData = {
                diaChiCuThe: specificAddressInput.value.trim(),
                thanhPho: cityName,
                quanHuyen: '',
                phuongXa: wardName,
                ghiChu: ghiChuInput.value.trim(),
            };

            try {
                await axios.post(`/dia-chi/add/${encodeURIComponent(email)}`, newAddressData);

                Swal.fire({
                    icon: 'success',
                    title: 'Thành công',
                    text: 'Địa chỉ đã được thêm thành công!',
                });

                $('#addressModal').modal('hide');
                showCustomerAddress();
            } catch (error) {
                console.error("Lỗi khi thêm địa chỉ:", error);
                Swal.fire({
                    icon: 'error',
                    title: 'Lỗi',
                    text: error.response?.data?.message || "Đã xảy ra lỗi, vui lòng thử lại.",
                });
            }
        });
    }

    async function updateAddress(addressId, email) {
        try {
            const response = await axios.get(`/dia-chi/find/${email}/${addressId}`);
            const address = response.data;
            if (!address) return;

            const specificAddressInput = document.getElementById("specificAddress");
            const ghiChuInput = document.getElementById("ghiChu");
            const citySelect = document.getElementById("city");
            const wardSelect = document.getElementById("ward");

            specificAddressInput.value = address.diaChiCuThe || '';
            ghiChuInput.value = address.ghiChu || '';

            // Match province by code or name
            let matchedCity = dataCache.find(c => c.code == address.thanhPho || c.name === address.thanhPho);
            if (!matchedCity && address.thanhPho) {
                const cleanT = address.thanhPho.toLowerCase().replace(/thành phố |tỉnh /g, '').trim();
                matchedCity = dataCache.find(c => c.name.toLowerCase().includes(cleanT));
            }

            if (matchedCity) {
                citySelect.value = matchedCity.code;
                await loadWardsForCity(matchedCity.code, address.phuongXa);
            } else {
                citySelect.value = '';
                if (wardSelect) {
                    wardSelect.innerHTML = "<option value='' disabled selected>-- Chọn Phường / Xã --</option>";
                    wardSelect.disabled = true;
                }
            }

            const clearErrors = () => {
                [specificAddressInput, citySelect, wardSelect].forEach(input => {
                    if (!input) return;
                    input.classList.remove("is-invalid");
                    const errorElement = input.nextElementSibling;
                    if (errorElement && errorElement.classList.contains("invalid-feedback")) {
                        errorElement.remove();
                    }
                });
            };

            const showError = (input, message) => {
                input.classList.add("is-invalid");
                if (!input.nextElementSibling || !input.nextElementSibling.classList.contains("invalid-feedback")) {
                    input.insertAdjacentHTML("afterend", `<div class="invalid-feedback">${message}</div>`);
                }
            };

            const validateInputs = () => {
                clearErrors();
                let isValid = true;

                if (!specificAddressInput.value.trim()) {
                    showError(specificAddressInput, "Địa chỉ cụ thể không được để trống.");
                    isValid = false;
                }
                if (!citySelect.value) {
                    showError(citySelect, "Vui lòng chọn Tỉnh/Thành phố.");
                    isValid = false;
                }
                if (!wardSelect.value) {
                    showError(wardSelect, "Vui lòng chọn Phường/Xã.");
                    isValid = false;
                }

                return isValid;
            };

            $('#addressModalLabel').text('Cập nhật địa chỉ');
            $('#addressModal').modal('show');

            $('#saveAddressButton').off('click').on('click', async function () {
                if (!validateInputs()) return;

                const cityName = citySelect.options[citySelect.selectedIndex].text;
                const wardName = wardSelect.options[wardSelect.selectedIndex].text;

                const updatedAddressData = {
                    diaChiCuThe: specificAddressInput.value.trim(),
                    ghiChu: ghiChuInput.value.trim(),
                    thanhPho: cityName,
                    quanHuyen: '',
                    phuongXa: wardName,
                };

                try {
                    await axios.put(`/dia-chi/update/${email}/${addressId}`, updatedAddressData);

                    Swal.fire({
                        icon: 'success',
                        title: 'Thành công',
                        text: 'Địa chỉ đã được cập nhật thành công!',
                    });

                    $('#addressModal').modal('hide');
                    showCustomerAddress();
                } catch (error) {
                    console.error("Lỗi khi cập nhật địa chỉ:", error);
                    Swal.fire({
                        icon: 'error',
                        title: 'Lỗi',
                        text: error.response?.data?.message || "Không thể cập nhật địa chỉ. Vui lòng thử lại.",
                    });
                }
            });
        } catch (error) {
            console.error("Lỗi khi lấy thông tin địa chỉ:", error);
            Swal.fire({
                icon: 'error',
                title: 'Lỗi',
                text: "Không thể tải dữ liệu địa chỉ để cập nhật.",
            });
        }
    }


    function deleteAddress(id, email) {
        Swal.fire({
            title: 'Xác nhận',
            text: 'Bạn chắc chắn muốn xóa địa chỉ này không?',
            icon: 'question',
            showCancelButton: true,
            confirmButtonText: 'Yes',
            cancelButtonText: 'Cancel',
            reverseButtons: true
        }).then((result) => {
            if (result.isConfirmed) {
                const url = `/dia-chi/delete/${encodeURIComponent(email)}/${id}`;

                // Thực hiện yêu cầu DELETE
                fetch(url, {
                    method: 'GET', // Sửa thành phương thức DELETE
                    headers: {
                        'Content-Type': 'application/json' // Đặt Content-Type nếu cần thiết
                    }
                })
                    .then(response => {
                        if (!response.ok) {
                            throw new Error('Có lỗi xảy ra khi xóa địa chỉ');
                        }
                        return response.json(); // Chuyển đổi phản hồi thành JSON
                    })
                    .then(data => {
                        // Hiển thị thông báo thành công và cập nhật giao diện
                        console.log('Địa chỉ đã được xóa:', data);
                        Swal.fire({
                            icon: 'success',
                            title: 'Thành công',
                            text: 'Địa chỉ đã được xóa thành công!',
                        });
                        showCustomerAddress(); // Gọi lại hàm để cập nhật danh sách địa chỉ
                    })
                    .catch(error => {
                        console.error('Lỗi:', error);
                        Swal.fire({
                            icon: 'error',
                            title: 'Lỗi',
                            text: error.message,
                        });
                    });
            } else {
                Swal.fire({
                    icon: 'info',
                    title: 'Đã hủy',
                    text: 'Địa chỉ không bị xóa.',
                });
            }
        });
    }


    async function showCustomerDetails() {
        try {
            let response = await loadCustomer(); // Gọi hàm để lấy dữ liệu
            htmlDetaisCustomer(response.response)
        } catch (error) {
        }
    }

    function htmlDetaisCustomer(customer) {
        content.html(''); // Đảm bảo rằng `content` đã có sẵn
        if (!customer) {
            content.html('<p class="text-center text-danger">Không tìm thấy thông tin khách hàng.</p>');
            return;
        }

        const hiddenPhone = customer.soDienThoai ? `********${customer.soDienThoai.slice(-2)}` : 'Không có số điện thoại';
        const hoVaTenValue = customer.hoVaTen || 'Chưa có tên'; // Hiển thị "Chưa có tên" nếu không có dữ liệu
        const emailValue = customer.email || 'Chưa có email';
        let actualPhone = customer.soDienThoai || ''; // Lưu tạm số điện thoại thật để lưu sau

        let buttonLabel = actualPhone ? "Đổi" : "Thêm"; // Tùy chỉnh nút theo trạng thái số điện thoại

        let html = `
    <div class="card-body p-0">
        <h4 class="card-title mb-4">Thông tin tài khoản</h4>
        <div class="form-group mb-3">
            <label for="email" class="form-label">Email tài khoản:</label>
            <input type="text" class="form-control" id="email" value="${emailValue}" readonly style="background-color: #f8fafc;" />
        </div>
        <div class="form-group mb-3">
            <label for="hoVaTen" class="form-label">Họ và tên:</label>
            <input type="text" class="form-control" id="hoVaTen" value="${hoVaTenValue}" placeholder="Nhập họ và tên" />
            <div class="invalid-feedback">Họ tên không được để trống</div>
        </div>
        <div class="form-group mb-3">
            <label class="form-label">Số điện thoại:</label>
            <div class="input-group">
                <input type="text" class="form-control" id="soDienThoai" value="${hiddenPhone}" readonly style="background-color: #f8fafc;" />
                <button id="changePhoneButton" class="btn btn-outline-secondary" type="button">${buttonLabel}</button>
            </div>
        </div>
        <div class="form-group mb-4">
            <label class="form-label d-block">Giới tính:</label>
            <div class="form-check form-check-inline">
                <input class="form-check-input" type="radio" name="gioiTinh" id="male" value="true" ${customer.gioiTinh ? 'checked' : ''}>
                <label class="form-check-label" for="male">Nam</label>
            </div>
            <div class="form-check form-check-inline">
                <input class="form-check-input" type="radio" name="gioiTinh" id="female" value="false" ${!customer.gioiTinh ? 'checked' : ''}>
                <label class="form-check-label" for="female">Nữ</label>
            </div>
        </div>
        <button id="saveCustomerButton" class="btn btn-success px-4 py-2">
            <i class="fe fe-save me-1"></i> Lưu thay đổi
        </button>
    </div>`;
        content.html(html); // Hiển thị nội dung vào DOM

        // Đặt màu nhạt cho "Chưa có tên" nếu giá trị là mặc định
        const hoVaTenInput = $('#hoVaTen');
        if (hoVaTenInput.val() === 'Chưa có tên') {
            hoVaTenInput.css('color', '#6c757d'); // Màu nhạt Bootstrap
        }

        // Khi người dùng nhấp vào input, xóa màu nhạt nếu là giá trị mặc định
        hoVaTenInput.focus(function () {
            if ($(this).val() === 'Chưa có tên') {
                $(this).val('').css('color', '#000'); // Đặt màu đen khi nhập
            }
        });

        // Khi người dùng rời khỏi input mà không nhập gì, đặt lại giá trị mặc định
        hoVaTenInput.blur(function () {
            if ($(this).val().trim() === '') {
                $(this).val('Chưa có tên').css('color', '#6c757d');
            }
        });
        $('#saveCustomerButton').click(function () {
            const hoVaTen = $('#hoVaTen').val().trim();

            // Reset trạng thái is-invalid
            $('#hoVaTen').removeClass('is-invalid');

            if (hoVaTen === 'Chưa có tên' || hoVaTen === '') {
                $('#hoVaTen').addClass('is-invalid');
                $('.invalid-feedback').text('Họ tên không được để trống');
                return;
            }

            if (!validateName(hoVaTen)) {
                $('#hoVaTen').addClass('is-invalid');
                $('.invalid-feedback').text('Họ và tên không được chứa ký tự đặc biệt hoặc số');
                return;
            }

            saveCustomerDetails();
        });
        // Gán sự kiện click cho nút Change/Thêm Phone
        $('#changePhoneButton').click(function () {
            if (!actualPhone) {
                // Trường hợp thêm số mới
                openPhoneInputModal("Thêm số điện thoại", "Vui lòng nhập số điện thoại mới");
            } else {
                // Trường hợp đổi số điện thoại
                Swal.fire({
                    title: 'Xác nhận số điện thoại',
                    input: 'text',
                    inputLabel: 'Nhập số điện thoại hiện tại của bạn',
                    inputPlaceholder: hiddenPhone,
                    showCancelButton: true,
                    confirmButtonText: 'Xác nhận',
                    cancelButtonText: 'Hủy',
                    inputValidator: (value) => {
                        if (value !== actualPhone) {
                            return 'Số điện thoại không khớp!';
                        }
                        return null;
                    }
                }).then((result) => {
                    if (result.isConfirmed) {
                        openPhoneInputModal("Nhập số điện thoại mới", "Vui lòng nhập số điện thoại mới");
                    }
                });
            }
        });

        // Hàm mở modal nhập số điện thoại
        function openPhoneInputModal(title, label) {
            Swal.fire({
                title: title,
                input: 'text',
                inputLabel: label,
                showCancelButton: true,
                confirmButtonText: 'Lưu',
                cancelButtonText: 'Hủy',
                inputValidator: (newPhone) => {
                    if (!newPhone) {
                        return 'Vui lòng nhập số điện thoại!';
                    } else if (!validateVietnamesePhone(newPhone)) {
                        return 'Số điện thoại không đúng định dạng của Việt Nam!';
                    }
                    return null;
                }
            }).then((newPhoneResult) => {
                if (newPhoneResult.isConfirmed) {
                    const newPhone = newPhoneResult.value;

                    // Kiểm tra trùng số điện thoại
                    checkDuplicatePhone(newPhone)
                        .then((isDuplicate) => {
                            if (isDuplicate) {
                                Swal.fire({
                                    title: 'Lỗi!',
                                    text: 'Số điện thoại đã tồn tại. Vui lòng nhập số khác.',
                                    icon: 'error',
                                    confirmButtonText: 'OK'
                                }).then(() => {
                                    // Gọi lại hàm mở form nhập số mới
                                    openPhoneInputModal(title, label);
                                });
                            } else {
                                actualPhone = newPhone;
                                $('#soDienThoai').val(actualPhone);
                                saveCustomerDetails();
                            }
                        })
                        .catch((error) => {
                            console.error('Error checking phone:', error);
                            Swal.fire({
                                title: 'Lỗi!',
                                text: 'Có lỗi xảy ra khi kiểm tra số điện thoại.',
                                icon: 'error',
                                confirmButtonText: 'OK'
                            });
                        });
                }
            });
        }

        // Hàm kiểm tra trùng số điện thoại
        function checkDuplicatePhone(phone) {
            return fetch(`/quan-ly-khach-hang/kiem-tra-so-dien-thoai?soDienThoai=${encodeURIComponent(phone)}`)
                .then(response => {
                    if (!response.ok) {
                        throw new Error('Failed to check phone');
                    }
                    return response.json();
                })
                .then(data => {
                    return data; // Trả về giá trị boolean
                });
        }

        // Hàm validate số điện thoại
        function validateVietnamesePhone(phone) {
            const phoneRegex = /^(0[3|5|7|8|9])+([0-9]{8})$/;
            return phoneRegex.test(phone);
        }
        function validateName(name) {
            const nameRegex = /^[a-zA-ZÀ-Ỹà-ỹ\s]+$/;
            return nameRegex.test(name);
        }
        // Hàm lưu thông tin khách hàng
        function saveCustomerDetails() {
            const email = $('#email').val();
            const hoVaTen = $('#hoVaTen').val();
            const gioiTinh = $('input[name="gioiTinh"]:checked').val() === 'true';

            const customerData = {
                hoVaTen: hoVaTen,
                gioiTinh: gioiTinh,
                soDienThoai: actualPhone,
            };

            $.ajax({
                url: `/khach-hang/update/${encodeURIComponent(email)}`,
                type: 'PUT',
                contentType: 'application/json',
                data: JSON.stringify(customerData),
                success: function (response) {
                    Swal.fire({
                        title: 'Thành công!',
                        text: 'Thông tin khách hàng đã được cập nhật thành công!',
                        icon: 'success',
                        confirmButtonText: 'OK'
                    }).then(() => {
                        htmlDetaisCustomer(response);
                    });
                },
                error: function (xhr, status, error) {
                    Swal.fire({
                        title: 'Lỗi!',
                        text: 'Có lỗi xảy ra khi cập nhật thông tin: ' + error,
                        icon: 'error',
                        confirmButtonText: 'OK'
                    });
                }
            });
        }
    }

    async function showCustomerChangerPass() {
        try {
            let response = await loadCustomer(); // Gọi hàm để lấy dữ liệu
            htmlCustomerChangerPass(response.response)
        } catch (error) {
        }

    }

    function htmlCustomerChangerPass(customer) {
        content.html(''); // Xóa nội dung cũ

        // Kiểm tra xem khách hàng có thông tin hợp lệ không
        if (!customer || !customer.email) {
            content.html('<p class="text-danger text-center">Không tìm thấy thông tin khách hàng hợp lệ.</p>');
            return;
        }

        // Nội dung đổi mật khẩu
        let html = `
        <div class="card-body p-0">
            <h4 class="card-title mb-2">Đổi mật khẩu tài khoản</h4>
            <p class="text-muted small mb-4">Để đảm bảo an toàn, vui lòng nhập mật khẩu hiện tại trước khi tạo mật khẩu mới.</p>
            
            <!-- Form nhập mật khẩu cũ -->
            <div id="changePasswordForm">
                <div class="form-group mb-3" style="max-width: 480px;">
                    <label for="oldPassword" class="form-label">Mật khẩu hiện tại:</label>
                    <input type="password" id="oldPassword" class="form-control" placeholder="Nhập mật khẩu hiện tại" required>
                </div>
                <button id="verifyOldPassword" class="btn btn-primary px-4">Xác nhận mật khẩu</button>
            </div>

            <!-- Form mật khẩu mới và xác nhận mật khẩu, ẩn mặc định -->
            <div id="newPasswordForm" style="display: none; max-width: 480px;">
                <div class="form-group mb-3">
                    <label for="newPassword" class="form-label">Mật khẩu mới:</label>
                    <input type="password" id="newPassword" class="form-control" placeholder="Nhập mật khẩu mới (6-15 ký tự)" required>
                </div>
                <div class="form-group mb-4">
                    <label for="confirmPassword" class="form-label">Xác nhận mật khẩu mới:</label>
                    <input type="password" id="confirmPassword" class="form-control" placeholder="Nhập lại mật khẩu mới" required>
                </div>
                <button id="submitNewPassword" class="btn btn-success px-4 py-2">
                    <i class="fe fe-check me-1"></i> Cập Nhật Mật Khẩu
                </button>
            </div>
        </div>
    `;

        content.html(html);

        // Xác nhận mật khẩu cũ
        $('#verifyOldPassword').on('click', function () {
            let oldPasswordInput = $('#oldPassword');
            let oldPassword = oldPasswordInput.val();

            // Reset trạng thái lỗi trước đó
            oldPasswordInput.removeClass('is-invalid');
            const invalidFeedback = oldPasswordInput.next('.invalid-feedback');
            if (invalidFeedback.length) {
                invalidFeedback.remove();
            }

            // Kiểm tra nếu người dùng chưa nhập mật khẩu
            if (!oldPassword) {
                oldPasswordInput.addClass('is-invalid'); // Đánh dấu input là không hợp lệ
                oldPasswordInput.after('<div class="invalid-feedback">Vui lòng nhập mật khẩu hiện tại.</div>'); // Hiển thị thông báo lỗi
                return; // Dừng xử lý nếu không có mật khẩu
            }

            let formData = {
                username: customer.email,
                password: oldPassword
            };

            $.ajax({
                url: '/api/auth/sign-in',
                type: 'POST',
                contentType: 'application/json',
                data: JSON.stringify(formData),
                success: function () {
                    $('#changePasswordForm').hide();
                    $('#newPasswordForm').show();
                },
                error: function (xhr) {
                    oldPasswordInput.addClass('is-invalid'); // Đánh dấu input mật khẩu cũ
                    Swal.fire({
                        title: 'Lỗi!',
                        text: 'Mật khẩu hiện tại không chính xác.',
                        icon: 'error',
                        confirmButtonText: 'OK'
                    });
                    // Xóa giá trị của mật khẩu cũ để người dùng nhập lại
                    oldPasswordInput.val('');
                }
            });
        });


        // Gửi mật khẩu mới
        $('#submitNewPassword').on('click', function () {
            let newPassword = $('#newPassword').val();
            let confirmPassword = $('#confirmPassword').val();

            // Hàm kiểm tra tính hợp lệ của mật khẩu
            function isPasswordValid(password) {
                const minLength = 6;
                const maxLength = 15;
                return password.length >= minLength && password.length <= maxLength;
            }

            // Reset thông báo lỗi
            $('.invalid-feedback').remove();
            $('#newPassword').removeClass('is-invalid');
            $('#confirmPassword').removeClass('is-invalid');

            if (!isPasswordValid(newPassword)) {
                $('#newPassword').addClass('is-invalid');
                $('#newPassword').after('<div class="invalid-feedback">Mật khẩu phải từ 6-15 ký tự.</div>');
                return;
            }

            // Kiểm tra mật khẩu xác nhận
            if (newPassword !== confirmPassword) {
                $('#confirmPassword').addClass('is-invalid');
                $('#confirmPassword').after('<div class="invalid-feedback">Mật khẩu mới và xác nhận không khớp.</div>');
                return;
            }

            // Gửi yêu cầu đổi mật khẩu nếu hợp lệ
            $.ajax({
                url: '/api/auth/change-pass',
                type: 'PUT',
                contentType: 'application/json',
                data: JSON.stringify({ password: newPassword }),
                success: function () {
                    Swal.fire({
                        title: 'Thành công!',
                        text: 'Mật khẩu đã được thay đổi thành công!',
                        icon: 'success',
                        confirmButtonText: 'OK'
                    }).then(() => {
                        window.location.reload();
                    });
                },
                error: function (xhr) {
                    console.log("Password change error:", xhr.responseText);
                    Swal.fire({
                        title: 'Lỗi!',
                        text: 'Đã xảy ra lỗi, vui lòng thử lại.',
                        icon: 'error',
                        confirmButtonText: 'OK'
                    });
                }
            });
        });
    }

});

