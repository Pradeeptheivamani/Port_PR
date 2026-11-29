import re

with open('pradeep_multiletter_svg.html', 'r', encoding='utf-8') as f:
    multiletter_svg = f.read().strip()

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Replace the hero SVG
pattern = r'<div class="nothin-hero-w">\s*<svg[^>]*class="nothin-hero-svg[^"]*"[^>]*>.*?</svg>\s*</div>'
replacement = f'<div class="nothin-hero-w">\n            {multiletter_svg}\n          </div>'

html = re.sub(pattern, replacement, html, flags=re.DOTALL)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Injected 7-letter SVG into index.html successfully!")
