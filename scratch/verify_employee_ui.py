import asyncio
import os
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True, channel="chrome")
        context = await browser.new_context(viewport={'width': 1400, 'height': 900})
        page = await context.new_page()

        print("Navigating to login page...")
        await page.goto("http://localhost:8080/login")
        await page.fill("#username", "truongvmph39949@gmail.com")
        await page.fill("#password", "123456")
        await page.click("button[type='submit']")

        print("Waiting for dashboard redirect...")
        await page.wait_for_url("**/dashboard", timeout=15000)
        await page.wait_for_timeout(3000)

        # Check sidebar items
        sidebar_links = await page.eval_on_selector_all(".sidebar-nav-list a.nav-link", "elements => elements.map(e => e.innerText.trim()).filter(Boolean)")
        print("Sidebar menu items visible to employee:", sidebar_links)

        # Check venue dropdown on dashboard
        selected_venue = await page.eval_on_selector("#venueFilter", "el => ({ value: el.value, text: el.options[el.selectedIndex]?.text, disabled: el.disabled })")
        print("Dashboard venue filter state:", selected_venue)

        art_dir = "C:/Users/hoang/.gemini/antigravity/brain/d02250d8-a4de-4b66-839e-f2f984144444"
        await page.screenshot(path=f"{art_dir}/employee_dashboard_scoped.png")
        print("Captured employee_dashboard_scoped.png")

        # Navigate to /dat-lich-tai-quay
        await page.goto("http://localhost:8080/dat-lich-tai-quay")
        await page.wait_for_timeout(3000)
        await page.screenshot(path=f"{art_dir}/employee_dat_lich_tai_quay.png")
        print("Captured employee_dat_lich_tai_quay.png")

        # Navigate to /dich-vu
        await page.goto("http://localhost:8080/dich-vu")
        await page.wait_for_timeout(3000)
        btn_text = await page.eval_on_selector("#venueFilterButton", "el => el.innerText.trim()")
        print("Dich vu venue filter button text:", btn_text)
        await page.screenshot(path=f"{art_dir}/employee_dich_vu_scoped.png")
        print("Captured employee_dich_vu_scoped.png")

        # Navigate to /list-san-ca
        await page.goto("http://localhost:8080/list-san-ca")
        await page.wait_for_timeout(3000)
        await page.screenshot(path=f"{art_dir}/employee_san_ca_scoped.png")
        print("Captured employee_san_ca_scoped.png")

        # Test direct URL access to protected admin route /quan-ly-co-so
        print("Testing direct navigation to /quan-ly-co-so...")
        await page.goto("http://localhost:8080/quan-ly-co-so")
        await page.wait_for_timeout(2000)
        print("Current URL after visiting /quan-ly-co-so:", page.url)

        # Test direct URL access to /listSanBong
        print("Testing direct navigation to /listSanBong...")
        await page.goto("http://localhost:8080/listSanBong")
        await page.wait_for_timeout(2000)
        print("Current URL after visiting /listSanBong:", page.url)

        await browser.close()
        print("All tests completed successfully!")

if __name__ == "__main__":
    asyncio.run(main())
