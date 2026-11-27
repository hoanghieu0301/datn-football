from playwright.sync_api import sync_playwright
import time

with sync_playwright() as p:
    browser = p.chromium.launch(channel="msedge", headless=True)
    page = browser.new_page(viewport={"width": 1400, "height": 950})
    page.goto("http://localhost:8080/khach-hang/dat-san", wait_until="networkidle")
    time.sleep(2)
    
    # 1. Test clicking a specific Ca chip (e.g. Ca 2: 07:00 - 08:00)
    ca_chips = page.query_selector_all(".ca-slot-chip")
    print(f"Total Ca chips: {len(ca_chips)}")
    if len(ca_chips) > 1:
        print(f"Clicking Ca chip: {ca_chips[1].inner_text().replace(chr(10), ' ')}")
        ca_chips[1].click()
        time.sleep(1.5)
        
        cards = page.query_selector_all(".pitch-card-box")
        print(f"Pitches matching this Ca: {len(cards)}")
        for i, card in enumerate(cards):
            title = card.query_selector("h6")
            badge = card.query_selector(".badge.bg-success-subtle")
            price = card.query_selector(".fs-5")
            print(f"  Match {i+1}: {title.inner_text() if title else ''} | {badge.inner_text() if badge else ''} | {price.inner_text() if price else ''}")
            
        page.screenshot(path="scratch/mode_by_slot_filtered.png")
        print("Saved mode_by_slot_filtered.png")

    # 2. Test switching to "Theo sân" mode
    btn_by_pitch = page.query_selector("#btnModeByPitch")
    if btn_by_pitch:
        print("\nSwitching to Mode: Theo sân...")
        btn_by_pitch.click()
        time.sleep(2)
        
        pitch_boxes = page.query_selector_all(".pitch-card-box")
        print(f"Courts rendered in Theo sân mode: {len(pitch_boxes)}")
        for i, pb in enumerate(pitch_boxes[:3]):
            title = pb.query_selector("h6")
            pills = pb.query_selector_all(".court-slot-pill")
            print(f"  Court {i+1}: {title.inner_text() if title else ''} has {len(pills)} ca slots")
            
        page.screenshot(path="scratch/mode_by_pitch.png")
        print("Saved mode_by_pitch.png")

    browser.close()
