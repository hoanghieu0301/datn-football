import os, time
import http.server
import socketserver
import threading
from playwright.sync_api import sync_playwright

WORKSPACE_ROOT = os.path.abspath(".")
PORT = 8999

class CustomHandler(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, path):
        # map /static/ to src/main/resources/static/
        if path.startswith("/static/"):
            rel = path[len("/static/"):]
            return os.path.join(WORKSPACE_ROOT, "src", "main", "resources", "static", rel.replace("/", os.sep))
        if path.startswith("/rendered/"):
            rel = path[len("/rendered/"):]
            return os.path.join(WORKSPACE_ROOT, "scratch", "real_rendered_pages", rel.replace("/", os.sep))
        return super().translate_path(path)

server = socketserver.TCPServer(("", PORT), CustomHandler)
server_thread = threading.Thread(target=server.serve_forever, daemon=True)
server_thread.start()
print(f"HTTP server started at http://localhost:{PORT}")

with sync_playwright() as p:
    browser = p.chromium.launch(channel="msedge", headless=True)
    page = browser.new_page(viewport={"width": 1366, "height": 850})

    # Test 1: khach-hang-index
    url1 = f"http://localhost:{PORT}/rendered/khach-hang-index.html"
    print("Navigating to:", url1)
    page.goto(url1, wait_until="networkidle")
    time.sleep(1)
    page.screenshot(path="scratch/real_rendered_pages/test_home.png")
    print("Saved test_home.png")

    # Test 2: quan-ly-san-bong3
    url2 = f"http://localhost:{PORT}/rendered/quan-ly-san-bong3.html"
    print("Navigating to:", url2)
    page.goto(url2, wait_until="networkidle")
    time.sleep(1)
    page.screenshot(path="scratch/real_rendered_pages/test_admin_san.png")
    print("Saved test_admin_san.png")

    browser.close()

server.shutdown()
print("All done!")
