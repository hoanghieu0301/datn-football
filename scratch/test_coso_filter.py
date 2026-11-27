from playwright.sync_api import sync_playwright

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, channel="chrome")
        context = browser.new_context(viewport={"width": 1400, "height": 900})
        page = context.new_page()

        print("Logging in...")
        page.goto("http://localhost:8080/login")
        page.fill("#username", "truongvmph39949@gmail.com")
        page.fill("#password", "123456")
        page.click("button[type='submit']")
        page.wait_for_timeout(2000)

        print("Navigating to /list-san-ca...")
        page.goto("http://localhost:8080/list-san-ca", wait_until="networkidle")
        page.wait_for_timeout(1500)

        # 1. Take initial screenshot with all 5 columns (Loại ngày, Ngày đến sân, Cơ sở, Loại sân bóng, Điền thông tin)
        page.screenshot(path="C:/Users/hoang/.gemini/antigravity/brain/d02250d8-a4de-4b66-839e-f2f984144444/coso_filter_initial.png")
        print("Saved coso_filter_initial.png")

        # 2. Click Cơ sở dropdown
        print("Clicking Cơ sở dropdown...")
        page.click("#actionMenuButtonCoSo")
        page.wait_for_timeout(500)
        page.screenshot(path="C:/Users/hoang/.gemini/antigravity/brain/d02250d8-a4de-4b66-839e-f2f984144444/coso_dropdown_opened.png")
        print("Saved coso_dropdown_opened.png")

        # 3. Select "FiveStu Arena - Mỹ Đình"
        print("Selecting FiveStu Arena - Mỹ Đình...")
        page.click("#coSoDropdown a:has-text('FiveStu Arena - Mỹ Đình')")
        page.wait_for_timeout(1200)
        page.screenshot(path="C:/Users/hoang/.gemini/antigravity/brain/d02250d8-a4de-4b66-839e-f2f984144444/coso_mydinh_selected.png")
        print("Saved coso_mydinh_selected.png")

        # 4. Click Loại sân bóng and select "Sân 7"
        print("Selecting pitch type Sân 7...")
        page.click("#actionMenuButton1")
        page.wait_for_timeout(500)
        page.click("#loaiSanDropdown a:has-text('Sân 7')")
        page.wait_for_timeout(1200)
        page.screenshot(path="C:/Users/hoang/.gemini/antigravity/brain/d02250d8-a4de-4b66-839e-f2f984144444/coso_mydinh_san7_selected.png")
        print("Saved coso_mydinh_san7_selected.png")

        # 5. Switch back to "Tất cả cơ sở"
        print("Switching back to Tất cả cơ sở...")
        page.click("#actionMenuButtonCoSo")
        page.wait_for_timeout(500)
        page.click("#coSoDropdown a:has-text('Tất cả cơ sở')")
        page.wait_for_timeout(1200)
        page.screenshot(path="C:/Users/hoang/.gemini/antigravity/brain/d02250d8-a4de-4b66-839e-f2f984144444/coso_all_san7_selected.png")
        print("Saved coso_all_san7_selected.png")

        browser.close()
        print("All done successfully!")

if __name__ == "__main__":
    run()
