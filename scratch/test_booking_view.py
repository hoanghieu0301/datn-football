import asyncio
import os
from playwright.async_api import async_playwright

async def run():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True, channel="msedge")
        page = await browser.new_page(viewport={"width": 1400, "height": 1800})

        await page.goto("http://localhost:8080/khach-hang/dat-san?venueId=1", wait_until="networkidle", timeout=30000)
        await page.wait_for_timeout(3000)

        # Select dropdownLoaiSan if it has multiple
        opts = await page.locator("#dropdownLoaiSan option").all_inner_texts()
        print("LoaiSan options:", opts)

        # Select first option or all
        await page.select_option("#dropdownLoaiSan", index=0)
        await page.wait_for_timeout(2000)

        cards = page.locator("#cardsGridContainer .pitch-card-box")
        card_count = await cards.count()
        print(f"Cards count after selecting index 0: {card_count}")

        await page.locator("#cardsGridContainer").scroll_into_view_if_needed()
        out_dir = r"C:\Users\hoang\.gemini\antigravity\brain\d02250d8-a4de-4b66-839e-f2f984144444"
        await page.screenshot(path=os.path.join(out_dir, "venue1_all_types.png"), full_page=False)

        await browser.close()

asyncio.run(run())
