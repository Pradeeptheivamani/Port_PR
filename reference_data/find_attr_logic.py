import os
import re

for fname in os.listdir('.'):
    if fname.endswith(('.js', '.html', '.css')):
        with open(fname, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
            for attr in ['no-scroll', 'line', 'opacity', 'works-word-block']:
                m = re.findall(rf'(\[?{attr}\]?\s*[:=,\{{]\s*[^;\}}\n]+)', content)
                if m:
                    print(f"File {fname} matches {attr}: {len(m)}")
                    for sample in m[:3]:
                        print("   ", sample[:100])
