import os
import urllib.request

os.makedirs('public/assets/images', exist_ok=True)
os.makedirs('public/assets/videos', exist_ok=True)

assets = {
    # Loader assets
    'bonbon.webp': 'https://cdn.prod.website-files.com/6a0c501c42b9751b78a9d1a7/6a101bf4d60716b3d6959657_bonbon.webp',
    'coeur.webp': 'https://cdn.prod.website-files.com/6a0c501c42b9751b78a9d1a7/6a101bf4026551468ed05521_coeur-bulle-nb.webp',
    'papier.webp': 'https://cdn.prod.website-files.com/6a0c501c42b9751b78a9d1a7/6a101bf3288a762026817436_papier-froisse.webp',
    'star.webp': 'https://cdn.prod.website-files.com/6a0c501c42b9751b78a9d1a7/6a101bf33377567d8f2bd507_asterix.webp',
    'chewinggum.webp': 'https://cdn.prod.website-files.com/6a0c501c42b9751b78a9d1a7/6a101c34913dd6111b16324e_chwing.webp',
    
    # 3D Objects & Studio grid
    'saussice.webp': 'https://cdn.prod.website-files.com/6a0c501c42b9751b78a9d1a7/6a31722974b25426299f5e83_saussice-V2.webp',
    'boule.webp': 'https://cdn.prod.website-files.com/6a0c501c42b9751b78a9d1a7/6a317205d7b275b2d2985000_boule-chelou-coline-V2.webp',
    'beton.webp': 'https://cdn.prod.website-files.com/6a0c501c42b9751b78a9d1a7/6a3171d9fb2a39d8054e9252_beton-plastic-V2.webp',
    'ballon_bureau.webp': 'https://cdn.prod.website-files.com/6a0c501c42b9751b78a9d1a7/6a3172364e89f407c6f0469a_ballon-bureau-V2.webp',
    'smiley.webp': 'https://cdn.prod.website-files.com/6a0c501c42b9751b78a9d1a7/6a3a7084cbb4dfa4268c289f_smiley.webp',
    'ballon.webp': 'https://cdn.prod.website-files.com/6a0c501c42b9751b78a9d1a7/6a3a7084cd10902f9b8c60cb_ballon.webp',
    'piniata.webp': 'https://cdn.prod.website-files.com/6a0c501c42b9751b78a9d1a7/6a3a7084f7d5b72a2a90fb9f_piniata.webp',
    'sac_plastic.webp': 'https://cdn.prod.website-files.com/6a0c501c42b9751b78a9d1a7/6a3a708485f3984771b5bfc0_sac-plastic.webp',
    'bouee.webp': 'https://cdn.prod.website-files.com/6a0c501c42b9751b78a9d1a7/6a3a70843445399a04fbee92_bouee.webp',
    'cube.webp': 'https://cdn.prod.website-files.com/6a0c501c42b9751b78a9d1a7/6a3a70847eeb828c7456d387_cube.webp',
    'chien.webp': 'https://cdn.prod.website-files.com/6a0c501c42b9751b78a9d1a7/6a3a708485f3984771b5bfd6_chien.webp',
    'glitch_ascenseur.webp': 'https://cdn.prod.website-files.com/6a0c501c42b9751b78a9d1a7/6a32453603101dc16b515779_a69d519b418ba234ececf4336989bfd0_260407_NOTHIN_KV08_1X1.webp',
    'hero_bg.webp': 'https://noth-in.b-cdn.net/freepik__photography-frontal-shot-of-a-huge-large-169-white__495122.webp'
}

headers = {'User-Agent': 'Mozilla/5.0'}
for fname, url in assets.items():
    dest = os.path.join('public/assets/images', fname)
    if not os.path.exists(dest):
        print(f"Downloading {fname} from {url}...")
        try:
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(req) as resp, open(dest, 'wb') as f:
                f.write(resp.read())
            print(f"Saved {fname} ({os.path.getsize(dest)} bytes)")
        except Exception as e:
            print(f"Failed {fname}: {e}")

# Video
video_url = 'https://noth-in.b-cdn.net/showreel-nothin_DEF.mp4'
video_dest = 'public/assets/videos/showreel.mp4'
if not os.path.exists(video_dest):
    print(f"Downloading showreel video...")
    try:
        req = urllib.request.Request(video_url, headers=headers)
        with urllib.request.urlopen(req) as resp, open(video_dest, 'wb') as f:
            f.write(resp.read())
        print(f"Saved showreel.mp4 ({os.path.getsize(video_dest)} bytes)")
    except Exception as e:
        print(f"Failed showreel: {e}")
