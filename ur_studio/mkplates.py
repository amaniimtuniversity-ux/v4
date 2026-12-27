#!/usr/bin/env python3
"""EP84: 4K plates (3840x2160) from the Titan / Dragonfly pulls."""
import os
import urllib.request, urllib.parse
from PIL import Image, ImageFilter

Image.MAX_IMAGE_PIXELS = None
UA = {'User-Agent': 'UnseenRealityStudio/1.0'}
RAW = '/home/user/.cache/ep84/raw'
OUT = '/home/user/.cache/ep84/plate'
TW, TH = 3840, 2160

# PIA08113 is only reachable as a huge ~orig; grab it once
if not os.path.exists(f'{RAW}/huygensmap.jpg'):
    col = __import__('json').loads(urllib.request.urlopen(urllib.request.Request(
        'https://images-api.nasa.gov/asset/PIA08113', headers=UA), timeout=60).read())
    url = [i['href'] for i in col['collection']['items'] if i['href'].endswith('~orig.jpg')][0]
    open(f'{RAW}/huygensmap.jpg', 'wb').write(
        urllib.request.urlopen(urllib.request.Request(urllib.parse.quote(url, safe=':/?=&%~'), headers=UA),
                               timeout=900).read())

SPEC = {
    'titanmosaic': ('titanmosaic.jpg', (0.0, 0.06, 1.0, 0.94)),
    'titannorth':  ('titannorth.jpg', None),
    'geolmap':     ('geolmap.jpg', (0.02, 0.04, 0.98, 0.96)),
    'mountains':   ('mountains.jpg', None),
    'lakes':       ('lakes.jpg', None),
    'huygensmap':  ('huygensmap.jpg', (0.02, 0.10, 0.98, 0.90)),
    'mosaic2005':  ('mosaic2005.jpg', None),
    'gsfc':        ('gsfc.jpg', None),
    'hga':         ('dfly_hga.jpg', None),
    'tap':         ('dfly_tap.jpg', None),
    'navcam':      ('dfly_navcam.jpg', None),
    'fheavy':      ('fheavy.jpg', (0.0, 0.16, 1.0, 0.92)),
}
os.makedirs(OUT, exist_ok=True)
for name, (fn, box) in SPEC.items():
    im = Image.open(f'{RAW}/{fn}')
    im.draft('RGB', (TW * 2, TH * 2))          # DCT-scaled decode keeps 4K renders inside 2 GB
    src = im.convert('RGB')
    if box:
        src = src.crop((int(box[0] * src.width), int(box[1] * src.height),
                        int(box[2] * src.width), int(box[3] * src.height)))
    sc = max(TW / src.width, TH / src.height)
    sw, sh = max(TW, int(src.width * sc + 0.5)), max(TH, int(src.height * sc + 0.5))
    out = src.resize((sw, sh), Image.LANCZOS)
    l, t = (sw - TW) // 2, (sh - TH) // 2
    out = out.crop((l, t, l + TW, t + TH))
    up = sc > 1.0
    out = out.filter(ImageFilter.UnsharpMask(radius=1.8 if up else 1.4,
                                             percent=70 if up else 45, threshold=3))
    out.save(f'{OUT}/{name}.jpg', quality=93, subsampling=1)
    print(f'{name}: {src.width}x{src.height} -> {TW}x{TH} ({sc:.2f}x)')
