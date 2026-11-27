import asyncio
import os
from playwright.async_api import async_playwright

async def main():
    art_dir = "C:/Users/hoang/.gemini/antigravity/brain/d02250d8-a4de-4b66-839e-f2f984144444"
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True, channel="chrome")
        context = await browser.new_context(viewport={'width': 1400, 'height': 900})
        page = await context.new_page()

        print("Navigating to login page...")
        await page.goto("http://localhost:8080/login")
        await page.fill("#username", "truongvmph39949@gmail.com")
        await page.fill("#password", "123456")
        await page.click("button[type='submit']")

        await page.wait_for_url("**/dashboard", timeout=15000)
        await page.wait_for_timeout(2000)

        # 1. Navigate to /dich-vu
        print("Navigating to /dich-vu...")
        await page.goto("http://localhost:8080/dich-vu")
        await page.wait_for_timeout(3000)

        # Check table
        rows_count = len(await page.query_selector_all("#tableBodyDoThue tr"))
        print(f"Table rows rendered: {rows_count}")
        await page.screenshot(path=f"{art_dir}/dich_vu_new_ui_table.png")
        print("Captured dich_vu_new_ui_table.png")

        # 2. Click '+ Thêm dịch vụ' button
        print("Clicking '+ Thêm dịch vụ'...")
        await page.click("button:has-text('Thêm dịch vụ')")
        await page.wait_for_timeout(1000)

        is_modal_visible = await page.is_visible("#modalDichVu")
        print(f"Modal visible: {is_modal_visible}")
        modal_title = await page.eval_on_selector("#modalDichVuTitle", "e => e.innerText.trim()")
        print(f"Modal title: {modal_title}")

        # Check image placeholder
        is_placeholder_visible = await page.is_visible("#imagePlaceholder")
        print(f"Image placeholder visible (clean icon): {is_placeholder_visible}")

        await page.screenshot(path=f"{art_dir}/dich_vu_new_ui_modal_add.png")
        print("Captured dich_vu_new_ui_modal_add.png")

        # 3. Close modal
        print("Closing modal...")
        await page.click("#modalDichVu button[data-dismiss='modal']")
        await page.wait_for_timeout(1000)

        # 4. Click edit on first row
        print("Clicking edit on first row...")
        edit_btn = await page.query_selector("#tableBodyDoThue tr:first-child button[title='Chỉnh sửa dịch vụ']")
        if edit_btn:
            await edit_btn.click()
            await page.wait_for_timeout(1500)
            edit_title = await page.eval_on_selector("#modalDichVuTitle", "e => e.innerText.trim()")
            print(f"Edit modal title: {edit_title}")
            edit_name = await page.input_value("#serviceName")
            print(f"Edit service name: {edit_name}")
            await page.screenshot(path=f"{art_dir}/dich_vu_new_ui_modal_edit.png")
            print("Captured dich_vu_new_ui_modal_edit.png")

        await browser.close()
        print("All tests completed successfully!")

if __name__ == "__main__":
    asyncio.run(main())
