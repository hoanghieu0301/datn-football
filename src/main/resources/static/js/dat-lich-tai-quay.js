/**
 * Đặt lịch tại quầy - POS Counter JavaScript
 * LockPitch Sports Management System
 */

let selectedInvoiceId = null;
let currentPage = 0;
let totalPages = 0;
let currentEmployeeId = null;
let currentEmployeeVenueId = null;
let currentEmployeeVenueName = null;
let currentActiveOrderTab = 'Đang hoạt động';

$(document).ready(function () {
    // Kiểm tra và hiển thị cơ sở của nhân viên
    checkCurrentEmployeeVenueAtDesk();

    // Tải dữ liệu ban đầu
    fetchData(0, '', 'Đang hoạt động', 'dang-hoat-dong-table', 'pagination-container', false);

    // Chuyển hướng khi bấm nút Đặt sân mới
    $('#addInvoiceButton, #btnDatSanMoi').on('click', function () {
        window.location.href = '/list-san-ca';
    });

    // Disable các nút thanh toán khi chưa chọn hóa đơn
    disablePaymentControls(true);

    // Lắng nghe sự kiện click trên bảng hóa đơn
    $('#dang-hoat-dong-table').on('click', 'tr[data-id]', async function (event) {
        // Nếu click vào nút check-in thì không kích hoạt chọn dòng
        if ($(event.target).closest('.check-in-btn').length > 0) return;

        $('#dang-hoat-dong-table tr').removeClass('table-active');
        $(this).addClass('table-active');

        selectedInvoiceId = $(this).attr('data-id');

        // Hiển thị form thanh toán, ẩn placeholder
        $('#noInvoiceSelectedPlaceholder').hide();
        $('#paymentForm').fadeIn(200);

        disablePaymentControls(false);

        // Nạp thông tin hóa đơn và dịch vụ
        await loadInvoiceDetails(selectedInvoiceId);
        await fillDichVuChoHoaDon(selectedInvoiceId);
        await loadChiTietHTTTTable(selectedInvoiceId);
        await calculateBestDiscount();
        await tinhTongThanhToan();
    });

    // Tìm kiếm hóa đơn
    $('#search').on('input', function () {
        const searchValue = $(this).val().trim();
        fetchData(0, searchValue, currentActiveOrderTab, 'dang-hoat-dong-table', 'pagination-container', false);
    });

    // Tìm kiếm trong modal check-in
    $('#checkInSearch').on('input', function () {
        const searchValue = $(this).val().trim();
        fetchData(0, searchValue, "Chờ nhận sân", 'checkInListTable', 'modal-pagination-container', true);
    });
});

// Điều khiển vô hiệu hóa / kích hoạt form thanh toán
function disablePaymentControls(disabled) {
    const formElements = document.querySelectorAll('#paymentForm input');
    formElements.forEach(element => {
        element.disabled = disabled;
    });

    $('#thanhToanHoaDon').prop('disabled', disabled);
    $('#btnNhanSanRightPanel').prop('disabled', disabled);
    $('#btnAddPhuPhi').prop('disabled', disabled);
    $('#btnTienKhachDua').prop('disabled', disabled);
    $('#btnShowModal').prop('disabled', disabled);
    $('#openServiceModal').prop('disabled', disabled);
}

// Chuyển tab giữa "Đang hoạt động" và "Chờ nhận sân"
function switchOrderTab(tabName) {
    currentActiveOrderTab = tabName;
    if (tabName === 'Đang hoạt động') {
        $('#tabBtnDangHoatDong').addClass('active font-weight-bold text-success border-success').removeClass('text-muted');
        $('#tabBtnChoNhanSan').removeClass('active font-weight-bold text-success border-success').addClass('text-muted');
        $('#thActionOrStatus').text('Trạng thái');
    } else {
        $('#tabBtnChoNhanSan').addClass('active font-weight-bold text-success border-success').removeClass('text-muted');
        $('#tabBtnDangHoatDong').removeClass('active font-weight-bold text-success border-success').addClass('text-muted');
        $('#thActionOrStatus').text('Thao tác');
    }

    // Reset trạng thái chọn đơn của tab cũ để tránh hiển thị sai lệch thông tin
    selectedInvoiceId = null;
    $('#paymentForm').hide();
    $('#checkInTopBanner').hide();
    $('#noInvoiceSelectedPlaceholder').show();
    disablePaymentControls(true);

    const keyword = $('#search').val().trim();
    fetchData(0, keyword, currentActiveOrderTab, 'dang-hoat-dong-table', 'pagination-container', false);
}

// Thông báo Toastify
function showSuccessToast(message) {
    if (window.Toastify) {
        Toastify({
            text: message,
            duration: 3000,
            gravity: "top",
            position: "right",
            style: { background: "#10b981", borderRadius: "8px" },
            stopOnFocus: true
        }).showToast();
    } else {
        Swal.fire({ icon: 'success', title: message, timer: 2000, showConfirmButton: false });
    }
}

function showErrorToast(message) {
    if (window.Toastify) {
        Toastify({
            text: message,
            duration: 3000,
            gravity: "top",
            position: "right",
            style: { background: "#ef4444", borderRadius: "8px" },
            stopOnFocus: true
        }).showToast();
    } else {
        Swal.fire({ icon: 'error', title: 'Lỗi', text: message });
    }
}

// Đặt lại ô tìm kiếm và lọc
function resetFilters(inputId) {
    const inputElement = document.getElementById(inputId);
    if (inputElement) inputElement.value = '';

    if (inputId === 'search') {
        fetchData(0, '', currentActiveOrderTab, 'dang-hoat-dong-table', 'pagination-container', false);
    } else if (inputId === 'checkInSearch') {
        fetchData(0, '', "Chờ nhận sân", 'checkInListTable', 'modal-pagination-container', true);
    }
}

// Kiểm tra cơ sở của nhân viên
async function checkCurrentEmployeeVenueAtDesk() {
    try {
        const res = await fetch('/nhan-vien/get-nv');
        if (res.ok) {
            const text = await res.text();
            if (text && text.trim().startsWith('{')) {
                const nv = JSON.parse(text);
                if (nv) {
                    if (nv.id) currentEmployeeId = nv.id;
                    if (nv.idVenue) {
                        currentEmployeeVenueId = nv.idVenue;
                        currentEmployeeVenueName = nv.tenVenue;
                        $('#currentVenueText').text(nv.tenVenue);
                        $('#currentVenueBadge').show();
                    }
                }
            }
        }
    } catch (e) {
        console.warn('Cannot fetch current employee info:', e);
    }
}

// Lấy danh sách lượt đặt sân từ server
async function fetchData(page = 0, keyWord = '', trangThai = "Đang hoạt động", tableBodyId = 'dang-hoat-dong-table', paginationContainerId = 'pagination-container', isModal = false) {
    try {
        const pageSize = 5;
        let url = `http://localhost:8080/hoa-don-chi-tiet/trang-thai?trangThai=${encodeURIComponent(trangThai)}&page=${page}&size=${pageSize}&keyWord=${encodeURIComponent(keyWord)}`;
        if (currentEmployeeVenueId) {
            url += `&venueId=${encodeURIComponent(currentEmployeeVenueId)}`;
        }

        const response = await fetch(url);
        const data = await response.json();

        currentPage = data.number || 0;
        totalPages = data.totalPages || 0;

        const tableBody = document.getElementById(tableBodyId);
        if (!tableBody) return;
        tableBody.innerHTML = '';

        const checkInParam = await fetchCheckInTimeParam();
        const { value: maxTime, type: timeUnit } = checkInParam;
        const currentTime = new Date();
        const currentTotalMinutes = currentTime.getHours() * 60 + currentTime.getMinutes();

        if (Array.isArray(data.content) && data.content.length > 0) {
            for (let i = 0; i < data.content.length; i++) {
                const item = data.content[i];
                const thoiGianBatDau = new Date(item.thoiGianBatDauCa);
                const thoiGianKetThuc = new Date(item.thoiGianKetThucCa);
                const startTotalMinutes = thoiGianBatDau.getHours() * 60 + thoiGianBatDau.getMinutes();
                const timeDifference = currentTotalMinutes - startTotalMinutes;

                const maxTimeInMinutes = timeUnit === 'Phút' ? maxTime :
                    timeUnit === 'Giờ' ? maxTime * 60 :
                        timeUnit === 'Ngày' ? maxTime * 24 * 60 : 0;

                if (item.trangThai === 'Chờ nhận sân' && isModal && timeDifference > maxTimeInMinutes) {
                    try {
                        await fetch(`http://localhost:8080/hoa-don-chi-tiet/huy/${item.id}`, {
                            method: 'PUT',
                            headers: { 'Content-Type': 'application/json' },
                            body: JSON.stringify({ trangThai: 'Đã hủy' }),
                        });
                    } catch (error) { }
                    continue;
                }

                const startTimeStr = thoiGianBatDau.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
                const endTimeStr = thoiGianKetThuc.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
                const isSelected = selectedInvoiceId && String(selectedInvoiceId) === String(item.id);

                const row = document.createElement('tr');
                row.setAttribute('data-id', item.id);
                row.className = isSelected ? 'table-active' : '';
                row.style.cursor = 'pointer';

                row.innerHTML = `
                    <td class="text-center font-weight-bold text-muted px-1">${i + 1 + (page * pageSize)}</td>
                    <td>
                        <div class="font-weight-bold text-dark text-truncate" style="font-size: 13px;" title="${item.hoVaTenKhachHang || ''}">
                            ${item.hoVaTenKhachHang || 'Khách vãng lai'}
                        </div>
                        <div class="d-flex align-items-center mt-1 text-truncate" style="gap: 4px;">
                            <span class="badge badge-light border font-weight-bold text-dark px-1 py-0" style="font-size: 10px;">
                                ${item.maHoaDonChiTiet || 'N/A'}
                            </span>
                            <small class="text-muted text-truncate"><i class="fe fe-phone mr-1"></i>${item.soDienThoaiKhachHang || 'Chưa có SĐT'}</small>
                        </div>
                    </td>
                    <td>
                        <div class="font-weight-bold text-success text-truncate mb-1" style="font-size: 13px;" title="${item.tenSanBong || ''}">
                            ${item.tenSanBong || ''}
                        </div>
                        <div class="text-truncate">
                            <span class="badge badge-light border text-dark px-1 py-0 font-weight-bold" style="font-size: 10px;">
                                <i class="fe fe-clock mr-1 text-primary"></i>${startTimeStr}-${endTimeStr}
                            </span>
                            <small class="text-muted ml-1" style="font-size: 11px;">${item.ngayDenSan || ''}</small>
                        </div>
                    </td>
                    <td class="text-center px-1">
                        ${trangThai === "Chờ nhận sân" ? `
                            <button class="btn btn-checkin-action btn-success check-in-btn shadow-sm" title="Check-in nhận sân" onclick="checkIn('${item.id}'); event.stopPropagation();">
                                <i class="fe fe-check mr-1"></i>Nhận sân
                            </button>
                        ` : `
                            <span class="badge badge-success px-2 py-1 font-weight-bold shadow-sm" style="font-size: 11px; border-radius: 6px; display: inline-flex; align-items: center; justify-content: center; height: 26px;">
                                <i class="fe fe-activity mr-1"></i>Đang đá
                            </span>
                        `}
                    </td>
                `;
                tableBody.appendChild(row);
            }
        } else {
            const emptyRow = document.createElement('tr');
            emptyRow.innerHTML = `
                <td colspan="4" class="text-center py-5 text-muted font-italic">
                    <i class="fe fe-inbox d-block mb-2" style="font-size: 32px; color: #cbd5e1;"></i>
                    Không có lượt đặt sân nào ở trạng thái "${trangThai}".
                </td>
            `;
            tableBody.appendChild(emptyRow);
        }

        if (paginationContainerId) {
            updatePagination(currentPage, totalPages, keyWord, trangThai, tableBodyId, paginationContainerId, isModal);
        }
    } catch (error) {
        console.error('Error fetching data:', error);
    }
}

// Cập nhật phân trang
function updatePagination(currentPage, totalPages, keyWord, trangThai, tableBodyId, paginationContainerId, isModal) {
    const container = document.getElementById(paginationContainerId);
    if (!container) return;
    container.innerHTML = '';

    if (totalPages <= 1) return;

    const nav = document.createElement('nav');
    const ul = document.createElement('ul');
    ul.className = 'pagination pagination-sm mb-0';

    // Nút Lùi
    const prevLi = document.createElement('li');
    prevLi.className = `page-item ${currentPage === 0 ? 'disabled' : ''}`;
    prevLi.innerHTML = `<a class="page-link" href="javascript:void(0)" aria-label="Trước"><i class="fe fe-chevron-left"></i></a>`;
    prevLi.onclick = (e) => {
        e.preventDefault();
        if (currentPage > 0) fetchData(currentPage - 1, keyWord, trangThai, tableBodyId, paginationContainerId, isModal);
    };
    ul.appendChild(prevLi);

    // Các số trang
    let startPage = Math.max(0, currentPage - 1);
    let endPage = Math.min(totalPages - 1, startPage + 2);
    if (endPage - startPage < 2) {
        startPage = Math.max(0, endPage - 2);
    }

    for (let p = startPage; p <= endPage; p++) {
        const pageLi = document.createElement('li');
        pageLi.className = `page-item ${p === currentPage ? 'active' : ''}`;
        pageLi.innerHTML = `<a class="page-link" href="javascript:void(0)">${p + 1}</a>`;
        pageLi.onclick = (e) => {
            e.preventDefault();
            fetchData(p, keyWord, trangThai, tableBodyId, paginationContainerId, isModal);
        };
        ul.appendChild(pageLi);
    }

    // Nút Tiến
    const nextLi = document.createElement('li');
    nextLi.className = `page-item ${currentPage === totalPages - 1 ? 'disabled' : ''}`;
    nextLi.innerHTML = `<a class="page-link" href="javascript:void(0)" aria-label="Sau"><i class="fe fe-chevron-right"></i></a>`;
    nextLi.onclick = (e) => {
        e.preventDefault();
        if (currentPage < totalPages - 1) fetchData(currentPage + 1, keyWord, trangThai, tableBodyId, paginationContainerId, isModal);
    };
    ul.appendChild(nextLi);

    nav.appendChild(ul);
    container.appendChild(nav);
}

// Xử lý click nhận sân từ panel bên phải
window.handlePanelCheckIn = function () {
    if (selectedInvoiceId) {
        checkIn(selectedInvoiceId);
    } else {
        showErrorToast('Vui lòng chọn một lượt đặt sân để nhận sân!');
    }
};

$(document).on('click', '#btnNhanSanRightPanel', function () {
    window.handlePanelCheckIn();
});

// Mở modal danh sách check-in
function showCheckInList() {
    fetchData(0, '', "Chờ nhận sân", 'checkInListTable', 'modal-pagination-container', true);
    $('#checkInListModal').modal('show');
}

// Xử lý check-in
async function checkIn(id) {
    if (!id) {
        showErrorToast('Vui lòng chọn một lượt đặt sân để nhận sân!');
        return;
    }
    try {
        const result = await Swal.fire({
            title: 'Xác nhận nhận sân',
            text: 'Bạn có chắc chắn muốn xác nhận nhận sân cho khách hàng này không?',
            icon: 'question',
            showCancelButton: true,
            confirmButtonColor: '#10b981',
            cancelButtonColor: '#6b7280',
            confirmButtonText: 'Xác nhận nhận sân',
            cancelButtonText: 'Đóng'
        });

        if (!result.isConfirmed) return;

        const response = await fetch(`http://localhost:8080/hoa-don-chi-tiet/update-trang-thai-chi-tiet/${id}?trangThai=${encodeURIComponent('Đang hoạt động')}`, {
            method: 'PUT'
        });

        if (response.ok) {
            showSuccessToast('Check-in nhận sân thành công!');
            $('#checkInListModal').modal('hide');

            // Chuyển sang tab "Đang hoạt động" và chọn ngay hóa đơn này
            currentActiveOrderTab = 'Đang hoạt động';
            $('#tabBtnDangHoatDong').addClass('active font-weight-bold text-success border-success').removeClass('text-muted');
            $('#tabBtnChoNhanSan').removeClass('active font-weight-bold text-success border-success').addClass('text-muted');
            $('#thActionOrStatus').text('Trạng thái');

            selectedInvoiceId = id;
            $('#noInvoiceSelectedPlaceholder').hide();
            $('#paymentForm').fadeIn(200);
            disablePaymentControls(false);

            await fetchData(0, '', 'Đang hoạt động', 'dang-hoat-dong-table', 'pagination-container', false);
            await loadInvoiceDetails(id);
            await fillDichVuChoHoaDon(id);
            await loadChiTietHTTTTable(id);
            await calculateBestDiscount();
            await tinhTongThanhToan();
        } else {
            showErrorToast('Không thể check-in lúc này.');
        }
    } catch (error) {
        console.error('Error during check-in:', error);
        showErrorToast('Có lỗi xảy ra khi thực hiện check-in.');
    }
}

// Tải thông tin chi tiết hóa đơn
async function loadInvoiceDetails(invoiceId) {
    try {
        const response = await fetch(`http://localhost:8080/hoa-don-chi-tiet/${invoiceId}`, { cache: 'no-store' });
        const data = await response.json();

        document.getElementById('id').value = data.id || '';
        document.getElementById('idHoaDon').value = data.idHoaDon || '';
        document.getElementById('maHoaDon').value = data.maHoaDon || '';
        document.getElementById('maHoaDonChiTiet').value = data.maHoaDonChiTiet || '';
        document.getElementById('hoVaTenKhachHang').value = data.hoVaTenKhachHang || 'Khách vãng lai';
        document.getElementById('idKhachHang').value = data.idKhachHang || '';
        document.getElementById('soDienThoaiKhachHang').value = data.soDienThoaiKhachHang || 'Chưa có SĐT';
        document.getElementById('tenSanBong').value = data.tenSanBong || '';

        const startTime = data.thoiGianBatDauCa
            ? new Date(data.thoiGianBatDauCa).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })
            : '';
        const endTime = data.thoiGianKetThucCa
            ? new Date(data.thoiGianKetThucCa).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })
            : '';

        document.getElementById('thoiGianBatDauCa').value = startTime;
        document.getElementById('thoiGianKetThucCa').value = endTime;
        document.getElementById('ngayTaoHoaDon').value = data.ngayTaoHoaDon || '';
        document.getElementById('ngayDenSan').value = data.ngayDenSan || '';

        const giaSan = data.giaSanCa || 0;
        const tienCoc = data.tienCocHdct || 0;
        document.getElementById('tienSan').value = giaSan.toLocaleString() + ' VND';
        document.getElementById('tienCoc').value = tienCoc.toLocaleString() + ' VND';

        // Phụ phí
        const tienPhuPhi = await fetchTienPhuPhi(invoiceId);
        document.getElementById('tienPhuPhi').value = tienPhuPhi.toLocaleString() + ' VND';
        await loadAvailablePhuPhi(selectedInvoiceId);

        // Hiển thị badge trạng thái trên card & chuyển đổi nút thao tác tương ứng
        if (data.trangThai === 'Chờ nhận sân') {
            $('#invoiceStatusBadge')
                .text('Chờ nhận sân')
                .removeClass('badge-secondary badge-success')
                .addClass('badge-warning text-dark font-weight-bold');
            $('#checkInTopBanner').removeClass('d-none').show();
            $('#thanhToanHoaDon').hide();
        } else {
            $('#invoiceStatusBadge')
                .text('Đang hoạt động')
                .removeClass('badge-secondary badge-warning text-dark')
                .addClass('badge-success');
            $('#checkInTopBanner').addClass('d-none').hide();
            $('#thanhToanHoaDon').show();
        }
    } catch (error) {
        console.error('Error fetching invoice details:', error);
    }
}

// Lấy tiền phụ phí của hóa đơn
async function fetchTienPhuPhi(invoiceId) {
    try {
        const response = await fetch(`http://localhost:8080/api/phu-phi-hoa-don/${invoiceId}`);
        if (!response.ok) return 0;
        const data = await response.json();
        return data.reduce((sum, item) => sum + (parseFloat(item.tienPhuPhi) || 0), 0);
    } catch (error) {
        return 0;
    }
}

// Tải danh sách phụ phí có sẵn
async function loadAvailablePhuPhi(invoiceId) {
    try {
        const response = await fetch(`http://localhost:8080/api/phu-phi-hoa-don/${invoiceId}`);
        if (!response.ok) return;
        const data = await response.json();

        const phuPhiSelect = document.getElementById('phuPhiSelect');
        phuPhiSelect.innerHTML = '';

        if (data.length > 0) {
            data.forEach(phuPhi => {
                const option = document.createElement('option');
                option.value = phuPhi.id;
                option.textContent = `${phuPhi.ten} - ${phuPhi.tienPhuPhi.toLocaleString()} VND`;
                phuPhiSelect.appendChild(option);
            });
        } else {
            phuPhiSelect.innerHTML = '<option value="">Không có phụ phí</option>';
        }

        const phuPhiList = document.getElementById('phuPhiList');
        if (phuPhiList) {
            phuPhiList.innerHTML = '';
            if (data.length > 0) {
                data.forEach((phuPhi, index) => {
                    const row = document.createElement('tr');
                    row.innerHTML = `
                        <td class="text-center font-weight-bold text-muted">${index + 1}</td>
                        <td><span class="font-weight-bold text-dark">${phuPhi.ten}</span></td>
                        <td><span class="text-danger font-weight-bold">${phuPhi.tienPhuPhi.toLocaleString()} VND</span></td>
                        <td class="text-center">
                            <button class="btn btn-sm btn-outline-danger" type="button" data-phuPhi-id="${phuPhi.id}" title="Xóa phụ phí" style="border-radius: 6px;">
                                <i class="fe fe-trash-2"></i>
                            </button>
                        </td>
                    `;
                    phuPhiList.appendChild(row);
                    row.querySelector('.btn-outline-danger').addEventListener('click', function () {
                        const phuPhiId = this.getAttribute('data-phuPhi-id');
                        handleDeletePhuPhi(phuPhiId, selectedInvoiceId);
                    });
                });
            } else {
                phuPhiList.innerHTML = `<tr><td colspan="4" class="text-center py-4 text-muted font-italic">Chưa có phụ phí nào cho hóa đơn này</td></tr>`;
            }
        }
    } catch (error) {
        console.error('Error loading surcharges:', error);
    }
}

// Thêm phụ phí mới vào hóa đơn
$(document).on('click', '#btnAddPhuPhi', function () {
    if (!selectedInvoiceId) {
        Swal.fire('Chú ý', 'Vui lòng chọn một hóa đơn trước khi thêm phụ phí!', 'warning');
        return;
    }
    $('#phuPhiModal').modal('show');
});

$(document).on('click', '#btnThemPhuPhi', async function () {
    const tenPhuPhi = $('#tenPhuPhi').val().trim();
    const giaPhuPhi = parseFloat($('#giaPhuPhi').val());

    let isValid = true;
    if (!tenPhuPhi) {
        $('#errorTenPhuPhi').show();
        isValid = false;
    } else {
        $('#errorTenPhuPhi').hide();
    }

    if (isNaN(giaPhuPhi) || giaPhuPhi <= 0) {
        $('#errorGiaPhuPhi').show();
        isValid = false;
    } else {
        $('#errorGiaPhuPhi').hide();
    }

    if (!isValid) return;

    try {
        const payload = {
            idHoaDonChiTiet: selectedInvoiceId,
            ten: tenPhuPhi,
            tienPhuPhi: giaPhuPhi,
        };

        const response = await fetch('http://localhost:8080/api/phu-phi-hoa-don/add', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(payload)
        });

        if (response.ok) {
            showSuccessToast('Thêm phụ phí thành công!');
            $('#tenPhuPhi').val('');
            $('#giaPhuPhi').val('');
            await loadAvailablePhuPhi(selectedInvoiceId);
            const tienPhuPhi = await fetchTienPhuPhi(selectedInvoiceId);
            $('#tienPhuPhi').val(tienPhuPhi.toLocaleString() + ' VND');
            tinhTongThanhToan();
        } else {
            showErrorToast('Không thể thêm phụ phí.');
        }
    } catch (error) {
        console.error('Error adding surcharge:', error);
    }
});

// Xóa phụ phí
async function handleDeletePhuPhi(phuPhiId, invoiceId) {
    try {
        const result = await Swal.fire({
            title: 'Xóa phụ phí',
            text: 'Bạn có chắc chắn muốn xóa phụ phí này không?',
            icon: 'warning',
            showCancelButton: true,
            confirmButtonColor: '#ef4444',
            cancelButtonColor: '#6b7280',
            confirmButtonText: 'Xóa',
            cancelButtonText: 'Hủy'
        });

        if (!result.isConfirmed) return;

        const response = await fetch(`http://localhost:8080/api/phu-phi-hoa-don/delete/${phuPhiId}`, {
            method: 'DELETE'
        });

        if (response.ok) {
            showSuccessToast('Xóa phụ phí thành công!');
            await loadAvailablePhuPhi(invoiceId);
            const tienPhuPhi = await fetchTienPhuPhi(invoiceId);
            $('#tienPhuPhi').val(tienPhuPhi.toLocaleString() + ' VND');
            tinhTongThanhToan();
        } else {
            showErrorToast('Không thể xóa phụ phí.');
        }
    } catch (error) {
        console.error('Error deleting surcharge:', error);
    }
}

// Hiển thị danh sách dịch vụ đã thuê của hóa đơn
async function fillDichVuChoHoaDon(idHDCT) {
    const container = $('#dichVuThueList');
    if (!idHDCT) {
        container.html(`
            <div class="col-12 text-center py-4 text-muted font-italic">
                <i class="fe fe-coffee d-block mb-2" style="font-size: 32px; color: #cbd5e1;"></i>
                Chưa có dịch vụ hoặc nước uống nào được thêm vào hóa đơn.
            </div>
        `);
        await tinhTongTienDichVu();
        await tinhTongThanhToan();
        return;
    }

    try {
        const res = await fetch(`http://localhost:8080/dich-vu-san-bong/tim-theo-idhdct/${idHDCT}`, { cache: "no-store" });
        if (!res.ok) throw new Error('Không thể tải danh sách dịch vụ.');
        const data = await res.json();

        if (!data || data.length === 0) {
            container.html(`
                <div class="col-12 text-center py-4 text-muted font-italic">
                    <i class="fe fe-coffee d-block mb-2" style="font-size: 32px; color: #cbd5e1;"></i>
                    Chưa có dịch vụ hoặc nước uống nào được thêm vào hóa đơn.
                </div>
            `);
        } else {
            let html = '<div class="col-12">';
            data.forEach(item => {
                const imageUrl = item.idDoThue ? item.imageDataDoThue : item.imageDataNuocUong || '';
                const serviceName = item.idDoThue ? item.tenDoThue : item.tenNuocUong || '';
                const price = item.idDoThue ? item.donGiasDoThue : item.donGiasNuocUong;
                const formattedPrice = price ? price.toLocaleString() : '0';
                const idDoThue = item.idDoThue || null;
                const idNuocUong = item.idNuocUong || null;
                const lineTotal = (item.soLuong * (price || 0)).toLocaleString();

                html += `
                    <div class="product-card d-flex align-items-center justify-content-between p-3 mb-2 bg-white border rounded shadow-none" style="border-radius: 10px !important;">
                        <div class="d-flex align-items-center" style="gap: 12px; flex: 1;">
                            ${imageUrl ? `
                                <img src="${imageUrl}" alt="${serviceName}" style="width: 44px; height: 44px; object-fit: cover; border-radius: 8px; border: 1px solid #e2e8f0;">
                            ` : `
                                <div class="d-flex align-items-center justify-content-center bg-light text-muted rounded" style="width: 44px; height: 44px; font-size: 20px;">
                                    <i class="fe fe-box"></i>
                                </div>
                            `}
                            <div>
                                <div class="font-weight-bold text-dark" style="font-size: 13px;">${serviceName}</div>
                                <div class="small text-muted">${formattedPrice} đ / lượt</div>
                            </div>
                        </div>

                        <div class="d-flex align-items-center" style="gap: 10px;">
                            <div class="d-flex align-items-center" style="width: 90px;">
                                <input type="number" class="form-control form-control-sm text-center font-weight-bold quantity-input" 
                                       value="${item.soLuong}" min="1" 
                                       data-id="${item.id}" data-id-hdct="${idHDCT}" 
                                       data-id-do-thue="${idDoThue}" data-id-nuoc-uong="${idNuocUong}" 
                                       style="border-radius: 6px;">
                            </div>
                            <div class="text-right" style="min-width: 90px;">
                                <span class="font-weight-bold text-success" style="font-size: 13px;">${lineTotal} đ</span>
                            </div>
                            <div class="d-flex" style="gap: 5px;">
                                <button class="btn btn-sm btn-outline-success update-btn" data-id="${item.id}" data-id-hdct="${idHDCT}" type="button" title="Cập nhật số lượng" style="border-radius: 6px; padding: 4px 8px;">
                                    <i class="fe fe-check"></i>
                                </button>
                                <button class="btn btn-sm btn-outline-danger cancel-btn" data-id="${item.id}" type="button" title="Xóa dịch vụ" style="border-radius: 6px; padding: 4px 8px;">
                                    <i class="fe fe-trash-2"></i>
                                </button>
                            </div>
                        </div>
                    </div>
                `;
            });
            html += '</div>';
            container.html(html);
        }
    } catch (e) {
        console.error('Cannot load services for invoice', e);
        container.html(`
            <div class="col-12 text-center py-4 text-muted font-italic">
                <i class="fe fe-coffee d-block mb-2" style="font-size: 32px; color: #cbd5e1;"></i>
                Chưa có dịch vụ hoặc nước uống nào được thêm vào hóa đơn.
            </div>
        `);
    } finally {
        await tinhTongTienDichVu();
        await tinhTongThanhToan();
    }
}

// Mở modal Thêm dịch vụ
$(document).on('click', '#openServiceModal', function () {
    if (!selectedInvoiceId) {
        Swal.fire({
            icon: 'warning',
            title: 'Chưa chọn hóa đơn',
            text: 'Vui lòng chọn một lượt đặt sân trước khi thêm dịch vụ.'
        });
        return;
    }

    let doThueUrl = 'http://localhost:8080/do_thue/hien-thi';
    let nuocUongUrl = 'http://localhost:8080/nuoc_uong/hien-thi';
    if (currentEmployeeVenueId) {
        doThueUrl += `?venueId=${currentEmployeeVenueId}`;
        nuocUongUrl += `?venueId=${currentEmployeeVenueId}`;
    }

    fetchAndRenderServices(doThueUrl, 'doThueTab', { ten: 'tenDoThue', donGia: 'donGias', imageField: 'imageData', soLuong: 'soLuongs', id: 'id' });
    fetchAndRenderServices(nuocUongUrl, 'nuocUongTab', { ten: 'tenNuocUong', donGia: 'donGias', imageField: 'imageData', soLuong: 'soLuongs', id: 'id' });

    $('#serviceModal').modal('show');
});

// Render danh sách sản phẩm trong Modal thêm dịch vụ
function fetchAndRenderServices(apiUrl, containerId, itemFields) {
    $.ajax({
        url: apiUrl,
        type: 'GET',
        success: function (data) {
            const container = $(`#${containerId}`);
            if (!data || data.length === 0) {
                container.html('<div class="col-12 text-center py-4 text-muted font-italic">Không có dịch vụ nào trong cơ sở này.</div>');
                return;
            }

            let html = '<div class="row">';
            data.forEach(item => {
                const imageUrl = item[itemFields.imageField] || '';
                const serviceName = item[itemFields.ten] || '';
                const stock = item[itemFields.soLuong] || 0;
                const price = item[itemFields.donGia] ? item[itemFields.donGia].toLocaleString() : '0';

                html += `
                    <div class="col-12 col-sm-6 col-md-4 mb-3">
                        <div class="product-card border p-3 rounded h-100 d-flex flex-column justify-content-between bg-white shadow-none" style="border-radius: 12px; border-color: #e2e8f0;">
                            <div class="text-center mb-2">
                                ${imageUrl ? `
                                    <img src="${imageUrl}" alt="${serviceName}" style="width: 100%; height: 125px; object-fit: cover; border-radius: 8px;">
                                ` : `
                                    <div class="d-flex align-items-center justify-content-center bg-light text-muted rounded" style="width: 100%; height: 125px; font-size: 32px;">
                                        <i class="fe fe-box"></i>
                                    </div>
                                `}
                            </div>
                            <div class="mb-2">
                                <h6 class="font-weight-bold text-dark mb-1 text-truncate" title="${serviceName}" style="font-size: 13.5px;">${serviceName}</h6>
                                <div class="d-flex justify-content-between align-items-center">
                                    <span class="font-weight-bold text-success" style="font-size: 13.5px;">${price} đ</span>
                                    <span class="badge badge-light border text-muted" style="font-size: 11px;">Kho: ${stock}</span>
                                </div>
                            </div>
                            <div class="d-flex" style="gap: 8px;">
                                <input type="number" class="form-control form-control-sm text-center quantity-input font-weight-bold" value="1" min="1" max="${stock}" style="width: 55px; border-radius: 6px; height: 36px;">
                                <button class="btn btn-sm btn-success flex-fill font-weight-bold add-btn" 
                                        data-id="${item[itemFields.id]}" 
                                        data-price="${item[itemFields.donGia]}" 
                                        data-name="${serviceName}" 
                                        data-so-luong="${stock}" 
                                        type="button" style="border-radius: 6px; height: 36px;">
                                    <i class="fe fe-plus mr-1"></i> Thêm
                                </button>
                            </div>
                        </div>
                    </div>
                `;
            });
            html += '</div>';
            container.html(html);
        }
    });
}

// Xử lý thêm dịch vụ vào hóa đơn
$(document).on('click', '.add-btn', async function () {
    const button = $(this);
    const id = parseInt(button.attr('data-id'), 10);
    const card = button.closest('.product-card');
    const soLuongInput = card.find('.quantity-input');
    const soLuong = parseInt(soLuongInput.val(), 10) || 1;
    const soLuongTonKho = parseInt(button.attr('data-so-luong'), 10);
    const idTabActive = $('#serviceTabs .nav-link.active').attr('id');
    const idHoaDonChiTiet = selectedInvoiceId;
    const donGia = parseInt(button.attr('data-price'), 10) || 0;

    if (!idHoaDonChiTiet) {
        showErrorToast('Vui lòng chọn hóa đơn!');
        return;
    }

    if (soLuong <= 0) {
        showErrorToast('Số lượng phải lớn hơn 0!');
        return;
    }

    if (soLuong > soLuongTonKho) {
        showErrorToast('Số lượng yêu cầu vượt quá tồn kho!');
        return;
    }

    const checkUrl = idTabActive === 'tab1'
        ? `http://localhost:8080/dich-vu-san-bong/tim-dvsb-do-thue?idHDCT=${idHoaDonChiTiet}&idDoThue=${id}`
        : `http://localhost:8080/dich-vu-san-bong/tim-dvsb-nuoc-uong?idHDCT=${idHoaDonChiTiet}&idNuocUong=${id}`;

    try {
        const checkRes = await fetch(checkUrl);
        let checkData = checkRes.ok ? await checkRes.json() : null;

        if (checkData) {
            const newQuantity = checkData.soLuong + soLuong;
            if (newQuantity > soLuongTonKho) {
                showErrorToast('Tổng số lượng vượt quá tồn kho!');
                return;
            }
            const updatePayload = {
                idDoThue: idTabActive === 'tab1' ? id : null,
                idNuocUong: idTabActive === 'tab2' ? id : null,
                idHoaDonChiTiet,
                soLuong: newQuantity,
                trangThai: checkData.trangThai || 'Đã đặt',
                tongTien: newQuantity * donGia,
                deletedAt: false
            };
            await fetch(`http://localhost:8080/dich-vu-san-bong/${checkData.id}`, {
                method: 'PUT',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(updatePayload)
            });
        } else {
            const addPayload = {
                idDoThue: idTabActive === 'tab1' ? id : null,
                idNuocUong: idTabActive === 'tab2' ? id : null,
                idHoaDonChiTiet,
                soLuong,
                trangThai: 'Đã đặt',
                tongTien: soLuong * donGia,
                deletedAt: false
            };
            await fetch('http://localhost:8080/dich-vu-san-bong', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(addPayload)
            });
        }

        // Cập nhật giảm tồn kho
        const soLuongConLai = Math.max(0, soLuongTonKho - soLuong);
        const updateStockUrl = idTabActive === 'tab1'
            ? `http://localhost:8080/do_thue/updateSoLuong/${id}`
            : `http://localhost:8080/nuoc_uong/updateSoLuong/${id}`;
        await fetch(updateStockUrl, {
            method: 'PUT',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ soLuongs: soLuongConLai })
        });

        showSuccessToast('Đã thêm dịch vụ vào hóa đơn!');
        $('#serviceModal').modal('hide');
        await fillDichVuChoHoaDon(selectedInvoiceId);
    } catch (e) {
        console.error(e);
        showErrorToast('Lỗi khi thêm dịch vụ!');
    }
});

// Cập nhật số lượng dịch vụ
$(document).on('click', '.update-btn', async function () {
    const idDichVu = $(this).attr('data-id');
    const idHoaDonChiTiet = $(this).attr('data-id-hdct') || selectedInvoiceId;
    const card = $(this).closest('.product-card');
    const soLuongMoi = parseInt(card.find('.quantity-input').val(), 10);

    if (isNaN(soLuongMoi) || soLuongMoi <= 0) {
        showErrorToast('Vui lòng nhập số lượng hợp lệ!');
        return;
    }

    try {
        const detailRes = await fetch(`http://localhost:8080/dich-vu-san-bong/${idDichVu}`);
        if (!detailRes.ok) throw new Error('Không lấy được chi tiết dịch vụ.');
        const detailData = await detailRes.json();

        const idDoThue = detailData.idDoThue;
        const idNuocUong = detailData.idNuocUong;
        const donGia = idDoThue ? detailData.donGiasDoThue : detailData.donGiasNuocUong;

        // Lấy tồn kho hiện tại
        let currentStock = 0;
        if (idDoThue) {
            const sRes = await fetch(`http://localhost:8080/do_thue/${idDoThue}`);
            if (sRes.ok) {
                const sData = await sRes.json();
                currentStock = sData.soLuongs || 0;
            }
        } else if (idNuocUong) {
            const sRes = await fetch(`http://localhost:8080/nuoc_uong/${idNuocUong}`);
            if (sRes.ok) {
                const sData = await sRes.json();
                currentStock = sData.soLuongs || 0;
            }
        }

        const chenhLechSoLuong = soLuongMoi - (detailData.soLuong || 0);
        if (chenhLechSoLuong > currentStock) {
            showErrorToast('Số lượng yêu cầu vượt quá tồn kho còn lại!');
            return;
        }

        const updatePayload = {
            idDoThue: idDoThue || null,
            idNuocUong: idNuocUong || null,
            idHoaDonChiTiet,
            soLuong: soLuongMoi,
            trangThai: detailData.trangThai || 'Đã đặt',
            tongTien: soLuongMoi * donGia,
            deletedAt: false
        };

        const res = await fetch(`http://localhost:8080/dich-vu-san-bong/${idDichVu}`, {
            method: 'PUT',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(updatePayload)
        });

        if (!res.ok) throw new Error('Cập nhật thất bại.');

        if (chenhLechSoLuong !== 0) {
            const newStock = Math.max(0, currentStock - chenhLechSoLuong);
            const updateStockUrl = idDoThue
                ? `http://localhost:8080/do_thue/updateSoLuong/${idDoThue}`
                : `http://localhost:8080/nuoc_uong/updateSoLuong/${idNuocUong}`;
            await fetch(updateStockUrl, {
                method: 'PUT',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ soLuongs: newStock })
            });
        }

        showSuccessToast('Cập nhật số lượng thành công!');
        await fillDichVuChoHoaDon(idHoaDonChiTiet);
    } catch (e) {
        showErrorToast('Lỗi khi cập nhật dịch vụ!');
    }
});

// Hủy / xóa dịch vụ khỏi hóa đơn
$(document).on('click', '.cancel-btn', async function () {
    const idDichVu = $(this).attr('data-id');
    const idHoaDonChiTiet = selectedInvoiceId;

    if (!idDichVu) {
        showErrorToast('Không tìm thấy thông tin dịch vụ.');
        return;
    }

    try {
        const confirmResult = await Swal.fire({
            title: 'Xóa dịch vụ',
            text: 'Bạn có chắc chắn muốn xóa dịch vụ này khỏi hóa đơn?',
            icon: 'warning',
            showCancelButton: true,
            confirmButtonColor: '#ef4444',
            cancelButtonColor: '#64748b',
            confirmButtonText: 'Đồng ý xóa',
            cancelButtonText: 'Hủy'
        });

        if (!confirmResult.isConfirmed) return;

        // 1. Lấy thông tin chi tiết dịch vụ
        const detailRes = await fetch(`http://localhost:8080/dich-vu-san-bong/${idDichVu}`);
        if (!detailRes.ok) throw new Error('Không lấy được thông tin dịch vụ.');
        const detailData = await detailRes.json();

        const idDoThue = detailData.idDoThue;
        const idNuocUong = detailData.idNuocUong;
        const soLuongHienTai = detailData.soLuong || 0;

        // 2. Cập nhật dịch vụ sân bóng: soLuong = 0, tongTien = 0, deletedAt = true
        const updatePayload = {
            idDoThue: idDoThue || null,
            idNuocUong: idNuocUong || null,
            idHoaDonChiTiet: idHoaDonChiTiet,
            soLuong: 0,
            tongTien: 0,
            trangThai: detailData.trangThai || 'Đã đặt',
            deletedAt: true
        };

        const updateRes = await fetch(`http://localhost:8080/dich-vu-san-bong/${idDichVu}`, {
            method: 'PUT',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(updatePayload)
        });

        if (!updateRes.ok) throw new Error('Cập nhật trạng thái xóa thất bại.');

        // 3. Hoàn lại số lượng tồn kho cho đồ thuê hoặc nước uống
        if (idDoThue) {
            try {
                const stockRes = await fetch(`http://localhost:8080/do_thue/${idDoThue}`);
                if (stockRes.ok) {
                    const itemData = await stockRes.json();
                    const newStock = (itemData.soLuongs || 0) + soLuongHienTai;
                    await fetch(`http://localhost:8080/do_thue/updateSoLuong/${idDoThue}`, {
                        method: 'PUT',
                        headers: { 'Content-Type': 'application/json' },
                        body: JSON.stringify({ soLuongs: newStock })
                    });
                }
            } catch (errStock) {
                console.warn('Lỗi hoàn kho đồ thuê:', errStock);
            }
        } else if (idNuocUong) {
            try {
                const stockRes = await fetch(`http://localhost:8080/nuoc_uong/${idNuocUong}`);
                if (stockRes.ok) {
                    const itemData = await stockRes.json();
                    const newStock = (itemData.soLuongs || 0) + soLuongHienTai;
                    await fetch(`http://localhost:8080/nuoc_uong/updateSoLuong/${idNuocUong}`, {
                        method: 'PUT',
                        headers: { 'Content-Type': 'application/json' },
                        body: JSON.stringify({ soLuongs: newStock })
                    });
                }
            } catch (errStock) {
                console.warn('Lỗi hoàn kho nước uống:', errStock);
            }
        }

        showSuccessToast('Đã xóa dịch vụ khỏi hóa đơn!');
        await fillDichVuChoHoaDon(idHoaDonChiTiet);
    } catch (e) {
        console.error('Lỗi khi xóa dịch vụ:', e);
        showErrorToast('Không thể xóa dịch vụ.');
    }
});

// Tính tổng tiền dịch vụ
async function tinhTongTienDichVu() {
    try {
        if (!selectedInvoiceId) return;
        const res = await fetch(`http://localhost:8080/dich-vu-san-bong/tim-theo-idhdct/${selectedInvoiceId}`, { cache: "no-store" });
        const services = await res.json();
        let totalCost = 0;
        if (Array.isArray(services)) {
            totalCost = services.reduce((sum, s) => sum + (parseFloat(s.tongTien) || 0), 0);
        }
        document.getElementById('giaDichVu').value = totalCost.toLocaleString() + ' VND';
    } catch (e) {
        document.getElementById('giaDichVu').value = '0 VND';
    }
}

// Chuyển đổi định dạng tiền
function parseCurrency(value) {
    if (!value) return 0;
    return parseFloat(String(value).replace(/[^\d]/g, '')) || 0;
}

function formatCurrency(value) {
    if (isNaN(value)) return '0 VND';
    return Number(value).toLocaleString('vi-VN') + ' VND';
}

// Tính tổng thanh toán cuối cùng
async function tinhTongThanhToan() {
    const tienSan = parseCurrency(document.getElementById('tienSan').value) || 0;
    const tienCoc = parseCurrency(document.getElementById('tienCoc').value) || 0;
    const giaDichVu = parseCurrency(document.getElementById('giaDichVu').value) || 0;
    const tienPhuPhi = parseCurrency(document.getElementById('tienPhuPhi').value) || 0;

    const tongTien = tienSan - tienCoc + giaDichVu + tienPhuPhi;
    document.getElementById('tongTien').value = tongTien.toLocaleString() + ' VND';

    const tienGiam = parseCurrency(document.getElementById('tienGiam').value) || 0;
    let tongTienPhaiTra = tongTien - tienGiam;
    if (tongTienPhaiTra < 0) tongTienPhaiTra = 0;

    document.getElementById('tongTienPhaiTra').value = tongTienPhaiTra.toLocaleString() + ' VND';

    const tienKhachDua = parseCurrency(document.getElementById('tienKhachDua').value) || 0;
    let tienTraLai = tienKhachDua - tongTienPhaiTra;
    if (tienTraLai < 0) tienTraLai = 0;

    document.getElementById('tienTraLai').value = tienKhachDua > 0 ? (tienTraLai.toLocaleString() + ' VND') : '0 VND';

    // Cập nhật hiển thị số tiền dạng text chuẩn đẹp, không dùng khung input
    $('#dispTienSan').text(tienSan.toLocaleString() + ' đ');
    $('#dispTienCoc').text('- ' + tienCoc.toLocaleString() + ' đ');
    $('#dispGiaDichVu').text(giaDichVu.toLocaleString() + ' đ');
    $('#dispTienPhuPhi').text(tienPhuPhi.toLocaleString() + ' đ');
    $('#dispTienGiam').text('- ' + tienGiam.toLocaleString() + ' đ');
    $('#dispTongTienPhaiTra').text(tongTienPhaiTra.toLocaleString() + ' đ');
}

// Mở modal thanh toán tiền khách đưa
$(document).on('click', '#btnTienKhachDua', async function () {
    if (!selectedInvoiceId) {
        showErrorToast('Vui lòng chọn một hóa đơn đang hoạt động!');
        return;
    }
    $('#exampleModal').modal('show');
    resetModalState();
    const tongTienPhaiTra = document.getElementById('tongTienPhaiTra').value.trim();
    $('#tongTienHang').text(parseCurrency(tongTienPhaiTra).toLocaleString());
    await loadChiTietHTTTTable(selectedInvoiceId);
});

function resetModalState() {
    $('#khachDuaDiv').show();
    $('#maGDDiv').hide();
    $('#khachDua').val('');
    $('#maGD').val('');
    $('#errorTienKhachDua').hide();
    $('#errorMaGD').hide();
    $('#btnTienMat').addClass('active btn-success').removeClass('btn-outline-success');
    $('#btnChuyenKhoan').removeClass('active btn-success').addClass('btn-outline-success');
}

$(document).on('click', '#btnTienMat', function () {
    $(this).addClass('active btn-success').removeClass('btn-outline-success');
    $('#btnChuyenKhoan').removeClass('active btn-success').addClass('btn-outline-success');
    $('#khachDuaDiv').show();
    $('#maGDDiv').hide();
});

$(document).on('click', '#btnChuyenKhoan', function () {
    $(this).addClass('active btn-success').removeClass('btn-outline-success');
    $('#btnTienMat').removeClass('active btn-success').addClass('btn-outline-success');
    $('#khachDuaDiv').show();
    $('#maGDDiv').show();
});

// Nạp chi tiết hình thức thanh toán
async function loadChiTietHTTTTable(invoiceId) {
    try {
        const response = await fetch(`http://localhost:8080/chi-tiet-hinh-thuc-thanh-toan/find-by-id-hdct/${invoiceId}`);
        const data = await response.json();
        const tbody = document.getElementById('tbodyCTHTTT');
        tbody.innerHTML = '';

        let tongTienKhachDua = 0;
        if (Array.isArray(data) && data.length > 0) {
            data.forEach((item, index) => {
                tongTienKhachDua += item.soTien || 0;
                const tr = document.createElement('tr');
                const tenHTTT = (item.idHinhThucThanhToan === 1 || item.maGiaoDich) ? 'Chuyển khoản' : 'Tiền mặt';
                const maGD = item.maGiaoDich || (item.idHinhThucThanhToan === 1 ? 'Chuyển khoản' : 'Tiền mặt');
                tr.innerHTML = `
                    <td class="text-center font-weight-bold text-muted">${index + 1}</td>
                    <td><small class="text-muted font-weight-bold">${maGD}</small></td>
                    <td><span class="badge badge-light border text-dark">${tenHTTT}</span></td>
                    <td><span class="font-weight-bold text-success">${(item.soTien || 0).toLocaleString()} VND</span></td>
                    <td class="text-center">
                        <button class="btn btn-sm btn-outline-danger" data-id="${item.id}" title="Xóa" style="border-radius: 6px;">
                            <i class="fe fe-trash-2"></i>
                        </button>
                    </td>
                `;
                tbody.appendChild(tr);
                tr.querySelector('.btn-outline-danger').addEventListener('click', function () {
                    deleteChiTietHTTT(this.getAttribute('data-id'), invoiceId);
                });
            });
        } else {
            tbody.innerHTML = `<tr><td colspan="5" class="text-center py-3 text-muted font-italic">Chưa có giao dịch thanh toán</td></tr>`;
        }

        document.getElementById('tienKhachDua').value = tongTienKhachDua.toLocaleString() + ' VND';

        const tongPhaiTra = parseCurrency(document.getElementById('tongTienPhaiTra').value) || 0;
        const conThieu = Math.max(0, tongPhaiTra - tongTienKhachDua);
        $('#tienConThieu').text(conThieu.toLocaleString());

        if (conThieu > 0 && !$('#khachDua').val()) {
            $('#khachDua').val(conThieu);
        }

        tinhTongThanhToan();
    } catch (e) {
        console.error('Error loading HTTT table:', e);
    }
}

// Xóa một dòng hình thức thanh toán
async function deleteChiTietHTTT(htttId, invoiceId) {
    try {
        const res = await fetch(`http://localhost:8080/chi-tiet-hinh-thuc-thanh-toan/xoa/${htttId}`, { method: 'PUT' });
        if (res.ok) {
            showSuccessToast('Đã xóa giao dịch.');
            await loadChiTietHTTTTable(invoiceId);
            tinhTongThanhToan();
        } else {
            showErrorToast('Không thể xóa giao dịch.');
        }
    } catch (e) {
        showErrorToast('Lỗi khi xóa giao dịch.');
    }
}

// Xác nhận thêm tiền khách đưa
$(document).on('click', '#btnXacNhanThanhToan', async function () {
    const isChuyenKhoan = $('#btnChuyenKhoan').hasClass('active');
    const khachDua = parseFloat($('#khachDua').val());
    const maGD = $('#maGD').val().trim();

    if (isNaN(khachDua) || khachDua <= 0) {
        $('#errorTienKhachDua').show();
        return;
    }
    $('#errorTienKhachDua').hide();

    if (isChuyenKhoan && !maGD) {
        $('#errorMaGD').show();
        return;
    }
    $('#errorMaGD').hide();

    if (!selectedInvoiceId) {
        showErrorToast('Vui lòng chọn hóa đơn!');
        return;
    }

    try {
        const payload = {
            idHoaDonChiTiet: parseInt(selectedInvoiceId),
            idHinhThucThanhToan: isChuyenKhoan ? 1 : 2,
            soTien: khachDua,
            maGiaoDich: isChuyenKhoan ? maGD : null
        };

        const res = await fetch('http://localhost:8080/chi-tiet-hinh-thuc-thanh-toan/save', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(payload)
        });

        if (res.ok) {
            showSuccessToast('Đã ghi nhận tiền thanh toán!');
            $('#exampleModal').modal('hide');
            await loadChiTietHTTTTable(selectedInvoiceId);
            tinhTongThanhToan();
        } else {
            const errData = await res.json().catch(() => null);
            console.error('Server error saving payment:', errData);
            showErrorToast('Lỗi khi lưu thanh toán từ máy chủ.');
        }
    } catch (e) {
        console.error('Error saving payment:', e);
        showErrorToast('Lỗi khi lưu thanh toán.');
    }
});

// Modal Phiếu giảm giá
$(document).on('click', '#btnShowModal', async function () {
    const tienSan = parseCurrency(document.getElementById('tienSan').value) || 0;
    const giaDichVu = parseCurrency(document.getElementById('giaDichVu').value) || 0;
    const tienPhuPhi = parseCurrency(document.getElementById('tienPhuPhi').value) || 0;
    const tongGiaTriDonHang = tienSan + giaDichVu + tienPhuPhi;
    const rawIdKhachHang = document.getElementById('idKhachHang').value;
    const idKhachHang = (rawIdKhachHang && rawIdKhachHang.trim() !== '' && rawIdKhachHang.trim() !== 'null' && rawIdKhachHang.trim() !== 'undefined')
        ? rawIdKhachHang.trim()
        : null;

    try {
        // Lấy phiếu giảm giá công khai đang hoạt động
        const fetchCongKhai = fetch(`http://localhost:8080/api-phieu-giam-gia/fill-PGG?tongTien=999999999`)
            .then(res => res.ok ? res.json() : [])
            .catch(() => []);

        // Chỉ lấy phiếu cá nhân nếu đã xác định được khách hàng
        const fetchCaNhan = idKhachHang ?
            fetch(`http://localhost:8080/api-phieu-giam-gia-chi-tiet/pgg-ca-nhan/${idKhachHang}?tongTien=999999999`)
                .then(res => res.ok ? res.json() : [])
                .catch(() => []) :
            Promise.resolve([]);

        const [pggCongKhai, pggCaNhan] = await Promise.all([fetchCongKhai, fetchCaNhan]);

        const combined = [];
        if (Array.isArray(pggCongKhai)) {
            pggCongKhai.forEach(item => {
                // Tuyệt đối không đưa phiếu cá nhân vào danh sách công khai
                if (item.doiTuongApDung === true || item.doiTuongApDung === 'true') return;
                if (item.trangThai === 'Đang diễn ra' && !item.deletedAt && (item.soLuong == null || item.soLuong > 0)) {
                    combined.push({
                        id: item.id,
                        idPhieuGiamGia: item.id,
                        idPGGCT: null,
                        maPhieuGiamGia: item.maPhieuGiamGia,
                        tenPhieuGiamGia: item.tenPhieuGiamGia,
                        mucGiam: item.mucGiam,
                        giaTriToiDa: item.giaTriToiDa,
                        hinhThucGiamGia: item.hinhThucGiamGia,
                        dieuKienSuDung: item.dieuKienSuDung || 0,
                        soLuong: item.soLuong,
                        trangThai: item.trangThai,
                        isPersonal: false
                    });
                }
            });
        }
        if (Array.isArray(pggCaNhan)) {
            pggCaNhan.forEach(item => {
                if (item.deletedAt) return;
                const trangThai = item.trangThaiPhieuGiamGia || item.trangThai;
                if (trangThai !== 'Đang diễn ra') return;
                const pggId = item.idPhieuGiamGia || item.id;
                if (!combined.some(c => c.idPhieuGiamGia === pggId)) {
                    combined.push({
                        id: item.id,
                        idPhieuGiamGia: pggId,
                        idPGGCT: item.id,
                        maPhieuGiamGia: item.maPhieuGiamGia,
                        tenPhieuGiamGia: item.tenPhieuGiamGia,
                        mucGiam: item.mucGiamPhieuGiamGia !== undefined ? item.mucGiamPhieuGiamGia : item.mucGiam,
                        giaTriToiDa: item.giaTriToiDaPhieuGiamGia !== undefined ? item.giaTriToiDaPhieuGiamGia : item.giaTriToiDa,
                        hinhThucGiamGia: item.hinhThucGiamGiaPhieuGiamGia !== undefined ? item.hinhThucGiamGiaPhieuGiamGia : item.hinhThucGiamGia,
                        dieuKienSuDung: item.dieuKienSuDungPhieuGiamGia !== undefined ? item.dieuKienSuDungPhieuGiamGia : (item.dieuKienSuDung || 0),
                        soLuong: item.soLuongPhieuGiamGia !== undefined ? item.soLuongPhieuGiamGia : item.soLuong,
                        trangThai: trangThai,
                        isPersonal: true
                    });
                }
            });
        }

        renderPhieuGiamGiaTable(combined, tongGiaTriDonHang);
        $('#modalPhieuGiamGia').modal('show');
    } catch (e) {
        console.error('Lỗi khi tải phiếu giảm giá:', e);
        showErrorToast('Không thể tải phiếu giảm giá.');
    }
});

function renderPhieuGiamGiaTable(data, tongGiaTriDonHang = 0) {
    const tbody = document.getElementById('tablePhieuGiamGiaBody');
    tbody.innerHTML = '';

    if (!data || data.length === 0) {
        tbody.innerHTML = `<tr><td colspan="7" class="text-center py-4 text-muted font-italic">Không có phiếu giảm giá nào đang hoạt động</td></tr>`;
        return;
    }

    data.forEach((pgg, i) => {
        const mucGiam = parseFloat(pgg.mucGiam) || 0;
        const toiDa = parseFloat(pgg.giaTriToiDa) || 0;
        const dieuKien = parseFloat(pgg.dieuKienSuDung) || 0;
        const isPercent = pgg.hinhThucGiamGia === true || pgg.hinhThucGiamGia === 'true' || pgg.hinhThucGiamGia === 1;
        const isEligible = tongGiaTriDonHang >= dieuKien;

        const tr = document.createElement('tr');
        tr.innerHTML = `
            <td class="text-center font-weight-bold text-muted">${i + 1}</td>
            <td><span class="badge badge-light border text-dark font-weight-bold">${pgg.maPhieuGiamGia}</span></td>
            <td>
                <div class="font-weight-bold text-dark text-left">${pgg.tenPhieuGiamGia}</div>
                <small class="text-muted d-block text-left">Đơn tối thiểu: ${dieuKien > 0 ? dieuKien.toLocaleString() + ' đ' : '0 đ'}</small>
                ${pgg.isPersonal ? '<span class="badge badge-info mt-1"><i class="fe fe-user mr-1"></i>Dành riêng cho bạn</span>' : '<span class="badge badge-success mt-1"><i class="fe fe-globe mr-1"></i>Công khai</span>'}
            </td>
            <td><span class="badge badge-light border text-primary">${isPercent ? 'Phần trăm (%)' : 'Tiền mặt (VNĐ)'}</span></td>
            <td><span class="text-success font-weight-bold">${isPercent ? mucGiam + '%' : mucGiam.toLocaleString() + ' đ'}</span></td>
            <td><small class="text-muted">${isPercent && toiDa > 0 ? 'Tối đa ' + toiDa.toLocaleString() + ' đ' : (isPercent ? 'Không giới hạn' : '-')}</small></td>
            <td class="text-center">
                ${isEligible ? `
                    <button class="btn btn-sm btn-success font-weight-bold btn-chon-pgg shadow-sm" 
                            data-ma="${pgg.maPhieuGiamGia}" 
                            data-muc-giam="${mucGiam}" 
                            data-gia-tri-toi-da="${toiDa}" 
                            data-id-pgg="${pgg.idPhieuGiamGia}" 
                            data-id-ct="${pgg.idPGGCT || ''}" 
                            data-so-luong="${pgg.soLuong || 0}" 
                            data-trang-thai="${pgg.trangThai || 'Đang diễn ra'}" 
                            data-hinh-thuc="${isPercent}" 
                            style="border-radius: 6px; padding: 4px 12px;">
                        <i class="fe fe-check mr-1"></i>Chọn
                    </button>
                ` : `
                    <span class="badge badge-warning text-dark font-weight-bold px-2 py-1" title="Cần đơn tối thiểu ${dieuKien.toLocaleString()} đ">
                        Cần đơn từ ${dieuKien.toLocaleString()} đ
                    </span>
                `}
            </td>
        `;
        tbody.appendChild(tr);
    });

    $('.btn-chon-pgg').off('click').on('click', function () {
        const tienSan = parseCurrency(document.getElementById('tienSan').value) || 0;
        const giaDichVu = parseCurrency(document.getElementById('giaDichVu').value) || 0;
        const tienPhuPhi = parseCurrency(document.getElementById('tienPhuPhi').value) || 0;
        const currentOrderTotal = tienSan + giaDichVu + tienPhuPhi;
        const tongTienCanThanhToan = parseCurrency(document.getElementById('tongTien').value) || 0;

        const tenPhieu = $(this).attr('data-ma');
        const mucGiam = parseFloat($(this).attr('data-muc-giam')) || 0;
        const toiDa = parseFloat($(this).attr('data-gia-tri-toi-da')) || 0;
        const isPercent = $(this).attr('data-hinh-thuc') === 'true';

        let tienGiam = isPercent ? (currentOrderTotal * mucGiam) / 100 : mucGiam;
        if (isPercent && toiDa > 0) tienGiam = Math.min(tienGiam, toiDa);
        if (tienGiam > tongTienCanThanhToan) tienGiam = tongTienCanThanhToan;

        document.getElementById('phieuGiamGia').value = tenPhieu;
        document.getElementById('tienGiam').value = Math.round(tienGiam).toLocaleString() + ' VND';
        document.getElementById('idPhieuGiamGia').value = $(this).attr('data-id-pgg');
        document.getElementById('idPhieuGiamGiaChiTiet').value = $(this).attr('data-id-ct') || '';
        document.getElementById('soLuongPhieuGiamGia').value = $(this).attr('data-so-luong');
        document.getElementById('trangThaiPhieuGiamGia').value = $(this).attr('data-trang-thai');

        tinhTongThanhToan();
        showSuccessToast(`Đã áp dụng voucher ${tenPhieu}: -${Math.round(tienGiam).toLocaleString()} đ`);
        $('#modalPhieuGiamGia').modal('hide');
    });
}

// Bỏ áp dụng phiếu giảm giá
$(document).on('click', '#khongApDungPGG', function () {
    document.getElementById('phieuGiamGia').value = '';
    document.getElementById('idPhieuGiamGia').value = '';
    document.getElementById('idPhieuGiamGiaChiTiet').value = '';
    document.getElementById('soLuongPhieuGiamGia').value = '';
    document.getElementById('trangThaiPhieuGiamGia').value = '';
    document.getElementById('tienGiam').value = '0 VND';

    tinhTongThanhToan();
    showSuccessToast('Đã bỏ áp dụng phiếu giảm giá.');
    $('#modalPhieuGiamGia').modal('hide');
});

// Tự động tìm voucher tốt nhất
async function calculateBestDiscount() {
    try {
        const tienSan = parseCurrency(document.getElementById('tienSan').value) || 0;
        const giaDichVu = parseCurrency(document.getElementById('giaDichVu').value) || 0;
        const tienPhuPhi = parseCurrency(document.getElementById('tienPhuPhi').value) || 0;
        const tongGiaTriDonHang = tienSan + giaDichVu + tienPhuPhi;
        const tongTienCanThanhToan = parseCurrency(document.getElementById('tongTien').value) || 0;
        const rawIdKhachHang = document.getElementById('idKhachHang').value;
        const idKhachHang = (rawIdKhachHang && rawIdKhachHang.trim() !== '' && rawIdKhachHang.trim() !== 'null' && rawIdKhachHang.trim() !== 'undefined')
            ? rawIdKhachHang.trim()
            : null;

        if (tongGiaTriDonHang <= 0 || tongTienCanThanhToan <= 0) return;

        const fetchCongKhai = fetch(`http://localhost:8080/api-phieu-giam-gia/fill-PGG?tongTien=999999999`)
            .then(res => res.ok ? res.json() : [])
            .catch(() => []);

        const fetchCaNhan = idKhachHang ?
            fetch(`http://localhost:8080/api-phieu-giam-gia-chi-tiet/pgg-ca-nhan/${idKhachHang}?tongTien=999999999`)
                .then(res => res.ok ? res.json() : [])
                .catch(() => []) :
            Promise.resolve([]);

        const [pggCongKhai, pggCaNhan] = await Promise.all([fetchCongKhai, fetchCaNhan]);

        const combined = [];
        if (Array.isArray(pggCongKhai)) {
            pggCongKhai.forEach(item => {
                // Không bao giờ nhận phiếu cá nhân từ danh sách công khai
                if (item.doiTuongApDung === true || item.doiTuongApDung === 'true') return;
                if (item.trangThai === 'Đang diễn ra' && !item.deletedAt && (item.soLuong == null || item.soLuong > 0)) {
                    combined.push({
                        idPhieuGiamGia: item.id,
                        idPGGCT: null,
                        maPhieuGiamGia: item.maPhieuGiamGia,
                        mucGiam: item.mucGiam,
                        giaTriToiDa: item.giaTriToiDa,
                        hinhThucGiamGia: item.hinhThucGiamGia,
                        dieuKienSuDung: item.dieuKienSuDung || 0,
                        soLuong: item.soLuong,
                        trangThai: item.trangThai
                    });
                }
            });
        }
        if (Array.isArray(pggCaNhan)) {
            pggCaNhan.forEach(item => {
                if (item.deletedAt) return;
                const trangThai = item.trangThaiPhieuGiamGia || item.trangThai;
                if (trangThai !== 'Đang diễn ra') return;
                const pggId = item.idPhieuGiamGia || item.id;
                if (!combined.some(c => c.idPhieuGiamGia === pggId)) {
                    combined.push({
                        idPhieuGiamGia: pggId,
                        idPGGCT: item.id,
                        maPhieuGiamGia: item.maPhieuGiamGia,
                        mucGiam: item.mucGiamPhieuGiamGia !== undefined ? item.mucGiamPhieuGiamGia : item.mucGiam,
                        giaTriToiDa: item.giaTriToiDaPhieuGiamGia !== undefined ? item.giaTriToiDaPhieuGiamGia : item.giaTriToiDa,
                        hinhThucGiamGia: item.hinhThucGiamGiaPhieuGiamGia !== undefined ? item.hinhThucGiamGiaPhieuGiamGia : item.hinhThucGiamGia,
                        dieuKienSuDung: item.dieuKienSuDungPhieuGiamGia !== undefined ? item.dieuKienSuDungPhieuGiamGia : (item.dieuKienSuDung || 0),
                        soLuong: item.soLuongPhieuGiamGia !== undefined ? item.soLuongPhieuGiamGia : item.soLuong,
                        trangThai: trangThai
                    });
                }
            });
        }

        // Lọc các voucher đủ điều kiện đơn hàng
        const eligibleList = combined.filter(v => tongGiaTriDonHang >= (v.dieuKienSuDung || 0));
        if (eligibleList.length === 0) {
            document.getElementById('phieuGiamGia').value = '';
            document.getElementById('tienGiam').value = '0 VND';
            return;
        }

        let bestDiscount = 0;
        let bestPgg = null;

        eligibleList.forEach(pgg => {
            const mucGiam = parseFloat(pgg.mucGiam) || 0;
            const giaTriToiDa = parseFloat(pgg.giaTriToiDa) || 0;
            const isDiscountPercentage = pgg.hinhThucGiamGia === true || pgg.hinhThucGiamGia === 'true' || pgg.hinhThucGiamGia === 1;

            let tienGiam = isDiscountPercentage ? (tongGiaTriDonHang * mucGiam) / 100 : mucGiam;
            if (isDiscountPercentage && giaTriToiDa > 0) tienGiam = Math.min(tienGiam, giaTriToiDa);
            if (tienGiam > tongTienCanThanhToan) tienGiam = tongTienCanThanhToan;

            if (tienGiam > bestDiscount) {
                bestDiscount = Math.round(tienGiam);
                bestPgg = pgg;
            }
        });

        if (bestPgg && bestDiscount > 0) {
            document.getElementById('phieuGiamGia').value = bestPgg.maPhieuGiamGia;
            document.getElementById('idPhieuGiamGiaChiTiet').value = bestPgg.idPGGCT || '';
            document.getElementById('idPhieuGiamGia').value = bestPgg.idPhieuGiamGia;
            document.getElementById('soLuongPhieuGiamGia').value = bestPgg.soLuong || 0;
            document.getElementById('trangThaiPhieuGiamGia').value = bestPgg.trangThai || 'Đang diễn ra';
            document.getElementById('tienGiam').value = bestDiscount.toLocaleString() + ' VND';
            tinhTongThanhToan();
        } else {
            document.getElementById('phieuGiamGia').value = '';
            document.getElementById('tienGiam').value = '0 VND';
        }
    } catch (e) {
        console.warn('Cannot calculate best discount:', e);
    }
}

// Xuất file hóa đơn PDF
async function exportPDFWithTemplate(invoiceId) {
    try {
        const hoVaTenKhachHang = document.getElementById('hoVaTenKhachHang').value || "Khách hàng";
        const soDienThoaiKhachHang = document.getElementById('soDienThoaiKhachHang').value || "Chưa có SĐT";
        const tenSanBong = document.getElementById('tenSanBong').value || "Sân bóng";
        const thoiGianBatDauCa = document.getElementById('thoiGianBatDauCa').value || "";
        const thoiGianKetThucCa = document.getElementById('thoiGianKetThucCa').value || "";
        const ngayTaoHoaDon = document.getElementById('ngayTaoHoaDon').value || "";
        const tongTien = document.getElementById('tongTien').value || "0";
        const phuPhi = document.getElementById('tienPhuPhi').value || "0";
        const tienSan = document.getElementById('tienSan').value || "0";
        const tongTienPhaiTra = document.getElementById('tongTienPhaiTra').value || "0";
        const tienKhachDua = document.getElementById('tienKhachDua').value || "0";
        const tienTraLai = document.getElementById('tienTraLai').value || "0";

        const response = await fetch(`http://localhost:8080/hoa-don-chi-tiet/${selectedInvoiceId}`);
        const data = await response.json();
        const maHoaDonChiTiet = data.maHoaDonChiTiet;

        const qr = new QRious({ value: maHoaDonChiTiet, size: 80 });

        $.ajax({
            url: `http://localhost:8080/dich-vu-san-bong/dichVuSanBongTheoHoaDon/${invoiceId}`,
            type: 'GET',
            success: function (dataServices) {
                let serviceDetailsHTML = '';
                if (dataServices && dataServices.length > 0) {
                    serviceDetailsHTML += `
                        <table style="width: 100%; border-collapse: collapse; margin-bottom: 20px;">
                            <thead>
                                <tr style="border-bottom: 1px solid #ddd;">
                                    <th style="padding: 8px; text-align: left;">Dịch vụ</th>
                                    <th style="padding: 8px; text-align: center;">Số lượng</th>
                                    <th style="padding: 8px; text-align: right;">Đơn giá</th>
                                    <th style="padding: 8px; text-align: right;">Thành tiền</th>
                                </tr>
                            </thead>
                            <tbody>
                    `;
                    dataServices.forEach(item => {
                        const donGia = item.idDoThue ? item.donGiasDoThue : item.donGiasNuocUong;
                        const ten = item.idDoThue ? item.tenDoThue : item.tenNuocUong;
                        serviceDetailsHTML += `
                            <tr style="border-bottom: 1px solid #f1f5f9;">
                                <td style="padding: 8px;">${ten}</td>
                                <td style="padding: 8px; text-align: center;">${item.soLuong}</td>
                                <td style="padding: 8px; text-align: right;">${donGia.toLocaleString()} đ</td>
                                <td style="padding: 8px; text-align: right;">${item.tongTien.toLocaleString()} đ</td>
                            </tr>
                        `;
                    });
                    serviceDetailsHTML += '</tbody></table>';
                }

                const invoiceContent = `
                    <div style="font-family: Arial, sans-serif; padding: 25px; max-width: 650px; margin: auto; border: 1px solid #eee;">
                        <div style="display: flex; justify-content: space-between; align-items: center; border-bottom: 2px solid #10b981; padding-bottom: 15px; margin-bottom: 20px;">
                            <div>
                                <h2 style="color: #10b981; margin: 0; font-size: 24px;">HÓA ĐƠN THANH TOÁN</h2>
                                <p style="margin: 4px 0 0 0; color: #64748b;">Hệ thống sân thể thao LockPitch</p>
                            </div>
                            <img src="${qr.toDataURL()}" alt="QR Code" style="width: 70px; height: 70px;">
                        </div>
                        <div style="margin-bottom: 15px;">
                            <p><strong>Mã hóa đơn:</strong> ${maHoaDonChiTiet}</p>
                            <p><strong>Khách hàng:</strong> ${hoVaTenKhachHang} - ${soDienThoaiKhachHang}</p>
                            <p><strong>Sân thi đấu:</strong> ${tenSanBong} (${thoiGianBatDauCa} - ${thoiGianKetThucCa})</p>
                            <p><strong>Ngày lập:</strong> ${ngayTaoHoaDon}</p>
                        </div>
                        ${serviceDetailsHTML}
                        <div style="border-top: 1px solid #ddd; padding-top: 10px;">
                            <p style="display: flex; justify-content: space-between;"><span>Tiền sân:</span> <strong>${tienSan}</strong></p>
                            <p style="display: flex; justify-content: space-between;"><span>Tiền phụ phí:</span> <strong>${phuPhi}</strong></p>
                            <p style="display: flex; justify-content: space-between; font-size: 16px; color: #10b981;"><span>Tổng thanh toán:</span> <strong>${tongTienPhaiTra}</strong></p>
                            <p style="display: flex; justify-content: space-between;"><span>Tiền khách đưa:</span> <span>${tienKhachDua}</span></p>
                            <p style="display: flex; justify-content: space-between;"><span>Tiền trả lại:</span> <span>${tienTraLai}</span></p>
                        </div>
                        <p style="text-align: center; margin-top: 30px; color: #94a3b8; font-size: 12px;">Cảm ơn quý khách đã sử dụng dịch vụ của LockPitch!</p>
                    </div>
                `;

                if (window.html2pdf) {
                    const opt = {
                        margin: 10,
                        filename: `HoaDon_${maHoaDonChiTiet}.pdf`,
                        image: { type: 'jpeg', quality: 0.98 },
                        html2canvas: { scale: 2 },
                        jsPDF: { unit: 'mm', format: 'a4', orientation: 'portrait' }
                    };
                    html2pdf().from(invoiceContent).set(opt).save();
                }
            }
        });
    } catch (e) {
        console.error('Error exporting PDF:', e);
    }
}

// Thanh toán hóa đơn
async function thanhToan() {
    if (!selectedInvoiceId) {
        Swal.fire('Chú ý', 'Vui lòng chọn hóa đơn cần thanh toán!', 'warning');
        return;
    }

    const tienKhachDua = parseCurrency(document.getElementById('tienKhachDua').value) || 0;
    const tongTienPhaiTra = parseCurrency(document.getElementById('tongTienPhaiTra').value) || 0;

    if (tienKhachDua < tongTienPhaiTra) {
        Swal.fire({
            icon: 'warning',
            title: 'Tiền khách đưa chưa đủ',
            text: `Khách mới đưa ${tienKhachDua.toLocaleString()} đ, còn thiếu ${(tongTienPhaiTra - tienKhachDua).toLocaleString()} đ!`
        });
        return;
    }

    const confirm = await Swal.fire({
        title: 'Xác nhận thanh toán',
        text: `Xác nhận hoàn tất thanh toán hóa đơn với tổng tiền ${tongTienPhaiTra.toLocaleString()} đ?`,
        icon: 'question',
        showCancelButton: true,
        confirmButtonColor: '#10b981',
        cancelButtonColor: '#6b7280',
        confirmButtonText: 'Xác nhận thanh toán',
        cancelButtonText: 'Đóng'
    });

    if (!confirm.isConfirmed) return;

    try {
        const idNhanVien = currentEmployeeId || 1;
        const resDetail = await fetch(`http://localhost:8080/hoa-don-chi-tiet/${selectedInvoiceId}`);
        const data = await resDetail.json();

        const idPhieuGiamGia = document.getElementById('idPhieuGiamGia').value || null;
        const idPhieuGiamGiaChiTiet = document.getElementById('idPhieuGiamGiaChiTiet').value || null;
        const soLuongPhieuGiamGia = parseInt(document.getElementById('soLuongPhieuGiamGia').value, 10) || 0;
        const trangThaiPhieuGiamGia = document.getElementById('trangThaiPhieuGiamGia').value || '';
        const idKhachHang = document.getElementById('idKhachHang').value || null;
        const tongTien = parseCurrency(document.getElementById('tongTien').value) || 0;
        const tienCocHdct = parseCurrency(document.getElementById('tienCoc').value) || 0;
        const tienGiamGia = parseCurrency(document.getElementById('tienGiam').value) || 0;

        const payload = {
            idHoaDon: data.idHoaDon,
            idSanCa: data.idSanCa,
            idNhanVien: data.idNhanVien || idNhanVien,
            idphieuGiamGia: idPhieuGiamGia ? parseInt(idPhieuGiamGia) : null,
            tongTien,
            tienCocHdct,
            tienGiamGia: tienGiamGia || null,
            tongTienThucTe: tongTienPhaiTra,
        };

        const resThanhToan = await fetch(`http://localhost:8080/hoa-don-chi-tiet/thanh-toan/${selectedInvoiceId}`, {
            method: 'PUT',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(payload),
        });

        if (!resThanhToan.ok) {
            const errText = await resThanhToan.text().catch(() => '');
            throw new Error(`Máy chủ từ chối thanh toán (${resThanhToan.status}): ${errText}`);
        }

        // Chỉ xuất file hóa đơn PDF khi lưu thanh toán thành công
        try {
            await exportPDFWithTemplate(selectedInvoiceId);
        } catch (pdfErr) {
            console.warn('Lỗi khi xuất PDF hóa đơn:', pdfErr);
        }

        if (idPhieuGiamGiaChiTiet) {
            try {
                await fetch(`http://localhost:8080/api-phieu-giam-gia-chi-tiet/${idPhieuGiamGiaChiTiet}`, {
                    method: 'PUT',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ idPhieuGiamGia: parseInt(idPhieuGiamGia), idKhachHang, deletedAt: true }),
                });
            } catch (pggCtErr) {
                console.warn('Lỗi cập nhật chi tiết voucher:', pggCtErr);
            }
        }

        if (idPhieuGiamGia) {
            try {
                await fetch(`http://localhost:8080/api-phieu-giam-gia/update2/${idPhieuGiamGia}`, {
                    method: 'PUT',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({
                        soLuong: soLuongPhieuGiamGia - 1,
                        trangThai: soLuongPhieuGiamGia - 1 <= 0 ? 'Đã kết thúc' : trangThaiPhieuGiamGia,
                        deletedAt: soLuongPhieuGiamGia - 1 <= 0,
                    }),
                });
            } catch (pggErr) {
                console.warn('Lỗi cập nhật số lượng voucher:', pggErr);
            }
        }

        Swal.fire({
            icon: 'success',
            title: 'Thanh toán thành công!',
            text: 'Hóa đơn đã được thanh toán và lưu vào hệ thống.',
            confirmButtonColor: '#10b981'
        });

        // Reset trạng thái sau thanh toán
        selectedInvoiceId = null;
        $('#paymentForm').hide();
        $('#noInvoiceSelectedPlaceholder').show();
        disablePaymentControls(true);

        // Nạp lại danh sách hóa đơn
        fetchData(0, '', currentActiveOrderTab, 'dang-hoat-dong-table', 'pagination-container', false);
    } catch (error) {
        console.error('Lỗi khi thanh toán:', error);
        showErrorToast('Lỗi khi xử lý thanh toán.');
    }
}

// Lấy tham số thời gian check-in
async function fetchCheckInTimeParam() {
    try {
        const response = await fetch('http://localhost:8080/tham-so/searchMaFake/TS_Gio_Check_In');
        if (!response.ok) throw new Error();
        const data = await response.json();
        return { value: parseInt(data.giaTri, 10), type: data.typeGiaTri };
    } catch (error) {
        return { value: 0, type: 'phút' };
    }
}
