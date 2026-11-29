import re

with open('nothin_raw.html', 'r', encoding='utf-8') as f:
    html = f.read()

scripts = re.findall(r'<script([^>]*)>(.*?)</script>', html, re.DOTALL)
print(f"Total script tags: {len(scripts)}")
for i, (attrs, body) in enumerate(scripts):
    print(f"\n=== Script {i} attrs: {attrs.strip()} ===")
    if body.strip():
        print(body.strip()[:300])
