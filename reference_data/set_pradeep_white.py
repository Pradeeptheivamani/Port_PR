import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Replace fill="currentColor" with fill="#ffffff" inside hero svg and footer svg
def replace_svg_fill(match):
    svg_block = match.group(0)
    svg_block = re.sub(r'fill="currentColor"', 'fill="#ffffff"', svg_block)
    svg_block = re.sub(r'fill="none"', 'fill="none" style="color:#ffffff;"', svg_block)
    return svg_block

html = re.sub(r'<svg[^>]*class="nothin-hero-svg pradeep-hero-svg"[^>]*>.*?</svg>', replace_svg_fill, html, flags=re.DOTALL)
html = re.sub(r'<svg[^>]*class="footer-nothin-svg footer-pradeep-svg"[^>]*>.*?</svg>', replace_svg_fill, html, flags=re.DOTALL)
html = re.sub(r'<svg[^>]*class="nav-logo"[^>]*>.*?</svg>', replace_svg_fill, html, flags=re.DOTALL)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Updated SVGs to fill=#ffffff!")
