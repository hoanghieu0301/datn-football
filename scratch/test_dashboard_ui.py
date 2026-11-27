import asyncio
from playwright.async_api import async_playwright

async def main():
    art_dir = "C:/Users/hoang/.gemini/antigravity/brain/d02250d8-a4de-4b66-839e-f2f984144444"
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True, channel="chrome")
        context = await browser.new_context(viewport={'width': 1440, 'height': 900})
        page = await context.new_page()

        # Listen to page errors
        page.on("pageerror", lambda err: print(f"[PAGE ERROR] {err}"))
        page.on("console", lambda msg: print(f"[CONSOLE {msg.type}] {msg.text}"))

        print("1. Logging in...")
        await page.goto("http://localhost:8080/login")
        await page.fill("#username", "truongvmph39949@gmail.com")
        await page.fill("#password", "123456")
        await page.click("button[type='submit']")

        await page.wait_for_url("**/dashboard", timeout=15000)
        await page.wait_for_timeout(2000)

        print("2. On /dashboard...")
        # Check quick action buttons
        quick_btns = page.locator(".quick-action-btn")
        count = await quick_btns.count()
        print(f"Number of quick-action-btn elements: {count}")

        # Capture full dashboard screenshot
        await page.screenshot(path=f"{art_dir}/dashboard_fixed.png", full_page=True)
        print("Captured dashboard_fixed.png")

        # Capture close up of today schedule table
        today_table = page.locator("#tableTodayBookings")
        if await today_table.is_visible():
            await page.locator(".panel-card").last.screenshot(path=f"{art_dir}/dashboard_today_table_fixed.png")
            print("Captured dashboard_today_table_fixed.png")

        await browser.close()
        print("Done verification!")

if __name__ == '__main__':
    asyncio.run(main())

