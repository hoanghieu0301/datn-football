import asyncio
from playwright.async_api import async_playwright

async def run():
    async with async_playwright() as p:
        browser = await p.chromium.launch(channel="chrome", headless=True)
        context = await browser.new_context(viewport={'width': 1366, 'height': 850})
        page = await context.new_page()

        print("1. Opening /history-book...")
        await page.goto("http://localhost:8080/history-book", wait_until="networkidle")

        print("Calling htmlCustomerCalendar for customer ID 13...")
        await page.evaluate("""() => {
            if (typeof window.htmlCustomerCalendar === 'function') {
                window.htmlCustomerCalendar({id: 13});
            }
        }""")
        await asyncio.sleep(2)

        # Inspect rows in #tbodyAll
        rows_data = await page.evaluate("""() => {
            const rows = Array.from(document.querySelectorAll('#tbodyAll tr'));
            return rows.map(r => Array.from(r.querySelectorAll('td')).map(td => td.innerText.trim()));
        }""")
        print("Rendered rows count:", len(rows_data))
        for r in rows_data[:4]:
            print("Row:", r)

        # Take screenshot of the history table
        await page.screenshot(path="C:/Users/hoang/.gemini/antigravity/brain/d02250d8-a4de-4b66-839e-f2f984144444/history_table_grouped_fixed.png")
        print("Saved history_table_grouped_fixed.png")

        # Click on the first eye icon (viewBookingDetail)
        print("Clicking view detail on first row...")
        await page.evaluate("""() => {
            const firstBtn = document.querySelector('#tbodyAll tr .btn-action-circle');
            if (firstBtn) firstBtn.click();
        }""")
        await asyncio.sleep(2)

        # Take screenshot of modal
        await page.screenshot(path="C:/Users/hoang/.gemini/antigravity/brain/d02250d8-a4de-4b66-839e-f2f984144444/modal_detail_invoice_grouped_fixed.png")
        print("Saved modal_detail_invoice_grouped_fixed.png")

        await browser.close()

asyncio.run(run())
