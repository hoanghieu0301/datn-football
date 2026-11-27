import asyncio
from playwright.async_api import async_playwright

async def test_ward_population():
    async with async_playwright() as p:
        browser = await p.chromium.launch(channel='chrome', headless=True)
        page = await browser.new_page()
        await page.goto('http://localhost:8080/customer', wait_until='networkidle')
        await page.evaluate("""() => {
            window.$('#addressModal').modal('show');
        }""")
        await asyncio.sleep(1)

        # Get province options
        prov_options = await page.evaluate("""() => {
            return Array.from(document.querySelectorAll('#city option')).map(o => ({text: o.text, val: o.value}));
        }""")
        print('Province options count:', len(prov_options))
        print('First 5 provinces:', prov_options[:5])

        # Select Hanoi (code 1)
        await page.select_option('#city', '1')
        await page.evaluate("""() => {
            window.$('#city').trigger('change');
        }""")
        await asyncio.sleep(2)

        # Check wards options
        ward_options = await page.evaluate("""() => {
            return Array.from(document.querySelectorAll('#ward option')).map(o => ({text: o.text, val: o.value}));
        }""")
        print('Wards options count for Hanoi:', len(ward_options))
        print('First 5 wards:', ward_options[:5])

        # Also select a ward and take a screenshot
        if len(ward_options) > 1:
            await page.select_option('#ward', ward_options[1]['val'])

        await page.screenshot(path='C:/Users/hoang/.gemini/antigravity/brain/d02250d8-a4de-4b66-839e-f2f984144444/modal_customer_address_hanoi_wards.png')
        await browser.close()

asyncio.run(test_ward_population())
