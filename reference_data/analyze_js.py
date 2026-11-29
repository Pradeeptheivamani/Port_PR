import re

with open('nothin_raw.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Find all script contents or script tags
scripts = re.findall(r'<script[^>]*>(.*?)</script>', html, re.DOTALL)
print(f"Total script tags: {len(scripts)}")
for i, s in enumerate(scripts):
    s_clean = s.strip()
    if s_clean:
        print(f"\n--- Inline Script {i} (len: {len(s_clean)}) ---")
        print(s_clean[:400])

# Let's search for animation libraries mentioned in HTML
keywords = ['gsap', 'ScrollTrigger', 'lenis', 'locomotive', 'three', 'webflow', 'taxi', 'barba']
for kw in keywords:
    matches = re.findall(rf'.{{0,30}}{kw}.{{0,30}}', html, re.I)
    print(f"Keyword '{kw}': {len(matches)} matches")
    for m in matches[:3]:
        print("  ...", m.strip(), "...")
