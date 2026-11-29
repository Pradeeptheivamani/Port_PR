import re
import urllib.request

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

urls = re.findall(r'href=[\'"](https?://[^\'"]+)[\'"]', html)
print(f"Testing {len(urls)} external links:")

headers = {'User-Agent': 'Mozilla/5.0'}
for url in set(urls):
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=5) as resp:
            print(f"  [STATUS {resp.status}]: {url}")
    except Exception as e:
        print(f"  [NOTE]: {url} -> {e}")
