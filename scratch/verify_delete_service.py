import asyncio
import os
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

        # Select invoice row
        first_row = page.locator("#dang-hoat-dong-table tr[data-id]").first
        if await first_row.count() > 0:
            print("Selecting invoice row...")
            await first_row.click()
            await page.wait_for_timeout(2000)

            # Check cancel buttons
            cancel_btns = page.locator("#dichVuThueList .cancel-btn")
            count = await cancel_btns.count()
            print(f"Found {count} rented service(s) to delete.")

            if count > 0:
                print("Clicking cancel button on first service...")
                await cancel_btns.first.click()
                await page.wait_for_timeout(800)

                # Check Swal
                swal_confirm = page.locator(".swal2-confirm")
                if await swal_confirm.is_visible():
                    print("Confirming SweetAlert dialog...")
                    await swal_confirm.click()
                    await page.wait_for_timeout(2000)

                # Take screenshot of page after deletion
                await page.screenshot(path=f"{art_dir}/dat_lich_service_deleted_success.png")
                print("Captured dat_lich_service_deleted_success.png")

                # Check remaining services
                remaining = await page.locator("#dichVuThueList .cancel-btn").count()
                print(f"Remaining services: {remaining}")
            else:
                print("No services currently rented on this invoice. Let's add one first.")
                await page.click("#openServiceModal")
                await page.wait_for_timeout(1000)
                add_btn = page.locator("#serviceModal .add-btn").first
                await add_btn.click()
                await page.wait_for_timeout(2000)

                # Now click cancel
                cancel_btn = page.locator("#dichVuThueList .cancel-btn").first
                await cancel_btn.click()
                await page.wait_for_timeout(800)
                await page.locator(".swal2-confirm").click()
                await page.wait_for_timeout(2000)

                await page.screenshot(path=f"{art_dir}/dat_lich_service_deleted_success.png")
                print("Captured dat_lich_service_deleted_success.png after add and delete")

        await browser.close()
        print("Done!")

if __name__ == '__main__':
    asyncio.run(main())
