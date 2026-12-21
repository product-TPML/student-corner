"""Build cms/index.html: the journalism page as one file to paste into a CMS.

dist/index.html already has its CSS and JS inline. This copies it and turns every
relative path (images, favicons) into a full URL under BASE, so the only outside
files are the images and Google Fonts.

usage: python -I tools/make_cms_page.py [base URL]
The default base is the GitHub Pages copy of dist/. Pass another base if the images
move (for example to the CMS's own image library); keep the same folder layout.
"""
import os
import re
import sys
from urllib.parse import urljoin

BASE = sys.argv[1] if len(sys.argv) > 1 else 'https://product-tpml.github.io/student-corner/dist/'
if not BASE.endswith('/'):
    BASE += '/'

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'dist', 'index.html')
OUT = os.path.join(ROOT, 'cms', 'index.html')

# Not relative: a scheme (https:, data:, mailto:), //host, #anchor, ?query, /root, or an encoded # (SVG url(%23id))
ABSOLUTE = re.compile(r'^(?:[a-z][a-z0-9+.-]*:|//|#|\?|/|%23)', re.I)
ATTR = re.compile(r'\b(src|href)="([^"]+)"')
CSS_URL = re.compile(r"""url\((['"]?)([^)'"]+)\1\)""")

html = open(SRC, encoding='utf-8-sig').read()  # drop the BOM
changed = []


def absolute(path):
    if ABSOLUTE.match(path):
        return path
    full = urljoin(BASE, path)
    changed.append((path, full))
    return full


html = ATTR.sub(lambda m: f'{m.group(1)}="{absolute(m.group(2))}"', html)
html = CSS_URL.sub(lambda m: f'url({m.group(1)}{absolute(m.group(2))}{m.group(1)})', html)

left = [v for _, v in ATTR.findall(html) if not ABSOLUTE.match(v)]
left += [v for _, v in CSS_URL.findall(html) if not ABSOLUTE.match(v)]
assert not left, f'relative paths left: {left}'

head = '<!doctype html>'
assert html.lower().startswith(head), html[:40]
html = html[:len(head)] + '\n<!-- Built by tools/make_cms_page.py from dist/index.html. Edit that file and rebuild; do not edit this one. -->' + html[len(head):]

os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, 'w', encoding='utf-8', newline='\n') as f:
    f.write(html)

for path, full in changed:
    print(f'{path} -> {full}')
print(f'{len(changed)} paths made absolute; wrote {OUT} ({os.path.getsize(OUT) // 1024} KB)')
