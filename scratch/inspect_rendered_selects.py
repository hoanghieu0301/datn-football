from playwright.sync_api import sync_playwright
import time

with sync_playwright() as p:
    browser = p.chromium.launch(channel="msedge", headless=True)
    page = browser.new_page(viewport={"width": 1400, "height": 900})
    page.goto("http://localhost:8080/khach-hang/trang-chu", wait_until="networkidle")
    time.sleep(2)
    
    # Check select elements text
    prov_text = page.evaluate("() => document.getElementById('heroProvinceSelect').selectedOptions[0].text")
    ward_text = page.evaluate("() => document.getElementById('heroWardSelect').selectedOptions[0].text")
    print(f"Selected Province text: '{prov_text}'")
    print(f"Selected Ward text: '{ward_text}'")
    
    # Check scrollWidth vs clientWidth to ensure no truncation
    prov_truncated = page.evaluate("() => { const el = document.getElementById('heroProvinceSelect'); return el.scrollWidth > el.clientWidth; }")
    ward_truncated = page.evaluate("() => { const el = document.getElementById('heroWardSelect'); return el.scrollWidth > el.clientWidth; }")
    print(f"Province select text truncated? {prov_truncated}")
    print(f"Ward select text truncated? {ward_truncated}")

    browser.close()
