import os
import urllib.request

os.makedirs('public/assets/fonts', exist_ok=True)

fonts = {
    'PPNeueMontreal-Thin.woff2': 'https://cdn.prod.website-files.com/6a0c501c42b9751b78a9d1a7/6a0c501c42b9751b78a9d1ce_PPNeueMontreal-Thin.woff2',
    'PPNeueMontreal-Light.woff2': 'https://cdn.prod.website-files.com/6a0c501c42b9751b78a9d1a7/6a0c501c42b9751b78a9d1d6_PPNeueMontreal-Light.woff2',
    'PPNeueMontreal-Book.woff2': 'https://cdn.prod.website-files.com/6a0c501c42b9751b78a9d1a7/6a0c501c42b9751b78a9d1cf_PPNeueMontreal-Book.woff2',
    'PPNeueMontreal-Regular.woff2': 'https://cdn.prod.website-files.com/6a0c501c42b9751b78a9d1a7/6a0c501c42b9751b78a9d1cd_PPNeueMontreal-Regular.woff2',
    'PPNeueMontreal-Medium.woff2': 'https://cdn.prod.website-files.com/6a0c501c42b9751b78a9d1a7/6a0c501c42b9751b78a9d1cc_PPNeueMontreal-Medium.woff2',
    'PPNeueMontreal-SemiBold.woff2': 'https://cdn.prod.website-files.com/6a0c501c42b9751b78a9d1a7/6a0c501c42b9751b78a9d1d2_PPNeueMontreal-SemiBold.woff2',
    'PPNeueMontreal-Bold.woff2': 'https://cdn.prod.website-files.com/6a0c501c42b9751b78a9d1a7/6a0c501c42b9751b78a9d1d4_PPNeueMontreal-Bold.woff2'
}

headers = {'User-Agent': 'Mozilla/5.0'}
for fname, url in fonts.items():
    dest = os.path.join('public/assets/fonts', fname)
    if not os.path.exists(dest):
        print(f"Downloading {fname}...")
        try:
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(req) as resp, open(dest, 'wb') as f:
                f.write(resp.read())
            print(f"Saved {fname} ({os.path.getsize(dest)} bytes)")
        except Exception as e:
            print(f"Failed {fname}: {e}")
