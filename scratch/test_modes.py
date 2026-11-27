import asyncio
import os
from playwright.async_api import async_playwright

async def run():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True, channel="msedge")
        page = await browser.new_page(viewport={"width": 1400, "height": 1800})

        print("Navigating to venueId=2...")
        await page.goto("http://localhost:8080/khach-hang/dat-san?venueId=2", wait_until="networkidle", timeout=30000)
        await page.wait_for_timeout(3000)

        # Select Tất cả loại sân if available
        opts = await page.locator("#dropdownLoaiSan option").count()
        if opts > 1:
            await page.select_option("#dropdownLoaiSan", index=0)
            await page.wait_for_timeout(2000)

        # Switch to Theo sân
        await page.locator("#btnModeByPitch").click()
        await page.wait_for_timeout(3000)

        await page.locator("#cardsGridContainer").scroll_into_view_if_needed()
        out_dir = r"C:\Users\hoang\.gemini\antigravity\brain\d02250d8-a4de-4b66-839e-f2f984144444"
        await page.screenshot(path=os.path.join(out_dir, "venue2_theo_san_side_by_side.png"), full_page=False)
        print("Saved venue2_theo_san_side_by_side.png")

        await browser.close()

asyncio.run(run())
