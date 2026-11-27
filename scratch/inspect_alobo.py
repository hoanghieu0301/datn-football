from playwright.sync_api import sync_playwright
import json, time

api_calls = []

with sync_playwright() as p:
    browser = p.chromium.launch(channel='msedge', headless=True)
    page = browser.new_page(viewport={'width': 1280, 'height': 800})
    
    def on_response(response):
        url = response.url
        if any(k in url for k in ['api', 'graphql', 'booking', 'venue', 'san', 'slot', 'user', 'alobo', 'backend']):
            try:
                content_type = response.headers.get('content-type', '')
                if 'json' in content_type:
                    body = response.text()
                    api_calls.append({
                        'url': url,
                        'method': response.request.method,
                        'status': response.status,
                        'body_len': len(body),
                        'body_preview': body[:300]
                    })
            except Exception:
                pass

    page.on('response', on_response)
    page.goto('https://datlich.alobo.vn/', timeout=30000)
    time.sleep(8)
    
    # Save screenshot of homepage
    page.screenshot(path='scratch/alobo_home.png')
    
    print(f'Captured {len(api_calls)} API calls:')
    for item in api_calls[:20]:
        print(f"{item['method']} {item['url']} -> Status {item['status']}, Len: {item['body_len']}")
        print("  Preview:", item['body_preview'][:180])
    
    browser.close()
