import re

with open('nothin_raw.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Extract embedded styles
styles = re.findall(r'<style[^>]*>(.*?)</style>', html, re.DOTALL)
print(f"Total embedded style tags: {len(styles)}")
for i, s in enumerate(styles):
    print(f"--- Style {i} (len {len(s)}) ---")
    print(s[:500])

# Find all unique class combinations
classes = set(re.findall(r'class=[\'"]([^\'"]+)[\'"]', html))
print(f"\nTotal unique class strings: {len(classes)}")

# Look for specific class names containing section, hero, nav, work, project, footer, loader
print("\n--- Structural Classes ---")
for c in sorted(classes):
    if any(k in c.lower() for k in ['hero', 'nav', 'loader', 'preloader', 'work', 'project', 'footer', 'about', 'intro', 'grid', 'track', 'slide', 'marquee', 'cursor', 'overlay', 'modal', 'card', 'item', 'studio', 'awards']):
        print(c)

# Extract main structure blocks
print("\n--- Key Tag IDs and Names ---")
ids = set(re.findall(r'id=[\'"]([^\'"]+)[\'"]', html))
for i in sorted(ids):
    print("ID:", i)
