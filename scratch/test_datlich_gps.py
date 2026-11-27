from playwright.sync_api import sync_playwright
import time

with sync_playwright() as p:
    browser = p.chromium.launch(channel="msedge", headless=True)
    page = browser.new_page(viewport={"width": 1400, "height": 900})
    
    print("Navigating to http://localhost:8080/khach-hang/dat-san...")
    page.goto("http://localhost:8080/khach-hang/dat-san", wait_until="networkidle")
    time.sleep(2)
    
    gps_btn = page.query_selector("button:has-text('Định vị GPS')")
    print(f"Dat-lich GPS button found: {gps_btn is not None}")
    if gps_btn:
        print("Clicking Dat-lich GPS button...")
        gps_btn.click()
        time.sleep(1)
        
        swal = page.query_selector(".swal2-popup")
        print(f"SweetAlert dialog appeared on Dat-lich: {swal is not None}")
        if swal:
            title = page.query_selector(".swal2-title")
            print(f"  Title: {title.inner_text() if title else ''}")
            page.screenshot(path="scratch/datlich_gps_confirm.png")
            print("Saved datlich_gps_confirm.png")
            
    browser.close()
