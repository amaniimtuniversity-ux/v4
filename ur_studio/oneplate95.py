#!/usr/bin/env python3
"""Build ONE 4K plate for EP95: python3 oneplate95.py <name>"""
import sys, gc, os
from PIL import Image, ImageFilter
Image.MAX_IMAGE_PIXELS = None
TW, TH = 3840, 2160

# name: (file, crop box as fractions or None, brightness multiplier)
SPEC = {
    'venus_global':    ('venus_global.jpg', None, 1.10),
    'venus_north':     ('venus_north.jpg', None, 1.0),
    'venus_npole':     ('venus_npole.jpg', (0.02, 0.02, 0.98, 0.90), 1.0),
    'venus_3d':        ('venus_3d.jpg', None, 1.0),
    'venus_gula':      ('venus_gula.jpg', None, 1.0),
    'venus_sif':       ('venus_sif.jpg', None, 1.0),
    'venus_craters':   ('venus_craters.jpg', None, 1.0),
    'venus_crater':    ('venus_crater.jpg', None, 1.0),
    'venus_coronae':   ('venus_coronae.jpg', (0.04, 0.10, 0.52, 0.90), 1.05),
    'venus_transit171': ('venus_transit171.jpg', None, 1.0),
    'venus_transit304': ('venus_transit304.jpg', None, 1.0),
    'earth':           ('earth_a.jpg', None, 1.0),
    'earth_moon':      ('earth_moon_voyager.jpg', None, 1.05),
    'sun_xray':        ('sun_xray.jpg', None, 1.0),
}

name = sys.argv[1]
fn, box, gain = SPEC[name]
im = Image.open(f'/home/user/ep95_assets/raw/{fn}')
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
if gain != 1.0:
    out = out.point(lambda v: min(255, int(v * gain)))
os.makedirs('/home/user/ep95_assets/plate', exist_ok=True)
out.save(f'/home/user/ep95_assets/plate/{name}.jpg', quality=93, subsampling=1)
print(f'{name}: {TW}x{TH} scale {sc:.2f}')
