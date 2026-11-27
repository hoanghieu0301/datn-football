
        let currentFilterType = 'week';
        let currentStartDate = null;
        let currentEndDate = null;
        let cachedBookings = [];

        let chartTrendInstance = null;
        let chartStatusInstance = null;
        let chartVenueInstance = null;
        let chartSportInstance = null;

        // State phân trang bảng
        let tableCurrentPage = 1;
        let tablePageSize = 10;
        let tableBookings = [];

        // Chart instances
        function formatVND(val) {
            if (!val || isNaN(val)) return '0 đ';
            return Number(val).toLocaleString('vi-VN') + ' đ';
        }

        function formatDate(d) {
            const dd = String(d.getDate()).padStart(2, '0');
            const mm = String(d.getMonth() + 1).padStart(2, '0');
            const yyyy = d.getFullYear();
            return `${dd}/${mm}/${yyyy}`;
        }

        function formatInputDate(d) {
            const yyyy = d.getFullYear();
            const mm = String(d.getMonth() + 1).padStart(2, '0');
            const dd = String(d.getDate()).padStart(2, '0');
            return `${yyyy}-${mm}-${dd}`;
        }

        function parseInputDate(str) {
            if (!str) return new Date();
            const parts = str.split('-');
            if (parts.length === 3) {
                return new Date(parseInt(parts[0], 10), parseInt(parts[1], 10) - 1, parseInt(parts[2], 10));
            }
            return new Date(str);
        }

        function parseDMY(str) {
            if (!str) return new Date();
            const parts = str.split('/');
            if (parts.length === 3) {
                return new Date(parseInt(parts[2], 10), parseInt(parts[1], 10) - 1, parseInt(parts[0], 10));
            }
            return new Date(str);
        }

        $(document).ready(function () {
            setTimeFilter('week');
        });

        function setTimeFilter(type) {
            currentFilterType = type;
            $('.btn-time-filter').removeClass('active');

            const now = new Date();
            const today = new Date(now.getFullYear(), now.getMonth(), now.getDate());

            if (type === 'today') {
                $('#btnFilterToday').addClass('active');
                $('#customDateRangeBox').slideUp(200);
                $('#chartTimeBadge').text(`Hôm nay (${formatDate(today)})`);
                currentStartDate = new Date(today);
                currentEndDate = new Date(today);
            } else if (type === 'week') {
                $('#btnFilterWeek').addClass('active');
                $('#customDateRangeBox').slideUp(200);
                currentStartDate = new Date(today);
                currentStartDate.setDate(today.getDate() - 6);
                currentEndDate = new Date(today);
                $('#chartTimeBadge').text(`7 ngày qua (${formatDate(currentStartDate)} - ${formatDate(currentEndDate)})`);
            } else if (type === 'month') {
                $('#btnFilterMonth').addClass('active');
                $('#customDateRangeBox').slideUp(200);
                currentStartDate = new Date(today.getFullYear(), today.getMonth(), 1);
                currentEndDate = new Date(today.getFullYear(), today.getMonth() + 1, 0);
                $('#chartTimeBadge').text(`Tháng ${today.getMonth() + 1}/${today.getFullYear()}`);
            } else if (type === 'year') {
                $('#btnFilterYear').addClass('active');
                $('#customDateRangeBox').slideUp(200);
                currentStartDate = new Date(today.getFullYear(), 0, 1);
                currentEndDate = new Date(today.getFullYear(), 11, 31);
                $('#chartTimeBadge').text(`Năm ${today.getFullYear()}`);
            } else if (type === 'custom') {
                $('#btnFilterCustom').addClass('active');
                if (!$('#inputStartDate').val()) {
                    const defStart = new Date(today);
                    defStart.setDate(today.getDate() - 30);
                    $('#inputStartDate').val(formatInputDate(defStart));
                }
                if (!$('#inputEndDate').val()) {
                    $('#inputEndDate').val(formatInputDate(today));
                }
                $('#customDateRangeBox').slideDown(250);
                currentStartDate = parseInputDate($('#inputStartDate').val());
                currentEndDate = parseInputDate($('#inputEndDate').val());
                $('#chartTimeBadge').text(`${formatDate(currentStartDate)} - ${formatDate(currentEndDate)}`);
            }

            fetchAndRenderAnalytics();
        }

        function applyCustomDateRange() {
            const startVal = $('#inputStartDate').val();
            const endVal = $('#inputEndDate').val();
            if (!startVal || !endVal) {
                alert('Vui lòng chọn đầy đủ ngày bắt đầu và ngày kết thúc');
                return;
            }
            const sDate = parseInputDate(startVal);
            const eDate = parseInputDate(endVal);

            if (sDate > eDate) {
                alert('Ngày bắt đầu không được lớn hơn ngày kết thúc!');
                return;
            }

            currentStartDate = sDate;
            currentEndDate = eDate;
            currentFilterType = 'custom';
            $('#chartTimeBadge').text(`${formatDate(currentStartDate)} - ${formatDate(currentEndDate)}`);
            fetchAndRenderAnalytics();
        }

        function refreshAnalytics() {
            fetchAndRenderAnalytics();
        }

        function applyAnalyticsFilters() {
            processAndRenderUI();
        }

            async function fetchAndRenderAnalytics() {
                if (!currentStartDate || !currentEndDate) return;
                try {
                    const startStr = formatDate(currentStartDate);
                    const endStr = formatDate(currentEndDate);

                    const res = await fetch(`/hoa-don-chi-tiet/khoang-ngay-den-san?startDate=${startStr}&endDate=${endStr}`);
                    if (res.ok) {
                        cachedBookings = await res.json();
                    } else {
                        cachedBookings = [];
                    }
                    processAndRenderUI();
                } catch (e) {
                    console.error('Error fetching analytics:', e);
                    cachedBookings = [];
                    processAndRenderUI();
                }
            }

            function processAndRenderUI() {
                const selectedVenueId = $('#filterVenue').val();

                // Lọc theo cơ sở
                const filtered = cachedBookings.filter(b => {
                    if (!selectedVenueId) return true;
                    return String(b.idVenue) === String(selectedVenueId);
                });

                // Tính toán các chỉ số KPI
                let totalRevenue = 0;
                let totalPitchRevenue = 0;
                let totalBookings = filtered.length;
                let successBookings = 0;
                let cancelledBookings = 0;

                filtered.forEach(b => {
                    if (b.trangThai === 'Đã thanh toán') {
                        const act = b.tongTienThucTe || b.tongTien || 0;
                        totalRevenue += act;
                        totalPitchRevenue += (b.tongTien || 0);
                        successBookings++;
                    } else if (b.trangThai === 'Đã hủy') {
                        cancelledBookings++;
                    }
                });

                const cancelRate = totalBookings > 0 ? ((cancelledBookings / totalBookings) * 100).toFixed(1) : 0;
                const avgPerBooking = successBookings > 0 ? (totalRevenue / successBookings) : 0;

                $('#kpiTotalRevenue').text(formatVND(totalRevenue));
                $('#kpiTotalRevenueSub').text(`Tiền sân: ${formatVND(totalPitchRevenue)} | Thực thu: ${formatVND(totalRevenue)}`);
                $('#kpiTotalBookings').text(totalBookings);
                $('#kpiTotalBookingsSub').text(`${successBookings} ca thành công`);
                $('#kpiCancelledBookings').text(cancelledBookings);
                $('#kpiCancelledBookingsSub').text(`Tỷ lệ hủy: ${cancelRate}%`);
                $('#kpiAvgRevenuePerBooking').text(formatVND(avgPerBooking));

                // Vẽ biểu đồ xu hướng theo thời gian (thay đổi linh hoạt theo bộ lọc)
                renderTrendChart(filtered);

                // Vẽ các biểu đồ khác
                renderStatusChart(filtered);
                renderVenueChart(cachedBookings);
                renderSportChart(filtered);

                // Hiển thị bảng chi tiết có phân trang
                renderAnalyticsTable(filtered);
            }

            /**
             * Biểu đồ xu hướng doanh thu theo thời gian
             * Tự động thay đổi trục thời gian (Labels & Data) theo từng bộ lọc:
             * - Hôm nay: Khung giờ trong ngày (07:00 - 22:00)
             * - 7 ngày qua: Đầy đủ 7 ngày liên tiếp
             * - Tháng này: Đầy đủ từng ngày trong tháng (01/MM đến cuối tháng)
             * - Năm nay: 12 tháng (Tháng 1 - Tháng 12)
             * - Tùy chỉnh: Linh hoạt theo ngày (nếu <= 31 ngày) hoặc theo tháng (nếu > 31 ngày)
             */
            function renderTrendChart(bookings) {
                let labels = [];
                let dataValues = [];

                if (currentFilterType === 'today') {
                    // Theo khung giờ 07:00 -> 22:00
                    const hours = ['07:00', '08:00', '09:00', '10:00', '11:00', '12:00', '13:00', '14:00', '15:00', '16:00', '17:00', '18:00', '19:00', '20:00', '21:00', '22:00'];
                    const hourMap = {};
                    hours.forEach(h => hourMap[h] = 0);

                    bookings.forEach(b => {
                        if (b.trangThai === 'Đã thanh toán') {
                            let hourKey = null;
                            if (b.thoiGianBatDauCa) {
                                hourKey = b.thoiGianBatDauCa.substring(11, 16);
                            } else if (b.gioDaSan && b.gioDaSan.includes(':')) {
                                hourKey = b.gioDaSan.split('-')[0].trim();
                            }
                            if (hourKey && hourMap.hasOwnProperty(hourKey)) {
                                hourMap[hourKey] += (b.tongTienThucTe || b.tongTien || 0);
                            }
                        }
                    });

                    labels = hours;
                    dataValues = hours.map(h => hourMap[h]);

                } else if (currentFilterType === 'week') {
                    // Đầy đủ 7 ngày liên tiếp từ currentStartDate đến currentEndDate
                    const days = [];
                    const dateMap = {};
                    let temp = new Date(currentStartDate);
                    while (temp <= currentEndDate) {
                        const dateStr = formatDate(temp);
                        days.push(dateStr);
                        dateMap[dateStr] = 0;
                        temp.setDate(temp.getDate() + 1);
                    }

                    bookings.forEach(b => {
                        if (b.trangThai === 'Đã thanh toán' && b.ngayDenSan) {
                            if (dateMap.hasOwnProperty(b.ngayDenSan)) {
                                dateMap[b.ngayDenSan] += (b.tongTienThucTe || b.tongTien || 0);
                            }
                        }
                    });

                    labels = days;
                    dataValues = days.map(d => dateMap[d]);

                } else if (currentFilterType === 'month') {
                    // Đầy đủ tất cả các ngày trong tháng hiện tại
                    const days = [];
                    const dateMap = {};
                    const year = currentStartDate.getFullYear();
                    const month = currentStartDate.getMonth();
                    const lastDay = new Date(year, month + 1, 0).getDate();

                    for (let d = 1; d <= lastDay; d++) {
                        const dateObj = new Date(year, month, d);
                        const dateStr = formatDate(dateObj);
                        const shortLabel = `${String(d).padStart(2, '0')}/${String(month + 1).padStart(2, '0')}`;
                        days.push({ key: dateStr, label: shortLabel });
                        dateMap[dateStr] = 0;
                    }

                    bookings.forEach(b => {
                        if (b.trangThai === 'Đã thanh toán' && b.ngayDenSan) {
                            if (dateMap.hasOwnProperty(b.ngayDenSan)) {
                                dateMap[b.ngayDenSan] += (b.tongTienThucTe || b.tongTien || 0);
                            }
                        }
                    });

                    labels = days.map(d => d.label);
                    dataValues = days.map(d => dateMap[d.key]);

                } else if (currentFilterType === 'year') {
                    // 12 tháng trong năm
                    const months = ['Tháng 1', 'Tháng 2', 'Tháng 3', 'Tháng 4', 'Tháng 5', 'Tháng 6', 'Tháng 7', 'Tháng 8', 'Tháng 9', 'Tháng 10', 'Tháng 11', 'Tháng 12'];
                    const monthMap = new Array(12).fill(0);
                    const targetYear = currentStartDate.getFullYear();

                    bookings.forEach(b => {
                        if (b.trangThai === 'Đã thanh toán' && b.ngayDenSan) {
                            const parsed = parseDMY(b.ngayDenSan);
                            if (parsed.getFullYear() === targetYear) {
                                const m = parsed.getMonth();
                                monthMap[m] += (b.tongTienThucTe || b.tongTien || 0);
                            }
                        }
                    });

                    labels = months;
                    dataValues = monthMap;

                } else if (currentFilterType === 'custom') {
                    // Tùy chỉnh: kiểm tra số ngày chênh lệch
                    const diffTime = Math.abs(currentEndDate - currentStartDate);
                    const diffDays = Math.ceil(diffTime / (1000 * 60 * 60 * 24));

                    if (diffDays <= 31) {
                        // Hiển thị chi tiết từng ngày
                        const days = [];
                        const dateMap = {};
                        let temp = new Date(currentStartDate);
                        while (temp <= currentEndDate) {
                            const dateStr = formatDate(temp);
                            days.push(dateStr);
                            dateMap[dateStr] = 0;
                            temp.setDate(temp.getDate() + 1);
                        }

                        bookings.forEach(b => {
                            if (b.trangThai === 'Đã thanh toán' && b.ngayDenSan) {
                                if (dateMap.hasOwnProperty(b.ngayDenSan)) {
                                    dateMap[b.ngayDenSan] += (b.tongTienThucTe || b.tongTien || 0);
                                }
                            }
                        });

                        labels = days;
                        dataValues = days.map(d => dateMap[d]);

                    } else {
                        // Khoảng thời gian dài (> 31 ngày): Nhóm theo từng Tháng
                        const monthKeys = [];
                        const monthLabels = [];
                        const monthMap = {};

                        let temp = new Date(currentStartDate.getFullYear(), currentStartDate.getMonth(), 1);
                        const endMonth = new Date(currentEndDate.getFullYear(), currentEndDate.getMonth(), 1);

                        while (temp <= endMonth) {
                            const k = `${temp.getFullYear()}-${String(temp.getMonth() + 1).padStart(2, '0')}`;
                            const lbl = `T${temp.getMonth() + 1}/${temp.getFullYear()}`;
                            monthKeys.push(k);
                            monthLabels.push(lbl);
                            monthMap[k] = 0;
                            temp.setMonth(temp.getMonth() + 1);
                        }

                        bookings.forEach(b => {
                            if (b.trangThai === 'Đã thanh toán' && b.ngayDenSan) {
                                const parsed = parseDMY(b.ngayDenSan);
                                const k = `${parsed.getFullYear()}-${String(parsed.getMonth() + 1).padStart(2, '0')}`;
                                if (monthMap.hasOwnProperty(k)) {
                                    monthMap[k] += (b.tongTienThucTe || b.tongTien || 0);
                                }
                            }
                        });

                        labels = monthLabels;
                        dataValues = monthKeys.map(k => monthMap[k]);
                    }
                }

                const ctx = document.getElementById('chartRevenueTrend').getContext('2d');
                if (chartTrendInstance) chartTrendInstance.destroy();

                chartTrendInstance = new Chart(ctx, {
                    type: 'line',
                    data: {
                        labels: labels,
                        datasets: [{
                            label: 'Doanh thu thực tế (VNĐ)',
                            data: dataValues,
                            borderColor: '#16a34a',
                            backgroundColor: 'rgba(22, 163, 74, 0.08)',
                            borderWidth: 2.5,
                            fill: true,
                            tension: 0.3,
                            pointBackgroundColor: '#16a34a',
                            pointRadius: labels.length > 20 ? 2 : 4,
                            pointHoverRadius: 6
                        }]
                    },
                    options: {
                        responsive: true,
                        maintainAspectRatio: false,
                        plugins: {
                            legend: { display: false },
                            tooltip: {
                                callbacks: {
                                    label: function (ctx) {
                                        return 'Doanh thu: ' + formatVND(ctx.parsed.y);
                                    }
                                }
                            }
                        },
                        scales: {
                            y: {
                                beginAtZero: true,
                                ticks: {
                                    callback: function (val) {
                                        if (val >= 1000000) return (val / 1000000) + ' Tr';
                                        if (val >= 1000) return (val / 1000) + 'k';
                                        return val;
                                    }
                                },
                                grid: { color: '#f1f5f9' }
                            },
                            x: {
                                grid: { display: false },
                                ticks: {
                                    maxRotation: 45,
                                    minRotation: 0,
                                    autoSkip: labels.length > 15
                                }
                            }
                        }
                    }
                });
            }

            // Biểu đồ trạng thái đơn đặt
            function renderStatusChart(bookings) {
                let completed = 0;
                let waiting = 0;
                let cancelled = 0;

                bookings.forEach(b => {
                    if (b.trangThai === 'Đã thanh toán') completed++;
                    else if (b.trangThai === 'Chờ nhận sân' || b.trangThai === 'Chờ thanh toán') waiting++;
                    else if (b.trangThai === 'Đã hủy') cancelled++;
                });

                const ctx = document.getElementById('chartBookingStatus').getContext('2d');
                if (chartStatusInstance) chartStatusInstance.destroy();

                chartStatusInstance = new Chart(ctx, {
                    type: 'doughnut',
                    data: {
                        labels: ['Đã hoàn thành', 'Chờ nhận sân', 'Đã hủy'],
                        datasets: [{
                            data: [completed, waiting, cancelled],
                            backgroundColor: ['#16a34a', '#f59e0b', '#ef4444'],
                            borderColor: '#ffffff',
                            borderWidth: 2
                        }]
                    },
                    options: {
                        responsive: true,
                        maintainAspectRatio: false,
                        plugins: {
                            legend: {
                                position: 'bottom',
                                labels: { boxWidth: 12, padding: 12 }
                            }
                        },
                        cutout: '70%'
                    }
                });
            }

            // Biểu đồ doanh thu giữa các cơ sở
            function renderVenueChart(allBookings) {
                const venueMap = {};
                allBookings.forEach(b => {
                    if (b.trangThai === 'Đã thanh toán') {
                        const venueName = b.tenVenue || 'Cơ sở chính';
                        venueMap[venueName] = (venueMap[venueName] || 0) + (b.tongTienThucTe || b.tongTien || 0);
                    }
                });

                const labels = Object.keys(venueMap);
                const values = Object.values(venueMap);

                const ctx = document.getElementById('chartVenueRevenue').getContext('2d');
                if (chartVenueInstance) chartVenueInstance.destroy();

                chartVenueInstance = new Chart(ctx, {
                    type: 'bar',
                    data: {
                        labels: labels.length > 0 ? labels : ['Chưa có dữ liệu'],
                        datasets: [{
                            label: 'Doanh thu (VNĐ)',
                            data: values.length > 0 ? values : [0],
                            backgroundColor: '#16a34a',
                            borderRadius: 6
                        }]
                    },
                    options: {
                        responsive: true,
                        maintainAspectRatio: false,
                        plugins: {
                            legend: { display: false },
                            tooltip: {
                                callbacks: {
                                    label: function (ctx) {
                                        return 'Doanh thu: ' + formatVND(ctx.parsed.y);
                                    }
                                }
                            }
                        },
                        scales: {
                            y: {
                                beginAtZero: true,
                                ticks: {
                                    callback: function (val) {
                                        if (val >= 1000000) return (val / 1000000) + ' Tr';
                                        if (val >= 1000) return (val / 1000) + 'k';
                                        return val;
                                    }
                                },
                                grid: { color: '#f1f5f9' }
                            },
                            x: { grid: { display: false } }
                        }
                    }
                });
            }

            // Biểu đồ doanh thu theo môn thể thao
            function renderSportChart(bookings) {
                const sportMap = {};
                bookings.forEach(b => {
                    if (b.trangThai === 'Đã thanh toán') {
                        const sportName = b.tenSport || 'Bóng đá';
                        sportMap[sportName] = (sportMap[sportName] || 0) + (b.tongTienThucTe || b.tongTien || 0);
                    }
                });

                const labels = Object.keys(sportMap);
                const values = Object.values(sportMap);
                const colors = ['#16a34a', '#2563eb', '#f59e0b', '#ec4899', '#8b5cf6', '#06b6d4'];

                const ctx = document.getElementById('chartSportRevenue').getContext('2d');
                if (chartSportInstance) chartSportInstance.destroy();

                chartSportInstance = new Chart(ctx, {
                    type: 'doughnut',
                    data: {
                        labels: labels.length > 0 ? labels : ['Bóng đá'],
                        datasets: [{
                            data: values.length > 0 ? values : [1],
                            backgroundColor: colors.slice(0, Math.max(labels.length, 1)),
                            borderColor: '#ffffff',
                            borderWidth: 2
                        }]
                    },
                    options: {
                        responsive: true,
                        maintainAspectRatio: false,
                        plugins: {
                            legend: {
                                position: 'bottom',
                                labels: { boxWidth: 12, padding: 12 }
                            }
                        },
                        cutout: '65%'
                    }
                });
            }

        // ==========================================
        // PHÂN TRANG BẢNG CHI TIẾT
        // ==========================================
        function renderAnalyticsTable(bookings) {
            tableBookings = bookings || [];
            tableCurrentPage = 1;
            renderTablePage();
        }

        function renderTablePage() {
            const totalRecords = tableBookings.length;
            const totalPages = Math.ceil(totalRecords / tablePageSize) || 1;

            if (tableCurrentPage > totalPages) tableCurrentPage = totalPages;
            if (tableCurrentPage < 1) tableCurrentPage = 1;

            $('#tableRecordCount').text(`${totalRecords} bản ghi`);

            const tbody = $('#tableAnalyticsBody');
            tbody.empty();

            if (totalRecords === 0) {
                tbody.append('<tr><td colspan="10" class="text-center py-4 text-muted font-italic">Không có dữ liệu trong khoảng thời gian đã chọn.</td></tr>');
                $('#tablePaginationRow').attr('style', 'display: none !important');
                return;
            }

            $('#tablePaginationRow').attr('style', 'display: flex !important');

            const startIndex = (tableCurrentPage - 1) * tablePageSize;
            const endIndex = Math.min(startIndex + tablePageSize, totalRecords);
            const pageItems = tableBookings.slice(startIndex, endIndex);

            pageItems.forEach((item, idx) => {
                let statusBadge = '<span class="badge badge-success px-2 py-1 font-weight-bold">Đã thanh toán</span>';
                if (item.trangThai === 'Chờ nhận sân' || item.trangThai === 'Chờ thanh toán') {
                    statusBadge = '<span class="badge badge-warning text-dark px-2 py-1 font-weight-bold">Chờ nhận sân</span>';
                } else if (item.trangThai === 'Đã hủy') {
                    statusBadge = '<span class="badge badge-danger px-2 py-1 font-weight-bold">Đã hủy</span>';
                }

                const timeSlot = (item.tenCa ? item.tenCa + ' • ' : '') + (item.gioDaSan || (item.thoiGianBatDauCa ? (item.thoiGianBatDauCa.substring(11, 16) + ' - ' + item.thoiGianKetThucCa.substring(11, 16)) : 'N/A'));

                const row = `
                <tr>
                    <td class="font-weight-bold text-muted">${startIndex + idx + 1}</td>
                    <td class="font-weight-bold text-primary">${item.maHoaDon || ('HD' + item.id)}</td>
                    <td class="font-weight-bold">${item.ngayDenSan || '---'}</td>
                    <td><span class="badge-ca">${timeSlot}</span></td>
                    <td class="font-weight-bold">${item.tenSanBong || 'Sân tiêu chuẩn'}</td>
                    <td><i class="fe fe-map-pin text-muted mr-1"></i>${item.tenVenue || 'Cơ sở chính'}</td>
                    <td>${item.hoVaTenKhachHang || 'Khách vãng lai'}</td>
                    <td>${formatVND(item.tongTien)}</td>
                    <td class="font-weight-bold text-success">${formatVND(item.tongTienThucTe || item.tongTien)}</td>
                    <td>${statusBadge}</td>
                </tr>
            `;
                tbody.append(row);
            });

            // Cập nhật thông tin phân trang
            $('#paginationInfo').text(`Hiển thị ${startIndex + 1} - ${endIndex} trong tổng số ${totalRecords} bản ghi`);

            // Vẽ các nút điều hướng phân trang
            renderPaginationButtons(totalPages);
        }

        function renderPaginationButtons(totalPages) {
            const nav = $('#paginationNav');
            nav.empty();

            if (totalPages <= 1) {
                nav.hide();
                return;
            }
            nav.show();

            // Nút Trước
            const prevDisabled = tableCurrentPage === 1 ? 'disabled' : '';
            nav.append(`
            <li class="page-item ${prevDisabled}">
                <a class="page-link" href="javascript:void(0)" onclick="goToTablePage(${tableCurrentPage - 1})" aria-label="Trước">
                    <i class="fe fe-chevron-left"></i>
                </a>
            </li>
        `);

            // Các số trang
            let startPage = Math.max(1, tableCurrentPage - 2);
            let endPage = Math.min(totalPages, startPage + 4);
            if (endPage - startPage < 4) {
                startPage = Math.max(1, endPage - 4);
            }

            if (startPage > 1) {
                nav.append(`<li class="page-item"><a class="page-link" href="javascript:void(0)" onclick="goToTablePage(1)">1</a></li>`);
                if (startPage > 2) {
                    nav.append(`<li class="page-item disabled"><span class="page-link">...</span></li>`);
                }
            }

            for (let p = startPage; p <= endPage; p++) {
                const activeClass = p === tableCurrentPage ? 'active' : '';
                nav.append(`
                <li class="page-item ${activeClass}">
                    <a class="page-link" href="javascript:void(0)" onclick="goToTablePage(${p})">${p}</a>
                </li>
            `);
            }

            if (endPage < totalPages) {
                if (endPage < totalPages - 1) {
                    nav.append(`<li class="page-item disabled"><span class="page-link">...</span></li>`);
                }
                nav.append(`<li class="page-item"><a class="page-link" href="javascript:void(0)" onclick="goToTablePage(${totalPages})">${totalPages}</a></li>`);
            }

            // Nút Sau
            const nextDisabled = tableCurrentPage === totalPages ? 'disabled' : '';
            nav.append(`
            <li class="page-item ${nextDisabled}">
                <a class="page-link" href="javascript:void(0)" onclick="goToTablePage(${tableCurrentPage + 1})" aria-label="Sau">
                    <i class="fe fe-chevron-right"></i>
                </a>
            </li>
        `);
        }

        function goToTablePage(page) {
            tableCurrentPage = page;
            renderTablePage();
        }

        function changePageSize(size) {
            tablePageSize = parseInt(size, 10) || 10;
            tableCurrentPage = 1;
            renderTablePage();
        }
    