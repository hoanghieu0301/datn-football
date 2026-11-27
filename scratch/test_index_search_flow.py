from playwright.sync_api import sync_playwright
import time

with sync_playwright() as p:
    browser = p.chromium.launch(channel="msedge", headless=True)
    page = browser.new_page(viewport={"width": 1400, "height": 900})
    
    page.goto("http://localhost:8080/khach-hang/trang-chu", wait_until="networkidle")
    time.sleep(2)
    
    print("Selecting Province = Hà Nội (code 1)...")
    page.select_option("#heroProvinceSelect", value="1")
    time.sleep(1)
    
    ward_options = page.query_selector_all("#heroWardSelect option")
    print(f"Ward options loaded: {len(ward_options)}")
    
    # Select first real ward (option index 1)
    if len(ward_options) > 1:
        first_ward_val = ward_options[1].get_attribute("value")
        first_ward_text = ward_options[1].inner_text()
        print(f"Selecting Ward: {first_ward_text} (value={first_ward_val})")
        page.select_option("#heroWardSelect", value=first_ward_val)
        time.sleep(0.5)
        
    area_name = page.query_selector("#currentAreaName")
    print(f"Area name display: {area_name.inner_text() if area_name else ''}")
    
    # Take screenshot of the populated search bar
    hero = page.query_selector(".portal-hero")
    if hero:
        hero.screenshot(path="scratch/hero_search_populated.png")
        print("Saved scratch/hero_search_populated.png")
        
    # Click search button
    print("Clicking Search button...")
    page.click("#btnHeroSearch")
    time.sleep(2)
    
    print(f"Redirected URL: {page.url}")
    page.screenshot(path="scratch/after_search_redirect.png")
    print("Saved scratch/after_search_redirect.png")
    
    browser.close()
