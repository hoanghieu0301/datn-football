// Khởi tạo trang quản lý phiếu giảm giá
document.addEventListener("DOMContentLoaded", function () {
    const cardBody1 = document.getElementById('tableCardBody1');
    if (cardBody1) {
        renderFilterToolbar(cardBody1);
    }
    showLoading();
    fetchDataAndRenderTable();
    hideLoading();
});

function renderFilterToolbar(container) {
    if (!container) return;
    container.innerHTML = `
        <div class="filter-panel mb-0 p-0 border-0 shadow-none">
            <div class="row align-items-center mb-3">
                <div class="col-12 col-md-8 mb-2 mb-md-0">
                    <div class="input-group">
                        <div class="input-group-prepend">
                            <span class="input-group-text bg-white border-right-0" style="border-radius: 8px 0 0 8px;">
                                <i class="fe fe-search text-muted"></i>
                            </span>
                        </div>
                        <input class="form-control border-left-0" id="search" oninput="searchPGG(this.value)" placeholder="Tìm kiếm voucher theo mã hoặc tên..." type="text" style="border-radius: 0 8px 8px 0;">
                    </div>
                </div>
                <div class="col-12 col-md-4 d-flex justify-content-md-end align-items-center" style="gap: 8px;">
                    <button class="btn btn-outline-success font-weight-bold" onclick="exportToExcel()" title="Xuất dữ liệu Excel" type="button" style="border-radius: 8px;">
                        <i class="fe fe-download mr-1"></i> Xuất Excel
                    </button>
                    <button class="btn btn-outline-secondary font-weight-bold" onclick="resetFilters()" title="Đặt lại bộ lọc" type="button" style="border-radius: 8px;">
                        <i class="fe fe-rotate-ccw mr-1"></i> Làm mới
                    </button>
                    <button class="btn btn-success font-weight-bold shadow-sm" onclick="showAddForm(this)" title="Thêm phiếu giảm giá mới" type="button" style="border-radius: 8px; background-color: #16a34a; border-color: #16a34a;">
                        <i class="fe fe-plus mr-1"></i> Thêm mới
                    </button>
                </div>
            </div>

            <div class="row align-items-center pt-3 border-top">
                <div class="col-12 col-md-6 col-lg-5 mb-2 mb-lg-0">
                    <div class="d-flex align-items-center" style="gap: 8px;">
                        <span class="font-weight-bold text-muted small" style="white-space: nowrap;"><i class="fe fe-calendar text-success mr-1"></i> Thời gian:</span>
                        <input class="form-control form-control-sm" id="searchStartDate" onchange="searchByDate()" type="date" style="border-radius: 6px;">
                        <span class="text-muted small">-</span>
                        <input class="form-control form-control-sm" id="searchEndDate" onchange="searchByDate()" type="date" style="border-radius: 6px;">
                    </div>
                </div>
                <div class="col-12 col-md-6 col-lg-7 d-flex flex-wrap justify-content-md-end align-items-center" style="gap: 8px;">
                    <div class="dropdown">
                        <button class="btn btn-sm btn-outline-secondary dropdown-toggle font-weight-semibold" data-toggle="dropdown" id="actionMenuButton1" type="button" style="border-radius: 6px;">
                            Kiểu: Tất cả
                        </button>
                        <div class="dropdown-menu dropdown-menu-right shadow-sm" aria-labelledby="actionMenuButton1" style="border-radius: 8px;">
                            <a class="dropdown-item" href="javascript:void(0)" onclick="setDoiTuongApDung(null)">Tất cả</a>
                            <a class="dropdown-item" href="javascript:void(0)" onclick="setDoiTuongApDung(true)">Cá nhân</a>
                            <a class="dropdown-item" href="javascript:void(0)" onclick="setDoiTuongApDung(false)">Công khai</a>
                        </div>
                    </div>

                    <div class="dropdown">
                        <button class="btn btn-sm btn-outline-secondary dropdown-toggle font-weight-semibold" data-toggle="dropdown" id="actionMenuButton2" type="button" style="border-radius: 6px;">
                            Loại: Tất cả
                        </button>
                        <div class="dropdown-menu dropdown-menu-right shadow-sm" aria-labelledby="actionMenuButton2" style="border-radius: 8px;">
                            <a class="dropdown-item" href="javascript:void(0)" onclick="setHinhThucGiamGia(null)">Tất cả</a>
                            <a class="dropdown-item" href="javascript:void(0)" onclick="setHinhThucGiamGia(true)">Giảm theo %</a>
                            <a class="dropdown-item" href="javascript:void(0)" onclick="setHinhThucGiamGia(false)">Giảm theo VNĐ</a>
                        </div>
                    </div>

                    <div class="dropdown">
                        <button class="btn btn-sm btn-outline-secondary dropdown-toggle font-weight-semibold" data-toggle="dropdown" id="actionMenuButton3" type="button" style="border-radius: 6px;">
                            Trạng thái: Tất cả
                        </button>
                        <div class="dropdown-menu dropdown-menu-right shadow-sm" aria-labelledby="actionMenuButton3" style="border-radius: 8px;">
                            <a class="dropdown-item" href="javascript:void(0)" onclick="setStatusFilter(null)">Tất cả</a>
                            <a class="dropdown-item" href="javascript:void(0)" onclick="setStatusFilter('Đang diễn ra')">Đang diễn ra</a>
                            <a class="dropdown-item" href="javascript:void(0)" onclick="setStatusFilter('Sắp diễn ra')">Sắp diễn ra</a>
                            <a class="dropdown-item" href="javascript:void(0)" onclick="setStatusFilter('Đã kết thúc')">Đã kết thúc</a>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    `;
}

let initialTableData = [];
let currentSearchQuery = "";
let currentSearchStartDate = "";
let currentSearchEndDate = "";
let currentDoiTuongApDung = null;
let currentHinhThucGiamGia = null;
let currentStatusFilter = null;


function fetchDataAndRenderTable(page = 0, size = 10) {
    let apiURL = `/api-phieu-giam-gia/search-and-filter?page=${page}&size=${size}`;

    if (currentSearchQuery) {
        apiURL += `&keyword=${encodeURIComponent(currentSearchQuery)}`;
    }
    if (currentSearchStartDate) {
        apiURL += `&ngayBatDau=${encodeURIComponent(currentSearchStartDate)}`;
    }
    if (currentSearchEndDate) {
        apiURL += `&ngayKetThuc=${encodeURIComponent(currentSearchEndDate)}`;
    }
    if (currentDoiTuongApDung !== null) {
        apiURL += `&doiTuongApDung=${currentDoiTuongApDung}`;
    }
    if (currentHinhThucGiamGia !== null) {
        apiURL += `&hinhThucGiamGia=${currentHinhThucGiamGia}`;
    }
    if (currentStatusFilter) {
        apiURL += `&trangThai=${encodeURIComponent(currentStatusFilter)}`;
    }


    fetch(apiURL)
        .then(response => response.json())
        .then(data => {
            renderTable(data, page, size);
        })
}

function renderTable(data) {
    const tableData = data.content || data;
    if (!Array.isArray(tableData)) {
        return;
    }
    initialTableData = tableData;
    const tableBody = document.getElementById('tableBody');
    tableBody.innerHTML = '';

    const validVouchers = tableData.filter(pgg => !pgg.deletedAt);

    if (validVouchers.length === 0) {
        tableBody.innerHTML = `<tr><td colspan="9" class="text-center py-4 text-muted font-italic">Không có phiếu giảm giá nào</td></tr>`;
        return;
    }

    validVouchers.forEach((phieuGiamGia, index) => {
        const mucGiamText = phieuGiamGia.hinhThucGiamGia ? `${phieuGiamGia.mucGiam} %` : `${phieuGiamGia.mucGiam ? phieuGiamGia.mucGiam.toLocaleString() : 0} VND`;
        const ngayBatDauFormatted = new Date(phieuGiamGia.ngayBatDau).toLocaleDateString('vi-VN');
        const ngayKetThucFormatted = new Date(phieuGiamGia.ngayKetThuc).toLocaleDateString('vi-VN');
        const now = new Date();
        const ngayKetThuc = new Date(phieuGiamGia.ngayKetThuc);
        const isSwitchChecked = (phieuGiamGia.trangThai === 'Sắp diễn ra' || phieuGiamGia.trangThai === 'Đang diễn ra')
            && phieuGiamGia.soLuong > 0 && ngayKetThuc >= now;
        const isSwitchHidden = ngayKetThuc < now;
        const row = `
            <tr>
                <td class="font-weight-bold text-muted">${index + 1}</td>
                <td class="font-weight-bold text-primary">${phieuGiamGia.maPhieuGiamGia}</td>
                <td class="font-weight-bold text-dark text-left">${phieuGiamGia.tenPhieuGiamGia}</td>
                <td class="text-center">
                    <span class="${phieuGiamGia.doiTuongApDung ? 'badge badge-info' : 'badge badge-success'} px-2 py-1 font-weight-bold">
                        <i class="fe ${phieuGiamGia.doiTuongApDung ? 'fe-user' : 'fe-globe'} mr-1"></i>${phieuGiamGia.doiTuongApDung ? "Cá nhân" : "Công khai"}
                    </span>
                </td>
                <td class="font-weight-bold text-success">${mucGiamText}</td>
                <td class="font-weight-bold">${phieuGiamGia.soLuong}</td>
                <td><span class="badge-ca">${ngayBatDauFormatted} - ${ngayKetThucFormatted}</span></td>
                <td>
                    <span class="${phieuGiamGia.trangThai === 'Đã kết thúc' ? 'badge badge-secondary' : phieuGiamGia.trangThai === 'Sắp diễn ra' ? 'badge badge-warning text-dark' : 'badge badge-success'} px-2 py-1 font-weight-bold">
                        ${phieuGiamGia.trangThai}
                    </span>
                </td>
                <td class="text-center align-middle">
                    <div class="d-flex align-items-center justify-content-center" style="gap: 6px;">
                        <button class="btn btn-sm btn-outline-primary" type="button" onclick="showUpdate(${phieuGiamGia.id})" title="Chỉnh sửa voucher" style="border-radius: 6px; padding: 4px 8px;">
                            <i class="fe fe-edit-2"></i>
                        </button>
                        <button class="btn btn-sm btn-outline-danger" type="button" onclick="deleteVoucher(${phieuGiamGia.id}, '${phieuGiamGia.maPhieuGiamGia}')" title="Xóa voucher" style="border-radius: 6px; padding: 4px 8px;">
                            <i class="fe fe-trash-2"></i>
                        </button>
                        <div class="custom-control custom-switch mb-0" ${isSwitchHidden ? 'style="display: none;"' : ''}>
                            <input type="checkbox" class="custom-control-input" id="switch-${phieuGiamGia.id}" 
                                   data-id="${phieuGiamGia.id}" ${isSwitchChecked ? 'checked' : ''} 
                                   onchange="updateVoucherStatus(this)" title="Bật/Tắt hoạt động"
                                   ${!isSwitchChecked ? 'disabled' : ''}>
                            <label class="custom-control-label cursor-pointer" for="switch-${phieuGiamGia.id}"></label>
                        </div>
                    </div>
                </td>
            </tr>
        `;
        tableBody.insertAdjacentHTML('beforeend', row);
    });

    const paginationElement = document.getElementById('pagination');
    paginationElement.innerHTML = '';

    const totalPages = data.totalPages;
    const currentPage = data.number;

    // Nút "Lùi"
    if (currentPage > 0) {
        const previousButton = `<li class="page-item"><a class="page-link" href="#" onclick="fetchDataAndRenderTable(${currentPage - 1}, ${data.size})" style="color: green"><</a></li>`;
        paginationElement.insertAdjacentHTML('beforeend', previousButton);
    }

    // Dropdown để chọn trang
    const selectWrapper = document.createElement('li');
    selectWrapper.className = 'page-item';
    const select = document.createElement('select');
    select.className = 'custom-select'; // Thêm margin để tạo khoảng cách với các nút
    for (let i = 0; i < totalPages; i++) {
        const option = document.createElement('option');
        option.value = i;
        option.textContent = `Trang ${i + 1}`;
        if (i === currentPage) {
            option.selected = true; // Đánh dấu trang hiện tại
        }
        select.appendChild(option);
    }
    select.addEventListener('change', (event) => {
        const selectedPage = parseInt(event.target.value);
        fetchDataAndRenderTable(selectedPage, data.size); // Gọi hàm fetch dữ liệu trang mới
    });
    selectWrapper.appendChild(select);
    paginationElement.appendChild(selectWrapper);

    // Nút "Tiến"
    if (currentPage < totalPages - 1) {
        const nextButton = `<li class="page-item"><a class="page-link" href="#" onclick="fetchDataAndRenderTable(${currentPage + 1}, ${data.size})" style="color: green">></a></li>`;
        paginationElement.insertAdjacentHTML('beforeend', nextButton);
    }
}

function searchByDate() {
    currentSearchStartDate = document.getElementById('searchStartDate').value;
    currentSearchEndDate = document.getElementById('searchEndDate').value;
    fetchDataAndRenderTable();
}

function showLoading() {
    document.getElementById('loadingOverlay').classList.remove('loading-hidden');
}

function hideLoading() {
    document.getElementById('loadingOverlay').classList.add('loading-hidden');
}

function searchPGG(query) {
    currentSearchQuery = query.trim() === "" ? null : query;
    fetchDataAndRenderTable();
}

function setDoiTuongApDung(doiTuongApDung) {
    currentDoiTuongApDung = doiTuongApDung;
    updateButtonContent('actionMenuButton1', doiTuongApDung ? 'Cá nhân' : 'Công khai');
    fetchDataAndRenderTable();
}

function setHinhThucGiamGia(hinhThucGiamGia) {
    currentHinhThucGiamGia = hinhThucGiamGia;
    updateButtonContent('actionMenuButton2', hinhThucGiamGia ? 'Giảm theo %' : 'Giảm theo VND');
    fetchDataAndRenderTable();
}

function setStatusFilter(statusFilter) {
    currentStatusFilter = statusFilter;
    updateButtonContent('actionMenuButton3', statusFilter);
    fetchDataAndRenderTable();
}

function updateButtonContent(buttonId, content) {
    const button = document.getElementById(buttonId);
    if (button) {
        button.textContent = content;
    }
}

// Hàm resetFilters để reset các giá trị của các trường lọc về giá trị mặc định
function resetFilters() {
    document.getElementById("search").value = ""; // Reset trường tìm kiếm
    document.getElementById("searchStartDate").value = ""; // Reset trường ngày bắt đầu
    document.getElementById("searchEndDate").value = ""; // Reset trường ngày kết thúc

    // Đặt lại các biến lưu trữ filter về giá trị mặc định
    currentSearchQuery = "";
    currentSearchStartDate = "";
    currentSearchEndDate = "";
    currentDoiTuongApDung = null;
    currentHinhThucGiamGia = null;
    currentStatusFilter = null;

    // Đặt lại nội dung của các dropdown về mặc định
    updateButtonContent('actionMenuButton1', 'Kiểu ');
    updateButtonContent('actionMenuButton2', 'Loại ');
    updateButtonContent('actionMenuButton3', 'Trạng thái ');

    fetchDataAndRenderTable(); // Gọi lại hàm để fetch và render lại bảng dữ liệu
}

//Ket thuc phan trang

//Notification
function showSuccessToast(message) {
    Toastify({
        text: message,
        duration: 3000,
        gravity: "top",
        position: "right",
        style: {
            background: "#4CAF50",
        },
        stopOnFocus: true
    }).showToast();
}

function showErrorToast(message) {
    Toastify({
        text: message,
        duration: 3000,
        gravity: "top",
        position: "right",
        style: {
            background: "#f44336",
        },
        stopOnFocus: true
    }).showToast();
}

// Confirm SweetAlert2
async function deleteVoucher(id, ma) {
    const result = await Swal.fire({
        title: 'Xóa phiếu giảm giá?',
        text: `Bạn có chắc chắn muốn xóa phiếu giảm giá "${ma}"?`,
        icon: 'warning',
        showCancelButton: true,
        confirmButtonColor: '#dc2626',
        cancelButtonColor: '#6b7280',
        confirmButtonText: 'Đồng ý xóa',
        cancelButtonText: 'Hủy'
    });

    if (!result.isConfirmed) return;

    try {
        let res = await fetch(`http://localhost:8080/api-phieu-giam-gia/${id}`, {
            method: 'DELETE'
        });

        if (!res.ok) {
            res = await fetch(`http://localhost:8080/api-phieu-giam-gia/update2/${id}`, {
                method: 'PUT',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    deletedAt: true,
                    trangThai: 'Đã kết thúc',
                    soLuong: 0
                })
            });
        }

        if (res.ok) {
            Swal.fire({
                title: 'Đã xóa!',
                text: `Phiếu giảm giá "${ma}" đã được xóa thành công.`,
                icon: 'success',
                timer: 1500,
                showConfirmButton: false
            });
            showSuccessToast('Đã xóa phiếu giảm giá thành công');
            fetchDataAndRenderTable();
        } else {
            const err = await res.json().catch(() => ({}));
            throw new Error(err.message || 'Không thể xóa phiếu giảm giá');
        }
    } catch (e) {
        Swal.fire('Lỗi', `Có lỗi xảy ra: ${e.message}`, 'error');
        showErrorToast('Lỗi khi xóa phiếu giảm giá');
    }
}

//Update trang thai
function updateVoucherStatus(checkbox) {
    const idPhieuGiamGia = checkbox.dataset.id;
    const isChecked = checkbox.checked;
    if (!checkbox.id.startsWith('switch-')) {
        // Nếu không phải là switch, không thực hiện
        return;
    }
    // Confirm action using SweetAlert2
    Swal.fire({
        title: 'Xác nhận',
        text: 'Bạn chắc chắn muốn kết thúc phiếu giảm giá?',
        icon: 'question',
        showCancelButton: true,
        confirmButtonText: 'Có',
        cancelButtonText: 'Không'
    }).then((result) => {
        if (result.isConfirmed) {
            // Update status
            fetch(`/api-phieu-giam-gia/${idPhieuGiamGia}`)
                .then(response => response.json())
                .then(data => {
                    const currentStatus = data.trangThai;

                    if ((currentStatus === 'Sắp diễn ra' || currentStatus === 'Đang diễn ra') && !isChecked) {

                        fetch(`http://localhost:8080/api-phieu-giam-gia-chi-tiet/${idPhieuGiamGia}/ket-thuc`, {
                            method: 'PUT',
                            headers: {
                                'Content-Type': 'application/json'
                            },
                        })
                            .then(response => {
                                if (!response.ok) {
                                    throw new Error('Failed to update status');
                                }
                                fetchDataAndRenderTable();
                            })
                            .then(data => {
                                Swal.fire({
                                    title: 'Cập nhật trạng thái thành công',
                                    text: 'Cập nhật trạng thái thành công',
                                    icon: 'success'
                                });
                                showSuccessToast('Cập nhật trạng thái thành công');
                                // Refresh table data
                                fetchDataAndRenderTable();
                            })
                            .catch(error => {
                                Swal.fire({
                                    title: 'Error',
                                    text: 'Không thể cập nhật trạng thái',
                                    icon: 'error'
                                });
                                showErrorToast('Không thể cập nhật trạng thái');
                                fetchDataAndRenderTable();
                            });
                    } else {
                    }
                })
                .catch(error => {
                    Swal.fire({
                        title: 'Error',
                        text: 'Failed to fetch current status.',
                        icon: 'error'
                    });
                    fetchDataAndRenderTable();
                });
        } else if (result.dismiss === Swal.DismissReason.cancel) {
            fetchDataAndRenderTable();
        }
    });
}

//Add

var selectedButton = null;

// Biến quản lý khách hàng áp dụng cho phiếu giảm giá
let globalCustomerList = [];
let selectedCustomerIds = new Set();
let currentKHSearch = '';
let currentKHPage = 1;
const KH_PAGE_SIZE = 5;

function selectButton(type) {
    if (type === 'VND') {
        const radVND = document.getElementById('hinhThucGiamGiaVND');
        if (radVND) radVND.checked = true;
        selectedButton = 'VND';
        updateTextColor('VND');
    } else if (type === 'Percent') {
        const radPercent = document.getElementById('hinhThucGiamGiaPercent');
        if (radPercent) radPercent.checked = true;
        selectedButton = 'Percent';
        updateTextColor('Percent');
    }
}

function updateTextColor(type) {
    var btnVND = document.getElementById('btnVND');
    var btnPercent = document.getElementById('btnPercent');
    const giaTriToiDa = document.getElementById('giaTriToiDa');
    const mucGiam = document.getElementById('mucGiam');
    if (!btnVND || !btnPercent) return;

    if (type === 'VND') {
        btnVND.classList.add('btn-success', 'text-white');
        btnVND.classList.remove('btn-outline-success');
        btnPercent.classList.remove('btn-success', 'text-white');
        btnPercent.classList.add('btn-outline-success');
        if (giaTriToiDa) {
            giaTriToiDa.disabled = false;
            giaTriToiDa.placeholder = 'Không giới hạn (để trống hoặc nhập tối đa)';
        }
        if (mucGiam) {
            mucGiam.placeholder = 'Nhập số tiền giảm (VNĐ)';
        }
    } else if (type === 'Percent') {
        btnPercent.classList.add('btn-success', 'text-white');
        btnPercent.classList.remove('btn-outline-success');
        btnVND.classList.remove('btn-success', 'text-white');
        btnVND.classList.add('btn-outline-success');
        if (giaTriToiDa) {
            giaTriToiDa.disabled = false;
            giaTriToiDa.placeholder = 'Nhập giá trị giảm tối đa (VNĐ)';
        }
        if (mucGiam) {
            mucGiam.placeholder = 'Nhập % giảm (1 - 100)';
        }
    }
}

async function checkDuplicateMaPhieuGiamGia(maPhieuGiamGia) {
    const response = await fetch(`/api-phieu-giam-gia/check-duplicate/${encodeURIComponent(maPhieuGiamGia)}`);
    if (!response.ok) {
        throw new Error('Không thể kiểm tra mã phiếu giảm giá');
    }
    return await response.json();
}

function showAddForm() {
    selectedCustomerIds.clear();
    currentKHSearch = '';
    currentKHPage = 1;

    const cardBody = document.getElementById('tableCardBody');
    const cardBody1 = document.getElementById('tableCardBody1');
    if (cardBody) cardBody.style.display = 'none';

    // Khởi tạo form
    renderAddForm(cardBody1);

    // Mặc định chọn "Công khai" khi mở form
    const doiTuongTatCa = document.getElementById('doiTuongTatCa');
    if (doiTuongTatCa) {
        doiTuongTatCa.checked = true;
        const tableBenPhai = document.getElementById('tableBenPhai');
        if (tableBenPhai) tableBenPhai.style.display = 'none';
        const formCol = document.getElementById('formLeftCol');
        if (formCol) formCol.className = 'col-12';
        const soLuong = document.getElementById('soLuong');
        if (soLuong) soLuong.disabled = false;
    }

    // Mặc định chọn VNĐ
    selectButton('VND');

    // Thêm sự kiện cho form và trạng thái
    setupEventListeners();
    handleAddFormSubmit();
}

function renderAddForm(container) {
    const formHTML = `
        <div class="card border-0 shadow-sm" style="border-radius: 12px;">
            <div class="card-header bg-white py-3 px-4 border-bottom d-flex justify-content-between align-items-center">
                <div>
                    <h5 class="mb-0 font-weight-bold text-dark"><i class="fe fe-plus-circle text-success mr-2"></i>Thêm mới phiếu giảm giá</h5>
                    <small class="text-muted">Thiết lập chương trình khuyến mại, mã voucher giảm giá cho khách hàng</small>
                </div>
                <button type="button" class="btn btn-sm btn-outline-secondary font-weight-bold" onclick="cancelAdd()" style="border-radius: 6px;">
                    <i class="fe fe-arrow-left mr-1"></i> Quay lại
                </button>
            </div>
            <div class="card-body p-4">
                <form id="addForm">
                    <div class="row">
                        ${renderLeftTable()}
                        ${renderRightCustomerTable()}
                    </div>
                    <div class="mt-4 pt-3 border-top d-flex justify-content-end align-items-center" style="gap: 10px;">
                        <button type="button" class="btn btn-light border font-weight-bold px-4 py-2" onclick="cancelAdd()" style="border-radius: 8px;">
                            <i class="fe fe-x mr-1"></i> Hủy
                        </button>
                        <button type="submit" class="btn btn-success font-weight-bold px-4 py-2 shadow-sm" style="border-radius: 8px; background-color: #16a34a; border-color: #16a34a;">
                            <i class="fe fe-check mr-1"></i> Lưu phiếu giảm giá
                        </button>
                    </div>
                </form>
            </div>
        </div>
    `;
    container.innerHTML = formHTML;
}

function renderLeftTable() {
    return `
        <div class="col-12" id="formLeftCol">
            <input type="text" class="form-control" id="id" hidden>
            <div class="form-row">
                <div class="form-group col-12 col-md-6 mb-3">
                    <label class="font-weight-bold text-dark small mb-1" for="maPhieuGiamGia">Mã phiếu giảm giá <span class="text-danger">*</span></label>
                    <input type="text" class="form-control" id="maPhieuGiamGia" placeholder="Nhập mã (hoặc để trống tự tạo mã)" style="border-radius: 8px;">
                    <span id="maPhieuGiamGiaError" class="text-danger small font-weight-semibold"></span>
                </div>
                <div class="form-group col-12 col-md-6 mb-3">
                    <label class="font-weight-bold text-dark small mb-1" for="tenPhieuGiamGia">Tên phiếu giảm giá <span class="text-danger">*</span></label>
                    <input type="text" class="form-control" id="tenPhieuGiamGia" placeholder="Nhập tên phiếu giảm giá" style="border-radius: 8px;">
                    <span id="tenPhieuGiamGiaError" class="text-danger small font-weight-semibold"></span>
                </div>
            </div>

            <div class="form-row">
                <div class="form-group col-12 col-md-6 mb-3">
                    <label class="font-weight-bold text-dark small mb-1" for="mucGiam">Mức giảm <span class="text-danger">*</span></label>
                    <div class="input-group">
                        <input type="number" class="form-control" id="mucGiam" placeholder="Nhập mức giảm" style="border-radius: 8px 0 0 8px;">
                        <div class="input-group-append">
                            <div class="btn-group" role="group">
                                <button type="button" class="btn btn-outline-success font-weight-bold px-3 shadow-none" id="btnVND" onclick="selectButton('VND')" style="border-radius: 0;">VNĐ</button>
                                <button type="button" class="btn btn-outline-success font-weight-bold px-3 shadow-none" id="btnPercent" onclick="selectButton('Percent')" style="border-radius: 0 8px 8px 0;">%</button>
                            </div>
                        </div>
                    </div>
                    <div style="display: none;">
                        <input type="radio" name="hinhThucGiamGia" id="hinhThucGiamGiaVND" value="false" checked>
                        <input type="radio" name="hinhThucGiamGia" id="hinhThucGiamGiaPercent" value="true">
                    </div>
                    <span id="mucGiamError" class="text-danger small font-weight-semibold"></span>
                </div>
                <div class="form-group col-12 col-md-6 mb-3">
                    <label class="font-weight-bold text-dark small mb-1" for="giaTriToiDa">Giá trị giảm tối đa</label>
                    <div class="input-group">
                        <input type="number" class="form-control" id="giaTriToiDa" placeholder="Không giới hạn (để trống hoặc nhập tối đa)" style="border-radius: 8px 0 0 8px;">
                        <div class="input-group-append">
                            <span class="input-group-text font-weight-bold text-muted bg-light" style="border-radius: 0 8px 8px 0;">VNĐ</span>
                        </div>
                    </div>
                    <span id="giaTriToiDaError" class="text-danger small font-weight-semibold"></span>
                </div>
            </div>

            <div class="form-row">
                <div class="form-group col-12 col-md-6 mb-3">
                    <label class="font-weight-bold text-dark small mb-1" for="soLuong">Số lượng phát hành <span class="text-danger">*</span></label>
                    <div class="input-group">
                        <input type="number" class="form-control" id="soLuong" placeholder="Nhập số lượng phát hành" style="border-radius: 8px 0 0 8px;">
                        <div class="input-group-append">
                            <span class="input-group-text font-weight-bold text-muted bg-light" style="border-radius: 0 8px 8px 0;">Lượt</span>
                        </div>
                    </div>
                    <small class="text-muted font-italic" id="soLuongHint" style="display: none;"><i class="fe fe-info mr-1"></i>Tự động tính theo số khách hàng được chọn</small>
                    <span id="soLuongError" class="text-danger small font-weight-semibold"></span>
                </div>
                <div class="form-group col-12 col-md-6 mb-3">
                    <label class="font-weight-bold text-dark small mb-1" for="dieuKienSuDung">Đơn hàng tối thiểu <span class="text-danger">*</span></label>
                    <div class="input-group">
                        <input type="number" class="form-control" id="dieuKienSuDung" placeholder="Nhập giá trị đơn hàng tối thiểu" style="border-radius: 8px 0 0 8px;">
                        <div class="input-group-append">
                            <span class="input-group-text font-weight-bold text-muted bg-light" style="border-radius: 0 8px 8px 0;">VNĐ</span>
                        </div>
                    </div>
                    <span id="dieuKienSuDungError" class="text-danger small font-weight-semibold"></span>
                </div>
            </div>

            <div class="form-row">
                <div class="form-group col-12 col-md-6 mb-3">
                    <label class="font-weight-bold text-dark small mb-1" for="ngayBatDau">Ngày bắt đầu <span class="text-danger">*</span></label>
                    <input type="date" class="form-control" id="ngayBatDau" style="border-radius: 8px;">
                    <span id="ngayBatDauError" class="text-danger small font-weight-semibold"></span>
                </div>
                <div class="form-group col-12 col-md-6 mb-3">
                    <label class="font-weight-bold text-dark small mb-1" for="ngayKetThuc">Ngày kết thúc <span class="text-danger">*</span></label>
                    <input type="date" class="form-control" id="ngayKetThuc" style="border-radius: 8px;">
                    <span id="ngayKetThucError" class="text-danger small font-weight-semibold"></span>
                </div>
            </div>

            <div class="form-row">
                <div class="form-group col-12 mb-3">
                    <label class="font-weight-bold text-dark small mb-2 d-block">Đối tượng áp dụng <span class="text-danger">*</span></label>
                    <div class="d-flex align-items-center flex-wrap" style="gap: 20px;">
                        <div class="custom-control custom-radio">
                            <input class="custom-control-input" type="radio" name="doiTuongApDung" id="doiTuongTatCa" value="false" checked>
                            <label class="custom-control-label font-weight-semibold cursor-pointer" for="doiTuongTatCa">
                                <i class="fe fe-globe text-primary mr-1"></i> Công khai <small class="text-muted">(Áp dụng tất cả khách hàng)</small>
                            </label>
                        </div>
                        <div class="custom-control custom-radio">
                            <input class="custom-control-input" type="radio" name="doiTuongApDung" id="doiTuongCaNhan" value="true">
                            <label class="custom-control-label font-weight-semibold cursor-pointer" for="doiTuongCaNhan">
                                <i class="fe fe-user-check text-success mr-1"></i> Cá nhân <small class="text-muted">(Chọn khách hàng cụ thể)</small>
                            </label>
                        </div>
                    </div>
                </div>
            </div>

            <div class="form-row">
                <div class="form-group col-12 col-md-6 mb-3">
                    <label class="font-weight-bold text-dark small mb-1" for="ghiChu">Ghi chú</label>
                    <input type="text" class="form-control" id="ghiChu" placeholder="Nhập mô tả hoặc ghi chú (tùy chọn)" style="border-radius: 8px;">
                </div>
                <div class="form-group col-12 col-md-6 mb-3">
                    <label class="font-weight-bold text-dark small mb-1" for="trangThai">Trạng thái phiếu</label>
                    <input type="text" class="form-control bg-light font-weight-bold text-success" id="trangThai" readonly style="border-radius: 8px;">
                    <input type="text" class="form-control" id="deletedAt" hidden>
                </div>
            </div>
        </div>
    `;
}

function renderRightCustomerTable() {
    return `
        <div class="col-xl-7 col-lg-7 col-12" id="tableBenPhai" style="display: none;">
            <div class="card border shadow-sm mb-3" style="border-radius: 12px; border-color: #e2e8f0 !important; background: #ffffff;">
                <div class="card-header bg-white py-3 px-3 border-bottom d-flex flex-wrap justify-content-between align-items-center" style="gap: 8px;">
                    <div class="d-flex align-items-center" style="gap: 10px;">
                        <span class="rounded-circle p-2 text-success d-inline-flex align-items-center justify-content-center" style="width: 36px; height: 36px; background: #ecfdf5;">
                            <i class="fe fe-users" style="font-size: 18px;"></i>
                        </span>
                        <div>
                            <h6 class="mb-0 font-weight-bold text-dark" style="font-size: 14px;">Chọn khách hàng áp dụng</h6>
                            <small class="text-muted">Chỉ những khách hàng được tích chọn mới được dùng voucher này</small>
                        </div>
                    </div>
                    <div class="d-flex align-items-center flex-wrap" style="gap: 6px;">
                        <span class="badge badge-success px-2 py-1 font-weight-bold" id="badgeSelectedCount" style="font-size: 12px; border-radius: 6px; background-color: #16a34a;">
                            Đã chọn: <b id="countSelectedKH">0</b> KH
                        </span>
                        <button type="button" class="btn btn-sm btn-outline-success font-weight-bold py-1 px-2" onclick="toggleSelectAllPage(true)" style="border-radius: 6px; font-size: 12px;">
                            <i class="fe fe-check mr-1"></i>Chọn trang này
                        </button>
                        <button type="button" class="btn btn-sm btn-outline-danger font-weight-bold py-1 px-2" onclick="clearAllSelectedKH()" style="border-radius: 6px; font-size: 12px;">
                            <i class="fe fe-trash-2 mr-1"></i>Bỏ chọn hết
                        </button>
                    </div>
                </div>
                <div class="card-body p-3">
                    <!-- Ô tìm kiếm -->
                    <div class="input-group mb-3">
                        <div class="input-group-prepend">
                            <span class="input-group-text bg-white border-right-0 text-muted" style="border-radius: 8px 0 0 8px;">
                                <i class="fe fe-search"></i>
                            </span>
                        </div>
                        <input class="form-control border-left-0" id="searchKH" placeholder="Tìm theo tên khách, mã KH, SĐT, Email..." type="text" style="border-radius: 0 8px 8px 0; font-size: 13px;">
                    </div>

                    <!-- Bảng khách hàng -->
                    <div class="table-responsive rounded border mb-2" style="max-height: 380px; overflow-y: auto;">
                        <table class="table table-hover table-sm mb-0" id="tableKhachHangContainer" style="font-size: 13px; table-layout: fixed; width: 100%;">
                            <thead class="bg-light sticky-top" style="z-index: 2;">
                                <tr>
                                    <th class="text-center" style="width: 44px;">
                                        <input type="checkbox" id="checkAllKHHeader" onchange="toggleSelectAllPage(this.checked)" style="width: 16px; height: 16px; cursor: pointer;">
                                    </th>
                                    <th style="width: 85px;">Mã KH</th>
                                    <th style="width: 175px;">Khách hàng & SĐT</th>
                                    <th>Email</th>
                                </tr>
                            </thead>
                            <tbody id="khachHangTableBody">
                                <!-- Dynamic rows -->
                            </tbody>
                        </table>
                    </div>

                    <!-- Phân trang -->
                    <div class="d-flex flex-wrap justify-content-between align-items-center pt-2 border-top">
                        <small class="text-muted" id="khachHangPagingInfo">Đang tải danh sách khách hàng...</small>
                        <ul class="pagination pagination-sm mb-0" id="paginationContainer"></ul>
                    </div>
                    <span id="khachHangError" class="text-danger small font-weight-semibold d-block mt-1"></span>
                </div>
            </div>
        </div>
    `;
}

function setupEventListeners() {
    const ngayBatDau = document.getElementById('ngayBatDau');
    const ngayKetThuc = document.getElementById('ngayKetThuc');
    const doiTuongCaNhan = document.getElementById('doiTuongCaNhan');
    const doiTuongTatCa = document.getElementById('doiTuongTatCa');
    const tableBenPhai = document.getElementById('tableBenPhai');
    const formLeftCol = document.getElementById('formLeftCol');
    const soLuongInput = document.getElementById('soLuong');
    const soLuongHint = document.getElementById('soLuongHint');
    const searchKH = document.getElementById('searchKH');

    if (ngayBatDau) ngayBatDau.addEventListener('change', updateTrangThai);
    if (ngayKetThuc) ngayKetThuc.addEventListener('change', updateTrangThai);
    if (soLuongInput) soLuongInput.addEventListener('change', updateTrangThai);

    if (doiTuongTatCa) {
        doiTuongTatCa.addEventListener('change', function () {
            if (doiTuongTatCa.checked) {
                if (tableBenPhai) tableBenPhai.style.display = 'none';
                if (formLeftCol) formLeftCol.className = 'col-12';
                if (soLuongHint) soLuongHint.style.display = 'none';
                if (soLuongInput) {
                    soLuongInput.disabled = false;
                }
            }
        });
    }

    if (doiTuongCaNhan) {
        doiTuongCaNhan.addEventListener('change', function () {
            if (doiTuongCaNhan.checked) {
                if (tableBenPhai) tableBenPhai.style.display = 'block';
                if (formLeftCol) formLeftCol.className = 'col-xl-5 col-lg-5 col-12';
                if (soLuongHint) soLuongHint.style.display = 'block';
                if (soLuongInput) {
                    soLuongInput.disabled = true;
                    soLuongInput.value = selectedCustomerIds.size;
                }
                loadAllCustomers();
            }
        });
    }

    if (searchKH) {
        searchKH.addEventListener('input', function () {
            currentKHSearch = searchKH.value;
            currentKHPage = 1;
            renderKhachHangUI();
        });
    }
}

function updateTrangThai() {
    const ngayBatDauElem = document.getElementById('ngayBatDau');
    const ngayKetThucElem = document.getElementById('ngayKetThuc');
    const soLuongElem = document.getElementById('soLuong');
    if (!ngayBatDauElem || !ngayKetThucElem || !ngayBatDauElem.value || !ngayKetThucElem.value) return;

    const currentDate = new Date();
    currentDate.setHours(0, 0, 0, 0);

    const sParts = ngayBatDauElem.value.split('-').map(Number);
    const startDate = new Date(sParts[0], sParts[1] - 1, sParts[2], 0, 0, 0, 0);

    const eParts = ngayKetThucElem.value.split('-').map(Number);
    const endDate = new Date(eParts[0], eParts[1] - 1, eParts[2], 23, 59, 59, 999);

    const soLuong = parseInt(soLuongElem ? soLuongElem.value : 0, 10);

    let trangThai = '';
    if (soLuong === 0) {
        trangThai = 'Đã kết thúc';
    } else if (currentDate < startDate) {
        trangThai = 'Sắp diễn ra';
    } else if (currentDate > endDate) {
        trangThai = 'Đã kết thúc';
    } else {
        trangThai = 'Đang diễn ra';
    }
    const ttElem = document.getElementById('trangThai');
    if (ttElem) ttElem.value = trangThai;
}

async function loadAllCustomers(initialSelectedIds = []) {
    try {
        if (!globalCustomerList || globalCustomerList.length === 0) {
            const res = await fetch('http://localhost:8080/khach-hang/hien-thi');
            if (res.ok) {
                globalCustomerList = await res.json();
            }
        }
        if (Array.isArray(initialSelectedIds) && initialSelectedIds.length > 0) {
            selectedCustomerIds = new Set(initialSelectedIds.map(id => parseInt(id, 10)));
        }
        currentKHPage = 1;
        renderKhachHangUI();
    } catch (e) {
        console.error('Lỗi khi tải khách hàng:', e);
    }
}

function renderKhachHangUI() {
    const tableBody = document.getElementById('khachHangTableBody');
    if (!tableBody) return;

    const query = (currentKHSearch || '').toLowerCase().trim();
    const filtered = (globalCustomerList || []).filter(kh =>
        (kh.hoVaTen && kh.hoVaTen.toLowerCase().includes(query)) ||
        (kh.maKhachHang && kh.maKhachHang.toLowerCase().includes(query)) ||
        (kh.soDienThoai && kh.soDienThoai.includes(query)) ||
        (kh.email && kh.email.toLowerCase().includes(query))
    );

    const totalPages = Math.max(1, Math.ceil(filtered.length / KH_PAGE_SIZE));
    if (currentKHPage > totalPages) currentKHPage = totalPages;
    if (currentKHPage < 1) currentKHPage = 1;

    const start = (currentKHPage - 1) * KH_PAGE_SIZE;
    const pageData = filtered.slice(start, start + KH_PAGE_SIZE);

    tableBody.innerHTML = '';
    if (pageData.length === 0) {
        tableBody.innerHTML = `<tr><td colspan="4" class="text-center py-4 text-muted font-italic">Không tìm thấy khách hàng nào phù hợp</td></tr>`;
    } else {
        pageData.forEach(kh => {
            const isChecked = selectedCustomerIds.has(kh.id);
            const tr = document.createElement('tr');
            tr.style.cursor = 'pointer';
            if (isChecked) tr.classList.add('table-success');

            tr.innerHTML = `
                <td class="text-center" style="vertical-align: middle;">
                    <input type="checkbox" class="item-checkbox" data-id="${kh.id}" ${isChecked ? 'checked' : ''} style="width: 16px; height: 16px; cursor: pointer;">
                </td>
                <td style="vertical-align: middle;">
                    <span class="badge badge-light border text-dark font-weight-bold" style="font-size: 11px;">${kh.maKhachHang}</span>
                </td>
                <td style="vertical-align: middle;">
                    <div class="font-weight-bold text-dark text-truncate" title="${kh.hoVaTen}">${kh.hoVaTen}</div>
                    <small class="text-muted"><i class="fe fe-phone mr-1"></i>${kh.soDienThoai || '---'}</small>
                </td>
                <td style="vertical-align: middle;">
                    <span class="text-muted small text-truncate d-block" title="${kh.email}">${kh.email || '---'}</span>
                </td>
            `;

            tr.addEventListener('click', function (e) {
                if (e.target.tagName !== 'INPUT') {
                    const cb = tr.querySelector('.item-checkbox');
                    if (cb) cb.checked = !cb.checked;
                }
                const cb = tr.querySelector('.item-checkbox');
                toggleCustomerId(kh.id, cb.checked);
            });

            const cb = tr.querySelector('.item-checkbox');
            if (cb) {
                cb.addEventListener('click', function(e) {
                    e.stopPropagation();
                });
                cb.addEventListener('change', function () {
                    toggleCustomerId(kh.id, cb.checked);
                });
            }

            tableBody.appendChild(tr);
        });
    }

    const headerCb = document.getElementById('checkAllKHHeader');
    if (headerCb) {
        headerCb.checked = pageData.length > 0 && pageData.every(kh => selectedCustomerIds.has(kh.id));
    }

    updateSelectedCustomerCountUI();
    renderKhachHangPagination(filtered.length, totalPages);
}

function toggleCustomerId(id, isSelected) {
    if (isSelected) {
        selectedCustomerIds.add(id);
    } else {
        selectedCustomerIds.delete(id);
    }
    updateSelectedCustomerCountUI();

    const row = document.querySelector(`#khachHangTableBody .item-checkbox[data-id="${id}"]`)?.closest('tr');
    if (row) {
        if (isSelected) {
            row.classList.add('table-success');
        } else {
            row.classList.remove('table-success');
        }
    }

    const visibleCbs = Array.from(document.querySelectorAll('#khachHangTableBody .item-checkbox'));
    const headerCb = document.getElementById('checkAllKHHeader');
    if (headerCb) {
        headerCb.checked = visibleCbs.length > 0 && visibleCbs.every(cb => cb.checked);
    }
}

function updateSelectedCustomerCountUI() {
    const count = selectedCustomerIds.size;
    const badgeCount = document.getElementById('countSelectedKH');
    if (badgeCount) badgeCount.textContent = count;

    const doiTuongCaNhan = document.getElementById('doiTuongCaNhan');
    const soLuongInput = document.getElementById('soLuong');
    if (doiTuongCaNhan && doiTuongCaNhan.checked && soLuongInput) {
        soLuongInput.value = count;
        updateTrangThai();
    }
}

function toggleSelectAllPage(check) {
    const pageCbs = document.querySelectorAll('#khachHangTableBody .item-checkbox');
    pageCbs.forEach(cb => {
        cb.checked = check;
        const id = parseInt(cb.getAttribute('data-id'), 10);
        if (check) selectedCustomerIds.add(id);
        else selectedCustomerIds.delete(id);
        const tr = cb.closest('tr');
        if (tr) {
            if (check) tr.classList.add('table-success');
            else tr.classList.remove('table-success');
        }
    });
    updateSelectedCustomerCountUI();
    const headerCb = document.getElementById('checkAllKHHeader');
    if (headerCb) headerCb.checked = check;
}

function clearAllSelectedKH() {
    selectedCustomerIds.clear();
    renderKhachHangUI();
}

function renderKhachHangPagination(totalItems, totalPages) {
    const container = document.getElementById('paginationContainer');
    const info = document.getElementById('khachHangPagingInfo');
    if (!container) return;
    container.innerHTML = '';

    if (info) {
        if (totalItems === 0) {
            info.textContent = 'Không có dữ liệu khách hàng';
        } else {
            const start = (currentKHPage - 1) * KH_PAGE_SIZE + 1;
            const end = Math.min(currentKHPage * KH_PAGE_SIZE, totalItems);
            info.textContent = `Hiển thị ${start} - ${end} trong ${totalItems} KH`;
        }
    }

    if (totalPages <= 1) return;

    const prevLi = document.createElement('li');
    prevLi.className = `page-item ${currentKHPage === 1 ? 'disabled' : ''}`;
    prevLi.innerHTML = `<a class="page-link" href="#" style="border-radius: 6px 0 0 6px;">«</a>`;
    prevLi.onclick = function (e) {
        e.preventDefault();
        if (currentKHPage > 1) {
            currentKHPage--;
            renderKhachHangUI();
        }
    };
    container.appendChild(prevLi);

    for (let i = 1; i <= totalPages; i++) {
        const li = document.createElement('li');
        li.className = `page-item ${i === currentKHPage ? 'active' : ''}`;
        const activeStyle = i === currentKHPage ? 'background-color: #16a34a; border-color: #16a34a; color: white;' : '';
        li.innerHTML = `<a class="page-link" href="#" style="${activeStyle}">${i}</a>`;
        li.onclick = function (e) {
            e.preventDefault();
            currentKHPage = i;
            renderKhachHangUI();
        };
        container.appendChild(li);
    }

    const nextLi = document.createElement('li');
    nextLi.className = `page-item ${currentKHPage === totalPages ? 'disabled' : ''}`;
    nextLi.innerHTML = `<a class="page-link" href="#" style="border-radius: 0 6px 6px 0;">»</a>`;
    nextLi.onclick = function (e) {
        e.preventDefault();
        if (currentKHPage < totalPages) {
            currentKHPage++;
            renderKhachHangUI();
        }
    };
    container.appendChild(nextLi);
}

function getSelectedIdKhachHangs() {
    const doiTuongTatCa = document.getElementById('doiTuongTatCa');
    if (doiTuongTatCa && doiTuongTatCa.checked) {
        return [];
    }
    return Array.from(selectedCustomerIds);
}

async function validateForm(isUpdate = false) {
    const tenPhieuGiamGia = document.getElementById('tenPhieuGiamGia').value.trim();
    const mucGiam = document.getElementById('mucGiam').value.trim();
    const giaTriToiDa = document.getElementById('giaTriToiDa').value.trim();
    const soLuong = document.getElementById('soLuong').value.trim();
    const dieuKienSuDung = document.getElementById('dieuKienSuDung').value.trim();
    const ngayBatDau = document.getElementById('ngayBatDau').value.trim();
    const ngayKetThuc = document.getElementById('ngayKetThuc').value.trim();
    const hinhThucGiamGiaVND = document.getElementById('hinhThucGiamGiaVND');
    const hinhThucGiamGiaPercent = document.getElementById('hinhThucGiamGiaPercent');
    const doiTuongCaNhan = document.getElementById('doiTuongCaNhan');
    const doiTuongTatCa = document.getElementById('doiTuongTatCa');

    document.getElementById('tenPhieuGiamGiaError').innerText = '';
    document.getElementById('mucGiamError').innerText = '';
    document.getElementById('giaTriToiDaError').innerText = '';
    document.getElementById('soLuongError').innerText = '';
    document.getElementById('dieuKienSuDungError').innerText = '';
    document.getElementById('ngayBatDauError').innerText = '';
    document.getElementById('ngayKetThucError').innerText = '';
    const khError = document.getElementById('khachHangError');
    if (khError) khError.innerText = '';

    let isValid = true;
    const isPercent = hinhThucGiamGiaPercent && hinhThucGiamGiaPercent.checked;

    if (!tenPhieuGiamGia) {
        document.getElementById('tenPhieuGiamGiaError').innerText = 'Tên phiếu giảm giá không được để trống';
        isValid = false;
    }
    if (!mucGiam || parseFloat(mucGiam) <= 0) {
        document.getElementById('mucGiamError').innerText = 'Mức giảm phải lớn hơn 0';
        isValid = false;
    } else if (isPercent && (parseFloat(mucGiam) <= 0 || parseFloat(mucGiam) > 100)) {
        document.getElementById('mucGiamError').innerText = "Mức giảm theo % phải trong khoảng 1% đến 100%";
        isValid = false;
    }

    if (isPercent) {
        if (!giaTriToiDa || parseFloat(giaTriToiDa) <= 0) {
            document.getElementById('giaTriToiDaError').innerText = 'Giá trị giảm tối đa phải lớn hơn 0 khi giảm theo %';
            isValid = false;
        }
    } else {
        if (giaTriToiDa && parseFloat(giaTriToiDa) <= 0) {
            document.getElementById('giaTriToiDaError').innerText = 'Giá trị giảm tối đa nếu nhập phải lớn hơn 0';
            isValid = false;
        }
    }

    if (doiTuongTatCa && doiTuongTatCa.checked) {
        if (soLuong !== "") {
            if (!Number.isInteger(Number(soLuong)) || Number(soLuong) <= 0) {
                document.getElementById('soLuongError').innerText = "Số lượng phải là số nguyên dương";
                isValid = false;
            }
        } else {
            document.getElementById('soLuongError').innerText = "Số lượng không được để trống";
            isValid = false;
        }
    }

    if (dieuKienSuDung === "" || isNaN(parseFloat(dieuKienSuDung)) || parseFloat(dieuKienSuDung) < 0) {
        document.getElementById('dieuKienSuDungError').innerText = 'Đơn hàng tối thiểu không được để trống và phải lớn hơn hoặc bằng 0';
        isValid = false;
    }
    if (!ngayBatDau) {
        document.getElementById('ngayBatDauError').innerText = 'Ngày bắt đầu không được để trống';
        isValid = false;
    }
    if (!ngayKetThuc) {
        document.getElementById('ngayKetThucError').innerText = 'Ngày kết thúc không được để trống';
        isValid = false;
    }

    if (ngayBatDau && ngayKetThuc && new Date(ngayBatDau) > new Date(ngayKetThuc)) {
        document.getElementById('ngayKetThucError').innerText = 'Ngày kết thúc phải sau hoặc bằng ngày bắt đầu';
        isValid = false;
    }

    if (!isUpdate && ngayBatDau) {
        const today = new Date();
        today.setHours(0, 0, 0, 0);
        if (new Date(ngayBatDau) < today) {
            document.getElementById('ngayBatDauError').innerText = 'Ngày bắt đầu không được nhỏ hơn ngày hiện tại';
            isValid = false;
        }
    }

    if (doiTuongCaNhan && doiTuongCaNhan.checked && selectedCustomerIds.size === 0) {
        if (khError) khError.innerText = 'Vui lòng chọn ít nhất một khách hàng.';
        isValid = false;
    }

    if (!isValid) {
        const firstError = document.querySelector('.text-danger:not(:empty)');
        if (firstError) {
            firstError.scrollIntoView({ behavior: 'smooth', block: 'center' });
        }
    }
    return isValid;
}

function cancelAdd() {
    selectedCustomerIds.clear();
    const tableBodyCard = document.getElementById('tableCardBody');
    const tableBodyCard1 = document.getElementById('tableCardBody1');

    if (tableBodyCard) tableBodyCard.style.display = 'block';
    if (tableBodyCard1) renderFilterToolbar(tableBodyCard1);
    fetchDataAndRenderTable();
}

function getSelectedRadioValue(name) {
    const selectedRadio = document.querySelector(`input[name="${name}"]:checked`);
    return selectedRadio ? selectedRadio.value : '';
}

async function handleAddFormSubmit() {
    const form = document.getElementById('addForm');
    if (!form) return;

    $(form).off('submit').on('submit', async function (event) {
        event.preventDefault();

        const isValid = await validateForm(false);
        if (!isValid) return;

        const selectedIdKhachHangs = getSelectedIdKhachHangs();
        const data = collectFormData(selectedIdKhachHangs);

        try {
            if (data.maPhieuGiamGia) {
                const isDuplicate = await checkDuplicateMaPhieuGiamGia(data.maPhieuGiamGia);
                if (isDuplicate) {
                    document.getElementById('maPhieuGiamGiaError').innerText = 'Mã phiếu giảm giá đã tồn tại.';
                    return;
                }
            }

            const confirmed = await Swal.fire({
                title: 'Xác nhận',
                text: 'Bạn chắc chắn muốn thêm phiếu giảm giá?',
                icon: 'question',
                showCancelButton: true,
                confirmButtonText: 'Có',
                cancelButtonText: 'Không'
            });

            if (confirmed.isConfirmed) {
                await savePhieuGiamGia(data, selectedIdKhachHangs);
                Swal.fire({
                    title: 'Thành công',
                    text: 'Thêm phiếu giảm giá thành công',
                    icon: 'success'
                });
                showSuccessToast('Thêm phiếu giảm giá thành công');
                cancelAdd();
            }
        } catch (error) {
            Swal.fire({
                title: 'Lỗi',
                text: error.message || 'Có lỗi xảy ra khi thêm phiếu giảm giá',
                icon: 'error'
            });
        }
    });
}

function collectFormData(selectedIdKhachHangs) {
    const isPercent = getSelectedRadioValue('hinhThucGiamGia') === 'true';
    const isPersonal = getSelectedRadioValue('doiTuongApDung') === 'true';
    const mucGiamVal = parseFloat(document.getElementById('mucGiam').value) || 0;
    const rawGiaTriToiDa = parseFloat(document.getElementById('giaTriToiDa').value);
    const giaTriToiDaVal = (!isNaN(rawGiaTriToiDa) && rawGiaTriToiDa > 0) ? rawGiaTriToiDa : null;
    const soLuongVal = isPersonal ? (selectedIdKhachHangs ? selectedIdKhachHangs.length : 0) : (parseInt(document.getElementById('soLuong').value, 10) || 0);

    return {
        maPhieuGiamGia: document.getElementById('maPhieuGiamGia').value.trim(),
        tenPhieuGiamGia: document.getElementById('tenPhieuGiamGia').value.trim(),
        mucGiam: mucGiamVal,
        hinhThucGiamGia: isPercent,
        giaTriToiDa: giaTriToiDaVal,
        soLuong: soLuongVal,
        dieuKienSuDung: parseFloat(document.getElementById('dieuKienSuDung').value) || 0,
        ngayBatDau: document.getElementById('ngayBatDau').value,
        ngayKetThuc: document.getElementById('ngayKetThuc').value,
        doiTuongApDung: isPersonal,
        ghiChu: document.getElementById('ghiChu').value.trim(),
        trangThai: document.getElementById('trangThai').value || 'Đang diễn ra',
        deletedAt: false
    };
}

async function savePhieuGiamGia(data, selectedIdKhachHangs) {
    const response = await fetch('http://localhost:8080/api-phieu-giam-gia/save', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify(data)
    });

    if (!response.ok) {
        const error = await response.json().catch(() => ({}));
        throw new Error(error.message || 'Không thể lưu phiếu giảm giá');
    }

    const phieuGiamGia = await response.json();

    if (data.doiTuongApDung === true && selectedIdKhachHangs && selectedIdKhachHangs.length > 0) {
        for (const idKhachHang of selectedIdKhachHangs) {
            try {
                await fetch('http://localhost:8080/api-phieu-giam-gia-chi-tiet/save', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({
                        idPhieuGiamGia: phieuGiamGia.id,
                        idKhachHang: idKhachHang
                    })
                });
            } catch (err) {
                console.warn('Lỗi lưu chi tiết khách hàng:', idKhachHang, err);
            }
        }
    }
}

function renderUpdateForm(container) {
    const formHTML = `
        <div class="card border-0 shadow-sm" style="border-radius: 12px;">
            <div class="card-header bg-white py-3 px-4 border-bottom d-flex justify-content-between align-items-center">
                <div>
                    <h5 class="mb-0 font-weight-bold text-dark"><i class="fe fe-edit text-success mr-2"></i>Cập nhật phiếu giảm giá</h5>
                    <small class="text-muted">Chỉnh sửa thông tin phiếu giảm giá, điều kiện áp dụng và khách hàng</small>
                </div>
                <button type="button" class="btn btn-sm btn-outline-secondary font-weight-bold" onclick="cancelAdd()" style="border-radius: 6px;">
                    <i class="fe fe-arrow-left mr-1"></i> Quay lại
                </button>
            </div>
            <div class="card-body p-4">
                <form id="updateForm">
                    <div class="row">
                        ${renderLeftTable()}
                        ${renderRightCustomerTable()}
                    </div>
                    <div class="mt-4 pt-3 border-top d-flex justify-content-end align-items-center" style="gap: 10px;">
                        <button type="button" class="btn btn-light border font-weight-bold px-4 py-2" onclick="cancelAdd()" style="border-radius: 8px;">
                            <i class="fe fe-x mr-1"></i> Hủy
                        </button>
                        <button type="submit" class="btn btn-success font-weight-bold px-4 py-2 shadow-sm" style="border-radius: 8px; background-color: #16a34a; border-color: #16a34a;">
                            <i class="fe fe-check mr-1"></i> Lưu thay đổi
                        </button>
                    </div>
                </form>
            </div>
        </div>
    `;
    container.innerHTML = formHTML;
}

function formatDateForInput(dateVal) {
    if (!dateVal) return '';
    if (typeof dateVal === 'string' && /^\d{4}-\d{2}-\d{2}$/.test(dateVal)) return dateVal;
    const d = new Date(dateVal);
    if (isNaN(d.getTime())) return '';
    return d.toISOString().split('T')[0];
}

function showUpdate(id) {
    selectedCustomerIds.clear();
    currentKHSearch = '';
    currentKHPage = 1;

    const cardBody = document.getElementById('tableCardBody');
    const cardBody1 = document.getElementById('tableCardBody1');
    if (cardBody) cardBody.style.display = 'none';
    if (cardBody1) {
        cardBody1.innerHTML = '';
        renderUpdateForm(cardBody1);
    }

    fetch(`http://localhost:8080/api-phieu-giam-gia/${id}`)
        .then(response => response.json())
        .then(async data => {
            document.getElementById('id').value = data.id;
            document.getElementById('maPhieuGiamGia').value = data.maPhieuGiamGia || '';
            document.getElementById('tenPhieuGiamGia').value = data.tenPhieuGiamGia || '';
            document.getElementById('mucGiam').value = data.mucGiam || 0;
            document.getElementById('giaTriToiDa').value = data.giaTriToiDa || '';
            document.getElementById('soLuong').value = data.soLuong || 0;
            document.getElementById('dieuKienSuDung').value = data.dieuKienSuDung || 0;
            document.getElementById('ngayBatDau').value = formatDateForInput(data.ngayBatDau);
            document.getElementById('ngayKetThuc').value = formatDateForInput(data.ngayKetThuc);
            document.getElementById('ghiChu').value = data.ghiChu || '';
            document.getElementById('trangThai').value = data.trangThai || 'Đang diễn ra';
            document.getElementById('deletedAt').value = data.deletedAt ? 'true' : 'false';

            const formLeftCol = document.getElementById('formLeftCol');
            const tableBenPhai = document.getElementById('tableBenPhai');
            const soLuongInput = document.getElementById('soLuong');
            const soLuongHint = document.getElementById('soLuongHint');

            // Xử lý hình thức giảm giá
            if (data.hinhThucGiamGia) {
                document.getElementById('hinhThucGiamGiaPercent').checked = true;
                selectButton('Percent');
                document.getElementById('giaTriToiDa').value = data.giaTriToiDa || '';
            } else {
                document.getElementById('hinhThucGiamGiaVND').checked = true;
                selectButton('VND');
                document.getElementById('giaTriToiDa').value = data.giaTriToiDa || '';
            }

            // Xử lý đối tượng áp dụng
            if (data.doiTuongApDung) {
                document.getElementById('doiTuongCaNhan').checked = true;
                if (tableBenPhai) tableBenPhai.style.display = 'block';
                if (formLeftCol) formLeftCol.className = 'col-xl-5 col-lg-5 col-12';
                if (soLuongHint) soLuongHint.style.display = 'block';
                if (soLuongInput) soLuongInput.disabled = true;

                try {
                    const resCT = await fetch(`http://localhost:8080/api-phieu-giam-gia-chi-tiet/pggct/${id}`);
                    if (resCT.ok) {
                        const ctData = await resCT.json();
                        const assignedIds = ctData.filter(item => !item.deletedAt).map(item => item.idKhachHang);
                        await loadAllCustomers(assignedIds);
                    }
                } catch (e) {
                    console.error('Lỗi lấy chi tiết khách hàng:', e);
                }
            } else {
                document.getElementById('doiTuongTatCa').checked = true;
                if (tableBenPhai) tableBenPhai.style.display = 'none';
                if (formLeftCol) formLeftCol.className = 'col-12';
                if (soLuongHint) soLuongHint.style.display = 'none';
                if (soLuongInput) soLuongInput.disabled = false;
            }

            setupEventListeners();
            handleUpdateFormSubmit();
        })
        .catch(error => {
            console.error('Error fetching data:', error);
            showErrorToast('Không thể tải thông tin phiếu giảm giá');
        });
}

// Hàm kiểm tra ID khách hàng đã tồn tại nhưng không có trong danh sách đã chọn
async function getNotSelectedIds(idPhieuGiamGia, selectedIds) {
    try {
        const response = await fetch(`http://localhost:8080/api-phieu-giam-gia-chi-tiet/pggct/${idPhieuGiamGia}`);
        const data = await response.json();

        const notSelectedIds = data
            .filter(chiTiet => !selectedIds.includes(chiTiet.idKhachHang) && !selectedIds.includes(chiTiet.idKhachHang.toString()) && !chiTiet.deletedAt)
            .map(chiTiet => chiTiet.idKhachHang.toString());

        return notSelectedIds;
    } catch (error) {
        return [];
    }
}

async function handleUpdateFormSubmit() {
    const form = document.getElementById('updateForm');
    if (!form) return;

    $(form).off('submit').on('submit', async function (event) {
        event.preventDefault();

        const isValid = await validateForm(true);
        if (!isValid) return;

        Swal.fire({
            title: 'Xác nhận',
            text: 'Bạn chắc chắn muốn cập nhật thông tin phiếu giảm giá?',
            icon: 'question',
            showCancelButton: true,
            confirmButtonText: 'Đồng ý',
            cancelButtonText: 'Hủy'
        }).then(async (result) => {
            if (result.isConfirmed) {
                try {
                    const isPercent = getSelectedRadioValue('hinhThucGiamGia') === 'true';
                    const isPersonal = getSelectedRadioValue('doiTuongApDung') === 'true';
                    const mucGiamVal = parseFloat(document.getElementById('mucGiam').value) || 0;
                    const rawGiaTriToiDa = parseFloat(document.getElementById('giaTriToiDa').value);
                    const giaTriToiDaVal = (!isNaN(rawGiaTriToiDa) && rawGiaTriToiDa > 0) ? rawGiaTriToiDa : null;

                    const selectedIdKhachHangs = isPersonal ? getSelectedIdKhachHangs() : [];
                    const soLuongVal = isPersonal ? (selectedIdKhachHangs ? selectedIdKhachHangs.length : 0) : (parseInt(document.getElementById('soLuong').value, 10) || 0);

                    const dataUpdate = {
                        id: parseInt(document.getElementById('id').value, 10),
                        tenPhieuGiamGia: document.getElementById('tenPhieuGiamGia').value.trim(),
                        maPhieuGiamGia: document.getElementById('maPhieuGiamGia').value.trim(),
                        mucGiam: mucGiamVal,
                        giaTriToiDa: giaTriToiDaVal,
                        soLuong: soLuongVal,
                        dieuKienSuDung: parseFloat(document.getElementById('dieuKienSuDung').value) || 0,
                        ngayBatDau: document.getElementById('ngayBatDau').value,
                        ngayKetThuc: document.getElementById('ngayKetThuc').value,
                        doiTuongApDung: isPersonal,
                        hinhThucGiamGia: isPercent,
                        ghiChu: document.getElementById('ghiChu').value.trim(),
                        deletedAt: document.getElementById('deletedAt').value === 'true',
                        trangThai: document.getElementById('trangThai').value || 'Đang diễn ra'
                    };

                    const responseUpdate = await fetch(`http://localhost:8080/api-phieu-giam-gia/${dataUpdate.id}`, {
                        method: 'PUT',
                        headers: { 'Content-Type': 'application/json' },
                        body: JSON.stringify(dataUpdate),
                    });

                    if (!responseUpdate.ok) {
                        const errorData = await responseUpdate.json().catch(() => ({}));
                        throw new Error(errorData.message || `Mã lỗi ${responseUpdate.status}`);
                    }

                    if (dataUpdate.doiTuongApDung === true) {
                        const selectedIdKhachHangs = getSelectedIdKhachHangs();
                        const notSelectedIds = await getNotSelectedIds(dataUpdate.id, selectedIdKhachHangs);

                        for (const idKhachHang of notSelectedIds) {
                            await fetch(`http://localhost:8080/api-phieu-giam-gia-chi-tiet/${dataUpdate.id}/khach-hang/${idKhachHang}`, {
                                method: 'PUT',
                                headers: { 'Content-Type': 'application/json' },
                                body: JSON.stringify(true),
                            }).catch(() => null);
                        }

                        for (const idKhachHang of selectedIdKhachHangs) {
                            const responseCheck = await fetch(
                                `http://localhost:8080/api-phieu-giam-gia-chi-tiet/${dataUpdate.id}/khach-hang/${idKhachHang}`
                            );

                            if (responseCheck.ok) {
                                const dataCheck = await responseCheck.json();
                                if (dataCheck.deletedAt) {
                                    await fetch(
                                        `http://localhost:8080/api-phieu-giam-gia-chi-tiet/${dataUpdate.id}/khach-hang/${idKhachHang}`,
                                        {
                                            method: 'PUT',
                                            headers: { 'Content-Type': 'application/json' },
                                            body: JSON.stringify(false),
                                        }
                                    ).catch(() => null);
                                }
                            } else if (responseCheck.status === 400 || responseCheck.status === 404) {
                                await fetch(
                                    `http://localhost:8080/api-phieu-giam-gia-chi-tiet/${dataUpdate.id}/chuyen-sang-ca-nhan`,
                                    {
                                        method: 'PUT',
                                        headers: { 'Content-Type': 'application/json' },
                                        body: JSON.stringify([idKhachHang]),
                                    }
                                ).catch(() => null);
                            }
                        }
                    }

                    Swal.fire({
                        title: 'Thành công!',
                        text: 'Cập nhật phiếu giảm giá thành công!',
                        icon: 'success'
                    });
                    showSuccessToast('Cập nhật phiếu giảm giá thành công');
                    cancelAdd();
                } catch (error) {
                    Swal.fire({
                        title: 'Lỗi',
                        text: `Có lỗi xảy ra: ${error.message}`,
                        icon: 'error'
                    });
                }
            }
        });
    });
}
