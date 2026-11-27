from playwright.sync_api import sync_playwright
import time

with sync_playwright() as p:
    browser = p.chromium.launch(channel="msedge", headless=True)
    page = browser.new_page(viewport={"width": 1400, "height": 900})
    page.goto("http://localhost:8080/khach-hang/dat-san", wait_until="networkidle")
    time.sleep(2)
    
    # Check date chips count
    date_chips = page.query_selector_all(".date-chip-item")
    print(f"Date chips rendered: {len(date_chips)}")
    for i, chip in enumerate(date_chips[:5]):
        print(f"  Day {i+1}: {chip.inner_text().replace(chr(10), ' ')}")
        
    # Check ca slot chips
    ca_chips = page.query_selector_all(".ca-slot-chip")
    print(f"Ca slot chips rendered: {len(ca_chips)}")
    for i, chip in enumerate(ca_chips[:5]):
        print(f"  Ca {i+1}: {chip.inner_text().replace(chr(10), ' ')}")
        
    # Check pitch cards
    pitch_cards = page.query_selector_all(".pitch-card-box")
    print(f"Pitch cards rendered: {len(pitch_cards)}")
    for i, card in enumerate(pitch_cards[:4]):
        title = card.query_selector("h6")
        price = card.query_selector(".fs-5")
        btn = card.query_selector("button")
        print(f"  Card {i+1}: Title='{title.inner_text() if title else ''}', Price='{price.inner_text() if price else ''}', Btn='{btn.inner_text() if btn else ''}'")
        
    # Check stats badge
    stats = page.query_selector("#slotStatsBadge")
    print(f"Stats badge: {stats.inner_text() if stats else 'None'}")
    
    # Check booking info bar
    info = page.query_selector("#bookingInfo")
    print(f"Booking info bar: {info.inner_text() if info else 'None'}")
    
    # Test clicking a date chip (e.g. Day 4)
    if len(date_chips) > 3:
        print("\nTesting click on Day 4...")
        date_chips[3].click()
        time.sleep(1.5)
        print("After clicking Day 4:")
        new_cards = page.query_selector_all(".pitch-card-box")
        print(f"Pitch cards rendered: {len(new_cards)}")
        for i, card in enumerate(new_cards[:3]):
            title = card.query_selector("h6")
            price = card.query_selector(".fs-5")
            print(f"  Card {i+1}: Title='{title.inner_text() if title else ''}', Price='{price.inner_text() if price else ''}'")

    # Test clicking a slot button
    action_btns = page.query_selector_all(".slot-action-btn")
    print(f"\nSelectable action buttons: {len(action_btns)}")
    if len(action_btns) > 0:
        print("Clicking first slot button...")
        action_btns[0].click()
        time.sleep(0.5)
        info_after = page.query_selector("#bookingInfo")
        print(f"Booking info after selecting: {info_after.inner_text() if info_after else ''}")
        
        # Take screenshot of selected state
        page.screenshot(path="scratch/selected_slot_state.png")
        print("Screenshot saved to scratch/selected_slot_state.png")

    browser.close()
