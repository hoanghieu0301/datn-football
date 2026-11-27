from playwright.sync_api import sync_playwright
import time

with sync_playwright() as p:
    browser = p.chromium.launch(channel="msedge", headless=True)
    page = browser.new_page(viewport={"width": 1400, "height": 900})
    
    logs = []
    page.on("console", lambda m: logs.append(f"[{m.type}] {m.text}"))
    page.on("pageerror", lambda e: logs.append(f"[ERR] {e}"))
    
    print("Navigating to http://localhost:8080/khach-hang/trang-chu...")
    page.goto("http://localhost:8080/khach-hang/trang-chu", wait_until="networkidle")
    time.sleep(2)
    
    # 1. Inspect search card width and form layout
    card = page.query_selector(".hero-search-card")
    card_box = card.bounding_box() if card else None
    print(f"Hero search card box: {card_box}")
    
    prov_select = page.query_selector("#heroProvinceSelect")
    prov_box = prov_select.bounding_box() if prov_select else None
    print(f"Province select box: {prov_box}, value='{prov_select.input_value() if prov_select else ''}'")
    
    ward_select = page.query_selector("#heroWardSelect")
    ward_box = ward_select.bounding_box() if ward_select else None
    print(f"Ward select box: {ward_box}, value='{ward_select.input_value() if ward_select else ''}'")
    
    # Check venues count loaded on initial page load
    venue_cards = page.query_selector_all(".venue-card")
    print(f"Venues loaded on initial load: {len(venue_cards)}")
    for i, v in enumerate(venue_cards[:4]):
        title = v.query_selector("h6")
        print(f"  Venue {i+1}: {title.inner_text() if title else ''}")
        
    # Take screenshot of the hero section
    hero = page.query_selector(".portal-hero")
    if hero:
        hero.screenshot(path="scratch/hero_wide_form.png")
        print("Hero section screenshot saved to scratch/hero_wide_form.png")
        
    # Take cropped screenshot of the search card specifically
    if card:
        card.screenshot(path="scratch/hero_search_card_cropped.png")
        print("Search card screenshot saved to scratch/hero_search_card_cropped.png")
        
    print("\nConsole logs:")
    for l in logs[-10:]:
        print(l)
        
    browser.close()
