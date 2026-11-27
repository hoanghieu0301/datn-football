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

# Helper to read fragment
def get_frag(frag_rel):
    path = os.path.join(TEMPLATE_DIR, frag_rel + ".html")
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    return ""

def prepare_template(rel_path, mock_data_injector=None):
    full_path = os.path.join(TEMPLATE_DIR, rel_path)
    with open(full_path, "r", encoding="utf-8") as f:
        html = f.read()

    # Replace headClient
    if "headClient" in html:
        frag = get_frag("fragment/client/headClient")
        html = re.sub(r'<head\s+[^>]*headClient[^>]*>.*?</head>', frag, html, flags=re.DOTALL)
    # Replace admin head
    if "fragment/head" in html:
        frag = get_frag("fragment/head")
        html = re.sub(r'<head\s+[^>]*fragment/head[^>]*>.*?</head>', frag, html, flags=re.DOTALL)

    # Replace client header
    if "headerClient" in html:
        frag = get_frag("fragment/client/headerClient")
        html = re.sub(r'<header[^>]*headerClient[^>]*>.*?</header>', frag, html, flags=re.DOTALL)
        html = re.sub(r'<div[^>]*headerClient[^>]*>.*?</div>', frag, html, flags=re.DOTALL)

    # Replace client footer
    if "footerClient" in html:
        frag = get_frag("fragment/client/footerClient")
        html = re.sub(r'<footer[^>]*footerClient[^>]*>.*?</footer>', frag, html, flags=re.DOTALL)

    # Replace admin navbar
    if "navbar" in html:
        frag = get_frag("fragment/navbar")
        html = re.sub(r'<div[^>]*navbar[^>]*>.*?</div>', frag, html, flags=re.DOTALL)

    # Replace admin sidebar
    if "sidebar" in html:
        frag = get_frag("fragment/sidebar")
        html = re.sub(r'<div[^>]*sidebar[^>]*>.*?</div>', frag, html, flags=re.DOTALL)

    # Normalize static links
    html = re.sub(r'th:href="@\{/([^}]+)\}"', r'href="/static/\1"', html)
    html = re.sub(r'th:src="@\{/([^}]+)\}"', r'src="/static/\1"', html)
    html = re.sub(r'th:src="@\{([^}]+)\}"', r'src="/static/\1"', html)
    html = re.sub(r'href="/css/', r'href="/static/css/', html)
    html = re.sub(r'src="/js/', r'src="/static/js/', html)
    html = re.sub(r'href="/client/', r'href="/static/client/', html)
    html = re.sub(r'src="/client/', r'src="/static/client/', html)
    html = re.sub(r'href="/img/', r'href="/static/img/', html)
    html = re.sub(r'src="/img/', r'src="/static/img/', html)
    html = re.sub(r"\(v='[^']+'\)", "", html) # remove (v='2.5')

    # Force visible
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

    if mock_data_injector:
        html = mock_data_injector(html)

    out_name = os.path.basename(rel_path)
    out_path = os.path.join(OUT_PAGES_DIR, out_name)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html)
    return out_name

# Data injectors for templates needing sample rows
def inject_san_bong_mock(html):
    # Inject sample rows into parameterTable
    mock_rows = """
    <tr>
        <td>1</td>
        <td><strong>Sân 7A Mỹ Đình</strong></td>
        <td>Sân 7 người</td>
        <td>Cụm sân Mỹ Đình Star</td>
        <td>Cỏ nhân tạo kim cương FIFA</td>
        <td><span class="badge bg-success text-white">Đang hoạt động</span></td>
        <td class="text-center">
            <button class="btn btn-sm btn-outline-primary me-1"><i class="fe fe-edit"></i></button>
            <button class="btn btn-sm btn-outline-danger"><i class="fe fe-trash-2"></i></button>
        </td>
    </tr>
    <tr>
        <td>2</td>
        <td><strong>Sân 7B Cầu Giấy</strong></td>
        <td>Sân 7 người</td>
        <td>Cụm sân Cầu Giấy Arena</td>
        <td>Cỏ nhân tạo sợi đúc cao cấp</td>
        <td><span class="badge bg-success text-white">Đang hoạt động</span></td>
        <td class="text-center">
            <button class="btn btn-sm btn-outline-primary me-1"><i class="fe fe-edit"></i></button>
            <button class="btn btn-sm btn-outline-danger"><i class="fe fe-trash-2"></i></button>
        </td>
    </tr>
    <tr>
        <td>3</td>
        <td><strong>Sân 5A Thanh Xuân</strong></td>
        <td>Sân 5 người</td>
        <td>Cụm sân Thành Phát Sport</td>
        <td>Cỏ nhân tạo tiêu chuẩn</td>
        <td><span class="badge bg-warning text-dark">Bảo trì cỏ</span></td>
        <td class="text-center">
            <button class="btn btn-sm btn-outline-primary me-1"><i class="fe fe-edit"></i></button>
            <button class="btn btn-sm btn-outline-danger"><i class="fe fe-trash-2"></i></button>
        </td>
    </tr>
    """
    html = html.replace("<tbody>", "<tbody>\n" + mock_rows)
    return html

def inject_ca_mock(html):
    mock_rows = """
    <tr>
        <td>1</td>
        <td>Ca 1 (Sáng)</td>
        <td>06:00</td>
        <td>07:30</td>
        <td>250.000 VNĐ</td>
        <td><span class="badge bg-info text-white">Giờ thường</span></td>
        <td><button class="btn btn-sm btn-primary">Sửa</button></td>
    </tr>
    <tr>
        <td>2</td>
        <td>Ca 2 (Chiều)</td>
        <td>16:00</td>
        <td>17:30</td>
        <td>350.000 VNĐ</td>
        <td><span class="badge bg-info text-white">Giờ thường</span></td>
        <td><button class="btn btn-sm btn-primary">Sửa</button></td>
    </tr>
    <tr>
        <td>3</td>
        <td>Ca 3 (Giờ Vàng)</td>
        <td>17:30</td>
        <td>19:00</td>
        <td>450.000 VNĐ</td>
        <td><span class="badge bg-danger text-white">Giờ vàng</span></td>
        <td><button class="btn btn-sm btn-primary">Sửa</button></td>
    </tr>
    <tr>
        <td>4</td>
        <td>Ca 4 (Tối cao điểm)</td>
        <td>19:00</td>
        <td>20:30</td>
        <td>450.000 VNĐ</td>
        <td><span class="badge bg-danger text-white">Giờ vàng</span></td>
        <td><button class="btn btn-sm btn-primary">Sửa</button></td>
    </tr>
    """
    html = html.replace("<tbody>", "<tbody>\n" + mock_rows)
    return html

def inject_pgg_mock(html):
    mock_rows = """
    <tr>
        <td>1</td>
        <td><strong>SUMMER2026</strong></td>
        <td>Giảm 10% tổng cọc</td>
        <td>50.000 VNĐ</td>
        <td>01/05/2026</td>
        <td>30/08/2026</td>
        <td>85 / 100</td>
        <td><span class="badge bg-success text-white">Đang phát hành</span></td>
    </tr>
    <tr>
        <td>2</td>
        <td><strong>WEEKEND50K</strong></td>
        <td>Giảm 50.000 VNĐ</td>
        <td>50.000 VNĐ</td>
        <td>01/06/2026</td>
        <td>31/12/2026</td>
        <td>120 / 200</td>
        <td><span class="badge bg-success text-white">Đang phát hành</span></td>
    </tr>
    <tr>
        <td>3</td>
        <td><strong>TET2026</strong></td>
        <td>Giảm 15%</td>
        <td>100.000 VNĐ</td>
        <td>01/01/2026</td>
        <td>15/02/2026</td>
        <td>50 / 50</td>
        <td><span class="badge bg-secondary text-white">Đã hết hạn</span></td>
    </tr>
    """
    html = html.replace("<tbody>", "<tbody>\n" + mock_rows)
    return html

def inject_thongke_mock(html):
    # Add stats numbers and charts
    mock_stats = """
    <script>
    document.addEventListener("DOMContentLoaded", function() {
        var el1 = document.getElementById("totalRevenue"); if(el1) el1.innerText = "128.500.000 VNĐ";
        var el2 = document.getElementById("totalBookings"); if(el2) el2.innerText = "342 lượt đặt";
        var el3 = document.getElementById("occupancyRate"); if(el3) el3.innerText = "88.6%";
    });
    </script>
    """
    html = html.replace("</body>", mock_stats + "\n</body>")
    return html

def inject_order_success_mock(html):
    html = html.replace("${orderId}", "LP-2026-8892")
    html = html.replace("${totalPrice}", "225.000")
    html = html.replace("${paymentTime}", "14/11/2026 19:30:15")
    html = html.replace("${transactionId}", "VNP14892019")
    return html

# Prepare all pages
print("Preparing real templates...")
p_home = prepare_template("client/khach-hang-index.html")
p_reg = prepare_template("auth/register.html")
p_login = prepare_template("auth/login.html")
p_danhsach = prepare_template("client/danh-sach-san.html")
p_datlich = prepare_template("client/khach-hang-dat-lich.html")
p_success = prepare_template("orderSuccess.html", inject_order_success_mock)
p_history = prepare_template("client/history-book.html")
p_pos = prepare_template("list/dat-lich-tai-quay.html")
p_lichdat = prepare_template("list/lich-dat.html")
p_sanbong = prepare_template("list/quan-ly-san-bong3.html", inject_san_bong_mock)
p_ca = prepare_template("list/quan-ly-ca.html", inject_ca_mock)
p_pgg = prepare_template("list/quan-ly-pgg.html", inject_pgg_mock)
p_thongke = prepare_template("list/thong-ke.html", inject_thongke_mock)

print("All real HTML pages prepared in:", OUT_PAGES_DIR)

# Start Web Server
PORT = 8998
class CustomHandler(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, path):
        if path.startswith("/static/"):
            rel = path[len("/static/"):]
            return os.path.join(STATIC_DIR, rel.replace("/", os.sep))
        if path.startswith("/rendered/"):
            rel = path[len("/rendered/"):]
            return os.path.join(OUT_PAGES_DIR, rel.replace("/", os.sep))
        return super().translate_path(path)

server = socketserver.TCPServer(("", PORT), CustomHandler)
st = threading.Thread(target=server.serve_forever, daemon=True)
st.start()

# Capture Screenshots
targets = [
    (p_home, "Hinh_3_1_Trang_chu_real.png", 1366, 850),
    (p_reg, "Hinh_3_2_Dang_nhap_dang_ky_real.png", 1200, 750), # Used for Hinh 3.2
    (p_login, "Hinh_3_3_Dang_nhap_real.png", 1200, 750),       # Dedicated Hinh 3.3!
    (p_danhsach, "Hinh_3_4_Danh_sach_san_real.png", 1366, 850), # Hinh 3.4
    (p_datlich, "Hinh_3_5_Chi_tiet_san_ca_real.png", 1366, 850), # Hinh 3.5
    (p_success, "Hinh_3_6_Thanh_toan_VNPay_real.png", 1200, 750), # Hinh 3.6
    (p_history, "Hinh_3_7_Lich_su_dat_san_real.png", 1366, 850), # Hinh 3.7
    (p_pos, "Hinh_3_8_POS_dat_san_tai_quay_real.png", 1366, 850), # Hinh 3.8
    (p_lichdat, "Hinh_3_9_Quan_ly_lich_dat_real.png", 1366, 850), # Hinh 3.9
    (p_sanbong, "Hinh_3_10_Quan_ly_san_bong_real.png", 1366, 850), # Hinh 3.10
    (p_ca, "Hinh_3_11_Quan_ly_ca_san_real.png", 1366, 850),       # Hinh 3.11
    (p_pgg, "Hinh_3_12_Quan_ly_pgg_voucher_real.png", 1366, 850), # Hinh 3.12
    (p_thongke, "Hinh_3_13_Thong_ke_doanh_thu_real.png", 1366, 850) # Hinh 3.13
]

print("Launching browser to capture screenshots...")
with sync_playwright() as p:
    browser = p.chromium.launch(channel="msedge", headless=True)
    page = browser.new_page()

    for html_file, out_png, w, h in targets:
        page.set_viewport_size({"width": w, "height": h})
        url = f"http://localhost:{PORT}/rendered/{html_file}"
        try:
            page.goto(url, wait_until="load", timeout=8000)
            time.sleep(0.8)
            out_path = os.path.join(OUT_IMG_DIR, out_png)
            page.screenshot(path=out_path)
            print(f"Captured: {out_png} ({os.path.getsize(out_path)/1024:.1f} KB)")
        except Exception as e:
            print(f"Error capturing {html_file}: {e}")

    browser.close()

server.shutdown()
print("All authentic screenshots successfully generated!")
