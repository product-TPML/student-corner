"""Build the front-page WebPs for the DH Premium student page.

usage: python -I make_pages.py <scan folder> <dist/frontpages folder>
"""
import sys, os, pymupdf
from PIL import Image, ImageOps
Image.MAX_IMAGE_PIXELS = None
src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)

def load(name, want_w):
    p = os.path.join(src, name)
    if name.lower().endswith('.pdf'):
        pg = pymupdf.open(p)[0]
        z = want_w * 1.6 / pg.rect.width
        pix = pg.get_pixmap(matrix=pymupdf.Matrix(z, z))
        return Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
    im = Image.open(p)
    if im.format == 'JPEG':
        im.draft(im.mode, (want_w * 2, want_w * 4))
    return im

def tone(im, paper, ink):
    g = ImageOps.autocontrast(im.convert('L'), cutoff=(0.5, 2))
    if paper is None:
        return g.convert('RGB')
    return ImageOps.colorize(g, black=ink, white=paper)

def crop_ratio(im, ratio, pad=None):  # ratio = w/h; keep the top, centre horizontally
    w, h = im.size
    if w / h > ratio and pad:  # wider page: keep full width, extend the bottom with paper colour
        canvas = Image.new('RGB', (w, round(w / ratio)), pad)
        canvas.paste(im, (0, 0))
        return canvas
    if w / h > ratio:
        nw = round(h * ratio); x = (w - nw) // 2
        return im.crop((x, 0, x + nw, h))
    return im.crop((0, 0, w, round(w / ratio)))

def save(im, fname, w, h=None, q=72):
    h = h or round(im.height * w / im.width)
    im = im.resize((w, h), Image.LANCZOS)
    im.save(os.path.join(out, fname), 'WEBP', quality=q, method=6)
    print(fname, im.size, os.path.getsize(os.path.join(out, fname)) // 1024, 'KB')

# Intro: 5:7 pages, aged per era (paper / ink match the intro sheet colours)
INTRO = [
    ('1948', 'DH 1st edition June17th  1948.tif', '#e7dcc2', '#2a2418'),
    ('1956', 'DH1956Nov02- New Mysore State formation.jpg', '#ebe1c9', '#2a2418'),
    ('1965', 'DH1965Jan25-Sharavathi Inauguration page.jpg', '#efe6d2', '#221f18'),
    ('1983', 'DH1983Jan10- Non Congress Government.jpg', '#f2ede2', '#1c1c1c'),
    ('1996', 'DH1996May29pg01Devegowda to be new PM.tif', '#f5f1e8', '#181818'),
    ('2000', 'DH2000Aug01pg01-Rajkimar Kidnapped.tif', '#f8f5ee', '#141414'),
    ('2008', 'dh_b_b_gc31_page 1.pdf', None, None),
    ('2025', 'DH2025May20- Booker Award- Banu Mushtaq.pdf', None, None),
]
for year, name, paper, ink in INTRO:
    im = load(name, 1000)
    im = tone(im, paper, ink) if paper else im.convert('RGB')
    save(crop_ratio(im, 5 / 7, paper or '#ffffff'), f'intro-{year}.webp', 1000, 1400, q=62)

# Hero: three whole pages, natural shape
HERO = [
    ('hero-1956.webp', 'DH1956Oct22- First CM of Mysore state –Nijalingappa.jpg', '#f1e6cc', '#2a2418'),
    ('hero-1948.webp', 'DH 1st edition June17th  1948 supplement pg01.pdf', '#ebe1c9', '#2a2418'),
    ('hero-2025.webp', 'DH2025May20- Booker Award- Banu Mushtaq.pdf', None, None),
]
for fname, name, paper, ink in HERO:
    im = load(name, 800)
    im = tone(im, paper, ink) if paper else im.convert('RGB')
    save(crop_ratio(im, 0.69, paper or '#ffffff'), fname, 800, q=65)
