import re

with open("src/main/resources/templates/client/khach-hang-dat-lich.html", "r", encoding="utf-8") as f:
    orig = f.read()

# 1. Add CSS in <style>
css_to_add = """
        /* === ALOBO-STYLE MODERN BOOKING EXPERIENCE === */
        .date-strip-wrapper {
            background: #ffffff;
            border: 1px solid #e2e8f0;
            border-radius: 12px;
            padding: 14px 18px;
            margin-bottom: 18px;
            box-shadow: 0 1px 3px rgba(0,0,0,0.03);
        }
        .date-chip-item {
            min-width: 66px;
            padding: 9px 10px;
            border-radius: 12px;
            border: 1.5px solid #e2e8f0;
            background: #ffffff;
            text-align: center;
            cursor: pointer;
            transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1);
            flex-shrink: 0;
            user-select: none;
        }
        .date-chip-item:hover {
            border-color: #16a34a;
            background: #f0fdf4;
            transform: translateY(-2px);
        }
        .date-chip-item .chip-day-name {
            font-size: 11.5px;
            font-weight: 500;
            color: #64748b;
            display: block;
            margin-bottom: 2px;
        }
        .date-chip-item .chip-day-num {
            font-size: 18px;
            font-weight: 700;
            color: #1e293b;
            line-height: 1.2;
            display: block;
        }
        .date-chip-item.active {
            background: #16a34a !important;
            border-color: #15803d !important;
            box-shadow: 0 4px 10px rgba(22, 163, 74, 0.3);
        }
        .date-chip-item.active .chip-day-name {
            color: #dcfce7 !important;
        }
        .date-chip-item.active .chip-day-num {
            color: #ffffff !important;
        }

        /* View Mode Buttons */
        .view-mode-pill-btn {
            border: none;
            background: transparent;
            padding: 7px 18px;
            border-radius: 20px;
            font-size: 13.5px;
            font-weight: 600;
            color: #64748b;
            transition: all 0.2s ease;
            cursor: pointer;
        }
        .view-mode-pill-btn:hover {
            color: #16a34a;
        }
        .view-mode-pill-btn.active {
            background: #16a34a !important;
            color: #ffffff !important;
            box-shadow: 0 2px 6px rgba(22, 163, 74, 0.25);
        }

        /* Ca Slot Chips */
        .ca-slot-chip {
            display: inline-flex;
            align-items: center;
            padding: 8px 16px;
            border-radius: 20px;
            border: 1.5px solid #e2e8f0;
            background: #ffffff;
            font-size: 13.5px;
            font-weight: 600;
            color: #334155;
            white-space: nowrap;
            cursor: pointer;
            transition: all 0.15s ease;
            flex-shrink: 0;
            user-select: none;
        }
        .ca-slot-chip:hover {
            border-color: #16a34a;
            background: #f0fdf4;
            color: #16a34a;
        }
        .ca-slot-chip.active {
            background: #16a34a !important;
            color: #ffffff !important;
            border-color: #15803d !important;
            box-shadow: 0 3px 8px rgba(22, 163, 74, 0.25);
        }
        .ca-slot-chip .ca-tag-badge {
            font-size: 10.5px;
            padding: 2px 6px;
            border-radius: 6px;
            margin-left: 6px;
            background: #fef08a;
            color: #854d0e;
            font-weight: 700;
        }
        .ca-slot-chip.active .ca-tag-badge {
            background: #ffffff;
            color: #15803d;
        }

        /* Pitch Booking Cards */
        .pitch-card-box {
            border: 1.5px solid #e2e8f0;
            border-radius: 14px;
            background: #ffffff;
            overflow: hidden;
            transition: all 0.2s ease;
            height: 100%;
            display: flex;
            flex-direction: column;
        }
        .pitch-card-box:hover {
            border-color: #94a3b8;
            box-shadow: 0 6px 18px rgba(0,0,0,0.06);
            transform: translateY(-2px);
        }
        .pitch-card-box.selected-card {
            border-color: #16a34a !important;
            background: #f0fdf4 !important;
            box-shadow: 0 0 0 2px rgba(22, 163, 74, 0.25);
        }

        /* Court Slot Pill (in "Theo sân" view) */
        .court-slot-pill {
            padding: 7px 11px;
            border-radius: 8px;
            border: 1.5px solid #e2e8f0;
            background: #ffffff;
            font-size: 12.5px;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.15s ease;
            text-align: center;
            user-select: none;
        }
        .court-slot-pill.free:hover {
            border-color: #16a34a;
            background: #dcfce7;
        }
        .court-slot-pill.free.selected {
            background: #16a34a !important;
            color: #ffffff !important;
            border-color: #15803d !important;
            box-shadow: 0 2px 6px rgba(22, 163, 74, 0.3);
        }
        .court-slot-pill.booked {
            background: #fff7ed !important;
            border-color: #fed7aa !important;
            color: #9a3412 !important;
            cursor: not-allowed;
            opacity: 0.7;
        }
        .court-slot-pill.passed {
            background: #f1f5f9 !important;
            border-color: #e2e8f0 !important;
            color: #94a3b8 !important;
            cursor: not-allowed;
            opacity: 0.6;
        }

        /* Sticky Bottom Booking Bar */
        .sticky-booking-bar {
            position: sticky;
            bottom: 0;
            z-index: 1000;
            background: #ffffff;
            border-top: 1.5px solid #cbd5e1;
            box-shadow: 0 -4px 16px rgba(0,0,0,0.07);
            border-radius: 0 0 12px 12px;
        }
    </style>
"""

# Replace style closing
orig_with_css = orig.replace("    </style>", css_to_add)

# 2. Find and replace <!-- TIME SLOT MATRIX CARD --> block
start_kw = "<!-- TIME SLOT MATRIX CARD -->"
end_kw = '<div th:replace="~{fragment/client/footerClient :: footerClient}"></div>'

start_idx = orig_with_css.find(start_kw)
end_idx = orig_with_css.find(end_kw)

if start_idx == -1 or end_idx == -1:
    print("Error: Could not locate markers in file!")
    exit(1)

new_html_block = """<!-- BOOKING SECTION (ALBO STYLE: SPLIT FLOW) -->
            <div class="card shadow-sm border-0 rounded-3 mb-4" id="mainContent">
                <!-- 1. DATE STRIP SELECTOR (DẢI CHỌN NGÀY) -->
                <div class="p-3 border-bottom bg-white rounded-top-3">
                    <div class="d-flex flex-wrap justify-content-between align-items-center mb-2">
                        <div class="d-flex align-items-center">
                            <i class="bi bi-calendar3 text-success fs-5 me-2"></i>
                            <span class="fw-bold text-dark fs-6">Ngày đặt sân:</span>
                            <span id="selectedDateDisplay" class="badge bg-success-subtle text-success fs-6 fw-bold ms-2 px-3 py-1 border border-success-subtle">
                                Hôm nay, 15/11/2026
                            </span>
                        </div>
                        <div class="text-muted small">
                            <i class="bi bi-calendar-range me-1"></i> <span id="dateRangeText">15/11 - 28/11/2026</span>
                        </div>
                    </div>
                    <!-- Horizontal 14-day strip -->
                    <div class="d-flex gap-2 overflow-auto py-2 flex-nowrap" id="dateStripContainer" style="scrollbar-width: thin; -webkit-overflow-scrolling: touch;">
                        <!-- Rendered by JS -->
                    </div>
                </div>

                <!-- 2. VIEW MODE SWITCHER & QUICK FILTERS -->
                <div class="p-3 bg-light border-bottom d-flex flex-wrap justify-content-between align-items-center gap-2">
                    <div class="btn-group p-1 bg-white rounded-pill border shadow-sm" role="group">
                        <button type="button" class="view-mode-pill-btn active" id="btnModeBySlot" onclick="switchViewMode('bySlot')">
                            <i class="bi bi-clock-history me-1"></i> Theo khung giờ
                        </button>
                        <button type="button" class="view-mode-pill-btn" id="btnModeByPitch" onclick="switchViewMode('byPitch')">
                            <i class="bi bi-flag-fill me-1"></i> Theo sân
                        </button>
                    </div>

                    <div class="d-flex align-items-center gap-3">
                        <div class="form-check form-switch mb-0">
                            <input class="form-check-input" type="checkbox" id="toggleOnlyAvailable" onchange="onToggleOnlyAvailable()">
                            <label class="form-check-label small fw-semibold text-dark user-select-none" for="toggleOnlyAvailable">
                                Chỉ hiện ca còn trống
                            </label>
                        </div>
                        <span class="badge bg-white text-dark border px-3 py-2 fw-semibold shadow-sm" id="slotStatsBadge">
                            <i class="bi bi-grid-3x3-gap-fill text-success me-1"></i> Đang tải dữ liệu...
                        </span>
                    </div>
                </div>

                <!-- 3. CA / TIME SLOT BAR (DẢI CHỌN CA - HIỂN THỊ Ở CHẾ ĐỘ 'THEO KHUNG GIỜ') -->
                <div id="slotBarSection" class="p-3 bg-white border-bottom">
                    <div class="d-flex justify-content-between align-items-center mb-2">
                        <span class="fw-bold small text-muted text-uppercase">
                            <i class="bi bi-lightning-charge-fill text-warning me-1"></i> 1. Chọn khung giờ (Ca thi đấu)
                        </span>
                        <span class="small text-muted" id="caSlotNotice">Bấm vào khung giờ để lọc danh sách sân khả dụng</span>
                    </div>
                    <div class="d-flex gap-2 overflow-auto py-1 flex-nowrap" id="caTabsList" style="scrollbar-width: thin; -webkit-overflow-scrolling: touch;">
                        <!-- Rendered by JS -->
                    </div>
                </div>

                <!-- 4. PITCH CARDS CONTAINER (GRID DANH SÁCH SÂN) -->
                <div class="p-3 bg-light min-vh-50">
                    <div class="d-flex justify-content-between align-items-center mb-3">
                        <span class="fw-bold small text-muted text-uppercase" id="gridTitleNotice">
                            <i class="bi bi-list-check text-success me-1"></i> 2. Danh sách sân khả dụng
                        </span>
                        <div class="legend-indicator-group d-flex align-items-center gap-3">
                            <span class="small text-muted d-inline-flex align-items-center">
                                <span class="d-inline-block rounded-circle bg-success me-1" style="width: 8px; height: 8px;"></span> Còn trống
                            </span>
                            <span class="small text-muted d-inline-flex align-items-center">
                                <span class="d-inline-block rounded-circle bg-primary me-1" style="width: 8px; height: 8px;"></span> Đang chọn
                            </span>
                            <span class="small text-muted d-inline-flex align-items-center">
                                <span class="d-inline-block rounded-circle bg-warning me-1" style="width: 8px; height: 8px;"></span> Đã đặt
                            </span>
                        </div>
                    </div>

                    <!-- Hidden old table elements to prevent JS breakage if any legacy script references it -->
                    <div style="display:none;"><tbody id="tableBody"></tbody><span id="currentRange"></span></div>

                    <!-- Cards Row (Lưới thẻ 2-3 cột) -->
                    <div class="row g-3" id="cardsGridContainer">
                        <!-- Cards rendered dynamically via JS -->
                    </div>
                </div>

                <!-- 5. STICKY BOTTOM ACTION BAR (THANH ĐẶT SÂN CỐ ĐỊNH) -->
                <div class="sticky-booking-bar p-3 d-flex flex-wrap justify-content-between align-items-center gap-2">
                    <div id="bookingInfo" class="text-dark font-weight-bold fs-6">
                        <i class="bi bi-info-circle text-primary me-1"></i> Chưa chọn sân nào. Vui lòng bấm <strong>"Chọn sân này"</strong> để đặt chỗ.
                    </div>
                    <div class="d-flex align-items-center gap-2">
                        <button id="btnClearSelection" class="btn btn-outline-secondary btn-sm px-3 rounded-2 fw-semibold" onclick="clearSelectedSlots()" style="display: none;">
                            <i class="bi bi-x-circle me-1"></i> Bỏ chọn
                        </button>
                        <button id="btnDatLich" class="btn btn-success btn-lg px-4 py-2 rounded-2 font-weight-bold shadow-sm">
                            Tiến hành đặt sân <i class="bi bi-arrow-right ml-1"></i>
                        </button>
                    </div>
                </div>
            </div>
        </div>
    </div>
</div>

"""

replaced_html = orig_with_css[:start_idx] + new_html_block + orig_with_css[end_idx:]
print("HTML replacement complete. New size:", len(replaced_html))

with open("scratch/test_out.html", "w", encoding="utf-8") as f:
    f.write(replaced_html)
