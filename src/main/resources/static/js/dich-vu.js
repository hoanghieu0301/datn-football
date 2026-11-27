// Quản lý Dịch vụ (Đồ thuê & Nước uống) - LockPitch

let currentServiceType = 'do_thue';
let currentSearchQuery = '';
let currentStatusFilter = '';
let currentVenueFilter = null;
let allVenuesList = [];
let currentEmployeeVenue = null;
const pageSize = 10;

// Khởi chạy khi tài liệu sẵn sàng
document.addEventListener('DOMContentLoaded', async function () {
    showLoading();
    await checkEmployeeVenueDichVu();
    await loadVenuesForFilter();
    currentServiceType = 'do_thue';
    await loadData(currentServiceType, 0);
    hideLoading();
});

// Kiểm tra quyền nhân viên theo cơ sở
async function checkEmployeeVenueDichVu() {
    try {
        const res = await fetch('/nhan-vien/get-nv');
        if (res.ok) {
            const nv = await res.json();
            if (nv && nv.idVenue) {
                currentEmployeeVenue = nv;
                currentVenueFilter = nv.idVenue;
                const btn = document.getElementById('venueFilterButton');
                if (btn) {
                    btn.innerHTML = `<span><i class="fe fe-map-pin mr-1 text-success"></i> ${nv.tenVenue}</span>`;
                    btn.disabled = true;
                    btn.classList.remove('dropdown-toggle');
                    btn.title = 'Cơ sở phân công: ' + nv.tenVenue;
                }
                const dropdown = document.getElementById('venueFilterDropdown');
                if (dropdown) {
                    dropdown.innerHTML = `<span class="dropdown-item active font-weight-bold">${nv.tenVenue}</span>`;
                }
            }
        }
    } catch (e) {
        console.warn('Cannot fetch employee info for venue isolation:', e);
    }
}

// Tải danh sách tất cả cơ sở cho bộ lọc quản trị viên
async function loadVenuesForFilter() {
    if (currentEmployeeVenue && currentEmployeeVenue.idVenue) return;
    try {
        const resp = await fetch('http://localhost:8080/api/venues');
        if (resp.ok) {
            const venues = await resp.json();
            window.allVenuesList = Array.isArray(venues) ? venues : (venues._embedded ? venues._embedded.venues : []);
            const dropdown = document.getElementById('venueFilterDropdown');
            if (dropdown) {
                dropdown.innerHTML = `<a class="dropdown-item font-weight-bold" href="javascript:void(0)" onclick="setVenueFilterDV(null, 'Tất cả cơ sở')">Tất cả cơ sở</a>`;
                (window.allVenuesList || []).forEach(v => {
                    dropdown.innerHTML += `<a class="dropdown-item" href="javascript:void(0)" onclick="setVenueFilterDV(${v.id}, '${v.name}')">${v.name}</a>`;
                });
            }
        }
    } catch (e) {
        console.error('Error loading venues:', e);
    }
}

// Thiết lập bộ lọc cơ sở
function setVenueFilterDV(venueId, venueName) {
    if (currentEmployeeVenue && currentEmployeeVenue.idVenue) return;
    currentVenueFilter = venueId;
    const btn = document.getElementById('venueFilterButton');
    if (btn) {
        btn.innerHTML = `<span><i class="fe fe-map-pin mr-1 text-success"></i> ${venueName}</span>`;
    }
    loadData(currentServiceType, 0);
}

// Thiết lập bộ lọc trạng thái
function setStatusFilterDV(status) {
    currentStatusFilter = status;
    const btn = document.getElementById('statusFilterButton');
    if (btn) {
        const text = status ? (status === 'Còn' ? 'Còn' : 'Hết') : 'Trạng thái';
        btn.innerHTML = `<span>${text}</span>`;
    }
    loadData(currentServiceType, 0);
}

// Tìm kiếm dịch vụ theo tên
function searchDV(query) {
    currentSearchQuery = query ? query.trim() : '';
    loadData(currentServiceType, 0);
}

// Đặt lại toàn bộ bộ lọc
function resetFilters() {
    $('#search').val('');
    currentSearchQuery = '';
    currentStatusFilter = '';
    const statusBtn = document.getElementById('statusFilterButton');
    if (statusBtn) statusBtn.innerHTML = `<span>Trạng thái</span>`;

    if (!currentEmployeeVenue) {
        currentVenueFilter = null;
        const venueBtn = document.getElementById('venueFilterButton');
        if (venueBtn) venueBtn.innerHTML = `<span><i class="fe fe-map-pin mr-1 text-success"></i> Tất cả cơ sở</span>`;
    }
    loadData(currentServiceType, 0);
}

// Chuyển đổi tab Đồ thuê / Nước uống
function changeTab(serviceType) {
    currentServiceType = serviceType;
    loadData(serviceType, 0);
}

// Tải dữ liệu dịch vụ từ máy chủ
async function loadData(serviceType, page = 0) {
    showLoading();
    currentServiceType = serviceType;
    let apiUrl = `http://localhost:8080/${currentServiceType}/search-and-filter?page=${page}&size=${pageSize}`;

    if (currentSearchQuery) apiUrl += `&keyword=${encodeURIComponent(currentSearchQuery)}`;
    if (currentStatusFilter) apiUrl += `&trangThai=${encodeURIComponent(currentStatusFilter)}`;
    if (currentVenueFilter) apiUrl += `&venueId=${encodeURIComponent(currentVenueFilter)}`;

    try {
        const response = await fetch(apiUrl);
        if (response.ok) {
            const data = await response.json();
            const items = data.content || [];
            renderTable(items, page, pageSize);
            updatePagination(data.totalElements || items.length, page, pageSize);
        } else {
            renderTable([], page, pageSize);
            updatePagination(0, page, pageSize);
        }
    } catch (e) {
        console.error('Error fetching data:', e);
        renderTable([], page, pageSize);
        updatePagination(0, page, pageSize);
    } finally {
        hideLoading();
    }
}

// Hiển thị danh sách dịch vụ vào bảng
function renderTable(items, page, size) {
    const tableId = currentServiceType === 'do_thue' ? 'tableBodyDoThue' : 'tableBodyNuocUong';
    const tbody = document.getElementById(tableId);
    if (!tbody) return;

    if (!items || items.length === 0) {
        tbody.innerHTML = `
            <tr>
                <td colspan="8" class="text-center py-5 text-muted font-italic">
                    <i class="fe fe-inbox d-block mb-2" style="font-size: 32px; color: #cbd5e1;"></i>
                    Không tìm thấy dịch vụ nào phù hợp với bộ lọc hiện tại.
                </td>
            </tr>
        `;
        return;
    }

    let rowsHtml = '';
    items.forEach((item, index) => {
        const stt = index + 1 + page * size;
        const name = item.tenDoThue || item.tenNuocUong || 'Chưa đặt tên';
        const price = item.donGias ? Number(item.donGias).toLocaleString('vi-VN') + ' đ' : '0 đ';
        const qty = item.soLuongs != null ? item.soLuongs : 0;
        const venueName = item.tenVenue || 'Toàn hệ thống';
        const isAvailable = qty > 0;
        const statusBadge = isAvailable
            ? '<span class="badge badge-success font-weight-bold px-2 py-1" style="border-radius: 6px;">Còn</span>'
            : '<span class="badge badge-danger font-weight-bold px-2 py-1" style="border-radius: 6px;">Hết</span>';

        const imageHtml = item.imageData
            ? `<img src="${item.imageData}" alt="${name}" class="service-img-thumb shadow-sm">`
            : `<div class="service-img-placeholder"><i class="fe fe-image" style="font-size: 20px;"></i></div>`;

        rowsHtml += `
            <tr data-item-id="${item.id}">
                <td class="text-center font-weight-bold text-muted">${stt}</td>
                <td class="font-weight-bold text-dark">${name}</td>
                <td class="text-center">${imageHtml}</td>
                <td class="font-weight-bold text-success">${price}</td>
                <td>
                    <span class="badge badge-light border font-weight-bold text-dark px-2 py-1" style="font-size: 12px;">${qty}</span>
                </td>
                <td>
                    <span class="badge badge-light border text-success font-weight-bold px-2 py-1" style="font-size: 11px;">
                        <i class="fe fe-map-pin mr-1"></i>${venueName}
                    </span>
                </td>
                <td>${statusBadge}</td>
                <td class="text-center">
                    <button class="btn btn-sm btn-outline-success font-weight-bold mr-1" type="button" onclick="editItem('${item.id}')" title="Chỉnh sửa dịch vụ" style="border-radius: 6px; padding: 4px 9px;">
                        <i class="fe fe-edit-3"></i>
                    </button>
                    <button class="btn btn-sm btn-outline-danger font-weight-bold" type="button" onclick="deleteItem('${item.id}')" title="Xóa dịch vụ" style="border-radius: 6px; padding: 4px 9px;">
                        <i class="fe fe-trash-2"></i>
                    </button>
                </td>
            </tr>
        `;
    });

    tbody.innerHTML = rowsHtml;
}

// Cập nhật phân trang
function updatePagination(totalElements, currentPage, size) {
    const paginationId = currentServiceType === 'do_thue' ? 'paginationDoThue' : 'paginationNuocUong';
    const pagination = document.getElementById(paginationId);
    if (!pagination) return;

    pagination.innerHTML = '';
    const totalPages = Math.ceil(totalElements / size);
    if (totalPages <= 1) return;

    // Nút Lùi
    const prevLi = document.createElement('li');
    prevLi.className = `page-item ${currentPage === 0 ? 'disabled' : ''}`;
    prevLi.innerHTML = `<a class="page-link" href="javascript:void(0)" aria-label="Trước"><i class="fe fe-chevron-left"></i></a>`;
    prevLi.onclick = (e) => {
        e.preventDefault();
        if (currentPage > 0) loadData(currentServiceType, currentPage - 1);
    };
    pagination.appendChild(prevLi);

    // Các trang số
    let startPage = Math.max(0, currentPage - 2);
    let endPage = Math.min(totalPages - 1, startPage + 4);
    if (endPage - startPage < 4) {
        startPage = Math.max(0, endPage - 4);
    }

    for (let p = startPage; p <= endPage; p++) {
        const pageLi = document.createElement('li');
        pageLi.className = `page-item ${p === currentPage ? 'active' : ''}`;
        pageLi.innerHTML = `<a class="page-link" href="javascript:void(0)">${p + 1}</a>`;
        pageLi.onclick = (e) => {
            e.preventDefault();
            loadData(currentServiceType, p);
        };
        pagination.appendChild(pageLi);
    }

    // Nút Tiến
    const nextLi = document.createElement('li');
    nextLi.className = `page-item ${currentPage === totalPages - 1 ? 'disabled' : ''}`;
    nextLi.innerHTML = `<a class="page-link" href="javascript:void(0)" aria-label="Sau"><i class="fe fe-chevron-right"></i></a>`;
    nextLi.onclick = (e) => {
        e.preventDefault();
        if (currentPage < totalPages - 1) loadData(currentServiceType, currentPage + 1);
    };
    pagination.appendChild(nextLi);
}

// ==========================================
// MODAL THÊM / CẬP NHẬT DỊCH VỤ HIỆN ĐẠI
// ==========================================

// Điền danh sách cơ sở vào select box trong modal
function populateVenueSelect(selectedVenueId) {
    const select = $('#serviceVenue');
    select.empty();

    if (currentEmployeeVenue && currentEmployeeVenue.idVenue) {
        select.append(`<option value="${currentEmployeeVenue.idVenue}" selected>${currentEmployeeVenue.tenVenue}</option>`);
        select.prop('disabled', true);
        select.css({'background-color': '#f8fafc', 'cursor': 'not-allowed'});
    } else {
        select.prop('disabled', false);
        select.css({'background-color': '#ffffff', 'cursor': 'pointer'});
        select.append('<option value="">-- Chọn cơ sở áp dụng --</option>');
        (window.allVenuesList || []).forEach(v => {
            const isSel = (selectedVenueId != null && String(v.id) === String(selectedVenueId)) ? 'selected' : '';
            select.append(`<option value="${v.id}" ${isSel}>${v.name}</option>`);
        });
    }
}

// Điều khiển hiển thị ảnh xem trước và placeholder
function toggleImagePreview(hasImage, src = '') {
    if (hasImage && src) {
        $('#imagePreview').attr('src', src).show();
        $('#imagePlaceholder').attr('style', 'display: none !important');
    } else {
        $('#imagePreview').hide().attr('src', '');
        $('#imagePlaceholder').attr('style', 'display: flex !important');
    }
}

// Mở modal thêm dịch vụ mới
function openAddModal() {
    $('#formDichVu')[0].reset();
    $('#serviceId').val('');
    $('#modalDichVuTitle').text('Thêm dịch vụ mới');
    $('#modalDichVuSubtitle').text('Nhập thông tin dịch vụ đồ thuê hoặc nước uống');
    $('#groupStatus').hide();
    toggleImagePreview(false);
    $('.text-danger.small').text('');

    // Cho phép chuyển loại dịch vụ khi thêm mới
    $('input[name="modalServiceType"]').prop('disabled', false);
    if (currentServiceType === 'nuoc_uong') {
        $('#radioTypeNuocUong').prop('checked', true);
    } else {
        $('#radioTypeDoThue').prop('checked', true);
    }

    populateVenueSelect(currentVenueFilter || null);
    $('#modalDichVu').modal('show');
}

// Đổi radio loại dịch vụ trong modal thêm mới
function onModalTypeChange(type) {
    if (!$('#serviceId').val()) {
        currentServiceType = type;
    }
}

// Mở modal cập nhật dịch vụ
function editItem(id) {
    const apiUrl = `http://localhost:8080/${currentServiceType}/${id}`;
    showLoading();

    $.get(apiUrl, function (data) {
        hideLoading();
        if (!data) return;

        $('#formDichVu')[0].reset();
        $('#serviceId').val(data.id);
        $('#modalDichVuTitle').text('Cập nhật dịch vụ');
        $('#modalDichVuSubtitle').text('Chỉnh sửa thông tin và đơn giá dịch vụ');
        $('.text-danger.small').text('');

        // Khóa chuyển loại khi đang sửa
        $('input[name="modalServiceType"]').prop('disabled', true);
        if (currentServiceType === 'nuoc_uong') {
            $('#radioTypeNuocUong').prop('checked', true);
            $('#serviceName').val(data.tenNuocUong || '');
        } else {
            $('#radioTypeDoThue').prop('checked', true);
            $('#serviceName').val(data.tenDoThue || '');
        }

        $('#servicePrice').val(data.donGias || 0);
        $('#serviceQuantity').val(data.soLuongs || 0);
        $('#groupStatus').show();
        $('#serviceStatus').val(data.trangThai || (data.soLuongs > 0 ? 'Còn' : 'Hết'));

        populateVenueSelect(data.idVenue);

        // Hiển thị ảnh hiện tại
        if (data.imageData) {
            toggleImagePreview(true, data.imageData);
        } else {
            toggleImagePreview(false);
        }

        $('#modalDichVu').modal('show');
    }).fail(function () {
        hideLoading();
        Swal.fire('Lỗi', 'Không tìm thấy thông tin dịch vụ!', 'error');
    });
}

// Xem trước ảnh khi người dùng chọn file
function onServiceImageFileChange(event) {
    const file = event.target.files[0];
    if (file) {
        if (!file.type.startsWith('image/')) {
            $('#errorServiceImage').text('Vui lòng chọn đúng tệp hình ảnh!');
            return;
        }
        $('#errorServiceImage').text('');
        const reader = new FileReader();
        reader.onload = function (e) {
            toggleImagePreview(true, e.target.result);
        };
        reader.readAsDataURL(file);
    }
}

// Lưu dữ liệu (Thêm mới hoặc Cập nhật)
function saveDichVu() {
    const id = $('#serviceId').val();
    const serviceType = $('input[name="modalServiceType"]:checked').val() || currentServiceType;
    const name = $('#serviceName').val() ? $('#serviceName').val().trim() : '';
    const venueId = $('#serviceVenue').val();
    const priceVal = $('#servicePrice').val();
    const price = parseFloat(priceVal);
    const quantityVal = $('#serviceQuantity').val();
    const quantity = parseInt(quantityVal, 10);
    const file = $('#serviceImageFile')[0].files[0];

    $('.text-danger.small').text('');

    let hasError = false;
    if (!name) {
        $('#errorServiceName').text('Tên dịch vụ không được để trống.');
        hasError = true;
    } else if (name.length < 2 || name.length > 100) {
        $('#errorServiceName').text('Tên dịch vụ phải có độ dài từ 2 đến 100 ký tự.');
        hasError = true;
    }

    if (!venueId) {
        $('#errorServiceVenue').text('Vui lòng chọn cơ sở thể thao.');
        hasError = true;
    }

    if (!priceVal || isNaN(price) || price <= 0) {
        $('#errorServicePrice').text('Đơn giá phải là số dương lớn hơn 0.');
        hasError = true;
    } else if (price > 50000000) {
        $('#errorServicePrice').text('Đơn giá không được vượt quá 50.000.000 VNĐ.');
        hasError = true;
    }

    if (quantityVal === '' || isNaN(quantity) || quantity < 0) {
        $('#errorServiceQuantity').text('Số lượng không được nhỏ hơn 0.');
        hasError = true;
    } else if (quantity > 100000) {
        $('#errorServiceQuantity').text('Số lượng kho không được vượt quá 100.000.');
        hasError = true;
    }

    if (!id && !file) {
        $('#errorServiceImage').text('Vui lòng chọn hình ảnh dịch vụ.');
        hasError = true;
    } else if (file) {
        if (!file.type.startsWith('image/')) {
            $('#errorServiceImage').text('Tệp tải lên phải là hình ảnh (.jpg, .png, .webp)!');
            hasError = true;
        } else if (file.size > 5 * 1024 * 1024) {
            $('#errorServiceImage').text('Dung lượng hình ảnh không được vượt quá 5MB!');
            hasError = true;
        }
    }

    if (hasError) return;

    const formData = new FormData();
    if (serviceType === 'do_thue') {
        formData.append('tenDoThue', name);
    } else {
        formData.append('tenNuocUong', name);
    }
    formData.append('donGias', price);
    formData.append('soLuongs', quantity);
    formData.append('trangThai', quantity > 0 ? 'Còn' : 'Hết');
    formData.append('idVenue', venueId);
    if (file) {
        formData.append('imageFile', file);
    }

    const isEdit = Boolean(id);
    const url = isEdit
        ? `http://localhost:8080/${serviceType}/${id}`
        : `http://localhost:8080/${serviceType}/save`;
    const method = isEdit ? 'PUT' : 'POST';

    Swal.fire({
        title: 'Xác nhận',
        text: isEdit ? 'Bạn chắc chắn muốn cập nhật dịch vụ này?' : 'Bạn chắc chắn muốn thêm dịch vụ mới?',
        icon: 'question',
        showCancelButton: true,
        confirmButtonText: 'Đồng ý',
        cancelButtonText: 'Hủy'
    }).then((res) => {
        if (res.isConfirmed) {
            showLoading();
            $.ajax({
                url: url,
                type: method,
                data: formData,
                contentType: false,
                processData: false,
                success: function () {
                    hideLoading();
                    $('#modalDichVu').modal('hide');
                    Swal.fire({
                        title: 'Thành công!',
                        text: isEdit ? 'Cập nhật dịch vụ thành công.' : 'Thêm mới dịch vụ thành công.',
                        icon: 'success',
                        timer: 1500,
                        showConfirmButton: false
                    });
                    currentServiceType = serviceType;
                    // Kích hoạt lại tab tương ứng
                    if (serviceType === 'nuoc_uong') {
                        $('#nuoc-uong-tab').tab('show');
                    } else {
                        $('#do-thue-tab').tab('show');
                    }
                    loadData(serviceType, 0);
                },
                error: function (xhr) {
                    hideLoading();
                    let errMsg = 'Không thể lưu dịch vụ!';
                    if (xhr.responseJSON && xhr.responseJSON.message) {
                        errMsg = xhr.responseJSON.message;
                    } else if (xhr.responseText) {
                        try {
                            const parsed = JSON.parse(xhr.responseText);
                            errMsg = parsed.message || parsed.error || xhr.responseText;
                        } catch (e) {
                            errMsg = xhr.responseText;
                        }
                    }
                    if (errMsg.includes('đã tồn tại')) {
                        $('#errorServiceName').text(errMsg);
                        $('#serviceName').focus();
                    }
                    Swal.fire('Lỗi', errMsg, 'error');
                }
            });
        }
    });
}

// Xóa dịch vụ
function deleteItem(id) {
    Swal.fire({
        title: 'Xác nhận xóa?',
        text: 'Dịch vụ này sẽ bị xóa khỏi danh mục!',
        icon: 'warning',
        showCancelButton: true,
        confirmButtonColor: '#ef4444',
        confirmButtonText: 'Xóa ngay',
        cancelButtonText: 'Hủy'
    }).then((result) => {
        if (result.isConfirmed) {
            showLoading();
            $.ajax({
                url: `http://localhost:8080/${currentServiceType}/delete/${id}`,
                type: 'DELETE',
                success: function () {
                    hideLoading();
                    Swal.fire({
                        title: 'Đã xóa!',
                        text: 'Dịch vụ đã được xóa thành công.',
                        icon: 'success',
                        timer: 1500,
                        showConfirmButton: false
                    });
                    loadData(currentServiceType, 0);
                },
                error: function (xhr) {
                    hideLoading();
                    Swal.fire('Lỗi', 'Không thể xóa dịch vụ: ' + (xhr.responseText || 'Lỗi hệ thống'), 'error');
                }
            });
        }
    });
}

// ==========================================
// EXCEL IMPORT / EXPORT
// ==========================================
async function exportToExcel(serviceType) {
    try {
        const response = await fetch(`http://localhost:8080/${serviceType}/export/excel`);
        if (response.ok) {
            const blob = await response.blob();
            const link = document.createElement('a');
            link.href = window.URL.createObjectURL(blob);
            link.download = `${serviceType}_data.xlsx`;
            link.click();
            Swal.fire('Thành công', 'Xuất file Excel thành công', 'success');
        } else {
            Swal.fire('Lỗi', 'Không thể xuất file Excel', 'error');
        }
    } catch (e) {
        Swal.fire('Lỗi', 'Có lỗi xảy ra: ' + e.message, 'error');
    }
}

function downloadTemplate(type) {
    const url = `http://localhost:8080/${type}/export/template`;
    const link = document.createElement('a');
    link.href = url;
    link.download = `${type}_template.xlsx`;
    link.click();
}

let selectedImportType = '';
function openFileDialog(type) {
    selectedImportType = type;
    $('#fileInput').click();
}

function handleFileChange(event) {
    const file = event.target.files[0];
    if (file && selectedImportType) {
        importFromExcel(selectedImportType, file);
    }
}

function importFromExcel(type, file) {
    const formData = new FormData();
    formData.append('file', file);
    const serviceType = type.replace('-', '_');
    showLoading();

    $.ajax({
        url: `http://localhost:8080/${serviceType}/import/excel`,
        type: 'POST',
        data: formData,
        contentType: false,
        processData: false,
        success: function () {
            hideLoading();
            $('#fileInput').val('');
            Swal.fire('Thành công', 'Nhập dữ liệu Excel thành công!', 'success');
            loadData(currentServiceType, 0);
        },
        error: function (xhr) {
            hideLoading();
            $('#fileInput').val('');
            Swal.fire('Lỗi', 'Không thể nhập file Excel: ' + (xhr.responseText || 'Lỗi hệ thống'), 'error');
        }
    });
}

function showLoading() {
    $('#loadingOverlay').removeClass('loading-hidden');
}

function hideLoading() {
    $('#loadingOverlay').addClass('loading-hidden');
}
