import re

with open('nothin_raw.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Let's write a script to inspect the body elements and sections
# Let's extract the main sections:
sections = re.findall(r'(<(?:div|section|footer)[^>]*class=[\'"][^\'"]*(?:loader|hero|works|studio|footer)[^\'"]*[\'"][^>]*>.*?</(?:div|section|footer)>)', html, re.DOTALL)

# Let's parse the body content sequentially
body_match = re.search(r'<body[^>]*>(.*?)</body>', html, re.DOTALL)
if body_match:
    body_content = body_match.group(1)
else:
    body_content = html

# Let's find all direct or major elements with their class
print("=== MAJOR DIVS / SECTIONS IN ORDER ===")
matches = list(re.finditer(r'<([a-zA-Z0-9]+)\s+([^>]*class=[\'"][^\'"]*[\'"][^>]*)>', body_content))
for m in matches[:60]:
    tag = m.group(1)
    attrs = m.group(2)
    cls = re.search(r'class=[\'"]([^\'"]*)[\'"]', attrs)
    cls_str = cls.group(1) if cls else ""
    id_m = re.search(r'id=[\'"]([^\'"]*)[\'"]', attrs)
    id_str = f" id='{id_m.group(1)}'" if id_m else ""
    if any(k in cls_str for k in ['loader', 'hero', 'nav', 'works', 'studio', 'footer', 'section', 'container', 'page', 'wrapper', 'cursor']):
        print(f"<{tag} class='{cls_str}'{id_str}>")

# Let's write out a comprehensive dump of the HTML structure into nothin_structure.txt
with open('nothin_structure.txt', 'w', encoding='utf-8') as out:
    for m in matches:
        tag = m.group(1)
        attrs = m.group(2)
        cls = re.search(r'class=[\'"]([^\'"]*)[\'"]', attrs)
        cls_str = cls.group(1) if cls else ""
        id_m = re.search(r'id=[\'"]([^\'"]*)[\'"]', attrs)
        id_str = f" id='{id_m.group(1)}'" if id_m else ""
        out.write(f"<{tag} class='{cls_str}'{id_str}>\n")

print("\nWrote nothin_structure.txt")
