import re

with open("scratch/test_out.html", "r", encoding="utf-8") as f:
    text = f.read()

# Replace updateWeekDays definition
old_uwd = """function updateWeekDays() {
        const daysInVietnamese = ["Thứ 2", "Thứ 3", "Thứ 4", "Thứ 5", "Thứ 6", "Thứ 7", "Chủ Nhật"];
        const dayIds = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"];
        let currentDay = new Date(currentWeekStart);

        dayIds.forEach((dayId, index) => {
            document.getElementById(dayId).textContent = `${daysInVietnamese[index]} (${formatDate(currentDay)})`;
            currentDay.setDate(currentDay.getDate() + 1);
        });

        const rangeEnd = new Date(currentWeekStart);
        rangeEnd.setDate(rangeEnd.getDate() + 6);
        document.getElementById("currentRange").textContent = `${formatDate(currentWeekStart)} - ${formatDate(rangeEnd)}`;
    }"""

new_uwd = """function updateWeekDays() {
        renderDateStrip();
    }"""

if old_uwd in text:
    text = text.replace(old_uwd, new_uwd)
    print("Replaced updateWeekDays successfully")
else:
    print("Warning: old updateWeekDays not found exactly, will do regex replace")
    text = re.sub(r'function updateWeekDays\(\)\s*\{[\s\S]*?document\.getElementById\("currentRange"\)\.textContent\s*=\s*`[^`]+`;\s*\}', new_uwd, text)

# Now find the section from "// Weekly pagination" up to "function updateBookingInfo()"
p1 = text.find("// Weekly pagination")
p2 = text.find("function updateBookingInfo()")

if p1 == -1 or p2 == -1:
    print("Error: Could not locate pagination or updateBookingInfo markers!")
    print(f"p1: {p1}, p2: {p2}")
    exit(1)

new_js_logic = """// === ALOBO-STYLE MODERN JAVASCRIPT BOOKING ENGINE ===
    let currentViewMode = 'bySlot'; // 'bySlot' (Theo khung giờ) or 'byPitch' (Theo sân)
    let selectedBookingDate = new Date();
    selectedBookingDate.setHours(0, 0, 0, 0);
    let selectedCaId = null; // null = Tất cả ca, or number
    let onlyShowAvailable = false;
    let selectedBookingsMap = new Map(); // key: `${date}_${idSanCa}` -> bookingObj
    let cachedCaData = [];
    let cachedSanData = [];
    let cachedDaysOfWeek = {};

    function renderDateStrip() {
        const container = document.getElementById('dateStripContainer');
        if (!container) return;
        container.innerHTML = '';

        const today = new Date();
        today.setHours(0, 0, 0, 0);

        const dayNamesShortVi = ["CN", "Th 2", "Th 3", "Th 4", "Th 5", "Th 6", "Th 7"];

        const endDate = new Date(today);
        endDate.setDate(endDate.getDate() + 13);
        const dateRangeStr = `${formatDateToDDMM(today)} - ${formatDateToDDMM(endDate)}/${endDate.getFullYear()}`;
        const rangeElem = document.getElementById('dateRangeText');
        if (rangeElem) rangeElem.textContent = dateRangeStr;

        for (let i = 0; i < 14; i++) {
            const d = new Date(today);
            d.setDate(d.getDate() + i);

            const isToday = (i === 0);
            const isSelected = (formatDateToYYYYMMDD(d) === formatDateToYYYYMMDD(selectedBookingDate));

            let dayLabel = isToday ? 'Hôm nay' : (i === 1 ? 'Ngày mai' : dayNamesShortVi[d.getDay()]);
            const dayNum = d.getDate();

            const item = document.createElement('div');
            item.className = `date-chip-item ${isSelected ? 'active' : ''}`;
            item.dataset.date = formatDateToYYYYMMDD(d);
            item.innerHTML = `
                <span class="chip-day-name">${dayLabel}</span>
                <span class="chip-day-num">${dayNum}</span>
            `;

            item.addEventListener('click', () => {
                selectedBookingDate = new Date(d);
                document.querySelectorAll('.date-chip-item').forEach(el => el.classList.remove('active'));
                item.classList.add('active');
                updateSelectedDateDisplay();
                renderBookingView(selectedLoaiSanId);
            });

            container.appendChild(item);
        }
        updateSelectedDateDisplay();
    }

    function formatDateToDDMM(d) {
        const day = String(d.getDate()).padStart(2, '0');
        const month = String(d.getMonth() + 1).padStart(2, '0');
        return `${day}/${month}`;
    }

    function updateSelectedDateDisplay() {
        const disp = document.getElementById('selectedDateDisplay');
        if (!disp) return;
        const dayNamesVi = ["Chủ Nhật", "Thứ Hai", "Thứ Ba", "Thứ Tư", "Thứ Năm", "Thứ Sáu", "Thứ Bảy"];
        const today = new Date();
        today.setHours(0, 0, 0, 0);

        const diffDays = Math.round((selectedBookingDate - today) / (1000 * 60 * 60 * 24));
        let prefix = '';
        if (diffDays === 0) prefix = 'Hôm nay, ';
        else if (diffDays === 1) prefix = 'Ngày mai, ';
        else prefix = `${dayNamesVi[selectedBookingDate.getDay()]}, `;

        disp.textContent = `${prefix}${formatDateToDDMM(selectedBookingDate)}/${selectedBookingDate.getFullYear()}`;
    }

    function switchViewMode(mode) {
        currentViewMode = mode;
        if (mode === 'bySlot') {
            $('#btnModeBySlot').addClass('active');
            $('#btnModeByPitch').removeClass('active');
            $('#slotBarSection').slideDown(150);
            $('#gridTitleNotice').html('<i class="bi bi-list-check text-success me-1"></i> 2. Danh sách sân khả dụng');
        } else {
            $('#btnModeByPitch').addClass('active');
            $('#btnModeBySlot').removeClass('active');
            $('#slotBarSection').slideUp(150);
            $('#gridTitleNotice').html('<i class="bi bi-flag-fill text-success me-1"></i> 1. Danh sách sân & khung giờ thi đấu');
        }
        renderBookingView(selectedLoaiSanId);
    }

    function onToggleOnlyAvailable() {
        onlyShowAvailable = $('#toggleOnlyAvailable').is(':checked');
        renderBookingView(selectedLoaiSanId);
    }

    // Fetch Slot / SanCa
    async function fetchSanCa(idSanBong, ngayTrongTuan, idCa) {
        let idNgayTrongTuan = cachedDaysOfWeek[ngayTrongTuan];
        if (!idNgayTrongTuan) {
            idNgayTrongTuan = await getIdByNgayTrongTuan(ngayTrongTuan);
            cachedDaysOfWeek[ngayTrongTuan] = idNgayTrongTuan;
        }
        if (!idNgayTrongTuan) return null;
        try {
            const response = await fetch(`/san-ca/danh-sach-san-ca/${idSanBong}/${idNgayTrongTuan}/${idCa}`);
            if (!response.ok) return null;
            return await response.json();
        } catch (e) {
            return null;
        }
    }

    async function getIdByNgayTrongTuan(tenNgay) {
        try {
            const response = await fetch(`/ngay-trong-tuan/tim-kiem-ngay-trong-tuan?thuTrongTuan=${encodeURIComponent(tenNgay)}`);
            if (!response.ok) return null;
            const data = await response.json();
            return data.id;
        } catch (e) {
            return null;
        }
    }

    function formatDateToDDMMYYYY(date) {
        if (!(date instanceof Date)) return '';
        const day = String(date.getDate()).padStart(2, '0');
        const month = String(date.getMonth() + 1).padStart(2, '0');
        const year = date.getFullYear();
        return `${day}/${month}/${year}`;
    }

    async function loadCustomer() {
        const response = await fetch('/customer/get-customer');
        if (!response.ok) throw new Error('Customer fetch error');
        const data = await response.json();
        return data.response;
    }

    async function checkAvailability(sanCaId, ngayDenSan) {
        if (!(ngayDenSan instanceof Date)) return null;
        const formattedDate = formatDateToDDMMYYYY(ngayDenSan);
        try {
            const response = await fetch(`/hoa-don-chi-tiet/kiem-tra-dat?idSanCa=${sanCaId}&ngayDenSan=${formattedDate}`);
            if (!response.ok) return null;
            return await response.text();
        } catch (e) {
            return null;
        }
    }

    async function fetchSystemParameters() {
        let advanceMinutes = 0;
        let advanceHoursText = '';
        let openMinutes = 0;
        let closeMinutes = 24 * 60;

        try {
            const resOpen = await fetch('/tham-so/searchMaFake/TS_Gio_Mo_Cua');
            if (resOpen.ok) {
                const data = await resOpen.json();
                if (data && data.trangThai && data.giaTri) {
                    const val = String(data.giaTri).trim();
                    if (val.includes(':')) {
                        const parts = val.split(':');
                        openMinutes = (parseInt(parts[0], 10) || 0) * 60 + (parseInt(parts[1], 10) || 0);
                    } else {
                        openMinutes = (parseInt(val, 10) || 0) * 60;
                    }
                }
            }
        } catch (e) {}

        try {
            const resClose = await fetch('/tham-so/searchMaFake/TS_Gio_Dong_Cua');
            if (resClose.ok) {
                const data = await resClose.json();
                if (data && data.trangThai && data.giaTri) {
                    const val = String(data.giaTri).trim();
                    if (val.includes(':')) {
                        const parts = val.split(':');
                        closeMinutes = (parseInt(parts[0], 10) || 0) * 60 + (parseInt(parts[1], 10) || 0);
                    } else {
                        closeMinutes = (parseInt(val, 10) || 0) * 60;
                    }
                }
            }
        } catch (e) {}

        return { advanceMinutes, advanceHoursText, openMinutes, closeMinutes };
    }

    // Main Dispatcher called by filters and date changes
    async function loadTableData(idLoaiSan) {
        await renderBookingView(idLoaiSan);
    }

    async function renderBookingView(idLoaiSan) {
        try {
            showLoading('Đang tải dữ liệu ca & sân...');
            const currentTime = new Date();
            const sysParams = await fetchSystemParameters();

            // 1. Fetch Ca list if not cached
            if (!cachedCaData || cachedCaData.length === 0) {
                const caResponse = await fetch('/ca/hien-thi');
                if (caResponse.ok) {
                    const caData = await caResponse.json();
                    cachedCaData = (caData || []).filter(ca => {
                        const isAct = ca.trangThai && (ca.trangThai.toLowerCase().includes('hoạt động') || ca.trangThai.toLowerCase() === 'active') && !ca.trangThai.toLowerCase().includes('ngừng');
                        if (!isAct) return false;
                        const startTime = new Date(ca.thoiGianBatDau);
                        const endTime = new Date(ca.thoiGianKetThuc);
                        const startMins = startTime.getHours() * 60 + startTime.getMinutes();
                        const endMins = endTime.getHours() * 60 + endTime.getMinutes();
                        if (startMins < sysParams.openMinutes) return false;
                        if (endMins > sysParams.closeMinutes) return false;
                        return true;
                    }).map(ca => {
                        const startTime = new Date(ca.thoiGianBatDau);
                        const endTime = new Date(ca.thoiGianKetThuc);
                        const startH = startTime.getHours();
                        const startM = startTime.getMinutes();
                        const endH = endTime.getHours();
                        const endM = endTime.getMinutes();
                        const isGoldenHour = (startH >= 17 && startH < 21);
                        return {
                            id: ca.id,
                            tenCa: ca.tenCa,
                            startHour: startH,
                            startMinute: startM,
                            endHour: endH,
                            endMinute: endM,
                            time: `${String(startH).padStart(2, '0')}:${String(startM).padStart(2, '0')} - ${String(endH).padStart(2, '0')}:${String(endM).padStart(2, '0')}`,
                            isGoldenHour: isGoldenHour,
                            tag: isGoldenHour ? 'Giờ vàng 🔥' : (startH < 12 ? 'Sáng' : (startH < 17 ? 'Chiều' : 'Tối'))
                        };
                    });
                }
            }

            // 2. Fetch Courts (sanData)
            let sanData = [];
            if (selectedVenueId) {
                let courtsUrl = currentSportId
                    ? `/san-bong/findByVenueAndSport?venueId=${selectedVenueId}&sportId=${currentSportId}`
                    : `/san-bong/findByVenue/${selectedVenueId}`;
                const sanResponse = await fetch(courtsUrl);
                if (sanResponse.ok) sanData = await sanResponse.json();
                sanData = (sanData || []).filter(s => !s.deletedAt && s.trangThai && (s.trangThai.toLowerCase().includes('hoạt động') || s.trangThai.toLowerCase().includes('active')));
                if (idLoaiSan) {
                    sanData = sanData.filter(s => String(s.idLoaiSan) === String(idLoaiSan));
                }
            } else if (idLoaiSan) {
                const sanResponse = await fetch(`/san-bong/findByIdLoaiSan/${idLoaiSan}`);
                if (sanResponse.ok) sanData = await sanResponse.json();
                sanData = (sanData || []).filter(s => !s.deletedAt && s.trangThai && (s.trangThai.toLowerCase().includes('hoạt động') || s.trangThai.toLowerCase().includes('active')));
            }
            cachedSanData = sanData;

            const cardsGrid = document.getElementById('cardsGridContainer');
            if (!sanData || sanData.length === 0) {
                cardsGrid.innerHTML = `
                    <div class="col-12 py-5 text-center text-muted">
                        <i class="bi bi-tools text-warning d-block mb-3" style="font-size: 3rem;"></i>
                        <h5 class="fw-bold text-dark">Sân hiện đang bảo trì hoặc chưa có sân khả dụng</h5>
                        <p class="small text-muted mb-0">Vui lòng chọn loại sân khác hoặc chuyển sang cơ sở thể thao lân cận.</p>
                    </div>
                `;
                $('#slotStatsBadge').html('<i class="bi bi-exclamation-triangle text-warning me-1"></i> 0 sân khả dụng');
                hideLoading();
                return;
            }

            // Preload day mapping
            const dayNamesInVietnamese = ["Chủ Nhật", "Thứ 2", "Thứ 3", "Thứ 4", "Thứ 5", "Thứ 6", "Thứ 7"];
            const currentDayVi = dayNamesInVietnamese[selectedBookingDate.getDay()];
            if (!cachedDaysOfWeek[currentDayVi]) {
                const dayId = await getIdByNgayTrongTuan(currentDayVi);
                cachedDaysOfWeek[currentDayVi] = dayId;
            }

            // 3. Render Mode
            if (currentViewMode === 'bySlot') {
                $('#slotBarSection').show();
                renderCaSlotChips(cachedCaData);
                await renderGridBySlot(sanData, cachedCaData, selectedCaId, selectedBookingDate);
            } else {
                $('#slotBarSection').hide();
                await renderGridByPitch(sanData, cachedCaData, selectedBookingDate);
            }

            updateBookingInfo();
            hideLoading();
        } catch (err) {
            console.error('Error in renderBookingView:', err);
            hideLoading();
        }
    }

    function renderCaSlotChips(caList) {
        const container = document.getElementById('caTabsList');
        if (!container) return;
        container.innerHTML = '';

        // "Tất cả khung giờ" chip
        const allChip = document.createElement('div');
        allChip.className = `ca-slot-chip ${selectedCaId === null ? 'active' : ''}`;
        allChip.innerHTML = `<i class="bi bi-grid-fill me-1"></i> Tất cả khung giờ`;
        allChip.addEventListener('click', async () => {
            selectedCaId = null;
            document.querySelectorAll('.ca-slot-chip').forEach(c => c.classList.remove('active'));
            allChip.classList.add('active');
            showLoading('Đang lọc tất cả khung giờ...');
            await renderGridBySlot(cachedSanData, cachedCaData, null, selectedBookingDate);
            hideLoading();
        });
        container.appendChild(allChip);

        caList.forEach(ca => {
            const chip = document.createElement('div');
            const isActive = (selectedCaId !== null && Number(selectedCaId) === Number(ca.id));
            chip.className = `ca-slot-chip ${isActive ? 'active' : ''}`;
            chip.innerHTML = `
                <span>${ca.time}</span>
                <span class="ca-tag-badge">${ca.tag}</span>
            `;
            chip.addEventListener('click', async () => {
                selectedCaId = ca.id;
                document.querySelectorAll('.ca-slot-chip').forEach(c => c.classList.remove('active'));
                chip.classList.add('active');
                showLoading(`Đang tải sân cho khung giờ ${ca.time}...`);
                await renderGridBySlot(cachedSanData, cachedCaData, ca.id, selectedBookingDate);
                hideLoading();
            });
            container.appendChild(chip);
        });
    }

    // Mode A: Theo khung giờ (Chọn Ca trước -> Đổ danh sách sân)
    async function renderGridBySlot(sanData, caList, targetCaId, targetDate) {
        const cardsGrid = document.getElementById('cardsGridContainer');
        cardsGrid.innerHTML = '';

        const currentTime = new Date();
        const dayNamesInVietnamese = ["Chủ Nhật", "Thứ 2", "Thứ 3", "Thứ 4", "Thứ 5", "Thứ 6", "Thứ 7"];
        const currentDayVi = dayNamesInVietnamese[targetDate.getDay()];
        const dateFormattedYMD = formatDateToYYYYMMDD(targetDate);
        const dateFormattedDMY = formatDateToDDMMYYYY(targetDate);

        // Filter caList if specific ca is selected
        const casToRender = (targetCaId !== null)
            ? caList.filter(c => Number(c.id) === Number(targetCaId))
            : caList;

        if (casToRender.length === 0) {
            cardsGrid.innerHTML = `
                <div class="col-12 py-5 text-center text-muted">
                    <i class="bi bi-calendar-x text-muted d-block mb-3" style="font-size: 2.8rem;"></i>
                    <h5 class="fw-bold text-dark">Không tìm thấy khung giờ phù hợp</h5>
                    <p class="small text-muted mb-0">Vui lòng chọn khung giờ khác hoặc đổi ngày tổ chức ở trên.</p>
                </div>
            `;
            $('#slotStatsBadge').html('<i class="bi bi-info-circle text-muted me-1"></i> 0 ca phù hợp');
            return;
        }

        // Build list of promises to fetch concurrently
        const slotChecks = [];
        casToRender.forEach(ca => {
            const combinedDateTime = new Date(
                targetDate.getFullYear(),
                targetDate.getMonth(),
                targetDate.getDate(),
                ca.startHour,
                ca.startMinute
            );
            const diffMinutes = Math.floor((combinedDateTime.getTime() - currentTime.getTime()) / (1000 * 60));
            const isPast = (diffMinutes < 0);

            sanData.forEach(san => {
                slotChecks.push((async () => {
                    if (isPast) {
                        return { san, ca, isPast: true, giaData: null, status: 'Đã qua giờ' };
                    }
                    const giaData = await fetchSanCa(san.id, currentDayVi, ca.id);
                    if (!giaData) {
                        return { san, ca, isPast: false, giaData: null, status: 'Không khả dụng' };
                    }
                    const avail = await checkAvailability(giaData.id, targetDate);
                    return { san, ca, isPast: false, giaData, status: (avail === 'Còn trống' ? 'Còn trống' : 'Đã đặt') };
                })());
            });
        });

        const results = await Promise.all(slotChecks);
        let freeCount = 0;
        let renderedCount = 0;

        results.forEach(item => {
            const { san, ca, isPast, giaData, status } = item;
            const isFree = (status === 'Còn trống');
            if (isFree) freeCount++;

            if (onlyShowAvailable && !isFree) {
                return; // skip if filtering only available
            }

            renderedCount++;
            const bookingKey = giaData ? `${dateFormattedYMD}_${giaData.id}` : '';
            const isSelected = giaData && selectedBookingsMap.has(bookingKey);

            const col = document.createElement('div');
            col.className = 'col-12 col-md-6 col-xl-4';
            col.innerHTML = `
                <div class="pitch-card-box p-3 shadow-sm ${isSelected ? 'selected-card' : ''}">
                    <div class="d-flex justify-content-between align-items-start mb-2">
                        <div>
                            <h6 class="fw-bold mb-1 text-dark">${san.tenSanBong}</h6>
                            <div class="d-flex align-items-center gap-1 flex-wrap">
                                <span class="badge bg-light text-dark border small">${san.tenLoaiSan || 'Sân thể thao'}</span>
                                <span class="badge bg-success-subtle text-success small font-weight-bold">${ca.time}</span>
                            </div>
                        </div>
                        <span class="badge ${isFree ? 'bg-success text-white' : (isPast ? 'bg-secondary text-white' : 'bg-warning text-dark')} px-2 py-1">
                            ${isFree ? '<i class="bi bi-check-circle-fill me-1"></i>Còn trống' : (isPast ? '<i class="bi bi-clock-history me-1"></i>Hết giờ' : '<i class="bi bi-lock-fill me-1"></i>Đã đặt')}
                        </span>
                    </div>

                    <div class="d-flex align-items-center text-muted small mb-3">
                        <i class="bi bi-geo-alt me-1 text-danger"></i>
                        <span class="text-truncate">${san.tenVenue || $('#currentVenueName').text() || 'Cơ sở hiện tại'}</span>
                    </div>

                    <div class="d-flex justify-content-between align-items-center mt-auto pt-2 border-top">
                        <div>
                            <span class="text-muted small d-block">Giá thuê ca:</span>
                            <span class="fw-bold fs-5 text-danger">${giaData ? formatCurrencyVND(giaData.gia) : '---'}</span>
                        </div>
                        <div>
                            ${isFree && giaData ? `
                                <button class="btn btn-sm ${isSelected ? 'btn-success' : 'btn-outline-success'} fw-bold px-3 py-2 rounded-2 clickable-cell slot-action-btn ${isSelected ? 'selected' : ''}"
                                    data-id-san-ca="${giaData.id}"
                                    data-id-san-bong="${san.id}"
                                    data-id-ngay-trong-tuan="${giaData.idNgayTrongTuan}"
                                    data-price="${giaData.gia}"
                                    data-date="${dateFormattedYMD}"
                                    data-time="${ca.time}"
                                    data-san="${san.tenSanBong}">
                                    <i class="bi ${isSelected ? 'bi-check-circle-fill' : 'bi-plus-circle'} me-1"></i>
                                    <span>${isSelected ? 'Đã chọn' : 'Chọn sân này'}</span>
                                </button>
                            ` : `
                                <button class="btn btn-sm btn-light border text-muted px-3 py-2 rounded-2 disabled" disabled>
                                    ${isPast ? 'Đã qua giờ' : 'Kín lịch'}
                                </button>
                            `}
                        </div>
                    </div>
                </div>
            `;

            // Action button listener
            const actionBtn = col.querySelector('.slot-action-btn');
            if (actionBtn) {
                actionBtn.addEventListener('click', () => {
                    actionBtn.classList.toggle('selected');
                    const isNowSel = actionBtn.classList.contains('selected');
                    const card = actionBtn.closest('.pitch-card-box');
                    const bKey = `${actionBtn.dataset.date}_${actionBtn.dataset.idSanCa}`;

                    if (isNowSel) {
                        actionBtn.classList.remove('btn-outline-success');
                        actionBtn.classList.add('btn-success');
                        actionBtn.querySelector('i').className = 'bi bi-check-circle-fill me-1';
                        actionBtn.querySelector('span').textContent = 'Đã chọn';
                        if (card) card.classList.add('selected-card');

                        const parts = actionBtn.dataset.date.split('-');
                        const fDate = `${parts[2]}/${parts[1]}/${parts[0]}`;
                        selectedBookingsMap.set(bKey, {
                            date: fDate,
                            idSanCa: actionBtn.dataset.idSanCa,
                            time: actionBtn.dataset.time,
                            san: actionBtn.dataset.san,
                            price: actionBtn.dataset.price
                        });
                    } else {
                        actionBtn.classList.remove('btn-success');
                        actionBtn.classList.add('btn-outline-success');
                        actionBtn.querySelector('i').className = 'bi bi-plus-circle me-1';
                        actionBtn.querySelector('span').textContent = 'Chọn sân này';
                        if (card) card.classList.remove('selected-card');
                        selectedBookingsMap.delete(bKey);
                    }
                    updateBookingInfo();
                });
            }

            cardsGrid.appendChild(col);
        });

        if (renderedCount === 0) {
            cardsGrid.innerHTML = `
                <div class="col-12 py-5 text-center text-muted">
                    <i class="bi bi-funnel text-muted d-block mb-3" style="font-size: 2.8rem;"></i>
                    <h5 class="fw-bold text-dark">Tất cả các ca trong khung giờ này đã kín lịch</h5>
                    <p class="small text-muted mb-0">Vui lòng tắt "Chỉ hiện ca còn trống" hoặc chọn khung giờ/ngày khác.</p>
                </div>
            `;
        }

        $('#slotStatsBadge').html(`<i class="bi bi-check-circle-fill text-success me-1"></i> ${freeCount} ca còn trống · ${sanData.length} sân`);
    }

    // Mode B: Theo sân (Hiển thị thẻ sân, bên trong có danh sách các ca của ngày)
    async function renderGridByPitch(sanData, caList, targetDate) {
        const cardsGrid = document.getElementById('cardsGridContainer');
        cardsGrid.innerHTML = '';

        const currentTime = new Date();
        const dayNamesInVietnamese = ["Chủ Nhật", "Thứ 2", "Thứ 3", "Thứ 4", "Thứ 5", "Thứ 6", "Thứ 7"];
        const currentDayVi = dayNamesInVietnamese[targetDate.getDay()];
        const dateFormattedYMD = formatDateToYYYYMMDD(targetDate);

        let totalFreeSlots = 0;

        for (const san of sanData) {
            const col = document.createElement('div');
            col.className = 'col-12 col-lg-6 mb-3';

            const card = document.createElement('div');
            card.className = 'pitch-card-box p-3 shadow-sm h-100';

            let slotsHtml = '<div class="d-flex flex-wrap gap-2 mt-2">';
            let hasAnySlot = false;

            for (const ca of caList) {
                const combinedDateTime = new Date(
                    targetDate.getFullYear(),
                    targetDate.getMonth(),
                    targetDate.getDate(),
                    ca.startHour,
                    ca.startMinute
                );
                const diffMinutes = Math.floor((combinedDateTime.getTime() - currentTime.getTime()) / (1000 * 60));
                const isPast = (diffMinutes < 0);

                if (isPast) {
                    if (!onlyShowAvailable) {
                        slotsHtml += `
                            <div class="court-slot-pill passed" title="Đã qua giờ">
                                <span class="d-block">${ca.time}</span>
                                <small class="text-muted">Hết giờ</small>
                            </div>
                        `;
                        hasAnySlot = true;
                    }
                    continue;
                }

                const giaData = await fetchSanCa(san.id, currentDayVi, ca.id);
                if (!giaData) continue;

                const avail = await checkAvailability(giaData.id, targetDate);
                const isFree = (avail === 'Còn trống');
                if (isFree) totalFreeSlots++;

                if (onlyShowAvailable && !isFree) continue;

                hasAnySlot = true;
                const bookingKey = `${dateFormattedYMD}_${giaData.id}`;
                const isSelected = selectedBookingsMap.has(bookingKey);

                if (isFree) {
                    slotsHtml += `
                        <div class="court-slot-pill free clickable-cell ${isSelected ? 'selected' : ''}"
                            data-id-san-ca="${giaData.id}"
                            data-id-san-bong="${san.id}"
                            data-id-ngay-trong-tuan="${giaData.idNgayTrongTuan}"
                            data-price="${giaData.gia}"
                            data-date="${dateFormattedYMD}"
                            data-time="${ca.time}"
                            data-san="${san.tenSanBong}">
                            <span class="d-block">${ca.time}</span>
                            <span class="small font-weight-bold ${isSelected ? 'text-white' : 'text-success'}">${formatCurrencyVND(giaData.gia)}</span>
                        </div>
                    `;
                } else {
                    slotsHtml += `
                        <div class="court-slot-pill booked" title="Đã có người đặt">
                            <span class="d-block">${ca.time}</span>
                            <small class="text-danger font-weight-bold">Đã đặt</small>
                        </div>
                    `;
                }
            }
            slotsHtml += '</div>';

            if (!hasAnySlot && onlyShowAvailable) {
                continue; // Skip court if no free slots
            }

            card.innerHTML = `
                <div class="d-flex justify-content-between align-items-start border-bottom pb-2 mb-2">
                    <div>
                        <h6 class="fw-bold mb-1 text-dark"><i class="bi bi-geo-fill text-success me-1"></i>${san.tenSanBong}</h6>
                        <span class="badge bg-light text-dark border small">${san.tenLoaiSan || 'Sân thể thao'}</span>
                    </div>
                    <span class="text-muted small">${san.tenVenue || $('#currentVenueName').text() || ''}</span>
                </div>
                <div class="small fw-bold text-muted mb-1"><i class="bi bi-clock me-1"></i>Chọn ca thi đấu mong muốn:</div>
                ${slotsHtml}
            `;

            // Attach click listeners to court-slot-pill
            card.querySelectorAll('.court-slot-pill.free').forEach(pill => {
                pill.addEventListener('click', () => {
                    pill.classList.toggle('selected');
                    const isNowSel = pill.classList.contains('selected');
                    const bKey = `${pill.dataset.date}_${pill.dataset.idSanCa}`;

                    if (isNowSel) {
                        const parts = pill.dataset.date.split('-');
                        const fDate = `${parts[2]}/${parts[1]}/${parts[0]}`;
                        selectedBookingsMap.set(bKey, {
                            date: fDate,
                            idSanCa: pill.dataset.idSanCa,
                            time: pill.dataset.time,
                            san: pill.dataset.san,
                            price: pill.dataset.price
                        });
                        pill.querySelector('.small').classList.remove('text-success');
                        pill.querySelector('.small').classList.add('text-white');
                    } else {
                        selectedBookingsMap.delete(bKey);
                        pill.querySelector('.small').classList.remove('text-white');
                        pill.querySelector('.small').classList.add('text-success');
                    }
                    updateBookingInfo();
                });
            });

            col.appendChild(card);
            cardsGrid.appendChild(col);
        }

        $('#slotStatsBadge').html(`<i class="bi bi-check-circle-fill text-success me-1"></i> ${totalFreeSlots} ca khả dụng · ${sanData.length} sân`);
    }

    function clearSelectedSlots() {
        selectedBookingsMap.clear();
        document.querySelectorAll('.clickable-cell.selected').forEach(c => {
            c.classList.remove('selected');
            c.classList.remove('btn-success');
            c.classList.add('btn-outline-success');
            const icon = c.querySelector('i');
            if (icon) icon.className = 'bi bi-plus-circle me-1';
            const span = c.querySelector('span');
            if (span) span.textContent = 'Chọn sân này';
            c.closest('.pitch-card-box')?.classList.remove('selected-card');
        });
        updateBookingInfo();
    }

    """

# Replace in script
script_replaced = text[:p1] + new_js_logic + text[p2:]
print("Script replacement done, new total size:", len(script_replaced))

# Also update getSelectedBookings to use selectedBookingsMap
old_getsel = """    function getSelectedBookings() {
        const selectedBookings = [];
        const cells = document.querySelectorAll('.clickable-cell.selected');
        cells.forEach(cell => {
            const dateParts = cell.dataset.date.split('-');
            const formattedDate = `${dateParts[2]}/${dateParts[1]}/${dateParts[0]}`;

            selectedBookings.push({
                date: formattedDate,
                idSanCa: cell.dataset.idSanCa,
                time: cell.dataset.time,
                san: cell.dataset.san,
                price: cell.dataset.price
            });
        });
        return selectedBookings;
    }"""

new_getsel = """    function getSelectedBookings() {
        if (selectedBookingsMap && selectedBookingsMap.size > 0) {
            return Array.from(selectedBookingsMap.values());
        }
        const selectedBookings = [];
        const cells = document.querySelectorAll('.clickable-cell.selected');
        cells.forEach(cell => {
            const dateParts = cell.dataset.date.split('-');
            const formattedDate = `${dateParts[2]}/${dateParts[1]}/${dateParts[0]}`;

            selectedBookings.push({
                date: formattedDate,
                idSanCa: cell.dataset.idSanCa,
                time: cell.dataset.time,
                san: cell.dataset.san,
                price: cell.dataset.price
            });
        });
        return selectedBookings;
    }"""

if old_getsel in script_replaced:
    script_replaced = script_replaced.replace(old_getsel, new_getsel)
    print("Replaced getSelectedBookings successfully")
else:
    print("Warning: old getSelectedBookings not found exactly")

# Also update updateBookingInfo to use getSelectedBookings()
old_ubi = """    function updateBookingInfo() {
        const selectedCells = document.querySelectorAll('.clickable-cell.selected');
        let totalCost = 0;
        let totalCount = selectedCells.length;

        selectedCells.forEach(cell => {
            totalCost += parseFloat(cell.dataset.price);
        });

        const bookingInfo = document.getElementById('bookingInfo');
        if (totalCount === 0) {
            bookingInfo.innerHTML = 'Chưa chọn khung giờ nào.';
        } else {
            bookingInfo.innerHTML = `Đã chọn: <strong class="text-success">${totalCount} khung giờ</strong> | Tổng tiền: <strong class="text-danger">${formatCurrencyVND(totalCost)}</strong>`;
        }
    }"""

new_ubi = """    function updateBookingInfo() {
        const bookings = getSelectedBookings();
        let totalCost = 0;
        let totalCount = bookings.length;

        bookings.forEach(b => {
            totalCost += parseFloat(b.price || 0);
        });

        const bookingInfo = document.getElementById('bookingInfo');
        const clearBtn = document.getElementById('btnClearSelection');
        if (totalCount === 0) {
            bookingInfo.innerHTML = '<i class="bi bi-info-circle text-primary me-1"></i> Chưa chọn sân nào. Vui lòng bấm <strong>"Chọn sân này"</strong> để đặt chỗ.';
            if (clearBtn) clearBtn.style.display = 'none';
        } else {
            bookingInfo.innerHTML = `<span class="badge bg-success me-2 fs-6">${totalCount} sân/khung giờ</span> Tổng tiền: <strong class="text-danger fs-5">${formatCurrencyVND(totalCost)}</strong>`;
            if (clearBtn) clearBtn.style.display = 'inline-block';
        }
    }"""

if old_ubi in script_replaced:
    script_replaced = script_replaced.replace(old_ubi, new_ubi)
    print("Replaced updateBookingInfo successfully")
else:
    print("Warning: old updateBookingInfo not found exactly")

with open("scratch/final_refactored_template.html", "w", encoding="utf-8") as f:
    f.write(script_replaced)

print("Saved final_refactored_template.html successfully!")
