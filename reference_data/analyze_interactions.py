import re
import json

with open('nothin_raw.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Find data-w-id
data_w_ids = re.findall(r'data-w-id="([^"]+)"', html)
print(f"Total data-w-id attributes: {len(data_w_ids)}")
print("Sample data-w-ids:", data_w_ids[:10])

# Find interaction data in scripts
ix2_matches = re.findall(r'(\{"events":\[.*?\}\])', html)
print(f"Total ix2 JSON matches: {len(ix2_matches)}")

# Let's search script_5.js (the webflow chunk) for animation config or interactions
with open('script_5.js', 'r', encoding='utf-8', errors='ignore') as f:
    s5 = f.read()

print("s5 len:", len(s5))
ix_matches = re.findall(r'IX2_([A-Z_]+)', s5)
print("IX2 actions in s5:", set(ix_matches))

# Let's search for SVG paths and exact assets in nothin_raw.html
svgs = re.findall(r'(<svg[^>]*class="[^"]*(?:nav-logo|nothin-hero-svg|footer-nothin-svg|n-load)[^"]*"[^>]*>.*?</svg>)', html, re.DOTALL)
print(f"\nFound {len(svgs)} core brand SVGs:")
for i, s in enumerate(svgs):
    cls = re.search(r'class="([^"]*)"', s).group(1)
    viewBox = re.search(r'viewBox="([^"]*)"', s).group(1) if 'viewBox=' in s else 'none'
    print(f"SVG {i}: class='{cls}', viewBox='{viewBox}', len: {len(s)}")
    with open(f"brand_svg_{i}_{cls.replace(' ', '_')}.svg", "w", encoding='utf-8') as sf:
        sf.write(s)

# Let's inspect images used in loader and hero
images = re.findall(r'<img[^>]+src="([^">]+)"[^>]*>', html)
print(f"\nTotal image tags in HTML: {len(images)}")
for img in set(images):
    print("IMG:", img)
