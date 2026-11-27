from playwright.sync_api import sync_playwright
import time

with sync_playwright() as p:
    browser = p.chromium.launch(channel='msedge', headless=True)
    page = browser.new_page(viewport={'width': 1366, 'height': 800})
    
    url = 'https://datlich.alobo.vn/tuong_anh'
    print(f"Navigating to {url} ...")
    page.goto(url, wait_until='networkidle', timeout=60000)
    print("Network idle! Waiting 6s for Flutter canvas to render...")
    time.sleep(6)
    
    page.screenshot(path='scratch/alobo_branch_tuong_anh.png', full_page=True)
    print("Screenshot saved to scratch/alobo_branch_tuong_anh.png")
    
    browser.close()
