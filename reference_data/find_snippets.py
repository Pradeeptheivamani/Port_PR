import re

with open('nothin_main_bundle.js', 'r', encoding='utf-8') as f:
    code = f.read()

# Let's search for mentions of loader, cursor, works, glitch, faq
sections = ['loader', 'cursor', 'hero', 'works', 'glitch', 'faq', 'lenis', 'taxi']

for sec in ['loader', 'cursor', 'works-word', 'faq', 'glitch', 'sound']:
    print(f"\n=================== SECTION: {sec} ===================")
    matches = [m.start() for m in re.finditer(re.escape(sec), code, re.I)]
    print(f"Found {len(matches)} occurrences")
    for pos in matches[:3]:
        start = max(0, pos - 150)
        end = min(len(code), pos + 350)
        print("--- SNIPPET ---")
        print(code[start:end])
