import asyncio
from playwright.async_api import async_playwright

async def main():
    art_dir = "C:/Users/hoang/.gemini/antigravity/brain/d02250d8-a4de-4b66-839e-f2f984144444"
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True, channel="chrome")
        context = await browser.new_context(viewport={'width': 1440, 'height': 900})
        page = await context.new_page()

        print("1. Logging in...")
        await page.goto("http://localhost:8080/login")
        await page.fill("#username", "truongvmph39949@gmail.com")
        await page.fill("#password", "123456")
        await page.click("button[type='submit']")

        await page.wait_for_url("**/dashboard", timeout=15000)
        await page.wait_for_timeout(1000)

        print("2. Navigating to /dat-lich-tai-quay...")
        await page.goto("http://localhost:8080/dat-lich-tai-quay")
        await page.wait_for_timeout(2000)

        first_row = page.locator("#dang-hoat-dong-table tr[data-id]").first
        if await first_row.count() > 0:
            print("Selecting invoice row...")
            await first_row.click()
            await page.wait_for_timeout(1500)

            # Capture the payment form specifically
            payment_card = page.locator(".col-lg-5 .card-pos")
            await payment_card.screenshot(path=f"{art_dir}/dat_lich_voucher_icon_buttons.png")
            print("Captured dat_lich_voucher_icon_buttons.png")

            # Also capture close up of the voucher block
            voucher_block = page.locator(".form-group.mb-0").first
            await voucher_block.screenshot(path=f"{art_dir}/dat_lich_voucher_closeup.png")
            print("Captured dat_lich_voucher_closeup.png")

        await browser.close()
        print("Done!")

if __name__ == '__main__':
    asyncio.run(main())
