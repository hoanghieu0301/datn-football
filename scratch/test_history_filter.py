import time
from playwright.sync_api import sync_playwright

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, channel="chrome")
        context = browser.new_context(viewport={"width": 1400, "height": 900})
        page = context.new_page()

        print("1. Navigating to /history-book...")
        page.goto("http://localhost:8080/history-book", wait_until="networkidle")

        # Simulate customer login if not logged in
        page.evaluate("""() => {
            if (window.htmlCustomerCalendar) {
                window.htmlCustomerCalendar({ id: 13, tenKhachHang: 'Hiếu Hoàng' });
            }
        }""")
        time.sleep(2)

        # 1. Check tab Tất cả rows
        rows = page.locator("#tbodyAll tr:not(.no-data)")
        count = rows.count()
        print(f"Tab 'Tất cả' count: {count}")
        for i in range(count):
            row_text = [t.strip() for t in rows.nth(i).locator("td").all_text_contents()]
            print(f"Row {i+1}: {row_text[1]} | Pitch: {row_text[2]} | Status: {row_text[9]}")

        # Capture initial screenshot
        page.screenshot(path="C:/Users/hoang/.gemini/antigravity/brain/d02250d8-a4de-4b66-839e-f2f984144444/test_history_status_fixed.png", full_page=False)
        print("Saved test_history_status_fixed.png")

        # 2. Test filter status dropdown: select 'cho_nhan_san'
        print("\n2. Testing filter status dropdown -> 'cho_nhan_san'...")
        page.select_option("#filterStatusSelect", "cho_nhan_san")
        time.sleep(1)
        future_rows = page.locator("#tbodyFuture tr:not(.no-data)")
        print(f"Tab 'Chờ nhận sân' count: {future_rows.count()}")
        for i in range(future_rows.count()):
            row_text = [t.strip() for t in future_rows.nth(i).locator("td").all_text_contents()]
            print(f"  Future row {i+1}: {row_text[1]} | Status: {row_text[9]}")
        page.screenshot(path="C:/Users/hoang/.gemini/antigravity/brain/d02250d8-a4de-4b66-839e-f2f984144444/test_history_filter_cho_nhan_san.png", full_page=False)

        # 3. Test filter status dropdown: select 'da_huy'
        print("\n3. Testing filter status dropdown -> 'da_huy'...")
        page.select_option("#filterStatusSelect", "da_huy")
        time.sleep(1)
        cancel_rows = page.locator("#tbodyCancel tr:not(.no-data)")
        print(f"Tab 'Đã hủy' count: {cancel_rows.count()}")
        for i in range(cancel_rows.count()):
            row_text = [t.strip() for t in cancel_rows.nth(i).locator("td").all_text_contents()]
            print(f"  Cancel row {i+1}: {row_text[1]} | Status: {row_text[9]}")

        # 4. Test search query
        print("\n4. Testing search query 'thanh xuan'...")
        page.select_option("#filterStatusSelect", "all")
        time.sleep(0.5)
        page.fill("#searchQuery", "thanh xuan")
        time.sleep(1)
        search_rows = page.locator("#tbodyAll tr:not(.no-data)")
        print(f"Search 'thanh xuan' in tab 'Tất cả' count: {search_rows.count()}")
        for i in range(search_rows.count()):
            row_text = [t.strip() for t in search_rows.nth(i).locator("td").all_text_contents()]
            print(f"  Search result {i+1}: {row_text[1]} | {row_text[2]} | {row_text[9]}")

        # 5. Test Reset button
        print("\n5. Testing Reset button...")
        page.click("button.btn-refresh-blue")
        time.sleep(1)
        reset_rows = page.locator("#tbodyAll tr:not(.no-data)")
        print(f"After reset, tab 'Tất cả' count: {reset_rows.count()}")

        # 6. Test modal detail
        print("\n6. Testing Modal detail on row 1...")
        rows.first.locator("button.btn-action-circle").click()
        time.sleep(1)
        page.screenshot(path="C:/Users/hoang/.gemini/antigravity/brain/d02250d8-a4de-4b66-839e-f2f984144444/test_history_modal_status_fixed.png")
        print("Saved test_history_modal_status_fixed.png")

        browser.close()

if __name__ == "__main__":
    run()
