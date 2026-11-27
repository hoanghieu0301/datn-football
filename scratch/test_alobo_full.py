from playwright.sync_api import sync_playwright
import time

all_requests = []

with sync_playwright() as p:
    browser = p.chromium.launch(channel='msedge', headless=True)
    page = browser.new_page(viewport={'width': 1366, 'height': 768})
    
    def on_req(request):
        all_requests.append(request.url)

    page.on('request', on_req)
    print("Navigating to https://datlich.alobo.vn/ ...")
    page.goto('https://datlich.alobo.vn/', wait_until='networkidle', timeout=60000)
    print("Network idle! Waiting 5s for UI to stabilize...")
    time.sleep(5)
    
    page.screenshot(path='scratch/alobo_rendered.png', full_page=True)
    print(f"Captured {len(all_requests)} total requests.")
    
    # Check for external API domains
    domains = set()
    for r in all_requests:
        try:
            domain = r.split('/')[2]
            domains.add(domain)
        except Exception:
            pass
    print("Visited domains:", domains)
    
    # Print requests that look like APIs
    print("\nAPI / Data requests:")
    for r in all_requests:
        if any(k in r for k in ['api', 'v1', 'v2', 'graphql', 'query', 'alobo']):
            print(" ", r)
            
    browser.close()
