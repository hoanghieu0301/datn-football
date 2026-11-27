import os, json, time
import http.server
import socketserver
import threading
from playwright.sync_api import sync_playwright

WORKSPACE_ROOT = os.path.abspath(".")
STATIC_DIR = os.path.join(WORKSPACE_ROOT, "src", "main", "resources", "static")
OUT_PAGES_DIR = os.path.join(WORKSPACE_ROOT, "scratch", "real_rendered_pages")

PORT = 8994
class CustomHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        # Mock APIs
        if self.path.startswith("/api/auth/get-role"):
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(b'["ROLE_ADMIN"]')
            return
        if self.path.startswith("/nhan-vien/get-nv"):
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(b'{"hoTen":"Nguyen Quang Son","chucVu":"Quan tri vien","email":"admin@lockpitch.vn"}')
            return
        if self.path.startswith("/customer/get-customer"):
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(b'{"hoTen":"Nguyen Quang Son","email":"sonnq@gmail.com"}')
            return
        if self.path.startswith("/api/sports"):
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(b'[{"id":1,"tenMonTheThao":"Bong da"}]')
            return
        if self.path.startswith("/api-phieu-giam-gia") or self.path.startswith("/api/"):
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(b'{"content":[],"totalPages":1}')
            return
        return super().do_GET()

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

with sync_playwright() as p:
    browser = p.chromium.launch(channel="msedge", headless=True)
    page = browser.new_page(viewport={"width": 1366, "height": 850})

    url = f"http://localhost:{PORT}/rendered/quan-ly-san-bong3.html"
    print("Navigating to:", url)
    page.goto(url, wait_until="networkidle")
    time.sleep(1.5)
    page.screenshot(path="scratch/real_rendered_pages/test_sanbong_success.png")
    sz = os.path.getsize("scratch/real_rendered_pages/test_sanbong_success.png") / 1024
    print(f"Captured! Size: {sz:.1f} KB")

    browser.close()

server.shutdown()
