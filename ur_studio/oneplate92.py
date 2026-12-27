#!/usr/bin/env python3
"""Build ONE 4K plate: python3 oneplate.py <name>"""
import sys, gc, os
from PIL import Image, ImageFilter
Image.MAX_IMAGE_PIXELS = None
TW, TH = 3840, 2160

# name: (file, crop box as fractions or None, brightness multiplier)
SPEC = {
    'mars_hubble': ('mars_hubble.jpg', None, 1.0),
    'mars_topo': ('mars_topo.jpg', None, 1.0),
    'mars_ice_north': ('mars_ice_north.jpg', (0.0, 0.0, 1.0, 0.84), 1.0),
    'mars_south_layers': ('mars_south_layers.jpg', None, 1.0),
    'ice_crater': ('ice_crater.jpg', None, 1.0),
    'swim_map': ('swim_map.jpg', None, 1.0),
    'jezero_kodiak': ('jezero_kodiak.jpg', None, 1.0),
    'route_delta': ('route_delta.jpg', None, 1.0),
    'nirgal_vallis': ('nirgal_vallis.jpg', None, 1.0),
    'curiosity_selfie': ('curiosity_selfie.jpg', None, 1.0),
    'curiosity_navcam': ('curiosity_navcam.jpg', None, 1.0),
    'mount_sharp': ('mount_sharp.jpg', (0.02, 0.0, 0.62, 1.0), 1.0),
    'murray_buttes': ('murray_buttes.jpg', (0.05, 0.0, 0.55, 1.0), 1.0),
    'dust_storm': ('dust_storm.jpg', None, 1.0),
    'maven_hardware': ('maven_hardware.jpg', None, 1.0),
    'perseverance_selfie': ('perseverance_selfie.jpg', None, 1.0),
    'sample_tube': ('sample_tube.jpg', None, 1.0),
    'mawrth_vallis': ('mawrth2.jpg', None, 1.0),
    'kasei_vallis': ('kasei.jpg', None, 1.0),
    'clouds': ('clouds.jpg', None, 1.0),
    'sun_rays': ('sun_rays.jpg', None, 1.0),
}

name = sys.argv[1]
fn, box, gamma = SPEC[name]
im = Image.open(f'/home/user/.cache/ep92/raw/{fn}')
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
os.makedirs('/home/user/.cache/ep92/plate', exist_ok=True)
out.save(f'/home/user/.cache/ep92/plate/{name}.jpg', quality=93, subsampling=1)
print(f'{name}: {TW}x{TH} scale {sc:.2f}')
