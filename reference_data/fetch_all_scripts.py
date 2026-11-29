import urllib.request
import re

with open('nothin_raw.html', 'r', encoding='utf-8') as f:
    html = f.read()

js_srcs = re.findall(r'<script[^>]+src=["\']([^"\']+)["\']', html)
print(f"Total script sources: {len(js_srcs)}")

for i, src in enumerate(js_srcs):
    print(f"\n--- Script {i}: {src} ---")
    if src.startswith('//'):
        src = 'https:' + src
    elif src.startswith('/'):
        src = 'https://www.noth.in' + src
    try:
        req = urllib.request.Request(src, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req) as resp:
            data = resp.read()
            text = data[:2000].decode('utf-8', errors='ignore')
            print(f"Size: {len(data)} bytes. Preview:")
            print(text[:400])
            with open(f"script_{i}.js", "wb") as sf:
                sf.write(data)
    except Exception as e:
        print(f"Failed to fetch {src}: {e}")
