import urllib.request
import re
import os

url = 'https://www.noth.in/'
headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'}
req = urllib.request.Request(url, headers=headers)
with urllib.request.urlopen(req) as resp:
    html = resp.read().decode('utf-8')

with open('nothin_raw.html', 'w', encoding='utf-8') as f:
    f.write(html)

print('Saved nothin_raw.html, length:', len(html))

# Find CSS
css_links = re.findall(r'href=[\'"]([^\'"]+?\.css)[\'"]', html)
print('Found CSS links:', len(css_links))
for i, css_url in enumerate(css_links):
    if css_url.startswith('//'):
        css_url = 'https:' + css_url
    elif css_url.startswith('/'):
        css_url = 'https://www.noth.in' + css_url
    print(f'Fetching CSS {i}: {css_url}')
    try:
        req_css = urllib.request.Request(css_url, headers=headers)
        with urllib.request.urlopen(req_css) as c_resp:
            css_data = c_resp.read().decode('utf-8')
        with open(f'nothin_style_{i}.css', 'w', encoding='utf-8') as f:
            f.write(css_data)
        print(f'Saved nothin_style_{i}.css, size: {len(css_data)}')
    except Exception as e:
        print(f'Error fetching {css_url}: {e}')

# Find JS
js_links = re.findall(r'src=[\'"]([^\'"]+?\.js)[\'"]', html)
print('Found JS links:', len(js_links))
for i, js_url in enumerate(js_links):
    print(f'JS link {i}: {js_url}')
