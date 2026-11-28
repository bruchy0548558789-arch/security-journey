import requests

r = requests.get("https://example.com", timeout=10)

print("Status:", r.status_code)

for key, value in r.headers.items():
    print(key, ":", value)
