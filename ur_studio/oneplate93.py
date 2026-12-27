#!/usr/bin/env python3
"""Build ONE 4K plate: python3 oneplate.py <name>"""
import sys, gc, os
from PIL import Image, ImageFilter
Image.MAX_IMAGE_PIXELS = None
TW, TH = 3840, 2160

# name: (file, crop box as fractions or None, brightness multiplier)
SPEC = {
    'sun_venus': ('sun_venus.jpg', None, 1.0),
    'sun_eclipse': ('sun_eclipse.jpg', None, 1.0),
    'prom': ('prom.jpg', None, 1.0),
    'earth': ('earth.jpg', None, 1.0),
    'city_iss': ('city_iss.jpg', None, 1.0),
    'jupiter': ('jupiter.jpg', None, 1.0),
    'jupiter2': ('jupiter2.jpg', None, 1.0),
    'saturn': ('saturn.jpg', None, 1.0),
    'neptune': ('neptune.jpg', None, 1.0),
    'mercury': ('mercury.jpg', None, 1.0),
    'venus': ('venus.jpg', None, 1.0),
    'galaxy': ('galaxy.jpg', None, 1.0),
    'galaxy_strip': ('galaxy2.jpg', None, 1.0),
    'galaxy_core': ('galaxy3.jpg', None, 1.0),
    'pale_blue_dot': ('pale_blue_dot.jpg', None, 1.0),
    'jupiter_marble': ('jupiter_marble.jpg', None, 1.0),
    'glimpse': ('glimpse.jpg', None, 1.0),
}

name = sys.argv[1]
fn, box, gamma = SPEC[name]
im = Image.open(f'/home/user/.cache/ep93/raw/{fn}')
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
os.makedirs('/home/user/.cache/ep93/plate', exist_ok=True)
out.save(f'/home/user/.cache/ep93/plate/{name}.jpg', quality=93, subsampling=1)
print(f'{name}: {TW}x{TH} scale {sc:.2f}')
