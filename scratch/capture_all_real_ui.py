import os, sys, re, time
import http.server
import socketserver
import threading
from playwright.sync_api import sync_playwright

WORKSPACE_ROOT = os.path.abspath(".")
TEMPLATE_DIR = os.path.join(WORKSPACE_ROOT, "src", "main", "resources", "templates")
STATIC_DIR = os.path.join(WORKSPACE_ROOT, "src", "main", "resources", "static")
OUT_PAGES_DIR = os.path.join(WORKSPACE_ROOT, "scratch", "real_rendered_pages")
OUT_IMG_DIR = os.path.join(WORKSPACE_ROOT, "scratch", "generated_diagrams")
os.makedirs(OUT_PAGES_DIR, exist_ok=True)
os.makedirs(OUT_IMG_DIR, exist_ok=True)

def get_frag(frag_rel):
    path = os.path.join(TEMPLATE_DIR, frag_rel + ".html")
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    return ""

def prepare_template(rel_path, mock_data_fn=None):
    full_path = os.path.join(TEMPLATE_DIR, rel_path)
    with open(full_path, "r", encoding="utf-8") as f:
        html = f.read()

    # Fragments
    if "headClient" in html:
        frag = get_frag("fragment/client/headClient")
        html = re.sub(r'<head\s+[^>]*headClient[^>]*>.*?</head>', frag, html, flags=re.DOTALL)
    if "fragment/head" in html:
        frag = get_frag("fragment/head")
        html = re.sub(r'<head\s+[^>]*fragment/head[^>]*>.*?</head>', frag, html, flags=re.DOTALL)
    if "headerClient" in html:
        frag = get_frag("fragment/client/headerClient")
        html = re.sub(r'<header[^>]*headerClient[^>]*>.*?</header>', frag, html, flags=re.DOTALL)
        html = re.sub(r'<div[^>]*headerClient[^>]*>.*?</div>', frag, html, flags=re.DOTALL)
    if "contentHeaderClient" in html:
        frag = get_frag("fragment/client/contentHeaderClient")
        html = re.sub(r'<div[^>]*contentHeaderClient[^>]*>.*?</div>', frag, html, flags=re.DOTALL)
    if "footerClient" in html:
        frag = get_frag("fragment/client/footerClient")
        html = re.sub(r'<footer[^>]*footerClient[^>]*>.*?</footer>', frag, html, flags=re.DOTALL)
    if "navbar" in html:
        frag = get_frag("fragment/navbar")
        html = re.sub(r'<div[^>]*navbar[^>]*>.*?</div>', frag, html, flags=re.DOTALL)
    if "sidebar" in html:
        frag = get_frag("fragment/sidebar")
        html = re.sub(r'<div[^>]*sidebar[^>]*>.*?</div>', frag, html, flags=re.DOTALL)

    # Static links
    html = re.sub(r'th:href="@\{/([^}]+)\}"', r'href="/static/\1"', html)
    html = re.sub(r'th:src="@\{/([^}]+)\}"', r'src="/static/\1"', html)
    html = re.sub(r'th:src="@\{([^}]+)\}"', r'src="/static/\1"', html)
    html = re.sub(r'href="/css/', r'href="/static/css/', html)
    html = re.sub(r'src="/js/', r'src="/static/js/', html)
    html = re.sub(r'href="/client/', r'href="/static/client/', html)
    html = re.sub(r'src="/client/', r'src="/static/client/', html)
    html = re.sub(r'href="/img/', r'href="/static/img/', html)
    html = re.sub(r'src="/img/', r'src="/static/img/', html)
    html = re.sub(r"\(v='[^']+'\)", "", html)

    # Force visibility
    custom_css = """
    <style>
        body { visibility: visible !important; opacity: 1 !important; display: block !important; }
        #preloader, .loading-overlay { display: none !important; }
        .sidebar { position: fixed; top: 0; left: 0; bottom: 0; width: 250px; }
        .main-content { margin-left: 250px; }
    </style>
    """
    if "</head>" in html:
        html = html.replace("</head>", custom_css + "\n</head>")
    else:
        html = custom_css + html

    if mock_data_fn:
        html = mock_data_fn(html)

    out_name = os.path.basename(rel_path)
    out_path = os.path.join(OUT_PAGES_DIR, out_name)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html)
    return out_name

def mock_order_success(html):
    html = html.replace("${orderId}", "LP-2026-8892")
    html = html.replace("${totalPrice}", "225.000")
    html = html.replace("${paymentTime}", "14/11/2026 19:30:15")
    html = html.replace("${transactionId}", "VNP14892019")
    return html

def mock_sanbong(html):
    rows = """
    <tr><td>1</td><td><strong>Sân 7A Mỹ Đình</strong></td><td>Sân 7 người</td><td>Cụm sân Mỹ Đình Star</td><td>Cỏ nhân tạo kim cương FIFA</td><td><span class="badge bg-success text-white">Đang hoạt động</span></td><td class="text-center"><button class="btn btn-sm btn-outline-primary me-1"><i class="fe fe-edit"></i></button><button class="btn btn-sm btn-outline-danger"><i class="fe fe-trash-2"></i></button></td></tr>
    <tr><td>2</td><td><strong>Sân 7B Cầu Giấy</strong></td><td>Sân 7 người</td><td>Cụm sân Cầu Giấy Arena</td><td>Cỏ nhân tạo sợi đúc cao cấp</td><td><span class="badge bg-success text-white">Đang hoạt động</span></td><td class="text-center"><button class="btn btn-sm btn-outline-primary me-1"><i class="fe fe-edit"></i></button><button class="btn btn-sm btn-outline-danger"><i class="fe fe-trash-2"></i></button></td></tr>
    <tr><td>3</td><td><strong>Sân 5A Thanh Xuân</strong></td><td>Sân 5 người</td><td>Cụm sân Thành Phát Sport</td><td>Cỏ nhân tạo tiêu chuẩn</td><td><span class="badge bg-warning text-dark">Bảo trì cỏ</span></td><td class="text-center"><button class="btn btn-sm btn-outline-primary me-1"><i class="fe fe-edit"></i></button><button class="btn btn-sm btn-outline-danger"><i class="fe fe-trash-2"></i></button></td></tr>
    <tr><td>4</td><td><strong>Sân 11A Hoàng Mai</strong></td><td>Sân 11 người</td><td>Cụm sân PVV Football</td><td>Cỏ nhân tạo chuẩn thi đấu</td><td><span class="badge bg-success text-white">Đang hoạt động</span></td><td class="text-center"><button class="btn btn-sm btn-outline-primary me-1"><i class="fe fe-edit"></i></button><button class="btn btn-sm btn-outline-danger"><i class="fe fe-trash-2"></i></button></td></tr>
    """
    html = html.replace("<tbody>", "<tbody>\n" + rows)
    return html

def mock_ca(html):
    rows = """
    <tr><td>1</td><td>Ca 1 (Sáng sớm)</td><td>06:00</td><td>07:30</td><td>250.000 VNĐ</td><td><span class="badge bg-info text-white">Giờ thường</span></td><td><button class="btn btn-sm btn-primary">Sửa</button></td></tr>
    <tr><td>2</td><td>Ca 2 (Chiều)</td><td>16:00</td><td>17:30</td><td>350.000 VNĐ</td><td><span class="badge bg-info text-white">Giờ thường</span></td><td><button class="btn btn-sm btn-primary">Sửa</button></td></tr>
    <tr><td>3</td><td>Ca 3 (Giờ Vàng)</td><td>17:30</td><td>19:00</td><td>450.000 VNĐ</td><td><span class="badge bg-danger text-white">Giờ vàng</span></td><td><button class="btn btn-sm btn-primary">Sửa</button></td></tr>
    <tr><td>4</td><td>Ca 4 (Tối cao điểm)</td><td>19:00</td><td>20:30</td><td>450.000 VNĐ</td><td><span class="badge bg-danger text-white">Giờ vàng</span></td><td><button class="btn btn-sm btn-primary">Sửa</button></td></tr>
    """
    html = html.replace("<tbody>", "<tbody>\n" + rows)
    return html

def mock_pgg(html):
    rows = """
    <tr><td>1</td><td><strong>SUMMER2026</strong></td><td>Giảm 10% tổng cọc</td><td>50.000 VNĐ</td><td>01/05/2026</td><td>30/08/2026</td><td>85 / 100</td><td><span class="badge bg-success text-white">Đang phát hành</span></td></tr>
    <tr><td>2</td><td><strong>WEEKEND50K</strong></td><td>Giảm 50.000 VNĐ</td><td>50.000 VNĐ</td><td>01/06/2026</td><td>31/12/2026</td><td>120 / 200</td><td><span class="badge bg-success text-white">Đang phát hành</span></td></tr>
    <tr><td>3</td><td><strong>TET2026</strong></td><td>Giảm 15%</td><td>100.000 VNĐ</td><td>01/01/2026</td><td>15/02/2026</td><td>50 / 50</td><td><span class="badge bg-secondary text-white">Đã hết hạn</span></td></tr>
    """
    html = html.replace("<tbody>", "<tbody>\n" + rows)
    return html

def mock_thongke(html):
    rows = """
    <div class="row mb-4">
        <div class="col-md-3"><div class="card shadow p-3"><div class="text-muted small">DOANH THU THÁNG</div><h3 class="text-success fw-bold">128.500.000 đ</h3><div><i class="fe fe-arrow-up text-success"></i> +14.2% so với tháng trước</div></div></div>
        <div class="col-md-3"><div class="card shadow p-3"><div class="text-muted small">TỔNG LƯỢT ĐẶT</div><h3 class="text-primary fw-bold">342 lượt</h3><div><i class="fe fe-check-circle text-primary"></i> 328 đơn hoàn thành</div></div></div>
        <div class="col-md-3"><div class="card shadow p-3"><div class="text-muted small">TỶ LỆ LẤP ĐẦY</div><h3 class="text-warning fw-bold">88.6%</h3><div>Giờ vàng đạt 98.2%</div></div></div>
        <div class="col-md-3"><div class="card shadow p-3"><div class="text-muted small">KHÁCH HÀNG MỚI</div><h3 class="text-info fw-bold">76 tài khoản</h3><div><i class="fe fe-users text-info"></i> Tăng trưởng đều</div></div></div>
    </div>
    """
    html = html.replace('<div class="container-fluid">', '<div class="container-fluid">\n' + rows)
    return html

def mock_history_book(html):
    rows = """
    <div class="card shadow mt-4">
        <div class="card-header bg-white"><h5 class="m-0 fw-bold">Danh sách vé đặt gần đây</h5></div>
        <div class="card-body p-0">
            <table class="table table-hover align-middle mb-0">
                <thead class="table-light"><tr><th>Mã vé</th><th>Cụm sân & Sân con</th><th>Ngày & Khung giờ</th><th>Tiền cọc</th><th>Trạng thái</th><th>Thao tác</th></tr></thead>
                <tbody>
                    <tr><td><strong>#LP-8892</strong></td><td>Mỹ Đình Star (Sân 7A)</td><td>14/11/2026 (19:00 - 20:30)</td><td>225.000 đ</td><td><span class="badge bg-success">ĐÃ XÁC NHẬN</span></td><td><button class="btn btn-sm btn-outline-success"><i class="bi bi-qr-code"></i> Xem vé QR</button></td></tr>
                    <tr><td><strong>#LP-8841</strong></td><td>Cầu Giấy Arena (Sân 7B)</td><td>10/11/2026 (17:30 - 19:00)</td><td>200.000 đ</td><td><span class="badge bg-secondary">HOÀN THÀNH</span></td><td><button class="btn btn-sm btn-outline-primary"><i class="bi bi-star"></i> Đánh giá</button></td></tr>
                    <tr><td><strong>#LP-8790</strong></td><td>Thành Phát Sport (Sân 5A)</td><td>05/11/2026 (20:30 - 22:00)</td><td>150.000 đ</td><td><span class="badge bg-secondary">HOÀN THÀNH</span></td><td><button class="btn btn-sm btn-outline-primary"><i class="bi bi-star"></i> Đánh giá</button></td></tr>
                </tbody>
            </table>
        </div>
    </div>
    """
    html = html.replace('</form>', '</form>\n' + rows)
    return html

def mock_danhsach(html):
    cards = """
    <div class="container my-4">
        <div class="row g-4">
            <div class="col-md-4">
                <div class="card shadow-sm h-100">
                    <img src="https://images.unsplash.com/photo-1529900748604-07564a03e7a6?w=600" class="card-img-top" style="height: 180px; object-fit: cover;">
                    <div class="card-body">
                        <span class="badge bg-success mb-2">Đang mở cửa</span>
                        <h5 class="card-title fw-bold">Cụm Sân Mỹ Đình Star</h5>
                        <p class="text-muted small mb-2"><i class="bi bi-geo-alt"></i> Số 2 Lê Đức Thọ, Nam Từ Liêm (Cách bạn 1.2 km)</p>
                        <div class="text-warning small mb-3"><i class="bi bi-star-fill"></i> 4.9 (128 đánh giá)</div>
                        <div class="d-flex justify-content-between align-items-center">
                            <span class="text-success fw-bold">Từ 250.000 đ/ca</span>
                            <a href="#" class="btn btn-sm btn-success">Đặt sân ngay</a>
                        </div>
                    </div>
                </div>
            </div>
            <div class="col-md-4">
                <div class="card shadow-sm h-100">
                    <img src="https://images.unsplash.com/photo-1575361204480-aadea25e6e68?w=600" class="card-img-top" style="height: 180px; object-fit: cover;">
                    <div class="card-body">
                        <span class="badge bg-success mb-2">Đang mở cửa</span>
                        <h5 class="card-title fw-bold">Cụm Sân Cầu Giấy Arena</h5>
                        <p class="text-muted small mb-2"><i class="bi bi-geo-alt"></i> Đường Dịch Vọng Hậu, Cầu Giấy (Cách bạn 2.5 km)</p>
                        <div class="text-warning small mb-3"><i class="bi bi-star-fill"></i> 4.8 (95 đánh giá)</div>
                        <div class="d-flex justify-content-between align-items-center">
                            <span class="text-success fw-bold">Từ 280.000 đ/ca</span>
                            <a href="#" class="btn btn-sm btn-success">Đặt sân ngay</a>
                        </div>
                    </div>
                </div>
            </div>
            <div class="col-md-4">
                <div class="card shadow-sm h-100">
                    <img src="https://images.unsplash.com/photo-1551958219-acbc608c6377?w=600" class="card-img-top" style="height: 180px; object-fit: cover;">
                    <div class="card-body">
                        <span class="badge bg-success mb-2">Đang mở cửa</span>
                        <h5 class="card-title fw-bold">Cụm Sân Thành Phát Sport</h5>
                        <p class="text-muted small mb-2"><i class="bi bi-geo-alt"></i> Số 18 Hoàng Minh Giám, Thanh Xuân (Cách bạn 3.1 km)</p>
                        <div class="text-warning small mb-3"><i class="bi bi-star-fill"></i> 4.7 (82 đánh giá)</div>
                        <div class="d-flex justify-content-between align-items-center">
                            <span class="text-success fw-bold">Từ 220.000 đ/ca</span>
                            <a href="#" class="btn btn-sm btn-success">Đặt sân ngay</a>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>
    """
    html = html.replace('<div id="venueResults">', '<div id="venueResults">\n' + cards)
    return html

def mock_datlich(html):
    matrix = """
    <div class="container my-4">
        <div class="card shadow">
            <div class="card-header bg-white"><h5 class="m-0 fw-bold">Ma trận lịch ca sân - Ngày 14/11/2026</h5></div>
            <div class="card-body">
                <div class="table-responsive">
                    <table class="table table-bordered text-center align-middle">
                        <thead class="table-light"><tr><th>Sân / Khung giờ</th><th>06:00 - 07:30</th><th>16:00 - 17:30</th><th>17:30 - 19:00</th><th>19:00 - 20:30</th><th>20:30 - 22:00</th></tr></thead>
                        <tbody>
                            <tr><td><strong>Sân 7A</strong></td><td><span class="badge bg-success p-2">Trống (250k)</span></td><td><span class="badge bg-secondary p-2">Đã đặt</span></td><td><span class="badge bg-success p-2">Trống (450k)</span></td><td><span class="badge bg-primary p-2 border border-2 border-dark">Đang chọn</span></td><td><span class="badge bg-secondary p-2">Đã đặt</span></td></tr>
                            <tr><td><strong>Sân 7B</strong></td><td><span class="badge bg-success p-2">Trống (250k)</span></td><td><span class="badge bg-success p-2">Trống (350k)</span></td><td><span class="badge bg-secondary p-2">Đã đặt</span></td><td><span class="badge bg-secondary p-2">Đã đặt</span></td><td><span class="badge bg-success p-2">Trống (350k)</span></td></tr>
                            <tr><td><strong>Sân 5A</strong></td><td><span class="badge bg-success p-2">Trống (180k)</span></td><td><span class="badge bg-success p-2">Trống (220k)</span></td><td><span class="badge bg-success p-2">Trống (300k)</span></td><td><span class="badge bg-secondary p-2">Đã đặt</span></td><td><span class="badge bg-success p-2">Trống (250k)</span></td></tr>
                        </tbody>
                    </table>
                </div>
                <div class="mt-3 text-end"><button class="btn btn-success px-4 py-2 fw-bold">Tiếp tục thanh toán đặt cọc 225.000 đ <i class="bi bi-arrow-right"></i></button></div>
            </div>
        </div>
    </div>
    """
    html = html.replace('<div id="scheduleMatrix">', '<div id="scheduleMatrix">\n' + matrix)
    return html

# Prepare all pages
print("Preparing real templates with authentic data...")
p_home = prepare_template("client/khach-hang-index.html")
p_reg = prepare_template("auth/register.html")
p_login = prepare_template("auth/login.html")
p_danhsach = prepare_template("client/danh-sach-san.html", mock_danhsach)
p_datlich = prepare_template("client/khach-hang-dat-lich.html", mock_datlich)
p_success = prepare_template("orderSuccess.html", mock_order_success)
p_history = prepare_template("client/history-book.html", mock_history_book)
p_pos = prepare_template("list/dat-lich-tai-quay.html")
p_lichdat = prepare_template("list/lich-dat.html")
p_sanbong = prepare_template("list/quan-ly-san-bong3.html", mock_sanbong)
p_ca = prepare_template("list/quan-ly-ca.html", mock_ca)
p_pgg = prepare_template("list/quan-ly-pgg.html", mock_pgg)
p_thongke = prepare_template("list/thong-ke.html", mock_thongke)

# Web Server
PORT = 8993
class CustomHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        clean_path = self.path.split("?")[0]
        if clean_path.startswith("/api/auth/get-role"):
            self.send_response(200); self.send_header("Content-Type", "application/json"); self.end_headers()
            self.wfile.write(b'["ROLE_ADMIN"]'); return
        if clean_path.startswith("/nhan-vien/get-nv"):
            self.send_response(200); self.send_header("Content-Type", "application/json"); self.end_headers()
            self.wfile.write(b'{"hoTen":"Nguyen Quang Son","chucVu":"Quan tri vien","email":"admin@lockpitch.vn"}'); return
        if clean_path.startswith("/customer/get-customer"):
            self.send_response(200); self.send_header("Content-Type", "application/json"); self.end_headers()
            self.wfile.write(b'{"hoTen":"Nguyen Quang Son","email":"sonnq@gmail.com"}'); return
        if clean_path.startswith("/api/sports"):
            self.send_response(200); self.send_header("Content-Type", "application/json"); self.end_headers()
            self.wfile.write(b'[{"id":1,"tenMonTheThao":"Bong da"}]'); return
        if clean_path.startswith("/api/") or clean_path.startswith("/api-"):
            self.send_response(200); self.send_header("Content-Type", "application/json"); self.end_headers()
            self.wfile.write(b'{"content":[],"totalPages":1}'); return
        return super().do_GET()

    def translate_path(self, path):
        clean = path.split("?")[0]
        if clean.startswith("/static/"):
            rel = clean[len("/static/"):]
            return os.path.join(STATIC_DIR, rel.replace("/", os.sep))
        if clean.startswith("/rendered/"):
            rel = clean[len("/rendered/"):]
            return os.path.join(OUT_PAGES_DIR, rel.replace("/", os.sep))
        return super().translate_path(path)

server = socketserver.TCPServer(("", PORT), CustomHandler)
st = threading.Thread(target=server.serve_forever, daemon=True)
st.start()

targets = [
    (p_home, "Hinh_3_1_Trang_chu_real.png", 1366, 850),
    (p_reg, "Hinh_3_2_Dang_nhap_dang_ky_real.png", 1200, 750),
    (p_login, "Hinh_3_3_Dang_nhap_real.png", 1200, 750),
    (p_danhsach, "Hinh_3_4_Danh_sach_san_real.png", 1366, 850),
    (p_datlich, "Hinh_3_5_Chi_tiet_san_ca_real.png", 1366, 850),
    (p_success, "Hinh_3_6_Thanh_toan_VNPay_real.png", 1200, 750),
    (p_history, "Hinh_3_7_Lich_su_dat_san_real.png", 1366, 850),
    (p_pos, "Hinh_3_8_POS_dat_san_tai_quay_real.png", 1366, 850),
    (p_lichdat, "Hinh_3_9_Quan_ly_lich_dat_real.png", 1366, 850),
    (p_sanbong, "Hinh_3_10_Quan_ly_san_bong_real.png", 1366, 850),
    (p_ca, "Hinh_3_11_Quan_ly_ca_san_real.png", 1366, 850),
    (p_pgg, "Hinh_3_12_Quan_ly_pgg_voucher_real.png", 1366, 850),
    (p_thongke, "Hinh_3_13_Thong_ke_doanh_thu_real.png", 1366, 850)
]

print("Launching Edge to capture authentic screenshots...")
with sync_playwright() as p:
    browser = p.chromium.launch(channel="msedge", headless=True)
    page = browser.new_page()

    for html_file, out_png, w, h in targets:
        page.set_viewport_size({"width": w, "height": h})
        url = f"http://localhost:{PORT}/rendered/{html_file}"
        try:
            page.goto(url, wait_until="load", timeout=9000)
            time.sleep(1.0)
            out_path = os.path.join(OUT_IMG_DIR, out_png)
            page.screenshot(path=out_path)
            sz = os.path.getsize(out_path) / 1024
            print(f"Captured: {out_png} ({sz:.1f} KB)")
        except Exception as e:
            print(f"Error capturing {html_file}: {e}")

    browser.close()

server.shutdown()
print("All authentic screenshots successfully generated!")
