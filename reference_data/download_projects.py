import os
import urllib.request

vignettes = {
    'vignette_subsaver.webp': 'https://cdn.prod.website-files.com/6a2679b9acc91890e34df140/6a319bb9740ace5d22b1065c_work-vignette-utopia-V2.webp',
    'vignette_scheme.webp': 'https://cdn.prod.website-files.com/6a2679b9acc91890e34df140/6a319bce1522d2bb4973451c_work-vignette-aurbse-V2.webp',
    'vignette_agrinova.webp': 'https://cdn.prod.website-files.com/6a2679b9acc91890e34df140/6a319be381e9a44c6244424b_work-vignette-in-cognita-V3.webp',
    'vignette_grievance.webp': 'https://cdn.prod.website-files.com/6a2679b9acc91890e34df140/6a319c01066b4f2379f3db78_work-vignette-lgm-V2.webp',
    'vignette_leetcode.webp': 'https://cdn.prod.website-files.com/6a2679b9acc91890e34df140/6a319bf45a0a1fa70477531a_work-vignette-haptify-V2.webp'
}

headers = {'User-Agent': 'Mozilla/5.0'}
for fname, url in vignettes.items():
    dest = os.path.join('public/assets/images', fname)
    if not os.path.exists(dest):
        try:
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(req) as resp, open(dest, 'wb') as f:
                f.write(resp.read())
            print(f"Saved {fname} ({os.path.getsize(dest)} bytes)")
        except Exception as e:
            print(f"Failed {fname}: {e}")
