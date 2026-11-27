import os
import time
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(channel="msedge", headless=True)
    page = browser.new_page(viewport={"width": 1400, "height": 900})
    
    console_logs = []
    page.on("console", lambda msg: console_logs.append(f"[{msg.type}] {msg.text}"))
    page.on("pageerror", lambda err: console_logs.append(f"[ERROR] {err}"))
    
    print("Navigating to http://localhost:8080/khach-hang/dat-san...")
    page.goto("http://localhost:8080/khach-hang/dat-san", wait_until="networkidle", timeout=15000)
    
    time.sleep(2) # Give a moment for asynchronous DOM updates
    
    # Take screenshot of the full booking area
    screenshot_path = "scratch/new_booking_ui.png"
    page.screenshot(path=screenshot_path, full_page=False)
    print(f"Screenshot saved to {screenshot_path}")
    
    # Also take full page screenshot
    full_path = "scratch/new_booking_ui_full.png"
    page.screenshot(path=full_path, full_page=True)
    print(f"Full page screenshot saved to {full_path}")
    
    browser.close()

print("\nConsole logs during page render:")
for log in console_logs[-20:]:
    print(log)
