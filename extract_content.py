import re

with open('nothin_raw.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Let's write a comprehensive inspection script
def clean_text(s):
    return " ".join(s.split())

# 1. Inspect Nav
print("--- 1. NAVBAR ---")
nav_match = re.search(r'<nav[^>]*>.*?</nav>', html, re.DOTALL)
if nav_match:
    print(nav_match.group(0)[:1500])

# 2. Inspect Loader
print("\n--- 2. LOADER ---")
loader_match = re.search(r'<div class="loader".*?</div>\s*</div>\s*</div>', html, re.DOTALL)
loader_chunk = re.search(r'<div class="loader">(.*?)<main', html, re.DOTALL)
if loader_chunk:
    print(loader_chunk.group(1)[:2000])

# 3. Inspect Main Content / Sections
print("\n--- 3. SECTIONS IN MAIN ---")
main_match = re.search(r'<main[^>]*>(.*?)</main>', html, re.DOTALL)
if main_match:
    main_html = main_match.group(1)
    # Find all top-level sections inside main
    sections = re.findall(r'(<(?:section|div|footer)[^>]*class="[^"]*(?:section|works|studio|footer|hero)[^"]*"[^>]*>.*?</(?:section|div|footer)>)', main_html, re.DOTALL)
    print(f"Found {len(sections)} main section blocks")
    for i, s in enumerate(sections):
        # find class
        cls = re.search(r'class="([^"]*)"', s)
        print(f"\n>> Section {i}: class='{cls.group(1) if cls else ''}' (len {len(s)})")
        # print text sample
        clean = clean_text(re.sub(r'<[^>]+>', ' ', s))
        print(f"Text sample: {clean[:200]}...")

# 4. Also check projects list in detail
print("\n--- 4. PROJECTS / WORKS LIST ---")
works_match = re.search(r'<div[^>]*class="[^"]*nbr-projects[^"]*"[^>]*>.*?</section>', html, re.DOTALL)
if not works_match:
    works_match = re.search(r'<section[^>]*id="works"[^>]*>.*?</section>', html, re.DOTALL)
if works_match:
    work_items = re.findall(r'<div[^>]*role="listitem"[^>]*>(.*?)</div>\s*</div>', works_match.group(0), re.DOTALL)
    print(f"Found {len(work_items)} work items")
    for idx, item in enumerate(work_items):
        clean = clean_text(re.sub(r'<[^>]+>', ' ', item))
        imgs = re.findall(r'src="([^"]+)"', item)
        links = re.findall(r'href="([^"]+)"', item)
        print(f"Work {idx}: Text: {clean[:100]} | Imgs: {imgs} | Links: {links}")

# 5. Studio / About section
print("\n--- 5. STUDIO SECTION ---")
studio_match = re.search(r'<section[^>]*id="studio"[^>]*>.*?</section>', html, re.DOTALL)
if studio_match:
    clean = clean_text(re.sub(r'<[^>]+>', ' ', studio_match.group(0)))
    print("Studio text:", clean[:800])

# 6. Footer section
print("\n--- 6. FOOTER SECTION ---")
footer_match = re.search(r'<footer[^>]*>.*?</footer>', html, re.DOTALL)
if footer_match:
    print(footer_match.group(0)[:1500])
