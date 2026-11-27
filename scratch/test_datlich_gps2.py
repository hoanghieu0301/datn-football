from playwright.sync_api import sync_playwright
import time

with sync_playwright() as p:
    browser = p.chromium.launch(channel="msedge", headless=True)
    page = browser.new_page(viewport={"width": 1400, "height": 900})
    
    logs = []
    page.on("console", lambda m: logs.append(f"[{m.type}] {m.text}"))
    page.on("pageerror", lambda e: logs.append(f"[ERR] {e}"))
    
    page.goto("http://localhost:8080/khach-hang/dat-san", wait_until="networkidle")
    time.sleep(2)
    
    btn = page.query_selector("#gpsButtonLabel")
    print("Found #gpsButtonLabel:", btn is not None)
    if btn:
        parent = btn.evaluate_handle("el => el.closest('button')")
        print("Clicking parent button...")
        parent.click()
        time.sleep(1)
        
        swal = page.query_selector(".swal2-popup")
        print("Swal popup:", swal is not None)
        if swal:
            title = page.query_selector(".swal2-title")
            print("Swal title:", title.inner_text() if title else '')
            page.screenshot(path="scratch/datlich_gps_confirm.png")
            print("Saved datlich_gps_confirm.png")
            
    print("Console logs:")
    for l in logs[-10:]:
        print(l)
    browser.close()
