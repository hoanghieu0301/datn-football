from playwright.sync_api import sync_playwright
import time

with sync_playwright() as p:
    browser = p.chromium.launch(channel="msedge", headless=True)
    page = browser.new_page(viewport={"width": 1400, "height": 900})
    
    console_logs = []
    page.on("console", lambda msg: console_logs.append(f"[{msg.type}] {msg.text}"))
    page.on("pageerror", lambda err: console_logs.append(f"[ERROR] {err}"))
    
    print("Navigating to http://localhost:8080/khach-hang/trang-chu...")
    page.goto("http://localhost:8080/khach-hang/trang-chu", wait_until="networkidle", timeout=15000)
    time.sleep(2)
    
    # Check Province options
    prov_select = page.query_selector("#heroProvinceSelect")
    prov_options = prov_select.query_selector_all("option") if prov_select else []
    print(f"Province select found: {prov_select is not None}, options count: {len(prov_options)}")
    for opt in prov_options[:5]:
        print(f"  Province: {opt.inner_text()}")
        
    # Check Ward options
    ward_select = page.query_selector("#heroWardSelect")
    ward_options = ward_select.query_selector_all("option") if ward_select else []
    print(f"Ward select found: {ward_select is not None}, options count: {len(ward_options)}")
    for opt in ward_options[:5]:
        print(f"  Ward: {opt.inner_text()}")

    # Screenshot of the search bar
    hero_card = page.query_selector(".portal-hero")
    if hero_card:
        hero_card.screenshot(path="scratch/hero_search_updated.png")
        print("Hero section screenshot saved to scratch/hero_search_updated.png")

    # Test clicking "Định vị GPS" button
    gps_btn = page.query_selector("#btnGpsAction")
    print(f"GPS button found: {gps_btn is not None}")
    if gps_btn:
        print("Clicking GPS button to verify confirmation prompt...")
        gps_btn.click()
        time.sleep(1)
        
        swal = page.query_selector(".swal2-popup")
        print(f"SweetAlert dialog appeared: {swal is not None}")
        if swal:
            title = page.query_selector(".swal2-title")
            content = page.query_selector(".swal2-html-container")
            confirm_btn = page.query_selector(".swal2-confirm")
            cancel_btn = page.query_selector(".swal2-cancel")
            print(f"  Title: {title.inner_text() if title else ''}")
            print(f"  Content: {content.inner_text() if content else ''}")
            print(f"  Confirm button: {confirm_btn.inner_text() if confirm_btn else ''}")
            print(f"  Cancel button: {cancel_btn.inner_text() if cancel_btn else ''}")
            
            # Take screenshot of the confirmation dialog
            page.screenshot(path="scratch/gps_confirm_modal.png")
            print("Confirmation modal screenshot saved to scratch/gps_confirm_modal.png")

    browser.close()

print("\nConsole logs:")
for log in console_logs[-15:]:
    print(log)
