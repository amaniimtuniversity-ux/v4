#!/usr/bin/env python3
"""Build ONE 4K plate: python3 oneplate.py <name>"""
import sys, gc, os
from PIL import Image, ImageFilter
Image.MAX_IMAGE_PIXELS = None
TW, TH = 3840, 2160

# name: (file, crop box as fractions or None, brightness multiplier)
SPEC = {
    'mw_core':    ('mw_core.png',            None, 1.0),
    'carina':     ('01M912197P56F57W76FA1F75HH.jpg', (0.06, 0.26, 0.94, 0.76), 1.0),
    'abell':      ('01M8YEM6DKGDVYNZAXYC0F3DBX.jpg', (0.05, 0.15, 0.95, 0.90), 1.0),
    'fornax':     ('01M90ZZTSTZEH4SZN6SVCJZVN4.jpg', (0.05, 0.12, 0.95, 0.88), 1.0),
    'galcenter':  ('01M91239P2E7R443PXVB8R7Y3H.jpg', (0.14, 0.0, 0.86, 1.0), 1.0),
    'goddard':    ('goddard.jpg',            None, 1.0),
    'launch_sun': ('launch_sun.jpg',         None, 1.0),
    'pad':        ('pad.jpg',                None, 1.0),
    'transport':  ('transport.jpg',          None, 1.0),
    'solar':      ('solar.jpg',              None, 1.0),
    'plaque':     ('plaque.jpg',             None, 1.0),
    'cgi_masks':  ('cgi_masks.jpg',          None, 1.0),
    'cgi_panel':  ('cgi_panel.jpg',          None, 1.0),
    'arrival':    ('arrival.jpg',            None, 1.0),
    'cgi_ship':   ('cgi_ship.jpg',           None, 1.0),
}

name = sys.argv[1]
fn, box, gamma = SPEC[name]
im = Image.open(f'/home/user/.cache/ep87/raw/{fn}')
im.draft('RGB', (TW * 2, TH * 2))
src = im.convert('RGB')
if box:
    src = src.crop((int(box[0] * src.width), int(box[1] * src.height),
                    int(box[2] * src.width), int(box[3] * src.height)))
sc = max(TW / src.width, TH / src.height)
sw, sh = max(TW, int(src.width * sc + 0.5)), max(TH, int(src.height * sc + 0.5))
out = src.resize((sw, sh), Image.LANCZOS)
del src, im
gc.collect()
l, t = (sw - TW) // 2, (sh - TH) // 2
out = out.crop((l, t, l + TW, t + TH))
out = out.filter(ImageFilter.UnsharpMask(radius=1.8 if sc > 1.0 else 1.4,
                                         percent=70 if sc > 1.0 else 45, threshold=3))
os.makedirs('/home/user/.cache/ep87/plate', exist_ok=True)
out.save(f'/home/user/.cache/ep87/plate/{name}.jpg', quality=93, subsampling=1)
print(f'{name}: {TW}x{TH} scale {sc:.2f}')
