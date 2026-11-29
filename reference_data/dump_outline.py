import re

with open('nothin_raw.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Let's find all sections, divs with IDs, and notable blocks
print("=== ALL ELEMENTS WITH ID ===")
for m in re.finditer(r'<([a-zA-Z0-9]+)\s+[^>]*id="([^"]+)"[^>]*>', html):
    print(f"Tag: {m.group(1)}, ID: {m.group(2)}")

# Let's search for the words section
print("\n=== SECTIONS IN ORDER ===")
for m in re.finditer(r'<section\s+([^>]*)>', html):
    print(f"<section {m.group(1)}>")

# Let's find all headings in the page
print("\n=== HEADINGS AND THEIR PARENT CONTEXT ===")
for m in re.finditer(r'<(h[1-6])[^>]*class="([^"]*)"[^>]*>(.*?)</\1>', html, re.DOTALL):
    clean = " ".join(re.sub(r'<[^>]+>', ' ', m.group(3)).split())
    print(f"<{m.group(1)} class='{m.group(2)}'>{clean}</{m.group(1)}>")

# Let's find all paragraphs or text blocks
print("\n=== IMPORTANT PARAGRAPHS / TEXT BLOCKS ===")
for m in re.finditer(r'<p[^>]*class="([^"]*)"[^>]*>(.*?)</p>', html, re.DOTALL):
    clean = " ".join(re.sub(r'<[^>]+>', ' ', m.group(2)).split())
    if len(clean) > 20:
        print(f"<p class='{m.group(1)}'>{clean[:120]}...</p>")
