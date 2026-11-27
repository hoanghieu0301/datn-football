import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True, channel="chrome")
        page = await browser.new_page()

        page.on("pageerror", lambda err: print(f"[PAGE ERROR] {err}"))
        page.on("console", lambda msg: print(f"[CONSOLE {msg.type}] {msg.text}"))

        await page.goto("http://localhost:8080/login")
        await page.fill("#username", "truongvmph39949@gmail.com")
        await page.fill("#password", "123456")
        await page.click("button[type='submit']")
        await page.wait_for_url("**/dashboard", timeout=15000)

        print("Navigating to /thong-ke...")
        await page.goto("http://localhost:8080/thong-ke")
        await page.wait_for_timeout(3000)

        await browser.close()
        print("Done debug!")

if __name__ == '__main__':
    asyncio.run(main())
