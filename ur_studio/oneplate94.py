#!/usr/bin/env python3
"""Build ONE 4K plate for EP94: python3 oneplate94.py <name>"""
import sys, gc, os
from PIL import Image, ImageFilter
Image.MAX_IMAGE_PIXELS = None
TW, TH = 3840, 2160

# name: (file, crop box as fractions or None, brightness multiplier)
SPEC = {
    'europa_galileo':   ('europa_galileo.jpg', None, 1.0),
    'europa_juno':      ('europa_juno.jpg', None, 1.05),
    'europa_chaos':     ('europa_chaos.jpg', None, 1.0),
    'europa_bands':     ('europa_bands.jpg', None, 1.0),
    'jupiter_grs':      ('jupiter_grs.jpg', (0.20, 0.30, 0.80, 0.72), 1.0),
    'jupiter_far':      ('jupiter_cassini.jpg', None, 1.1),
    'jupiter_limb':     ('jupiter_cassini2.jpg', None, 1.0),
    'io':               ('io_galileo.jpg', None, 1.0),
    'ganymede':         ('ganymede_global.jpg', None, 1.0),
    'mars':             ('mars.jpg', None, 1.0),
    'clipper_room':     ('clipper_room.jpg', None, 1.0),
    'clipper_arrays':   ('clipper_arrays.jpg', None, 1.0),
    'earth_africa':     ('earth_africa.jpg', None, 1.0),
    'earth_limb':       ('earth_limb.jpg', None, 1.0),
}

name = sys.argv[1]
fn, box, gain = SPEC[name]
im = Image.open(f'/home/user/ep94_assets/raw/{fn}')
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
os.makedirs('/home/user/ep94_assets/plate', exist_ok=True)
out.save(f'/home/user/ep94_assets/plate/{name}.jpg', quality=93, subsampling=1)
print(f'{name}: {TW}x{TH} scale {sc:.2f}')
