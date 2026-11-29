import os
import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

srcs = re.findall(r'(?:src|href)=[\'"](/assets/[^\'"]+)[\'"]', html)
print(f"Checking {len(srcs)} local asset links:")
missing = []
for s in set(srcs):
    rel_path = s.lstrip('/')
    pub_path = os.path.join('public', rel_path)
    dist_path = os.path.join('dist', rel_path)
    if not (os.path.exists(pub_path) or os.path.exists(dist_path)):
        missing.append(s)
        print(f"  [MISSING]: {s}")
    else:
        print(f"  [OK]: {s}")

if not missing:
    print("\nALL ASSET LINKS EXIST AND ARE VALID!")
else:
    print(f"\n{len(missing)} ASSETS MISSING!")
