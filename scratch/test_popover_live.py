from playwright.sync_api import sync_playwright
import time

with sync_playwright() as p:
    browser = p.chromium.launch(channel="msedge", headless=True)
    page = browser.new_page(viewport={"width": 1400, "height": 900})
    
    logs = []
    page.on("console", lambda m: logs.append(f"[{m.type}] {m.text}"))
    page.on("pageerror", lambda e: logs.append(f"[ERR] {e}"))
    
    page.goto("http://localhost:8080/khach-hang/trang-chu", wait_until="networkidle")
    time.sleep(2)
    
    # 1. Screenshot of the clean, spacious 3-field search bar
    hero = page.query_selector(".portal-hero")
    if hero:
        hero.screenshot(path="scratch/hero_clean_3fields.png")
        print("Saved scratch/hero_clean_3fields.png")
        
    loc_input = page.query_selector("#heroLocationDisplay")
    print(f"Location input found: {loc_input is not None}, val='{loc_input.input_value() if loc_input else ''}'")
    
    # 2. Click to open popover
    print("Clicking location input to open popover...")
    loc_input.click()
    time.sleep(1)
    
    popover = page.query_selector("#locationPopoverPanel")
    is_visible = popover.is_visible() if popover else False
    print(f"Popover visible: {is_visible}")
    
    # Check province options in popover
    prov_opts = page.query_selector_all("#popoverProvinceSelect option")
    print(f"Popover province options: {len(prov_opts)}")
    
    # Check ward count in popover
    ward_items = page.query_selector_all(".popover-ward-item")
    print(f"Popover ward items rendered: {len(ward_items)}")
    for item in ward_items[:4]:
        print(" ", item.inner_text().replace(chr(10), ' '))
        
    # Take screenshot of open popover
    if hero:
        hero.screenshot(path="scratch/hero_popover_open.png")
        print("Saved scratch/hero_popover_open.png")
        
    # 3. Select a ward from popover
    if len(ward_items) > 2:
        target_ward = ward_items[2]
        print(f"Clicking ward: {target_ward.inner_text().replace(chr(10), ' ')}")
        target_ward.click()
        time.sleep(1)
        
        print(f"Location input after selecting ward: '{loc_input.input_value()}'")
        if hero:
            hero.screenshot(path="scratch/hero_ward_selected.png")
            print("Saved scratch/hero_ward_selected.png")
            
    print("\nConsole logs:")
    for l in logs[-10:]:
        print(l)
        
    browser.close()
