import urllib.request
import json

def fetch_json(url):
    try:
        req = urllib.request.urlopen(url, timeout=3)
        return json.loads(req.read().decode('utf-8'))
    except Exception as e:
        return f"Error: {e}"

print("Venues:", fetch_json("http://localhost:8080/api/venues/nearby?latitude=21.028511&longitude=105.789230&sortBy=distance"))
print("\nCourts for Venue 1:", fetch_json("http://localhost:8080/san-bong/findByVenue/1"))
print("\nSports:", fetch_json("http://localhost:8080/api/sports"))
