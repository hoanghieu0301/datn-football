import asyncio
from playwright.async_api import async_playwright

async def run():
    async with async_playwright() as p:
        browser = await p.chromium.launch(channel="chrome", headless=True)
        context = await browser.new_context(viewport={'width': 1280, 'height': 800})
        page = await context.new_page()

        # 1. Customer profile - Add address modal
        print("Navigating to http://localhost:8080/customer...")
        await page.goto("http://localhost:8080/customer", wait_until="networkidle")
        
        # Click on address tab if needed, or trigger modal
        await page.evaluate("""
            () => {
                if (typeof showCustomerAddress === 'function') {
                    // simulate user having email
                }
                // Open modal
                $('#addressModal').modal('show');
            }
        """)
        await asyncio.sleep(1)

        # Check fields in modal
        labels = await page.evaluate("""
            () => {
                const modal = document.querySelector('#addressModal');
                if (!modal) return [];
                return Array.from(modal.querySelectorAll('label')).map(l => l.innerText.trim());
            }
        """)
        print("Address Modal Labels:", labels)

        # Take screenshot of the modal
        await page.screenshot(path="C:/Users/hoang/.gemini/antigravity/brain/d02250d8-a4de-4b66-839e-f2f984144444/modal_customer_address_2tier.png")
        print("Saved modal_customer_address_2tier.png")

        # 2. Check Admin Staff management - Add Staff / Update Staff
        print("Navigating to http://localhost:8080/quan-ly-nhan-vien...")
        await page.goto("http://localhost:8080/quan-ly-nhan-vien", wait_until="networkidle")
        # Click add button to show add form
        await page.evaluate("""
            () => {
                $('#btnThemNhanVien').trigger('click');
            }
        """)
        await asyncio.sleep(1)
        staff_labels = await page.evaluate("""
            () => {
                const form = document.querySelector('#formAdd');
                if (!form) return [];
                return Array.from(form.querySelectorAll('label')).map(l => l.innerText.trim());
            }
        """)
        print("Add Staff Labels:", staff_labels)
        await page.screenshot(path="C:/Users/hoang/.gemini/antigravity/brain/d02250d8-a4de-4b66-839e-f2f984144444/admin_staff_add_2tier.png")
        print("Saved admin_staff_add_2tier.png")

        # 3. Check Admin Customer Address Management
        print("Navigating to http://localhost:8080/quan-ly-khach-hang-detail?id=1...")
        await page.goto("http://localhost:8080/quan-ly-khach-hang-detail?id=1", wait_until="networkidle")
        await asyncio.sleep(1)
        diachi_labels = await page.evaluate("""
            () => {
                const form = document.querySelector('#addAddressForm');
                if (!form) return [];
                return Array.from(form.querySelectorAll('label')).map(l => l.innerText.trim());
            }
        """)
        print("Admin Customer Address Labels:", diachi_labels)
        await page.screenshot(path="C:/Users/hoang/.gemini/antigravity/brain/d02250d8-a4de-4b66-839e-f2f984144444/admin_customer_address_2tier.png")
        print("Saved admin_customer_address_2tier.png")

        await browser.close()

asyncio.run(run())
