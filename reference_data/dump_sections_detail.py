import re

with open('nothin_raw.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Let's inspect the loader
loader_m = re.search(r'<div class="loader".*?</div>\s*</div>\s*</div>\s*</div>', html, re.DOTALL)
if loader_m:
    print("=== LOADER HTML ===")
    print(loader_m.group(0)[:1500])

# Let's inspect all <section> elements
sections = re.findall(r'(<section[^>]*>.*?</section>)', html, re.DOTALL)
print(f"\nFound {len(sections)} sections")
for i, sec in enumerate(sections):
    sec_header = re.match(r'<section[^>]*>', sec).group(0)
    print(f"\n==========================================")
    print(f"SECTION {i}: {sec_header} (len: {len(sec)})")
    print(f"==========================================")
    # Print the first 1200 chars of this section
    print(sec[:1500])

# Let's inspect footer
footer_m = re.search(r'<footer[^>]*>.*?</footer>', html, re.DOTALL)
if footer_m:
    print(f"\n==========================================")
    print(f"FOOTER (len: {len(footer_m.group(0))})")
    print(f"==========================================")
    print(footer_m.group(0)[:2000])
