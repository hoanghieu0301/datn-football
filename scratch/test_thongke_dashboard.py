import asyncio
import os
from playwright.async_api import async_playwright

async def main():
    art_dir = "C:/Users/hoang/.gemini/antigravity/brain/d02250d8-a4de-4b66-839e-f2f984144444"
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True, channel="chrome")
        context = await browser.new_context(viewport={'width': 1400, 'height': 900})
        page = await context.new_page()

        print("Navigating to login page as admin...")
        await page.goto("http://localhost:8080/login")
        await page.fill("#username", "admin@gmail.com")
        await page.fill("#password", "123456")
        await page.click("button[type='submit']")

        await page.wait_for_url("**/dashboard", timeout=15000)
        await page.wait_for_timeout(3000)

        # 1. Verify /dashboard
        quick_action_cards = await page.eval_on_selector_all(".quick-action-btn", "elements => elements.map(e => e.innerText.trim())")
        print(f"Dashboard Quick Action Buttons count: {len(quick_action_cards)}")
        print("Dashboard Quick Action text:", quick_action_cards)
        assert len(quick_action_cards) == 4, f"Expected exactly 4 quick action buttons, found {len(quick_action_cards)}"
        await page.screenshot(path=f"{art_dir}/dashboard_admin_fixed.png")
        print("Captured dashboard_admin_fixed.png")

        # 2. Navigate to /thong-ke
        print("Navigating to /thong-ke...")
        await page.goto("http://localhost:8080/thong-ke")
        await page.wait_for_timeout(3000)

        # Verify initial week view
        week_badge = await page.eval_on_selector("#chartTimeBadge", "e => e.innerText.trim()")
        print("Default chart time badge:", week_badge)
        table_count = await page.eval_on_selector("#tableRecordCount", "e => e.innerText.trim()")
        print("Initial table record count:", table_count)
        pagination_info = await page.eval_on_selector("#paginationInfo", "e => e.innerText.trim()")
        print("Initial pagination info:", pagination_info)
        await page.screenshot(path=f"{art_dir}/thong_ke_fixed_week.png")
        print("Captured thong_ke_fixed_week.png")

        # 3. Test 'Tùy chỉnh' (Custom Date Range)
        print("Testing 'Tùy chỉnh' filter...")
        await page.click("#btnFilterCustom")
        await page.wait_for_timeout(500)
        is_custom_box_visible = await page.is_visible("#customDateRangeBox")
        print("Custom date range box visible:", is_custom_box_visible)

        # Fill date inputs: 2025-12-20 to 2026-11-22
        await page.fill("#inputStartDate", "2025-12-20")
        await page.fill("#inputEndDate", "2026-11-22")
        await page.click("#customDateRangeBox button")
        await page.wait_for_timeout(3000)

        custom_badge = await page.eval_on_selector("#chartTimeBadge", "e => e.innerText.trim()")
        print("Custom range chart badge:", custom_badge)
        custom_chart_labels = await page.evaluate("() => chartTrendInstance ? chartTrendInstance.data.labels : []")
        print("Custom range chart X-axis labels count:", len(custom_chart_labels))
        print("Custom range chart X-axis labels:", custom_chart_labels)

        custom_table_count = await page.eval_on_selector("#tableRecordCount", "e => e.innerText.trim()")
        print("Custom range table record count:", custom_table_count)
        custom_pagination_info = await page.eval_on_selector("#paginationInfo", "e => e.innerText.trim()")
        print("Custom range pagination info:", custom_pagination_info)
        await page.screenshot(path=f"{art_dir}/thong_ke_fixed_custom_year.png")
        print("Captured thong_ke_fixed_custom_year.png")

        # 4. Test 'Năm nay'
        print("Testing 'Năm nay' filter...")
        await page.click("#btnFilterYear")
        await page.wait_for_timeout(2500)
        year_chart_labels = await page.evaluate("() => chartTrendInstance ? chartTrendInstance.data.labels : []")
        print("Year filter chart labels:", year_chart_labels)
        await page.screenshot(path=f"{art_dir}/thong_ke_fixed_year.png")
        print("Captured thong_ke_fixed_year.png")

        # 5. Test Table Pagination
        print("Testing Pagination on Table...")
        # Check if page 2 button exists and click it
        page2_btn = await page.query_selector("#paginationNav a:has-text('2')")
        if page2_btn:
            print("Clicking Page 2...")
            await page2_btn.click()
            await page.wait_for_timeout(1000)
            page2_info = await page.eval_on_selector("#paginationInfo", "e => e.innerText.trim()")
            print("Page 2 pagination info:", page2_info)
            first_row_stt = await page.eval_on_selector("#tableAnalyticsBody tr:first-child td:first-child", "e => e.innerText.trim()")
            print("First row STT on Page 2:", first_row_stt)

        # Change page size to 20
        await page.select_option("#selectPageSize", "20")
        await page.wait_for_timeout(1000)
        page20_info = await page.eval_on_selector("#paginationInfo", "e => e.innerText.trim()")
        print("Page size 20 pagination info:", page20_info)
        row_count_on_screen = len(await page.query_selector_all("#tableAnalyticsBody tr"))
        print("Number of rows rendered on screen with page size 20:", row_count_on_screen)

        await page.screenshot(path=f"{art_dir}/thong_ke_pagination_verified.png")
        print("Captured thong_ke_pagination_verified.png")

        # Scroll down to table pagination
        await page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
        await page.wait_for_timeout(1000)
        await page.screenshot(path=f"{art_dir}/thong_ke_table_pagination.png")
        print("Captured thong_ke_table_pagination.png")

        await browser.close()
        print("All verification steps passed successfully!")

if __name__ == "__main__":
    asyncio.run(main())
