import time
from playwright.sync_api import sync_playwright

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, channel="chrome")
        context = browser.new_context(viewport={"width": 1400, "height": 900})
        page = context.new_page()

        # Login
        page.goto("http://localhost:8080/login")
        page.fill("#username", "truongvmph39949@gmail.com")
        page.fill("#password", "123456")
        page.click("button[type='submit']")
        page.wait_for_timeout(2000)

        # Navigate to /list-san-ca
        page.goto("http://localhost:8080/list-san-ca", wait_until="networkidle")
        page.wait_for_timeout(1000)

        # Click dropdown "Chọn loại sân"
        page.click("#actionMenuButton1")
        page.wait_for_timeout(500)
        page.screenshot(path="C:/Users/hoang/.gemini/antigravity/brain/d02250d8-a4de-4b66-839e-f2f984144444/dropdown_fixed_opened.png")
        print("Saved dropdown_fixed_opened.png")

        # Click "Sân 7"
        page.click("#loaiSanDropdown a:has-text('Sân 7')")
        page.wait_for_timeout(1000)
        page.screenshot(path="C:/Users/hoang/.gemini/antigravity/brain/d02250d8-a4de-4b66-839e-f2f984144444/san_7_selected.png")
        print("Saved san_7_selected.png")

        browser.close()

if __name__ == "__main__":
    run()
