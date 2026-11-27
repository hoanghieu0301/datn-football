import asyncio
from playwright.async_api import async_playwright

async def main():
    art_dir = "C:/Users/hoang/.gemini/antigravity/brain/d02250d8-a4de-4b66-839e-f2f984144444"
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True, channel="chrome")
        context = await browser.new_context(viewport={'width': 1440, 'height': 900})
        page = await context.new_page()

        page.on("pageerror", lambda err: print(f"[PAGE ERROR] {err}"))
        page.on("console", lambda msg: print(f"[CONSOLE {msg.type}] {msg.text}"))

        print("1. Logging in as admin...")
        await page.goto("http://localhost:8080/login")
        await page.fill("#username", "admin@gmail.com")
        await page.fill("#password", "123456")
        await page.click("button[type='submit']")
        await page.wait_for_url("**/dashboard", timeout=15000)

        print("2. Navigating to /thong-ke...")
        await page.goto("http://localhost:8080/thong-ke")
        await page.wait_for_timeout(3000)

        # Full page screenshot of /thong-ke
        await page.screenshot(path=f"{art_dir}/thong_ke_fixed_full.png", full_page=True)
        print("Captured thong_ke_fixed_full.png")

        # Check total revenue and record count
        kpi_rev = await page.locator("#kpiTotalRevenue").text_content()
        kpi_bookings = await page.locator("#kpiTotalBookings").text_content()
        table_count = await page.locator("#tableRecordCount").text_content()
        print(f"KPI Revenue: {kpi_rev}")
        print(f"KPI Bookings: {kpi_bookings}")
        print(f"Table Record Count: {table_count}")

        # Check number of tables on page
        tables = page.locator(".panel-card-title:has-text('Bảng phân tích')")
        table_count_num = await tables.count()
        print(f"Number of analytics table cards: {table_count_num}")
        assert table_count_num == 1, f"Expected exactly 1 analytics table card, found {table_count_num}"

        # 3. Test Year filter to see rich data
        print("3. Testing 'Năm nay' filter...")
        await page.click("#btnFilterYear")
        await page.wait_for_timeout(2000)
        year_kpi_rev = await page.locator("#kpiTotalRevenue").text_content()
        year_table_count = await page.locator("#tableRecordCount").text_content()
        print(f"Year KPI Revenue: {year_kpi_rev}")
        print(f"Year Table Record Count: {year_table_count}")
        await page.screenshot(path=f"{art_dir}/thong_ke_year_full.png", full_page=True)
        print("Captured thong_ke_year_full.png")

        await browser.close()
        print("SUCCESS: Thong ke verification complete!")

if __name__ == '__main__':
    asyncio.run(main())
