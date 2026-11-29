import re

with open('nothin_style_0.css', 'r', encoding='utf-8') as f:
    css0 = f.read()

with open('nothin_style_1.css', 'r', encoding='utf-8') as f:
    css1 = f.read()

full_css = css0 + "\n" + css1

# Find font-family declarations
fonts = set(re.findall(r'font-family:\s*([^;}]+)', full_css))
print("=== FONTS ===")
for font in fonts:
    print(font.strip())

# Find background-color declarations
bg_colors = set(re.findall(r'background(?:-color)?:\s*([^;}]+)', full_css))
print("\n=== BACKGROUND COLORS (TOP 20) ===")
for bg in sorted(bg_colors)[:20]:
    print(bg.strip())

# Find color declarations
colors = set(re.findall(r'(?<![a-z-])color:\s*([^;}]+)', full_css))
print("\n=== TEXT COLORS (TOP 20) ===")
for c in sorted(colors)[:20]:
    print(c.strip())

# Find key animations or transitions
keyframes = re.findall(r'@keyframes\s+([a-zA-Z0-9_-]+)', full_css)
print("\n=== KEYFRAME ANIMATIONS ===")
for kf in set(keyframes):
    print(kf)

# Look for specific classes
print("\n=== SELECTED CSS RULES ===")
for cls_target in ['loader', 'works-word', 'btn', 'h1-home', 'nav-logo', 'section-footer', 'glitch']:
    matches = re.findall(rf'(\.{cls_target}[^{{]*\{{[^}}]+\}})', full_css)
    print(f"\nTarget: {cls_target} (found {len(matches)})")
    for m in matches[:3]:
        print(m[:250])
