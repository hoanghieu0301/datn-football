import urllib.request

try:
    req = urllib.request.urlopen("http://localhost:8080/khach-hang/dat-san", timeout=5)
    html = req.read().decode('utf-8')
    print("Response status: 200, length:", len(html))
    if "dateStripContainer" in html:
        print("SUCCESS! The live server is already serving the new template with dateStripContainer!")
    else:
        print("Live server is still caching the old template. We may need to restart the Spring Boot process or check cache.")
except Exception as e:
    print("Error fetching page:", e)
