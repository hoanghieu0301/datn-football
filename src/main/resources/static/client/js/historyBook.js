$(document).ready(function () {

    const content = $('#contentHistory');
    let currentRawBookings = [];
    let currentGroupedInvoices = [];

    window.htmlCustomerCalendar = htmlCustomerCalendar;
    showCustomerCalendar();

    async function loadCustomer() {
        const response = await fetch('/customer/get-customer');
        if (!response.ok) {
            throw new Error('Network response was not ok');
        }
        return await response.json();
    }

    async function showCustomerCalendar() {
        try {
            let response = await loadCustomer();
            if (response && response.response && response.response.id) {
                htmlCustomerCalendar(response.response);
            } else {
                setTableInTab();
                $('#contentHistory').html(`
                    <div class="card border-0 shadow-sm rounded-4 p-5 text-center my-4 bg-white">
                        <div class="mb-3">
                            <div class="d-inline-flex p-3 rounded-circle bg-light text-muted">
                                <i class="bi bi-person-x fs-1"></i>
                            </div>
                        </div>
                        <h4 class="fw-bold text-dark">Bạn chưa đăng nhập</h4>
                        <p class="text-muted mb-4">Vui lòng đăng nhập tài khoản để tra cứu và quản lý lịch sử đặt sân của bạn.</p>
                        <div>
                            <a href="/login" class="btn btn-success px-4 py-2 rounded-2 font-weight-bold">
                                <i class="bi bi-box-arrow-in-right me-2"></i>Đăng nhập ngay
                            </a>
                        </div>
                    </div>
                `);
            }
        } catch (error) {
            console.error("Error loading customer calendar:", error);
            setTableInTab();
        }
    }

    function htmlCustomerCalendar(customer) {
        setTableInTab();
        if (!customer || !customer.id) return;
        $.ajax({
            url: '/san-ca/for-customer-profile/' + customer.id,
            type: 'GET',
            dataType: 'json',
            success: function (response) {
                if (response && response.response && response.response.length > 0) {
                    currentRawBookings = response.response;
                    // Gom nhóm các ca theo từng Hóa đơn (Đơn đặt sân)
                    currentGroupedInvoices = groupBookingsByInvoice(currentRawBookings);
                    applyHistoryFilter();
                } else {
                    renderAllTables([]);
                }
            },
            error: function () {
                renderAllTables([]);
            }
        });
    }

    function determineInvoiceStatus(inv) {
        // 1. Kiểm tra Đã hủy
        const isCancelled = inv.cancel ||
            (inv.trangThaiHoaDon && (inv.trangThaiHoaDon.toLowerCase().includes('hủy') || inv.trangThaiHoaDon.toLowerCase().includes('huỷ'))) ||
            (inv.slots && inv.slots.length > 0 && inv.slots.every(s => s.cancel || (s.trangThaiCheckIn && (s.trangThaiCheckIn.toLowerCase().includes('hủy') || s.trangThaiCheckIn.toLowerCase().includes('huỷ')))));
        if (isCancelled) {
            return {
                key: 'DA_HUY',
                text: 'Đã hủy',
                badgeClass: 'custom-3',
                canCancel: false
            };
        }

        // 2. Kiểm tra Đã hoàn thành / Đã thanh toán
        const isCompleted = (inv.trangThaiHoaDon && (inv.trangThaiHoaDon.toLowerCase().includes('hoàn thành') || inv.trangThaiHoaDon.toLowerCase() === 'đã thanh toán')) ||
            (inv.slots && inv.slots.length > 0 && inv.slots.every(s => s.trangThaiCheckIn && (s.trangThaiCheckIn.toLowerCase().includes('hoàn thành') || s.trangThaiCheckIn.toLowerCase() === 'đã thanh toán')));
        if (isCompleted) {
            return {
                key: 'HOAN_THANH',
                text: 'Đã hoàn thành',
                badgeClass: 'custom-4',
                canCancel: false
            };
        }

        // 3. Kiểm tra Chờ nhận sân / Đang hoạt động
        const isWaitingCheckIn = (inv.slots && inv.slots.some(s => s.trangThaiCheckIn === 'Chờ nhận sân' || s.trangThaiCheckIn === 'Đang hoạt động')) ||
            inv.trangThaiCheckIn === 'Chờ nhận sân' ||
            inv.trangThaiCheckIn === 'Đang hoạt động' ||
            (inv.tienCoc && inv.tienCoc > 0);
        if (isWaitingCheckIn) {
            return {
                key: 'CHO_NHAN_SAN',
                text: 'Chờ nhận sân',
                badgeClass: 'custom-1',
                canCancel: true
            };
        }

        // 4. Kiểm tra Chờ thanh toán (khi chưa cọc)
        if (inv.trangThaiHoaDon && (inv.trangThaiHoaDon.toLowerCase().includes('chờ thanh toán') || inv.trangThaiHoaDon.toLowerCase().includes('chờ đặt cọc'))) {
            return {
                key: 'CHO_THANH_TOAN',
                text: 'Chờ thanh toán',
                badgeClass: 'custom-5',
                canCancel: true
            };
        }

        return {
            key: 'CHO_NHAN_SAN',
            text: inv.trangThaiCheckIn || 'Chờ nhận sân',
            badgeClass: 'custom-1',
            canCancel: true
        };
    }

    function groupBookingsByInvoice(list) {
        const map = new Map();
        list.forEach(item => {
            const maHD = item.maHoaDon || ('HD_' + item.idHdct);
            if (!map.has(maHD)) {
                map.set(maHD, {
                    maHoaDon: maHD,
                    idHoaDon: item.idHoaDon,
                    idKhachHang: item.idKhachHang,
                    ngayDat: item.ngayDat,
                    trangThaiHoaDon: item.trangThaiHoaDon,
                    trangThaiCheckIn: item.trangThaiCheckIn,
                    cancel: item.cancel || false,
                    tongTien: item.tongTien || 0,
                    tienCoc: item.tienCoc || 0,
                    tongGiamGia: item.tongGiamGia || 0,
                    slots: []
                });
            }
            const inv = map.get(maHD);
            inv.slots.push(item);

            if (item.trangThaiCheckIn === 'Chờ nhận sân' || item.trangThaiCheckIn === 'Đang hoạt động') {
                inv.trangThaiCheckIn = item.trangThaiCheckIn;
            }
            if (item.cancel) {
                inv.cancel = true;
            }
        });

        const invoices = Array.from(map.values());
        invoices.forEach(inv => {
            // Sắp xếp các ca trong đơn theo giờ bắt đầu tăng dần
            inv.slots.sort((a, b) => {
                const tA = new Date(a.thoiGianBatDau).getTime();
                const tB = new Date(b.thoiGianBatDau).getTime();
                return tA - tB;
            });

            // Xác định trạng thái chính xác cho đơn đặt sân của khách hàng
            const statusInfo = determineInvoiceStatus(inv);
            inv.statusText = statusInfo.text;
            inv.statusKey = statusInfo.key;
            inv.badgeClass = statusInfo.badgeClass;
            inv.canCancel = statusInfo.canCancel;

            // Định dạng sẵn các trường hiển thị
            inv.ngayDatFormatted = formatVietnamDateTime(inv.ngayDat);
            inv.pitchNames = [...new Set(inv.slots.map(s => s.tenSanBong).filter(Boolean))].join(', ') || 'Sân bóng';
            inv.matchDates = [...new Set(inv.slots.map(s => formatDateOnly(s.ngayDenSan)).filter(Boolean))].join(', ') || '---';

            let caBadges = inv.slots.map(s => {
                const caStr = formatTimeSlot(s.thoiGianBatDau, s.thoiGianKetThuc);
                return `<span class="badge bg-light text-dark border px-2 py-1 me-1 mb-1 text-nowrap"><i class="bi bi-clock me-1 text-primary"></i>${caStr}</span>`;
            }).join('');
            inv.caDisplay = `<div class="d-flex flex-wrap gap-1 align-items-center">${caBadges}</div>`;
            if (inv.slots.length > 1) {
                inv.caDisplay += `<div class="text-muted small mt-1">(${inv.slots.length} ca thi đấu)</div>`;
            }

            inv.tongTienFormatted = (inv.tongTien ? inv.tongTien.toLocaleString('vi-VN') : '0') + ' đ';
            inv.tienCocFormatted = (inv.tienCoc ? inv.tienCoc.toLocaleString('vi-VN') : '0') + ' đ';
            inv.tongGiamGiaFormatted = (inv.tongGiamGia ? inv.tongGiamGia.toLocaleString('vi-VN') : '0') + ' đ';
        });

        // Sắp xếp hóa đơn theo thời gian đặt gần nhất lên đầu
        invoices.sort((a, b) => {
            const timeA = parseToTimestamp(a.ngayDat);
            const timeB = parseToTimestamp(b.ngayDat);
            if (timeB !== timeA) return timeB - timeA;
            return (b.idHoaDon || 0) - (a.idHoaDon || 0);
        });

        return invoices;
    }

    function parseToTimestamp(dateString) {
        if (!dateString) return 0;
        let s = String(dateString).trim();
        const isoMatch = s.match(/^(\d{4})-(\d{2})-(\d{2})[T ](\d{1,2}):(\d{2})(?::(\d{2}))?/);
        if (isoMatch) {
            const y = parseInt(isoMatch[1], 10);
            const m = parseInt(isoMatch[2], 10) - 1;
            const d = parseInt(isoMatch[3], 10);
            const h = parseInt(isoMatch[4], 10);
            const min = parseInt(isoMatch[5], 10);
            const sec = isoMatch[6] ? parseInt(isoMatch[6], 10) : 0;
            return new Date(y, m, d, h, min, sec).getTime();
        }
        const dmyMatch = s.match(/^(\d{1,2})\/(\d{1,2})\/(\d{4})(?:\s+(\d{1,2}):(\d{2}))?/);
        if (dmyMatch) {
            const d = parseInt(dmyMatch[1], 10);
            const m = parseInt(dmyMatch[2], 10) - 1;
            const y = parseInt(dmyMatch[3], 10);
            const h = dmyMatch[4] ? parseInt(dmyMatch[4], 10) : 0;
            const min = dmyMatch[5] ? parseInt(dmyMatch[5], 10) : 0;
            return new Date(y, m, d, h, min, 0).getTime();
        }
        const d = new Date(s);
        return isNaN(d.getTime()) ? 0 : d.getTime();
    }

    function formatTimeSlot(start, end) {
        if (!start) return '---';
        const s = formatHour(start);
        if (end) {
            const e = formatHour(end);
            return `${s} - ${e}`;
        }
        const sMatch = String(start).match(/(?:T|\s|^)(\d{1,2}):(\d{2})/);
        if (sMatch) {
            const h = (parseInt(sMatch[1], 10) + 1) % 24;
            const e = `${String(h).padStart(2, '0')}:${sMatch[2]}`;
            return `${s} - ${e}`;
        }
        return s;
    }

    function extractISODate(dStr) {
        if (!dStr) return '';
        const s = String(dStr).trim();
        if (s.includes('T')) {
            return s.split('T')[0];
        }
        if (s.includes(' ')) {
            return s.split(' ')[0];
        }
        return s;
    }

    function formatDateOnly(dateString) {
        if (!dateString) return '---';
        const s = extractISODate(dateString);
        const parts = s.split('-');
        if (parts.length === 3) {
            return `${parts[2]}/${parts[1]}/${parts[0]}`;
        }
        return s;
    }

    function formatHour(dateString) {
        if (!dateString) return '---';
        const s = String(dateString).trim();
        const timeMatch = s.match(/(?:T|\s|^)(\d{1,2}):(\d{2})/);
        if (timeMatch) {
            return `${timeMatch[1].padStart(2, '0')}:${timeMatch[2]}`;
        }
        const date = new Date(s);
        if (!isNaN(date.getTime())) {
            const hours = String(date.getHours()).padStart(2, '0');
            const minutes = String(date.getMinutes()).padStart(2, '0');
            return `${hours}:${minutes}`;
        }
        return s;
    }

    function formatVietnamDateTime(dateString) {
        if (!dateString) return '---';
        let s = String(dateString).trim();

        // 1. Nếu đã có định dạng HH:mm - DD/MM/YYYY hoặc DD/MM/YYYY HH:mm
        const dmyMatch = s.match(/^(\d{1,2})\/(\d{1,2})\/(\d{4})(?:\s+(\d{1,2}):(\d{2}))?/);
        if (dmyMatch) {
            const day = dmyMatch[1].padStart(2, '0');
            const month = dmyMatch[2].padStart(2, '0');
            const year = dmyMatch[3];
            const hour = dmyMatch[4] ? dmyMatch[4].padStart(2, '0') : '00';
            const minute = dmyMatch[5] || '00';
            return `${hour}:${minute} - ${day}/${month}/${year}`;
        }

        // 2. Định dạng chuẩn ISO hoặc SQL: YYYY-MM-DD[T ]HH:mm(:ss)?
        const isoMatch = s.match(/^(\d{4})-(\d{2})-(\d{2})[T ](\d{1,2}):(\d{2})/);
        if (isoMatch) {
            const year = isoMatch[1];
            const month = isoMatch[2];
            const day = isoMatch[3];
            const hour = isoMatch[4].padStart(2, '0');
            const minute = isoMatch[5];
            return `${hour}:${minute} - ${day}/${month}/${year}`;
        }

        // 3. Fallback Date object parsing
        const d = new Date(s);
        if (!isNaN(d.getTime())) {
            const hours = String(d.getHours()).padStart(2, '0');
            const minutes = String(d.getMinutes()).padStart(2, '0');
            const day = String(d.getDate()).padStart(2, '0');
            const month = String(d.getMonth() + 1).padStart(2, '0');
            const year = d.getFullYear();
            return `${hours}:${minutes} - ${day}/${month}/${year}`;
        }

        return s;
    }

    function removeVietnameseTones(str) {
        if (!str) return '';
        str = str.toLowerCase();
        str = str.replace(/à|á|ạ|ả|ã|â|ầ|ấ|ậ|ẩ|ẫ|ă|ằ|ắ|ặ|ẳ|ẵ/g, "a");
        str = str.replace(/è|é|ẹ|ẻ|ẽ|ê|ề|ế|ệ|ể|ễ/g, "e");
        str = str.replace(/ì|í|ị|ỉ|ĩ/g, "i");
        str = str.replace(/ò|ó|ọ|ỏ|õ|ô|ồ|ố|ộ|ổ|ỗ|ơ|ờ|ớ|ợ|ở|ỡ/g, "o");
        str = str.replace(/ù|ú|ụ|ủ|ũ|ư|ừ|ứ|ự|ử|ữ/g, "u");
        str = str.replace(/ỳ|ý|ỵ|ỷ|ỹ/g, "y");
        str = str.replace(/đ/g, "d");
        str = str.replace(/\u0300|\u0301|\u0303|\u0309|\u0323/g, "");
        str = str.replace(/\u02C6|\u0306|\u031B/g, "");
        return str.trim();
    }

    function renderInvoiceRow(inv, stt) {
        return `
        <tr>
            <td class="font-weight-bold text-muted text-center">${stt}</td>
            <td><span class="font-monospace text-primary font-weight-bold text-nowrap">${inv.maHoaDon}</span></td>
            <td class="font-weight-semibold text-dark">${inv.pitchNames}</td>
            <td>${inv.caDisplay}</td>
            <td><span class="fw-bold text-dark text-nowrap"><i class="bi bi-calendar-check me-1 text-success"></i>${inv.matchDates}</span></td>
            <td><span class="text-muted small text-nowrap">${inv.ngayDatFormatted}</span></td>
            <td class="font-weight-bold text-dark text-nowrap">${inv.tongTienFormatted}</td>
            <td class="text-muted text-nowrap">${inv.tienCocFormatted}</td>
            <td class="text-success text-nowrap">${inv.tongGiamGiaFormatted}</td>
            <td><span class="${inv.badgeClass} text-nowrap">${inv.statusText}</span></td>
            <td>
                <div class="d-flex align-items-center gap-2">
                    <button type="button" class="btn-action-circle" title="Xem chi tiết hóa đơn" onclick="viewBookingDetail('${inv.maHoaDon}', ${inv.idHoaDon || 'null'})">
                        <i class="fe fe-eye"></i>
                    </button>
                    ${inv.canCancel ? `
                    <button type="button" class="btn btn-outline-danger btn-sm rounded-pill px-2 py-1 text-nowrap" style="font-size: 12px;" onclick="huyHoaDon('${inv.maHoaDon}', ${inv.idHoaDon || 'null'})">
                        <i class="fe fe-x me-1"></i>Hủy
                    </button>` : ''}
                </div>
            </td>
        </tr>
        `;
    }

    function renderAllTables(invoices) {
        // Tab Tất cả
        const $tbodyAll = $('#tbodyAll');
        $tbodyAll.empty();
        if (invoices.length === 0) {
            $tbodyAll.html(`
                <tr class="no-data">
                    <td colspan="11" class="text-center py-4 text-muted">
                        <i class="bi bi-inbox fs-3 d-block mb-1"></i>
                        Không tìm thấy đơn đặt sân phù hợp
                    </td>
                </tr>
            `);
        } else {
            invoices.forEach((inv, idx) => {
                $tbodyAll.append(renderInvoiceRow(inv, idx + 1));
            });
        }

        // Tab Chờ nhận sân / Sắp diễn ra
        const futureInvoices = invoices.filter(inv => inv.statusKey === 'CHO_NHAN_SAN');
        const $tbodyFuture = $('#tbodyFuture');
        $tbodyFuture.empty();
        if (futureInvoices.length === 0) {
            $tbodyFuture.html(`
                <tr class="no-data">
                    <td colspan="11" class="text-center py-4 text-muted">
                        <i class="bi bi-inbox fs-3 d-block mb-1"></i>
                        Không có lịch đặt sân nào sắp diễn ra
                    </td>
                </tr>
            `);
        } else {
            futureInvoices.forEach((inv, idx) => {
                $tbodyFuture.append(renderInvoiceRow(inv, idx + 1));
            });
        }

        // Tab Đã thanh toán / Hoàn thành
        const pastInvoices = invoices.filter(inv => inv.statusKey === 'HOAN_THANH');
        const $tbodySince = $('#tbodySince');
        $tbodySince.empty();
        if (pastInvoices.length === 0) {
            $tbodySince.html(`
                <tr class="no-data">
                    <td colspan="11" class="text-center py-4 text-muted">
                        <i class="bi bi-inbox fs-3 d-block mb-1"></i>
                        Không có lịch đặt sân nào đã hoàn thành
                    </td>
                </tr>
            `);
        } else {
            pastInvoices.forEach((inv, idx) => {
                $tbodySince.append(renderInvoiceRow(inv, idx + 1));
            });
        }

        // Tab Đã hủy
        const cancelInvoices = invoices.filter(inv => inv.statusKey === 'DA_HUY');
        const $tbodyCancel = $('#tbodyCancel');
        $tbodyCancel.empty();
        if (cancelInvoices.length === 0) {
            $tbodyCancel.html(`
                <tr class="no-data">
                    <td colspan="11" class="text-center py-4 text-muted">
                        <i class="bi bi-inbox fs-3 d-block mb-1"></i>
                        Không có lịch đặt sân nào bị hủy
                    </td>
                </tr>
            `);
        } else {
            cancelInvoices.forEach((inv, idx) => {
                $tbodyCancel.append(renderInvoiceRow(inv, idx + 1));
            });
        }
    }

    function applyHistoryFilter() {
        const rawQuery = ($('#searchQuery').val() || '').trim();
        const query = removeVietnameseTones(rawQuery);
        const statusVal = $('#filterStatusSelect').val() || 'all';
        const dateFrom = $('#filterDateFrom').val() || '';
        const dateTo = $('#filterDateTo').val() || '';

        const filtered = currentGroupedInvoices.filter(inv => {
            // 1. Tìm kiếm theo từ khóa (Mã HD, tên sân, ca, ngày...)
            if (query) {
                const searchString = [
                    inv.maHoaDon,
                    inv.pitchNames,
                    inv.matchDates,
                    inv.ngayDatFormatted,
                    inv.statusText,
                    ...inv.slots.map(s => formatTimeSlot(s.thoiGianBatDau, s.thoiGianKetThuc))
                ].join(' ');
                const normalized = removeVietnameseTones(searchString);
                if (!normalized.includes(query)) {
                    return false;
                }
            }

            // 2. Lọc theo trạng thái dropdown
            if (statusVal && statusVal !== 'all') {
                if (statusVal === 'cho_nhan_san' && inv.statusKey !== 'CHO_NHAN_SAN') return false;
                if (statusVal === 'da_thanh_toan' && inv.statusKey !== 'HOAN_THANH') return false;
                if (statusVal === 'da_huy' && inv.statusKey !== 'DA_HUY') return false;
            }

            // 3. Lọc theo ngày (Từ ngày / Đến ngày)
            if (dateFrom || dateTo) {
                const dates = [
                    ...inv.slots.map(s => extractISODate(s.ngayDenSan)),
                    extractISODate(inv.ngayDat)
                ].filter(Boolean);

                if (dateFrom) {
                    const hasValidFrom = dates.some(d => d >= dateFrom);
                    if (!hasValidFrom) return false;
                }
                if (dateTo) {
                    const hasValidTo = dates.some(d => d <= dateTo);
                    if (!hasValidTo) return false;
                }
            }

            return true;
        });

        renderAllTables(filtered);
    }

    window.handleClientFilterChange = function () {
        const statusVal = $('#filterStatusSelect').val() || 'all';
        // Tự động chuyển tab tương ứng với dropdown trạng thái (nếu có bootstrap.Tab)
        if (typeof bootstrap !== 'undefined' && bootstrap.Tab) {
            let targetTabSelector = '#all-tab';
            if (statusVal === 'cho_nhan_san') targetTabSelector = '#future-tab';
            else if (statusVal === 'da_thanh_toan') targetTabSelector = '#past-tab';
            else if (statusVal === 'da_huy') targetTabSelector = '#cancel-tab';

            const tabEl = document.querySelector(targetTabSelector);
            if (tabEl) {
                bootstrap.Tab.getOrCreateInstance(tabEl).show();
            }
        }
        applyHistoryFilter();
    };

    window.resetClientFilter = function () {
        $('#searchQuery').val('');
        $('#filterStatusSelect').val('all');
        $('#filterDateFrom').val('');
        $('#filterDateTo').val('');

        if (typeof bootstrap !== 'undefined' && bootstrap.Tab) {
            const allTabEl = document.querySelector('#all-tab');
            if (allTabEl) {
                bootstrap.Tab.getOrCreateInstance(allTabEl).show();
            }
        }
        applyHistoryFilter();
    };

    // Khi người dùng bấm chuyển tab thủ công -> đồng bộ lại dropdown bộ lọc
    $(document).on('shown.bs.tab', 'button[data-bs-toggle="pill"]', function (e) {
        const targetId = $(e.target).attr('id');
        let newStatus = 'all';
        if (targetId === 'future-tab') newStatus = 'cho_nhan_san';
        else if (targetId === 'past-tab') newStatus = 'da_thanh_toan';
        else if (targetId === 'cancel-tab') newStatus = 'da_huy';

        if ($('#filterStatusSelect').val() !== newStatus) {
            $('#filterStatusSelect').val(newStatus);
            applyHistoryFilter();
        }
    });

    function setTableInTab() {
        content.html('');
        let html = `
        <div class="col-md-12 p-0">
            <!-- Pills / Tabs matching screenshot -->
            <ul class="nav nav-pills mb-4" id="pills-tab" role="tablist">
                <li class="nav-item me-2">
                    <button class="nav-link active" id="all-tab" data-bs-toggle="pill" data-bs-target="#all" type="button" role="tab" aria-controls="all" aria-selected="true">
                        Tất cả
                    </button>
                </li>
                <li class="nav-item me-2">
                    <button class="nav-link" id="future-tab" data-bs-toggle="pill" data-bs-target="#future" type="button" role="tab" aria-controls="future" aria-selected="false">
                        Chờ nhận sân / Sắp diễn ra
                    </button>
                </li>
                <li class="nav-item me-2">
                    <button class="nav-link" id="past-tab" data-bs-toggle="pill" data-bs-target="#past" type="button" role="tab" aria-controls="past" aria-selected="false">
                        Đã thanh toán / Hoàn thành
                    </button>
                </li>
                <li class="nav-item">
                    <button class="nav-link" id="cancel-tab" data-bs-toggle="pill" data-bs-target="#cancel" type="button" role="tab" aria-controls="cancel" aria-selected="false">
                        Đã hủy
                    </button>
                </li>
            </ul>

            <div class="tab-content" id="pills-tabContent">
                <!-- Tab Tất cả -->
                <div class="tab-pane fade show active" id="all" role="tabpanel" aria-labelledby="all-tab">
                    <div class="table-responsive">
                        <table class="table">
                            <thead>
                                <tr>
                                    <th style="width: 45px; text-align: center;">STT</th>
                                    <th>Mã hóa đơn</th>
                                    <th>Tên sân</th>
                                    <th>Khung giờ (Ca)</th>
                                    <th>Ngày đá</th>
                                    <th>Ngày đặt</th>
                                    <th>Tổng tiền</th>
                                    <th>Tiền cọc</th>
                                    <th>Giảm giá</th>
                                    <th>Trạng thái</th>
                                    <th>Hành động</th>
                                </tr>
                            </thead>
                            <tbody id="tbodyAll">
                                <tr class="no-data">
                                    <td colspan="11" class="text-center py-4 text-muted">
                                        <i class="bi bi-inbox fs-3 d-block mb-1"></i>
                                        Chưa có lịch sử đặt sân nào
                                    </td>
                                </tr>
                            </tbody>
                        </table>
                    </div>
                </div>

                <!-- Tab Sắp diễn ra -->
                <div class="tab-pane fade" id="future" role="tabpanel" aria-labelledby="future-tab">
                    <div class="table-responsive">
                        <table class="table">
                            <thead>
                                <tr>
                                    <th style="width: 45px; text-align: center;">STT</th>
                                    <th>Mã hóa đơn</th>
                                    <th>Tên sân</th>
                                    <th>Khung giờ (Ca)</th>
                                    <th>Ngày đá</th>
                                    <th>Ngày đặt</th>
                                    <th>Tổng tiền</th>
                                    <th>Tiền cọc</th>
                                    <th>Giảm giá</th>
                                    <th>Trạng thái</th>
                                    <th>Hành động</th>
                                </tr>
                            </thead>
                            <tbody id="tbodyFuture">
                                <tr class="no-data">
                                    <td colspan="11" class="text-center py-4 text-muted">
                                        <i class="bi bi-inbox fs-3 d-block mb-1"></i>
                                        Chưa có lịch đặt sân nào sắp diễn ra
                                    </td>
                                </tr>
                            </tbody>
                        </table>
                    </div>
                </div>

                <!-- Tab Đã kết thúc -->
                <div class="tab-pane fade" id="past" role="tabpanel" aria-labelledby="past-tab">
                    <div class="table-responsive">
                        <table class="table">
                            <thead>
                                <tr>
                                    <th style="width: 45px; text-align: center;">STT</th>
                                    <th>Mã hóa đơn</th>
                                    <th>Tên sân</th>
                                    <th>Khung giờ (Ca)</th>
                                    <th>Ngày đá</th>
                                    <th>Ngày đặt</th>
                                    <th>Tổng tiền</th>
                                    <th>Tiền cọc</th>
                                    <th>Giảm giá</th>
                                    <th>Trạng thái</th>
                                    <th>Hành động</th>
                                </tr>
                            </thead>
                            <tbody id="tbodySince">
                                <tr class="no-data">
                                    <td colspan="11" class="text-center py-4 text-muted">
                                        <i class="bi bi-inbox fs-3 d-block mb-1"></i>
                                        Chưa có lịch đặt sân nào đã kết thúc
                                    </td>
                                </tr>
                            </tbody>
                        </table>
                    </div>
                </div>

                <!-- Tab Đã hủy -->
                <div class="tab-pane fade" id="cancel" role="tabpanel" aria-labelledby="cancel-tab">
                    <div class="table-responsive">
                        <table class="table">
                            <thead>
                                <tr>
                                    <th style="width: 45px; text-align: center;">STT</th>
                                    <th>Mã hóa đơn</th>
                                    <th>Tên sân</th>
                                    <th>Khung giờ (Ca)</th>
                                    <th>Ngày đá</th>
                                    <th>Ngày đặt</th>
                                    <th>Tổng tiền</th>
                                    <th>Tiền cọc</th>
                                    <th>Giảm giá</th>
                                    <th>Trạng thái</th>
                                    <th>Hành động</th>
                                </tr>
                            </thead>
                            <tbody id="tbodyCancel">
                                <tr class="no-data">
                                    <td colspan="11" class="text-center py-4 text-muted">
                                        <i class="bi bi-inbox fs-3 d-block mb-1"></i>
                                        Không có lịch đặt sân nào bị hủy
                                    </td>
                                </tr>
                            </tbody>
                        </table>
                    </div>
                </div>
            </div>
        </div>
        `;
        content.html(html);
    }

    window.huyHoaDon = function (maHD, idHoaDon) {
        Swal.fire({
            title: "Xác nhận hủy đặt sân?",
            text: `Bạn có chắc muốn hủy đơn đặt sân ${maHD}? Nếu hủy sát giờ, bạn có thể bị mất tiền cọc theo quy định của sân!`,
            icon: "warning",
            showCancelButton: true,
            confirmButtonColor: "#ef4444",
            cancelButtonColor: "#64748b",
            confirmButtonText: "Xác nhận hủy",
            cancelButtonText: "Đóng",
            customClass: {
                confirmButton: 'btn btn-danger px-4 rounded-2',
                cancelButton: 'btn btn-secondary px-4 rounded-2'
            }
        }).then(async (result) => {
            if (result.isConfirmed) {
                let inv = currentGroupedInvoices.find(b => b.maHoaDon === maHD);
                if (inv && inv.slots && inv.slots.length > 0) {
                    const isLate = await checkDataFromServer(inv.slots[0]);
                    if (isLate) {
                        Swal.fire({
                            title: "Không thể hủy đơn!",
                            text: "Đã quá thời gian quy định cho phép hủy đặt sân.",
                            icon: "error"
                        });
                        return;
                    }

                    try {
                        for (const s of inv.slots) {
                            await $.ajax({ url: '/hoa-don-chi-tiet/huy-dat/' + s.idHdct, type: 'PUT' });
                        }
                        if (idHoaDon) {
                            await $.ajax({ url: '/hoa-don/update-trang-thai/' + idHoaDon + '?trangThai=' + encodeURIComponent('Đã hủy'), type: 'PUT' });
                        }
                        Swal.fire({
                            title: "Hủy thành công!",
                            text: `Đơn đặt sân ${maHD} đã được hủy thành công.`,
                            icon: "success"
                        });
                        showCustomerCalendar();
                    } catch (e) {
                        Swal.fire({
                            title: "Có lỗi xảy ra!",
                            text: "Không thể hủy đơn đặt sân. Vui lòng thử lại sau.",
                            icon: "error"
                        });
                    }
                }
            }
        });
    };

    function checkDataFromServer(item) {
        return new Promise((resolve) => {
            $.ajax({
                url: '/san-ca/tham-so',
                method: 'GET',
                dataType: 'json',
                success: function (response) {
                    const now = new Date();
                    const hoursBeforeItem = parseInt(response);
                    const itemTime = new Date(item["ngayDenSan"]);
                    const now1 = new Date(itemTime);
                    now1.setHours(now1.getHours() - hoursBeforeItem);

                    if (now < now1) {
                        resolve(true);
                    } else {
                        resolve(false);
                    }
                },
                error: function () {
                    resolve(false);
                }
            });
        });
    }

    window.viewBookingDetail = async function (maHD, idHoaDon) {
        let inv = currentGroupedInvoices.find(b => b.maHoaDon === maHD);
        let items = inv ? inv.slots : currentRawBookings.filter(b => b.maHoaDon === maHD);

        // Lấy chi tiết đầy đủ từ API theo idHoaDon nếu có
        let serverDetails = null;
        if (idHoaDon) {
            try {
                const res = await fetch('/hoa-don-chi-tiet/hien-thi/' + idHoaDon);
                if (res.ok) {
                    serverDetails = await res.json();
                }
            } catch (e) {
                console.warn("Could not fetch details by idHoaDon, using cached", e);
            }
        }

        let slotRowsHtml = '';
        let totalThue = inv ? inv.tongTien : 0;
        let totalCoc = inv ? inv.tienCoc : 0;
        let ngayDatStr = inv ? inv.ngayDatFormatted : '---';
        let statusStr = inv ? inv.statusText : '---';
        let badgeClass = inv ? inv.badgeClass : 'custom-1';

        if (serverDetails && serverDetails.length > 0) {
            // Sắp xếp các ca theo giờ bắt đầu tăng dần
            serverDetails.sort((a, b) => {
                const tA = (a.thoiGianBatDauCa || a.gioDaSan || '').toString();
                const tB = (b.thoiGianBatDauCa || b.gioDaSan || '').toString();
                return tA.localeCompare(tB);
            });

            serverDetails.forEach((s, idx) => {
                const price = s.tongTien || s.giaSanCa || 0;
                const deposit = s.tienCocHdct || 0;
                slotRowsHtml += `
                    <tr style="border-bottom: 1px solid #e2e8f0;">
                        <td style="padding: 9px 8px; text-align: center; white-space: nowrap;">${idx + 1}</td>
                        <td style="padding: 9px 10px; font-weight: 600;">${s.tenSanBong || 'Sân bóng'}</td>
                        <td style="padding: 9px 10px; text-align: center; white-space: nowrap;">${s.ngayDenSanFormatted || s.ngayDenSan || '---'}</td>
                        <td style="padding: 9px 10px; text-align: center; font-weight: 600; color: #0284c7; white-space: nowrap;">${s.gioDaSan || '---'}</td>
                        <td style="padding: 9px 10px; text-align: right; white-space: nowrap;">${price.toLocaleString('vi-VN')} đ</td>
                        <td style="padding: 9px 10px; text-align: right; font-weight: 600; color: #16a34a; white-space: nowrap;">${deposit.toLocaleString('vi-VN')} đ</td>
                    </tr>
                `;
            });
        } else if (items.length > 0) {
            items.forEach((s, idx) => {
                const price = s.giaCa != null ? s.giaCa : (s.tongTien / items.length);
                const deposit = s.tienCocCa != null ? s.tienCocCa : (s.tienCoc / items.length);
                const caStr = formatTimeSlot(s.thoiGianBatDau, s.thoiGianKetThuc);
                const ngayDaStr = formatDateOnly(s.ngayDenSan);
                slotRowsHtml += `
                    <tr style="border-bottom: 1px solid #e2e8f0;">
                        <td style="padding: 9px 8px; text-align: center; white-space: nowrap;">${idx + 1}</td>
                        <td style="padding: 9px 10px; font-weight: 600;">${s.tenSanBong || 'Sân bóng'}</td>
                        <td style="padding: 9px 10px; text-align: center; white-space: nowrap;">${ngayDaStr}</td>
                        <td style="padding: 9px 10px; text-align: center; font-weight: 600; color: #0284c7; white-space: nowrap;">${caStr}</td>
                        <td style="padding: 9px 10px; text-align: right; white-space: nowrap;">${price.toLocaleString('vi-VN')} đ</td>
                        <td style="padding: 9px 10px; text-align: right; font-weight: 600; color: #16a34a; white-space: nowrap;">${deposit.toLocaleString('vi-VN')} đ</td>
                    </tr>
                `;
            });
        }

        const conLai = Math.max(0, totalThue - totalCoc);

        Swal.fire({
            title: `<div style="font-size: 18px; font-weight: 700;">Chi tiết hóa đơn: <span class="text-primary font-monospace">${maHD}</span></div>`,
            width: '740px',
            html: `
                <div class="text-start" style="font-size: 13px; line-height: 1.6;">
                    <div class="d-flex justify-content-between p-2 mb-3 bg-light rounded border align-items-center">
                        <div><strong>Thời gian đặt đơn:</strong> <span class="text-dark">${ngayDatStr}</span></div>
                        <div><strong>Trạng thái:</strong> <span class="${badgeClass}">${statusStr}</span></div>
                    </div>

                    <div class="mb-2 fw-bold text-dark" style="font-size: 14px;">Danh sách ca sân trong hóa đơn:</div>
                    <div class="table-responsive mb-3 border rounded">
                        <table class="table table-sm table-striped mb-0" style="font-size: 13px;">
                            <thead class="table-light">
                                <tr>
                                    <th style="text-align: center; width: 45px; white-space: nowrap;">STT</th>
                                    <th>Sân bóng</th>
                                    <th style="text-align: center; white-space: nowrap; width: 110px;">Ngày đá</th>
                                    <th style="text-align: center; white-space: nowrap; width: 120px;">Khung giờ</th>
                                    <th style="text-align: right; white-space: nowrap; width: 100px;">Giá thuê</th>
                                    <th style="text-align: right; white-space: nowrap; width: 100px;">Tiền cọc</th>
                                </tr>
                            </thead>
                            <tbody>
                                ${slotRowsHtml}
                            </tbody>
                        </table>
                    </div>

                    <div class="p-3 bg-light rounded border" style="font-size: 13px;">
                        <div class="d-flex justify-content-between py-1">
                            <span class="text-muted">Tổng tiền thuê sân:</span>
                            <strong class="text-dark">${totalThue.toLocaleString('vi-VN')} đ</strong>
                        </div>
                        <div class="d-flex justify-content-between py-1 text-success">
                            <span>Tiền cọc đã thanh toán (VNPay):</span>
                            <strong>${totalCoc.toLocaleString('vi-VN')} đ</strong>
                        </div>
                        <div class="d-flex justify-content-between py-1 border-top mt-1 pt-1 text-danger">
                            <strong>Số tiền còn lại thanh toán tại sân:</strong>
                            <strong style="font-size: 15px;">${conLai.toLocaleString('vi-VN')} đ</strong>
                        </div>
                    </div>
                </div>
            `,
            confirmButtonText: 'Đóng',
            customClass: {
                confirmButton: 'btn btn-secondary px-4 rounded-2'
            }
        });
    };
});
