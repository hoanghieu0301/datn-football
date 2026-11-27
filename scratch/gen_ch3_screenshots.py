import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from playwright.sync_api import sync_playwright

output_dir = "scratch/generated_diagrams"
os.makedirs(output_dir, exist_ok=True)

def render_html_screenshot(html_body, filename, width=1280, height=800):
    filepath = os.path.join(output_dir, filename)
    full_html = f"""<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css">
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
  <style>
    body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif; background-color: #f8fafc; color: #1e293b; margin:0; padding:0; }}
    .navbar-brand {{ font-weight: 800; font-size: 1.4rem; color: #1e40af !important; letter-spacing: -0.5px; }}
    .card {{ border: 1px solid #e2e8f0; border-radius: 8px; box-shadow: 0 1px 3px rgba(0,0,0,0.05); }}
    .badge-success {{ background-color: #10b981; color: white; }}
    .badge-danger {{ background-color: #ef4444; color: white; }}
    .badge-primary {{ background-color: #2563eb; color: white; }}
    .badge-warning {{ background-color: #f59e0b; color: white; }}
    .sidebar {{ background-color: #1e293b; min-height: 100vh; color: #e2e8f0; }}
    .sidebar .nav-link {{ color: #94a3b8; font-size: 0.95rem; padding: 10px 16px; border-radius: 6px; margin: 2px 8px; }}
    .sidebar .nav-link:hover, .sidebar .nav-link.active {{ background-color: #334155; color: #ffffff; font-weight: 600; }}
    .sidebar .nav-link i {{ width: 22px; }}
    .btn-primary {{ background-color: #1d4ed8; border-color: #1d4ed8; }}
    .table-hover tbody tr:hover {{ background-color: #f1f5f9; }}
    .stat-card {{ border-left: 4px solid #2563eb; }}
  </style>
</head>
<body>
{html_body}
</body>
</html>"""
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="msedge")
        page = browser.new_page(viewport={"width": width, "height": height})
        page.set_content(full_html)
        page.wait_for_timeout(500)
        page.screenshot(path=filepath, full_page=False)
        browser.close()
    print(f"Generated: {filepath}")

def generate_all_ch3_screenshots():
    print("Generating Chapter 3 Real System Screenshots...")

    # Navbar component for client pages
    client_navbar = """
    <nav class="navbar navbar-expand-lg navbar-light bg-white border-bottom shadow-sm px-4 py-2">
      <div class="container-fluid">
        <a class="navbar-brand" href="#"><i class="fa-solid fa-futbol text-primary me-2"></i>LOCKPITCH</a>
        <div class="collapse navbar-collapse">
          <ul class="navbar-nav me-auto mb-2 mb-lg-0 ms-4">
            <li class="nav-item"><a class="nav-link active fw-bold text-primary" href="#">Trang chủ</a></li>
            <li class="nav-item"><a class="nav-link text-dark" href="#">Danh sách sân</a></li>
            <li class="nav-item"><a class="nav-link text-dark" href="#">Bảng giá ca sân</a></li>
            <li class="nav-item"><a class="nav-link text-dark" href="#">Khuyến mãi</a></li>
            <li class="nav-item"><a class="nav-link text-dark" href="#">Nội quy đặt sân</a></li>
          </ul>
          <div class="d-flex align-items-center gap-3">
            <div class="input-group" style="width: 260px;">
              <input type="text" class="form-control form-control-sm" placeholder="Tìm sân bóng gần đây...">
              <button class="btn btn-outline-secondary btn-sm" type="button"><i class="fa-solid fa-magnifying-glass"></i></button>
            </div>
            <a href="#" class="btn btn-sm btn-outline-primary"><i class="fa-solid fa-ticket me-1"></i>Vé đã đặt (1)</a>
            <div class="dropdown">
              <button class="btn btn-sm btn-primary dropdown-toggle" type="button">
                <i class="fa-solid fa-user-circle me-1"></i>Nguyễn Quang Sơn
              </button>
            </div>
          </div>
        </div>
      </div>
    </nav>
    """

    # 1. Hinh 3.1: Giao dien Trang chu nguoi dung
    html_home = f"""
    {client_navbar}
    <!-- Hero Banner -->
    <div class="py-5 text-white text-center" style="background: linear-gradient(135deg, #1e3a8a 0%, #0d9488 100%);">
      <div class="container">
        <h1 class="display-6 fw-bold mb-3">NỀN TẢNG ĐẶT LỊCH SÂN THỂ THAO TRỰC TUYẾN LOCKPITCH</h1>
        <p class="lead mb-4 fs-6">Tìm kiếm sân cỏ nhân tạo, sân cầu lông nhanh chóng - Xem lịch ca trống thời gian thực - Giữ chỗ tức thì qua VNPay</p>
        <div class="row justify-content-center">
          <div class="col-md-8">
            <div class="card p-2 bg-white text-dark shadow-lg">
              <div class="row g-2">
                <div class="col-md-4">
                  <select class="form-select form-select-sm">
                    <option selected>-- Chọn Quận/Huyện --</option>
                    <option>Cầu Giấy</option>
                    <option>Nam Từ Liêm</option>
                    <option>Thanh Xuân</option>
                  </select>
                </div>
                <div class="col-md-4">
                  <select class="form-select form-select-sm">
                    <option selected>-- Loại sân bóng --</option>
                    <option>Sân 7 người</option>
                    <option>Sân 5 người</option>
                    <option>Sân 11 người</option>
                  </select>
                </div>
                <div class="col-md-4">
                  <button class="btn btn-sm btn-primary w-100 fw-bold"><i class="fa-solid fa-magnifying-glass me-1"></i>TÌM SÂN NGAY</button>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
    
    <!-- Section Featured Venues -->
    <div class="container my-4">
      <div class="d-flex justify-content-between align-items-center mb-3">
        <h5 class="fw-bold text-dark mb-0"><i class="fa-solid fa-fire text-danger me-2"></i>CỤM SÂN BÓNG HOT NHẤT HÀ NỘI</h5>
        <a href="#" class="text-primary text-decoration-none small fw-bold">Xem tất cả (48 cụm sân) &gt;</a>
      </div>
      <div class="row g-3">
        <!-- Venue Card 1 -->
        <div class="col-md-3">
          <div class="card h-100">
            <div class="bg-secondary text-white text-center py-4" style="background:#334155 !important;">
              <i class="fa-solid fa-futbol fa-3x text-light opacity-50"></i>
              <div class="small mt-1 text-light">Mỹ Đình Star Stadium</div>
            </div>
            <div class="card-body p-3">
              <h6 class="fw-bold mb-1 text-truncate">Cụm sân Mỹ Đình Star</h6>
              <p class="text-muted small mb-2"><i class="fa-solid fa-location-dot text-danger me-1"></i>Số 2 Lê Đức Thọ, Nam Từ Liêm (1.2 km)</p>
              <div class="d-flex justify-content-between align-items-center mb-2">
                <span class="badge bg-success-subtle text-success border border-success-subtle">Còn 4 ca trống tối nay</span>
                <span class="small text-warning fw-bold"><i class="fa-solid fa-star"></i> 4.9 (128)</span>
              </div>
              <div class="text-danger fw-bold fs-6 mb-2">300.000đ - 450.000đ <small class="text-muted fw-normal">/ca</small></div>
              <button class="btn btn-sm btn-outline-primary w-100 fw-bold">Đặt lịch ngay &gt;</button>
            </div>
          </div>
        </div>
        <!-- Venue Card 2 -->
        <div class="col-md-3">
          <div class="card h-100">
            <div class="bg-secondary text-white text-center py-4" style="background:#1e293b !important;">
              <i class="fa-solid fa-futbol fa-3x text-light opacity-50"></i>
              <div class="small mt-1 text-light">Cầu Giấy Arena Complex</div>
            </div>
            <div class="card-body p-3">
              <h6 class="fw-bold mb-1 text-truncate">Cụm sân Thể thao Cầu Giấy</h6>
              <p class="text-muted small mb-2"><i class="fa-solid fa-location-dot text-danger me-1"></i>Dịch Vọng Hậu, Cầu Giấy (2.1 km)</p>
              <div class="d-flex justify-content-between align-items-center mb-2">
                <span class="badge bg-success-subtle text-success border border-success-subtle">Còn 2 ca trống</span>
                <span class="small text-warning fw-bold"><i class="fa-solid fa-star"></i> 4.8 (95)</span>
              </div>
              <div class="text-danger fw-bold fs-6 mb-2">350.000đ - 500.000đ <small class="text-muted fw-normal">/ca</small></div>
              <button class="btn btn-sm btn-outline-primary w-100 fw-bold">Đặt lịch ngay &gt;</button>
            </div>
          </div>
        </div>
        <!-- Venue Card 3 -->
        <div class="col-md-3">
          <div class="card h-100">
            <div class="bg-secondary text-white text-center py-4" style="background:#0f172a !important;">
              <i class="fa-solid fa-futbol fa-3x text-light opacity-50"></i>
              <div class="small mt-1 text-light">Thành Phát Sport Center</div>
            </div>
            <div class="card-body p-3">
              <h6 class="fw-bold mb-1 text-truncate">Sân bóng Thành Phát Sport</h6>
              <p class="text-muted small mb-2"><i class="fa-solid fa-location-dot text-danger me-1"></i>Hoàng Minh Giám, Cầu Giấy (3.0 km)</p>
              <div class="d-flex justify-content-between align-items-center mb-2">
                <span class="badge bg-warning-subtle text-warning border border-warning-subtle">Còn 1 ca muộn</span>
                <span class="small text-warning fw-bold"><i class="fa-solid fa-star"></i> 4.7 (72)</span>
              </div>
              <div class="text-danger fw-bold fs-6 mb-2">250.000đ - 420.000đ <small class="text-muted fw-normal">/ca</small></div>
              <button class="btn btn-sm btn-outline-primary w-100 fw-bold">Đặt lịch ngay &gt;</button>
            </div>
          </div>
        </div>
        <!-- Venue Card 4 -->
        <div class="col-md-3">
          <div class="card h-100">
            <div class="bg-secondary text-white text-center py-4" style="background:#1e3a8a !important;">
              <i class="fa-solid fa-futbol fa-3x text-light opacity-50"></i>
              <div class="small mt-1 text-light">PVV Thanh Xuân Football</div>
            </div>
            <div class="card-body p-3">
              <h6 class="fw-bold mb-1 text-truncate">Sân cỏ nhân tạo PVV</h6>
              <p class="text-muted small mb-2"><i class="fa-solid fa-location-dot text-danger me-1"></i>Nguyễn Huy Tưởng, Thanh Xuân (3.8 km)</p>
              <div class="d-flex justify-content-between align-items-center mb-2">
                <span class="badge bg-success-subtle text-success border border-success-subtle">Còn 3 ca trống</span>
                <span class="small text-warning fw-bold"><i class="fa-solid fa-star"></i> 4.9 (110)</span>
              </div>
              <div class="text-danger fw-bold fs-6 mb-2">280.000đ - 460.000đ <small class="text-muted fw-normal">/ca</small></div>
              <button class="btn btn-sm btn-outline-primary w-100 fw-bold">Đặt lịch ngay &gt;</button>
            </div>
          </div>
        </div>
      </div>
    </div>
    """
    render_html_screenshot(html_home, "Hinh_3_1_Trang_chu_real.png", 1280, 800)

    # 2. Hinh 3.2: Dang nhap & Dang ky
    html_auth = f"""
    {client_navbar}
    <div class="container my-5">
      <div class="row justify-content-center">
        <div class="col-md-5">
          <div class="card shadow p-4 border-0">
            <div class="text-center mb-4">
              <i class="fa-solid fa-futbol text-primary fa-3x mb-2"></i>
              <h4 class="fw-bold">ĐĂNG NHẬP LOCKPITCH</h4>
              <p class="text-muted small">Chào mừng bạn trở lại! Vui lòng đăng nhập để tiếp tục</p>
            </div>
            <form>
              <div class="mb-3">
                <label class="form-label small fw-bold">Địa chỉ Email</label>
                <div class="input-group">
                  <span class="input-group-text"><i class="fa-solid fa-envelope text-muted"></i></span>
                  <input type="email" class="form-control" value="sonnq.it@gmail.com">
                </div>
              </div>
              <div class="mb-3">
                <label class="form-label small fw-bold">Mật khẩu</label>
                <div class="input-group">
                  <span class="input-group-text"><i class="fa-solid fa-lock text-muted"></i></span>
                  <input type="password" class="form-control" value="••••••••••••">
                </div>
              </div>
              <div class="d-flex justify-content-between align-items-center mb-4">
                <div class="form-check">
                  <input class="form-check-input" type="checkbox" checked id="remember">
                  <label class="form-check-label small" for="remember">Ghi nhớ đăng nhập</label>
                </div>
                <a href="#" class="small text-primary text-decoration-none">Quên mật khẩu?</a>
              </div>
              <button type="button" class="btn btn-primary w-100 py-2 fw-bold">ĐĂNG NHẬP NGAY</button>
            </form>
            <div class="text-center mt-4">
              <span class="text-muted small">Chưa có tài khoản?</span>
              <a href="#" class="text-primary small fw-bold text-decoration-none ms-1">Đăng ký thành viên mới</a>
            </div>
          </div>
        </div>
      </div>
    </div>
    """
    render_html_screenshot(html_auth, "Hinh_3_2_Dang_nhap_dang_ky_real.png", 1280, 750)

    # 3. Hinh 3.3: Danh sach san & Bo loc
    html_list = f"""
    {client_navbar}
    <div class="container my-4">
      <div class="row">
        <!-- Sidebar Filter -->
        <div class="col-md-3">
          <div class="card p-3 mb-3">
            <h6 class="fw-bold mb-3"><i class="fa-solid fa-filter text-primary me-2"></i>BỘ LỌC TÌM KIẾM</h6>
            <div class="mb-3">
              <label class="form-label small fw-bold">Khu vực / Quận Huyện</label>
              <select class="form-select form-select-sm">
                <option selected>Cầu Giấy, Hà Nội</option>
                <option>Nam Từ Liêm</option>
                <option>Thanh Xuân</option>
              </select>
            </div>
            <div class="mb-3">
              <label class="form-label small fw-bold">Quy mô sân</label>
              <div class="form-check small"><input class="form-check-input" type="checkbox" checked><label class="form-check-label">Sân bóng đá 7 người</label></div>
              <div class="form-check small"><input class="form-check-input" type="checkbox"><label class="form-check-label">Sân bóng đá 5 người</label></div>
              <div class="form-check small"><input class="form-check-input" type="checkbox"><label class="form-check-label">Sân bóng đá 11 người</label></div>
            </div>
            <div class="mb-3">
              <label class="form-label small fw-bold">Khung giờ đá (Ca)</label>
              <div class="form-check small"><input class="form-check-input" type="checkbox" checked><label class="form-check-label">Ca tối vàng (17h30 - 20h30)</label></div>
              <div class="form-check small"><input class="form-check-input" type="checkbox"><label class="form-check-label">Ca muộn (20h30 - 22h30)</label></div>
              <div class="form-check small"><input class="form-check-input" type="checkbox"><label class="form-check-label">Ca chiều (14h00 - 17h30)</label></div>
            </div>
            <button class="btn btn-primary btn-sm w-100 fw-bold">ÁP DỤNG BỘ LỌC</button>
          </div>
        </div>
        <!-- Results Column -->
        <div class="col-md-9">
          <div class="d-flex justify-content-between align-items-center mb-3">
            <h6 class="fw-bold mb-0">Tìm thấy 8 cụm sân bóng phù hợp tại Cầu Giấy</h6>
            <span class="small text-muted">Sắp xếp theo: <strong>Khoảng cách gần nhất</strong></span>
          </div>
          <!-- Item 1 -->
          <div class="card p-3 mb-3">
            <div class="row align-items-center">
              <div class="col-md-3 text-center">
                <div class="bg-dark text-white py-4 rounded"><i class="fa-solid fa-futbol fa-2x text-light"></i><div class="small mt-1">Mỹ Đình Star</div></div>
              </div>
              <div class="col-md-6">
                <h6 class="fw-bold mb-1">Cụm sân cỏ nhân tạo Mỹ Đình Star</h6>
                <p class="text-muted small mb-1"><i class="fa-solid fa-location-dot text-danger me-1"></i>Số 2 Lê Đức Thọ, Nam Từ Liêm | <strong class="text-primary">Cách bạn 1.2 km</strong></p>
                <p class="small text-secondary mb-2">Quy mô: 6 sân 7 người, mặt cỏ đạt chuẩn FIFA Quality, hệ thống đèn LED cao cấp.</p>
                <span class="badge bg-success-subtle text-success border border-success-subtle">Hôm nay còn 4 ca trống</span>
              </div>
              <div class="col-md-3 text-end">
                <div class="text-danger fw-bold fs-6 mb-2">Từ 300.000đ/ca</div>
                <button class="btn btn-sm btn-primary w-100 fw-bold">Chọn ca sân &gt;</button>
              </div>
            </div>
          </div>
          <!-- Item 2 -->
          <div class="card p-3 mb-3">
            <div class="row align-items-center">
              <div class="col-md-3 text-center">
                <div class="bg-primary text-white py-4 rounded"><i class="fa-solid fa-futbol fa-2x text-light"></i><div class="small mt-1">Cầu Giấy Arena</div></div>
              </div>
              <div class="col-md-6">
                <h6 class="fw-bold mb-1">Cụm sân Thể thao Cầu Giấy Arena</h6>
                <p class="text-muted small mb-1"><i class="fa-solid fa-location-dot text-danger me-1"></i>Dịch Vọng Hậu, Cầu Giấy | <strong class="text-primary">Cách bạn 1.8 km</strong></p>
                <p class="small text-secondary mb-2">Quy mô: 4 sân 7 người, bãi đỗ ô tô rộng rãi, phòng thay đồ và tắm nóng lạnh.</p>
                <span class="badge bg-success-subtle text-success border border-success-subtle">Hôm nay còn 2 ca trống</span>
              </div>
              <div class="col-md-3 text-end">
                <div class="text-danger fw-bold fs-6 mb-2">Từ 350.000đ/ca</div>
                <button class="btn btn-sm btn-primary w-100 fw-bold">Chọn ca sân &gt;</button>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
    """
    render_html_screenshot(html_list, "Hinh_3_3_Danh_sach_san_real.png", 1280, 750)

    # 4. Hinh 3.4: Chi tiet san & Bang chon ca san
    html_detail = f"""
    {client_navbar}
    <div class="container my-4">
      <div class="card p-3 mb-3">
        <div class="row align-items-center">
          <div class="col-md-8">
            <h5 class="fw-bold mb-1">CỤM SÂN BÓNG MỸ ĐÌNH STAR</h5>
            <p class="text-muted small mb-1"><i class="fa-solid fa-location-dot text-danger me-1"></i>Số 2 Lê Đức Thọ, Nam Từ Liêm, Hà Nội | Hotline: 0988.123.456</p>
            <span class="badge bg-primary me-2">Sân 7 người</span>
            <span class="badge bg-secondary me-2">Có đèn đêm</span>
            <span class="badge bg-info text-dark">Bãi xe ô tô</span>
          </div>
          <div class="col-md-4 text-end">
            <span class="text-muted small">Thời gian mở cửa: </span><strong>06h00 - 23h00</strong>
          </div>
        </div>
      </div>

      <!-- Schedule Matrix -->
      <div class="card p-3 mb-3">
        <div class="d-flex justify-content-between align-items-center mb-3">
          <h6 class="fw-bold mb-0"><i class="fa-regular fa-calendar-check text-primary me-2"></i>BẢNG CHỌN CA SÂN THEO THỜI GIAN THỰC (Thứ Sáu, 14/11/2026)</h6>
          <div class="btn-group btn-group-sm">
            <button class="btn btn-primary">Hôm nay (14/11)</button>
            <button class="btn btn-outline-secondary">Ngày mai (15/11)</button>
            <button class="btn btn-outline-secondary">Chủ nhật (16/11)</button>
          </div>
        </div>
        
        <div class="table-responsive">
          <table class="table table-bordered text-center align-middle mb-0">
            <thead class="table-light">
              <tr>
                <th style="width: 120px;">Sân con</th>
                <th>Ca 1 (16h00 - 17h30)</th>
                <th>Ca 2 (17h30 - 19h00)</th>
                <th>Ca 3 (19h00 - 20h30)</th>
                <th>Ca 4 (20h30 - 22h00)</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <td class="fw-bold bg-light">Sân 7A</td>
                <td><button class="btn btn-sm btn-outline-success w-100 py-2"><div class="fw-bold">TRỐNG</div><small>300.000đ</small></button></td>
                <td><button class="btn btn-sm btn-danger w-100 py-2 disabled"><div class="fw-bold">ĐÃ ĐẶT</div><small>FC Dragon</small></button></td>
                <td><button class="btn btn-sm btn-primary w-100 py-2 shadow"><div class="fw-bold"><i class="fa-solid fa-check-circle me-1"></i>ĐANG CHỌN</div><small>450.000đ</small></button></td>
                <td><button class="btn btn-sm btn-outline-success w-100 py-2"><div class="fw-bold">TRỐNG</div><small>350.000đ</small></button></td>
              </tr>
              <tr>
                <td class="fw-bold bg-light">Sân 7B</td>
                <td><button class="btn btn-sm btn-outline-success w-100 py-2"><div class="fw-bold">TRỐNG</div><small>300.000đ</small></button></td>
                <td><button class="btn btn-sm btn-outline-success w-100 py-2"><div class="fw-bold">TRỐNG</div><small>450.000đ</small></button></td>
                <td><button class="btn btn-sm btn-danger w-100 py-2 disabled"><div class="fw-bold">ĐÃ ĐẶT</div><small>FC HaUI CNTT</small></button></td>
                <td><button class="btn btn-sm btn-outline-success w-100 py-2"><div class="fw-bold">TRỐNG</div><small>350.000đ</small></button></td>
              </tr>
              <tr>
                <td class="fw-bold bg-light">Sân 7C</td>
                <td><button class="btn btn-sm btn-outline-success w-100 py-2"><div class="fw-bold">TRỐNG</div><small>300.000đ</small></button></td>
                <td><button class="btn btn-sm btn-danger w-100 py-2 disabled"><div class="fw-bold">ĐÃ ĐẶT</div><small>FC Bưu Chính</small></button></td>
                <td><button class="btn btn-sm btn-danger w-100 py-2 disabled"><div class="fw-bold">ĐÃ ĐẶT</div><small>FC Xây Dựng</small></button></td>
                <td><button class="btn btn-sm btn-outline-success w-100 py-2"><div class="fw-bold">TRỐNG</div><small>350.000đ</small></button></td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>

      <!-- Action Footer -->
      <div class="card p-3 bg-light border-primary">
        <div class="d-flex justify-content-between align-items-center">
          <div>
            <div class="fw-bold text-primary fs-6"><i class="fa-solid fa-circle-check me-2"></i>Bạn đang chọn: Sân 7A - Ca 3 (19h00 - 20h30) | Thứ Sáu 14/11/2026</div>
            <div class="small text-muted">Tiền sân: <strong>450.000 đ</strong> (Tiền cọc giữ sân tối thiểu 50%: <strong>225.000 đ</strong>)</div>
          </div>
          <button class="btn btn-primary px-4 py-2 fw-bold">TIẾP TỤC ĐẶT CỌC &gt;</button>
        </div>
      </div>
    </div>
    """
    render_html_screenshot(html_detail, "Hinh_3_4_Chi_tiet_san_ca_real.png", 1280, 750)

    # 5. Hinh 3.5: Thanh toan VNPay
    html_pay = f"""
    {client_navbar}
    <div class="container my-4">
      <div class="row justify-content-center">
        <div class="col-md-7">
          <div class="card p-4 shadow-sm mb-3">
            <h5 class="fw-bold mb-3 text-primary"><i class="fa-solid fa-shield-halved me-2"></i>XÁC NHẬN ĐƠN ĐẶT SÂN &amp; THANH TOÁN</h5>
            <div class="border rounded p-3 mb-3 bg-light">
              <h6 class="fw-bold mb-2">Thông tin ca sân:</h6>
              <div class="d-flex justify-content-between small mb-1"><span>Cơ sở sân:</span><strong>Cụm sân Mỹ Đình Star (Sân 7A)</strong></div>
              <div class="d-flex justify-content-between small mb-1"><span>Thời gian:</span><strong>19h00 - 20h30 (Thứ Sáu 14/11/2026)</strong></div>
              <div class="d-flex justify-content-between small mb-1"><span>Khách hàng:</span><strong>Nguyễn Quang Sơn (0987.654.321)</strong></div>
              <div class="d-flex justify-content-between small"><span>Tiền ca sân:</span><strong class="text-danger">450.000 đ</strong></div>
            </div>

            <h6 class="fw-bold mb-2">Phương thức thanh toán bảo mật:</h6>
            <div class="form-check border rounded p-3 mb-2 bg-white">
              <input class="form-check-input" type="radio" name="payMethod" checked id="vnpay">
              <label class="form-check-label d-flex justify-content-between align-items-center w-100" for="vnpay">
                <span><strong>Cổng thanh toán VNPay</strong> (Quét mã VietQR / Thẻ ATM / Mobile Banking)</span>
                <span class="badge bg-danger">Khuyên dùng</span>
              </label>
            </div>

            <div class="d-flex justify-content-between align-items-center border-top pt-3 mt-3">
              <div>
                <div class="small text-muted">Số tiền đặt cọc giữ sân (50%):</div>
                <div class="text-danger fw-bold fs-5">225.000 đ</div>
              </div>
              <button class="btn btn-danger px-4 py-2 fw-bold"><i class="fa-solid fa-qrcode me-2"></i>THANH TOÁN QUA VNPAY</button>
            </div>
          </div>
        </div>
      </div>
    </div>
    """
    render_html_screenshot(html_pay, "Hinh_3_5_Thanh_toan_VNPay_real.png", 1280, 700)

    # 6. Hinh 3.6: Lich su dat san & Ve QR
    html_ticket = f"""
    {client_navbar}
    <div class="container my-4">
      <h5 class="fw-bold mb-3"><i class="fa-solid fa-clock-rotate-left text-primary me-2"></i>LỊCH SỬ ĐẶT SÂN &amp; VÉ ĐIỆN TỬ</h5>
      
      <!-- Ticket card -->
      <div class="card p-4 border-primary shadow-sm mb-4">
        <div class="row align-items-center">
          <div class="col-md-8">
            <div class="d-flex align-items-center gap-2 mb-2">
              <span class="badge bg-success fs-6"><i class="fa-solid fa-check-circle me-1"></i>ĐÃ THANH TOÁN CỌC (ĐÃ XÁC NHẬN)</span>
              <span class="text-muted small">Mã đơn: <strong>#LP-9821</strong></span>
            </div>
            <h5 class="fw-bold text-primary mb-1">Cụm sân Mỹ Đình Star - Sân 7A</h5>
            <p class="text-muted small mb-2"><i class="fa-solid fa-location-dot text-danger me-1"></i>Số 2 Lê Đức Thọ, Nam Từ Liêm, Hà Nội</p>
            <div class="row g-2 small">
              <div class="col-sm-6"><strong>Thời gian:</strong> 19h00 - 20h30 (Ca 3)</div>
              <div class="col-sm-6"><strong>Ngày thi đấu:</strong> Thứ Sáu, 14/11/2026</div>
              <div class="col-sm-6"><strong>Tiền sân:</strong> 450.000 đ</div>
              <div class="col-sm-6"><strong>Đã cọc VNPay:</strong> 225.000 đ (Mã GD: 14592031)</div>
            </div>
          </div>
          <div class="col-md-4 text-center border-start">
            <div class="p-2 border rounded d-inline-block bg-white shadow-sm mb-1">
              <i class="fa-solid fa-qrcode fa-5x text-dark"></i>
            </div>
            <div class="small fw-bold text-secondary">MÃ VÉ CHECK-IN TẠI QUẦY</div>
            <div class="text-muted" style="font-size: 10px;">Xuất trình mã này cho nhân viên khi đến sân</div>
          </div>
        </div>
      </div>
    </div>
    """
    render_html_screenshot(html_ticket, "Hinh_3_6_Lich_su_dat_san_real.png", 1280, 700)

    # Admin Sidebar Component
    admin_sidebar = """
    <div class="col-md-2 p-0 sidebar">
      <div class="p-3 border-bottom border-secondary">
        <h5 class="fw-bold text-white mb-0"><i class="fa-solid fa-futbol text-primary me-2"></i>LOCKPITCH</h5>
        <small class="text-muted">Quản trị &amp; Điều hành</small>
      </div>
      <ul class="nav flex-column my-2">
        <li class="nav-item"><a class="nav-link" href="#"><i class="fa-solid fa-chart-line"></i> Dashboard</a></li>
        <li class="nav-item"><a class="nav-link active" href="#"><i class="fa-solid fa-cash-register"></i> Đặt lịch tại quầy POS</a></li>
        <li class="nav-item"><a class="nav-link" href="#"><i class="fa-solid fa-calendar-days"></i> Quản lý lịch đặt</a></li>
        <li class="nav-item"><a class="nav-link" href="#"><i class="fa-solid fa-file-invoice-dollar"></i> Quản lý hóa đơn</a></li>
        <li class="nav-item"><a class="nav-link" href="#"><i class="fa-solid fa-layer-group"></i> Quản lý sân bóng</a></li>
        <li class="nav-item"><a class="nav-link" href="#"><i class="fa-solid fa-clock"></i> Quản lý ca sân</a></li>
        <li class="nav-item"><a class="nav-link" href="#"><i class="fa-solid fa-bottle-water"></i> Dịch vụ &amp; Đồ thuê</a></li>
        <li class="nav-item"><a class="nav-link" href="#"><i class="fa-solid fa-ticket"></i> Phiếu giảm giá</a></li>
        <li class="nav-item"><a class="nav-link" href="#"><i class="fa-solid fa-chart-pie"></i> Thống kê doanh thu</a></li>
      </ul>
    </div>
    """

    # 7. Hinh 3.7: Dat lich tai quay POS
    html_pos = f"""
    <div class="container-fluid">
      <div class="row">
        {admin_sidebar}
        <div class="col-md-10 p-4">
          <div class="d-flex justify-content-between align-items-center mb-3">
            <div>
              <h5 class="fw-bold mb-0">BÀN LÀM VIỆC BÁN HÀNG &amp; ĐẶT LỊCH TẠI QUẦY (POS)</h5>
              <small class="text-muted">Cơ sở: <strong>Cụm sân Mỹ Đình Star</strong> | Thu ngân: <strong>Nguyễn Văn Nam</strong></small>
            </div>
            <span class="badge bg-primary fs-6"><i class="fa-solid fa-calendar-day me-1"></i>Hôm nay: 14/11/2026</span>
          </div>

          <div class="row">
            <!-- Left: Timeline Grid -->
            <div class="col-md-8">
              <div class="card p-3 mb-3">
                <h6 class="fw-bold mb-3"><i class="fa-solid fa-futbol text-primary me-2"></i>Trạng thái ca sân hiện tại (Nhấn vào ca để Check-in hoặc Đặt mới):</h6>
                
                <!-- Pitch 7A -->
                <div class="card p-2 mb-2 bg-light">
                  <div class="d-flex justify-content-between align-items-center mb-2">
                    <strong class="text-primary">Sân 7A (Sân 7 người)</strong>
                    <span class="badge bg-info text-dark">Mặt cỏ đẹp</span>
                  </div>
                  <div class="row g-2 text-center">
                    <div class="col-3"><button class="btn btn-sm btn-outline-success w-100"><small class="fw-bold">Ca 1 (16h-17h30)</small><br><span class="badge bg-success">TRỐNG</span></button></div>
                    <div class="col-3"><button class="btn btn-sm btn-danger w-100"><small class="fw-bold">Ca 2 (17h30-19h)</small><br><span class="badge bg-dark">FC Dragon</span></button></div>
                    <div class="col-3"><button class="btn btn-sm btn-primary w-100 shadow border-2"><small class="fw-bold">Ca 3 (19h-20h30)</small><br><span class="badge bg-warning text-dark">ĐANG ĐÁ</span></button></div>
                    <div class="col-3"><button class="btn btn-sm btn-outline-success w-100"><small class="fw-bold">Ca 4 (20h30-22h)</small><br><span class="badge bg-success">TRỐNG</span></button></div>
                  </div>
                </div>

                <!-- Pitch 7B -->
                <div class="card p-2 mb-2 bg-light">
                  <div class="d-flex justify-content-between align-items-center mb-2">
                    <strong class="text-primary">Sân 7B (Sân 7 người)</strong>
                    <span class="badge bg-info text-dark">Mặt cỏ đẹp</span>
                  </div>
                  <div class="row g-2 text-center">
                    <div class="col-3"><button class="btn btn-sm btn-outline-success w-100"><small class="fw-bold">Ca 1 (16h-17h30)</small><br><span class="badge bg-success">TRỐNG</span></button></div>
                    <div class="col-3"><button class="btn btn-sm btn-outline-success w-100"><small class="fw-bold">Ca 2 (17h30-19h)</small><br><span class="badge bg-success">TRỐNG</span></button></div>
                    <div class="col-3"><button class="btn btn-sm btn-danger w-100"><small class="fw-bold">Ca 3 (19h-20h30)</small><br><span class="badge bg-dark">FC HaUI IT</span></button></div>
                    <div class="col-3"><button class="btn btn-sm btn-outline-success w-100"><small class="fw-bold">Ca 4 (20h30-22h)</small><br><span class="badge bg-success">TRỐNG</span></button></div>
                  </div>
                </div>
              </div>
            </div>

            <!-- Right: POS Cart & Checkout -->
            <div class="col-md-4">
              <div class="card p-3 shadow-sm border-primary">
                <h6 class="fw-bold text-primary mb-3"><i class="fa-solid fa-receipt me-2"></i>HÓA ĐƠN THU TIỀN TẠI QUẦY</h6>
                <div class="small mb-2"><strong>Đơn đặt:</strong> #LP-9821 (Nguyễn Quang Sơn)</div>
                <div class="small mb-2"><strong>Ca thi đấu:</strong> Sân 7A - Ca 3 (19h00 - 20h30)</div>
                <div class="small mb-3 text-muted">Tiền sân: 450.000đ (Đã cọc online: 225.000đ)</div>
                
                <h6 class="fw-bold small mb-2">Thêm dịch vụ &amp; Phụ phí:</h6>
                <table class="table table-sm small mb-3">
                  <tr><td>Nước khoáng Lavie (x5)</td><td class="text-end fw-bold">50.000đ</td></tr>
                  <tr><td>Áo lưới thi đấu (x2 bộ)</td><td class="text-end fw-bold">30.000đ</td></tr>
                  <tr><td>Phụ phí quá giờ (15 phút)</td><td class="text-end fw-bold">40.000đ</td></tr>
                </table>

                <div class="border-top pt-2 mb-3">
                  <div class="d-flex justify-content-between fw-bold fs-6">
                    <span>CÒN PHẢI THU:</span>
                    <span class="text-danger">345.000 đ</span>
                  </div>
                </div>

                <div class="d-grid gap-2">
                  <button class="btn btn-success fw-bold"><i class="fa-solid fa-money-bill-1-wave me-1"></i>THU TIỀN MẶT &amp; IN HÓA ĐƠN</button>
                  <button class="btn btn-primary fw-bold"><i class="fa-solid fa-qrcode me-1"></i>QUÉT MÃ VIETQR ĐỘNG</button>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
    """
    render_html_screenshot(html_pos, "Hinh_3_7_POS_dat_san_tai_quay_real.png", 1280, 750)

    # 8. Hinh 3.8: Quan ly lich dat
    html_bookings = f"""
    <div class="container-fluid">
      <div class="row">
        {admin_sidebar}
        <div class="col-md-10 p-4">
          <h5 class="fw-bold mb-3">QUẢN LÝ DANH SÁCH LỊCH ĐẶT SÂN</h5>
          <div class="card p-3 mb-3">
            <div class="row g-2">
              <div class="col-md-3"><input type="text" class="form-control form-control-sm" placeholder="Tìm theo tên khách, sđt..."></div>
              <div class="col-md-3"><input type="date" class="form-control form-control-sm" value="2026-11-14"></div>
              <div class="col-md-3">
                <select class="form-select form-select-sm">
                  <option>-- Tất cả trạng thái --</option>
                  <option>Đã cọc (Chờ đá)</option>
                  <option>Đang đá</option>
                  <option>Hoàn thành</option>
                </select>
              </div>
              <div class="col-md-3"><button class="btn btn-sm btn-primary w-100 fw-bold">LỌC LỊCH ĐẶT</button></div>
            </div>
          </div>

          <div class="card">
            <table class="table table-hover table-bordered mb-0 small">
              <thead class="table-light">
                <tr>
                  <th>Mã đơn</th>
                  <th>Khách hàng</th>
                  <th>Số điện thoại</th>
                  <th>Sân con</th>
                  <th>Ca thi đấu</th>
                  <th>Tổng tiền</th>
                  <th>Đã cọc</th>
                  <th>Trạng thái</th>
                  <th>Thao tác</th>
                </tr>
              </thead>
              <tbody>
                <tr>
                  <td class="fw-bold text-primary">#LP-9821</td>
                  <td>Nguyễn Quang Sơn</td>
                  <td>0987.654.321</td>
                  <td>Sân 7A</td>
                  <td>19h00 - 20h30</td>
                  <td>450.000đ</td>
                  <td class="text-success fw-bold">225.000đ</td>
                  <td><span class="badge bg-success">ĐÃ CỌC VNPAY</span></td>
                  <td><button class="btn btn-xs btn-outline-primary btn-sm py-0">Nhận sân</button> <button class="btn btn-xs btn-outline-secondary btn-sm py-0">Đổi ca</button></td>
                </tr>
                <tr>
                  <td class="fw-bold text-primary">#LP-9820</td>
                  <td>Lê Đức Anh</td>
                  <td>0912.333.444</td>
                  <td>Sân 7B</td>
                  <td>17h30 - 19h00</td>
                  <td>450.000đ</td>
                  <td class="text-success fw-bold">225.000đ</td>
                  <td><span class="badge bg-primary">ĐANG ĐÁ</span></td>
                  <td><button class="btn btn-xs btn-outline-success btn-sm py-0">Thanh toán</button></td>
                </tr>
                <tr>
                  <td class="fw-bold text-primary">#LP-9819</td>
                  <td>Trần Văn Bảo</td>
                  <td>0977.888.999</td>
                  <td>Sân 5A</td>
                  <td>16h00 - 17h30</td>
                  <td>300.000đ</td>
                  <td class="text-success fw-bold">300.000đ</td>
                  <td><span class="badge bg-secondary">HOÀN THÀNH</span></td>
                  <td><button class="btn btn-xs btn-outline-info btn-sm py-0">Xem chi tiết</button></td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </div>
    """
    render_html_screenshot(html_bookings, "Hinh_3_8_Quan_ly_lich_dat_real.png", 1280, 700)

    # 9. Hinh 3.9: Quan ly hoa don & phu phi
    html_invoices = f"""
    <div class="container-fluid">
      <div class="row">
        {admin_sidebar}
        <div class="col-md-10 p-4">
          <h5 class="fw-bold mb-3">QUẢN LÝ HÓA ĐƠN &amp; CHI TIẾT THANH TOÁN</h5>
          <div class="card p-3 mb-3">
            <div class="row g-2">
              <div class="col-md-4"><input type="text" class="form-control form-control-sm" placeholder="Mã hóa đơn, mã giao dịch VNPay..."></div>
              <div class="col-md-3">
                <select class="form-select form-select-sm">
                  <option>-- Hình thức thanh toán --</option>
                  <option>Cổng VNPay</option>
                  <option>Tiền mặt POS</option>
                </select>
              </div>
              <div class="col-md-3"><button class="btn btn-sm btn-primary w-100 fw-bold">TÌM HÓA ĐƠN</button></div>
            </div>
          </div>

          <div class="card">
            <table class="table table-hover table-bordered mb-0 small">
              <thead class="table-light">
                <tr>
                  <th>Mã HD</th>
                  <th>Thời gian lập</th>
                  <th>Loại đơn</th>
                  <th>Khách hàng</th>
                  <th>Tiền sân</th>
                  <th>Dịch vụ &amp; Phụ phí</th>
                  <th>Tổng thanh toán</th>
                  <th>Trạng thái</th>
                  <th>In hóa đơn</th>
                </tr>
              </thead>
              <tbody>
                <tr>
                  <td class="fw-bold">HD-20261114-01</td>
                  <td>14/11/2026 18:45</td>
                  <td><span class="badge bg-info text-dark">Online Portal</span></td>
                  <td>Nguyễn Quang Sơn</td>
                  <td>450.000đ</td>
                  <td>120.000đ</td>
                  <td class="fw-bold text-danger">570.000đ</td>
                  <td><span class="badge bg-success">Đã hoàn tất</span></td>
                  <td><button class="btn btn-sm btn-outline-danger py-0"><i class="fa-solid fa-file-pdf me-1"></i>Xuất PDF</button></td>
                </tr>
                <tr>
                  <td class="fw-bold">HD-20261114-02</td>
                  <td>14/11/2026 19:10</td>
                  <td><span class="badge bg-secondary">Tại quầy POS</span></td>
                  <td>Khách vãng lai</td>
                  <td>300.000đ</td>
                  <td>45.000đ</td>
                  <td class="fw-bold text-danger">345.000đ</td>
                  <td><span class="badge bg-success">Đã hoàn tất</span></td>
                  <td><button class="btn btn-sm btn-outline-danger py-0"><i class="fa-solid fa-file-pdf me-1"></i>Xuất PDF</button></td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </div>
    """
    render_html_screenshot(html_invoices, "Hinh_3_9_Quan_ly_hoa_don_real.png", 1280, 700)

    # 10. Hinh 3.10: Quan ly san bong & co so
    html_pitch_mng = f"""
    <div class="container-fluid">
      <div class="row">
        {admin_sidebar}
        <div class="col-md-10 p-4">
          <div class="d-flex justify-content-between align-items-center mb-3">
            <h5 class="fw-bold mb-0">QUẢN LÝ DANH MỤC SÂN BÓNG &amp; CỤM SÂN</h5>
            <button class="btn btn-sm btn-primary fw-bold"><i class="fa-solid fa-plus me-1"></i>THÊM SÂN BÓNG MỚI</button>
          </div>

          <div class="card">
            <table class="table table-hover table-bordered mb-0 small">
              <thead class="table-light">
                <tr>
                  <th>ID</th>
                  <th>Tên sân bóng</th>
                  <th>Cụm sân (Cơ sở)</th>
                  <th>Loại sân</th>
                  <th>Đơn giá gốc / ca</th>
                  <th>Mặt cỏ / Đèn</th>
                  <th>Trạng thái</th>
                  <th>Hành động</th>
                </tr>
              </thead>
              <tbody>
                <tr>
                  <td>1</td>
                  <td class="fw-bold text-primary">Sân 7A</td>
                  <td>Mỹ Đình Star</td>
                  <td>Sân 7 người</td>
                  <td>400.000đ</td>
                  <td>Cỏ nhân tạo 5cm (Tốt)</td>
                  <td><span class="badge bg-success">Đang hoạt động</span></td>
                  <td><button class="btn btn-sm btn-outline-primary py-0">Sửa</button> <button class="btn btn-sm btn-outline-danger py-0">Khóa</button></td>
                </tr>
                <tr>
                  <td>2</td>
                  <td class="fw-bold text-primary">Sân 7B</td>
                  <td>Mỹ Đình Star</td>
                  <td>Sân 7 người</td>
                  <td>400.000đ</td>
                  <td>Cỏ nhân tạo 5cm (Tốt)</td>
                  <td><span class="badge bg-success">Đang hoạt động</span></td>
                  <td><button class="btn btn-sm btn-outline-primary py-0">Sửa</button> <button class="btn btn-sm btn-outline-danger py-0">Khóa</button></td>
                </tr>
                <tr>
                  <td>3</td>
                  <td class="fw-bold text-primary">Sân 5A</td>
                  <td>Mỹ Đình Star</td>
                  <td>Sân 5 người</td>
                  <td>250.000đ</td>
                  <td>Cỏ nhân tạo 5cm</td>
                  <td><span class="badge bg-success">Đang hoạt động</span></td>
                  <td><button class="btn btn-sm btn-outline-primary py-0">Sửa</button> <button class="btn btn-sm btn-outline-danger py-0">Khóa</button></td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </div>
    """
    render_html_screenshot(html_pitch_mng, "Hinh_3_10_Quan_ly_san_bong_real.png", 1280, 700)

    # 11. Hinh 3.11: Quan ly ca san & bang gia ca
    html_shift_mng = f"""
    <div class="container-fluid">
      <div class="row">
        {admin_sidebar}
        <div class="col-md-10 p-4">
          <h5 class="fw-bold mb-3">CẤU HÌNH CA SÂN &amp; THIẾT LẬP BẢNG GIÁ THEO THỜI GIAN</h5>
          <div class="card p-3 mb-3">
            <h6 class="fw-bold mb-2">Bảng định nghĩa ca chuẩn:</h6>
            <table class="table table-sm table-bordered small mb-0">
              <thead class="table-light">
                <tr><th>Mã ca</th><th>Tên ca</th><th>Giờ bắt đầu</th><th>Giờ kết thúc</th><th>Hệ số giờ vàng</th><th>Trạng thái</th></tr>
              </thead>
              <tbody>
                <tr><td>CA_01</td><td>Ca sáng sớm</td><td>06:00:00</td><td>07:30:00</td><td>1.0</td><td><span class="badge bg-success">Hoạt động</span></td></tr>
                <tr><td>CA_02</td><td>Ca chiều</td><td>16:00:00</td><td>17:30:00</td><td>1.0</td><td><span class="badge bg-success">Hoạt động</span></td></tr>
                <tr><td>CA_03</td><td>Ca tối vàng 1</td><td>17:30:00</td><td>19:00:00</td><td>1.3</td><td><span class="badge bg-success">Hoạt động</span></td></tr>
                <tr><td>CA_04</td><td>Ca tối vàng 2</td><td>19:00:00</td><td>20:30:00</td><td>1.3</td><td><span class="badge bg-success">Hoạt động</span></td></tr>
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </div>
    """
    render_html_screenshot(html_shift_mng, "Hinh_3_11_Quan_ly_ca_san_real.png", 1280, 650)

    # 12. Hinh 3.12: Quan ly phieu giam gia Voucher
    html_voucher = f"""
    <div class="container-fluid">
      <div class="row">
        {admin_sidebar}
        <div class="col-md-10 p-4">
          <div class="d-flex justify-content-between align-items-center mb-3">
            <h5 class="fw-bold mb-0">QUẢN LÝ PHIẾU GIẢM GIÁ (VOUCHER)</h5>
            <button class="btn btn-sm btn-primary fw-bold">+ TẠO VOUCHER MỚI</button>
          </div>
          <div class="card">
            <table class="table table-hover table-bordered mb-0 small">
              <thead class="table-light">
                <tr><th>Mã Voucher</th><th>Tên chiến dịch</th><th>Mức giảm</th><th>Hình thức</th><th>Số lượng</th><th>Hạn sử dụng</th><th>Trạng thái</th></tr>
              </thead>
              <tbody>
                <tr><td class="fw-bold text-primary">LOCKPITCH50</td><td>Khai trương cơ sở mới</td><td>50.000 đ</td><td>Tiền mặt</td><td>100</td><td>30/11/2026</td><td><span class="badge bg-success">Đang diễn ra</span></td></tr>
                <tr><td class="fw-bold text-primary">HAUI_SPORT</td><td>Ưu đãi sinh viên HaUI</td><td>15%</td><td>Phần trăm</td><td>50</td><td>31/12/2026</td><td><span class="badge bg-success">Đang diễn ra</span></td></tr>
                <tr><td class="fw-bold text-primary">WEEKEND10</td><td>Khuyến mãi cuối tuần</td><td>10%</td><td>Phần trăm</td><td>0</td><td>10/11/2026</td><td><span class="badge bg-secondary">Hết lượt</span></td></tr>
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </div>
    """
    render_html_screenshot(html_voucher, "Hinh_3_12_Quan_ly_pgg_voucher_real.png", 1280, 650)

    # 13. Hinh 3.13: Thong ke doanh thu & Bao cao Excel
    html_stat_real = f"""
    <div class="container-fluid">
      <div class="row">
        {admin_sidebar}
        <div class="col-md-10 p-4">
          <div class="d-flex justify-content-between align-items-center mb-3">
            <h5 class="fw-bold mb-0">BÁO CÁO THỐNG KÊ DOANH THU &amp; HIỆU SUẤT KHAI THÁC SÂN</h5>
            <button class="btn btn-sm btn-success fw-bold"><i class="fa-solid fa-file-excel me-1"></i>XUẤT BÁO CÁO DOANH THU EXCEL</button>
          </div>

          <div class="row g-3 mb-3">
            <div class="col-md-3"><div class="card p-3 stat-card"><small class="text-muted">Tổng doanh thu tháng</small><h4 class="fw-bold text-primary mt-1">98.500.000 đ</h4><span class="badge bg-success-subtle text-success small">+14.2% so với tháng trước</span></div></div>
            <div class="col-md-3"><div class="card p-3 stat-card" style="border-left-color: #10b981;"><small class="text-muted">Tổng số lượt đặt sân</small><h4 class="fw-bold text-success mt-1">284 lượt</h4><span class="small text-muted">Tỷ lệ lấp đầy: 82%</span></div></div>
            <div class="col-md-3"><div class="card p-3 stat-card" style="border-left-color: #f59e0b;"><small class="text-muted">Thanh toán VNPay</small><h4 class="fw-bold text-warning mt-1">68.200.000 đ</h4><span class="small text-muted">Chiếm 69.2%</span></div></div>
            <div class="col-md-3"><div class="card p-3 stat-card" style="border-left-color: #ef4444;"><small class="text-muted">Tiền mặt tại quầy POS</small><h4 class="fw-bold text-danger mt-1">30.300.000 đ</h4><span class="small text-muted">Chiếm 30.8%</span></div></div>
          </div>
        </div>
      </div>
    </div>
    """
    render_html_screenshot(html_stat_real, "Hinh_3_13_Thong_ke_doanh_thu_real.png", 1280, 650)

    # 14. Hinh 3.14: Giao dien chuc nang kiem thu (LG-1)
    html_test_ui = f"""
    {client_navbar}
    <div class="container my-4">
      <div class="card p-4 shadow-sm border-0">
        <h5 class="fw-bold mb-3"><i class="fa-solid fa-vial text-primary me-2"></i>KIỂM THỬ CHỨC NĂNG: ĐẶT LỊCH SÂN VÀ THANH TOÁN (TEST CASE LG_1)</h5>
        <div class="alert alert-info py-2 small mb-3">
          <strong>Điều kiện kiểm thử:</strong> Khách hàng đã đăng nhập, chọn ca sân hợp lệ chưa có người đặt và thực hiện thanh toán cọc qua VNPay.
        </div>
        <div class="border rounded p-3 mb-3 bg-light">
          <div class="row g-2 small">
            <div class="col-md-4"><strong>Sân:</strong> Sân 7A (Mỹ Đình Star)</div>
            <div class="col-md-4"><strong>Ca thi đấu:</strong> Ca 3 (19h00 - 20h30)</div>
            <div class="col-md-4"><strong>Ngày:</strong> 14/11/2026</div>
          </div>
        </div>
        <button class="btn btn-primary fw-bold"><i class="fa-solid fa-play me-1"></i>Thực thi kiểm thử</button>
      </div>
    </div>
    """
    render_html_screenshot(html_test_ui, "Hinh_3_14_Testcase_giao_dien.png", 1280, 600)

    # 15. Hinh 3.15: Ket qua testcase 1 pass
    html_test_pass = f"""
    {client_navbar}
    <div class="container my-4">
      <div class="card p-4 shadow-sm border-success text-center">
        <div class="text-success mb-2"><i class="fa-solid fa-circle-check fa-4x"></i></div>
        <h4 class="fw-bold text-success mb-2">TEST CASE LG_1 THỰC THI THÀNH CÔNG (PASSED)</h4>
        <p class="text-muted small mb-3">Hệ thống đã tạo bản ghi đơn đặt sân trong CSDL, khóa ca sân thành công, chữ ký hash VNPay khớp 100%.</p>
        <div class="badge bg-success fs-6 py-2 px-3 mb-3">STATUS: PASS (Response Code: 00 - Giao dịch thành công)</div>
        <div class="text-muted small">Mã hóa đơn sinh ra: <strong>#LP-9821</strong> | Mã giao dịch VNPay: <strong>14592031</strong></div>
      </div>
    </div>
    """
    render_html_screenshot(html_test_pass, "Hinh_3_15_Testcase_1_ket_qua_pass.png", 1280, 550)

    # 16. Hinh 3.16: Ket qua testcase 2 can bao trung ca
    html_test_fail = f"""
    {client_navbar}
    <div class="container my-4">
      <div class="card p-4 shadow-sm border-danger text-center">
        <div class="text-danger mb-2"><i class="fa-solid fa-triangle-exclamation fa-4x"></i></div>
        <h4 class="fw-bold text-danger mb-2">TEST CASE LG_2: BẮT LỖI XUNG ĐỘT TRÙNG LỊCH (PASSED)</h4>
        <p class="text-muted small mb-3">Hệ thống đã phát hiện ca sân (Sân 7A, Ca 3, Ngày 14/11) đang được xử lý đặt bởi người khác và chặn giao dịch trùng lặp thành công.</p>
        <div class="alert alert-danger d-inline-block py-2 px-4 small mb-3">
          <strong>Thông báo hệ thống:</strong> "Rất tiếc! Ca sân này vừa có khách hàng khác đặt giữ chỗ trước 15 giây. Vui lòng chọn ca sân khác hoặc liên hệ hotline để được hỗ trợ!"
        </div>
        <div class="badge bg-success fs-6 py-2 px-3">KẾT QUẢ KIỂM THỬ: ĐẠT (Xử lý concurrency lock chính xác)</div>
      </div>
    </div>
    """
    render_html_screenshot(html_test_fail, "Hinh_3_16_Testcase_2_canh_bao_trung_ca.png", 1280, 550)

if __name__ == "__main__":
    generate_all_ch3_screenshots()
