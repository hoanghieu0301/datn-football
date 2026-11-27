import asyncio
import os
from playwright.async_api import async_playwright

async def main():
    art_dir = "C:/Users/hoang/.gemini/antigravity/brain/d02250d8-a4de-4b66-839e-f2f984144444"
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True, channel="chrome")
        context = await browser.new_context(viewport={'width': 1440, 'height': 900})
        page = await context.new_page()

        print("Navigating to login page...")
        await page.goto("http://localhost:8080/login")
        await page.fill("#username", "truongvmph39949@gmail.com")
        await page.fill("#password", "123456")
        await page.click("button[type='submit']")

        await page.wait_for_url("**/dashboard", timeout=15000)
        await page.wait_for_timeout(1500)

        print("Navigating to /dat-lich-tai-quay...")
        await page.goto("http://localhost:8080/dat-lich-tai-quay")
        await page.wait_for_timeout(2000)

        # 1. Select first invoice row
        first_row = page.locator("#dang-hoat-dong-table tr[data-id]").first
        if await first_row.count() > 0:
            print("Selecting first invoice row...")
            await first_row.click()
            await page.wait_for_timeout(1500)

            # Screenshot the right payment form
            payment_card = page.locator(".col-lg-5 .card-pos")
            await payment_card.screenshot(path=f"{art_dir}/dat_lich_form_aligned.png")
            print("Captured dat_lich_form_aligned.png")

            await page.screenshot(path=f"{art_dir}/dat_lich_full_page_aligned.png")
            print("Captured dat_lich_full_page_aligned.png")

            # 2. Open service modal
            print("Opening service modal...")
            await page.click("#openServiceModal")
            await page.wait_for_timeout(1200)

            modal_content = page.locator("#serviceModal .modal-content")
            await modal_content.screenshot(path=f"{art_dir}/dat_lich_service_modal_aligned.png")
            print("Captured dat_lich_service_modal_aligned.png")

        await browser.close()
        print("Verification completed successfully!")

if __name__ == '__main__':
    asyncio.run(main())
