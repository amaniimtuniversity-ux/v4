#!/usr/bin/env python3
"""Build ONE 4K plate for EP96: python3 oneplate96.py <name>"""
import sys, gc, os
from PIL import Image, ImageFilter
Image.MAX_IMAGE_PIXELS = None
TW, TH = 3840, 2160

# name: (file, crop box as fractions or None, brightness multiplier)
SPEC = {
    'sls_launch':      ('sls_launch.jpg', (0.22, 0.00, 0.82, 1.00), 1.05),
    'sls_liftoff':     ('sls_liftoff.jpg', None, 1.0),
    'crew':            ('crew_observe.jpg', (0.05, 0.10, 0.95, 0.95), 2.45),
    'earth_window':    ('earth_home.jpg', (0.10, 0.14, 0.95, 0.86), 1.55),
    'earth_crescent':  ('earth_crescent.jpg', (0.18, 0.18, 0.86, 0.82), 1.35),
    'earth_from_orion': ('earth_orion.jpg', None, 1.35),
    'earthset':        ('earthset.jpg', None, 1.0),
    'earthset_limb':   ('earthset_limb.jpg', (0.30, 0.20, 0.88, 0.82), 1.9),
    'moon_scar':       ('moon_scar.jpg', None, 1.0),
    'moon_vavilov':    ('moon_vavilov.jpg', None, 1.0),
    'moon_birkhoff':   ('moon_birkhoff.jpg', None, 1.25),
    'moon_terminator': ('moon_terminator.jpg', (0.10, 0.20, 0.95, 0.90), 2.20),
    'moon_limb':       ('moon_limb_earth.jpg', (0.08, 0.30, 0.95, 0.95), 2.00),
    'splash':          ('splash_capsule.jpg', None, 1.0),
    'recovery':        ('splash_recovery.jpg', None, 1.0),
    'heat_shield':     ('heat_shield.jpg', (0.06, 0.02, 0.94, 0.98), 1.0),
    'moon_window':     ('moon_close.jpg', (0.00, 0.10, 0.95, 1.00), 1.1),
}

name = sys.argv[1]
fn, box, gain = SPEC[name]
im = Image.open(f'/home/user/ep96_assets/raw/{fn}')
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
os.makedirs('/home/user/ep96_assets/plate', exist_ok=True)
out.save(f'/home/user/ep96_assets/plate/{name}.jpg', quality=93, subsampling=1)
print(f'{name}: {TW}x{TH} scale {sc:.2f}')
