import re

with open('nothin_main_bundle.js', 'r', encoding='utf-8') as f:
    code = f.read()

print("File size:", len(code))

# Check for popular libraries
libs = ['gsap', 'ScrollTrigger', 'SplitType', 'SplitText', 'Lenis', 'three', 'matter', 'barba', 'taxi', 'flip', 'motion']
for lib in libs:
    m = re.findall(rf'\b{lib}\b', code, re.I)
    print(f"Library '{lib}': {len(m)} occurrences")

# Find function names, export names, or module definitions
modules = re.findall(r'(?:function\s+([a-zA-Z0-9_$]+)|const\s+([a-zA-Z0-9_$]+)\s*=\s*(?:function|\([^)]*\)\s*=>))', code)
print(f"Found {len(modules)} functions/const declarations")

# Let's search for selectors in the code
selectors = set(re.findall(r'querySelector(?:All)?\([\'"]([^\'"]+)[\'"]\)', code))
print(f"\n=== SELECTORS FOUND IN MAIN BUNDLE ({len(selectors)}) ===")
for s in sorted(selectors):
    print("  ", s)

# Let's search for classList operations
class_ops = set(re.findall(r'classList\.(?:add|remove|toggle)\([\'"]([^\'"]+)[\'"]\)', code))
print(f"\n=== CLASSLIST MODIFICATIONS ({len(class_ops)}) ===")
for c in sorted(class_ops):
    print("  ", c)
