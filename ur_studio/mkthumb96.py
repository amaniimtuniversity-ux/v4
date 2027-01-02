#!/usr/bin/env python3
"""EP96 thumbnail, 3840x2160."""
from PIL import Image, ImageDraw, ImageFont

W, H = 3840, 2160
FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
FR = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
YELLOW = (244, 185, 66)
WHITE = (255, 255, 255)
GREY = (168, 182, 200)

base = Image.open('/home/user/ep96_assets/plate/earthset.jpg').convert('RGB').resize((W, H), Image.LANCZOS)

grad = Image.new('L', (W, 1), 0)
gpx = grad.load()
for x in range(W):
    a = 226 if x < int(W * 0.34) else max(0, int(226 * (1 - (x - W * 0.34) / (W * 0.16))))
    gpx[x, 0] = min(255, a)
dark = Image.new('RGB', (W, H), (6, 8, 14))
base = Image.composite(dark, base, grad.resize((W, H)))

v = Image.new('L', (1, H), 0)
vpx = v.load()
for y in range(H):
    vpx[0, y] = max(0, int(160 * ((y - H * 0.55) / (H * 0.45)) ** 1.4)) if y > H * 0.55 else 0
base = Image.composite(dark, base, v.resize((W, H)))

d = ImageDraw.Draw(base)


def tracked(xy, text, fnt, fill, track):
    x, y = xy
    for ch in text:
        d.text((x, y), ch, font=fnt, fill=fill)
        x += d.textlength(ch, font=fnt) + track


f_kick = ImageFont.truetype(FB, 74)
f_head = ImageFont.truetype(FB, 232)
f_sub = ImageFont.truetype(FR, 104)
f_strip = ImageFont.truetype(FB, 82)
f_word = ImageFont.truetype(FB, 62)

tracked((190, 250), 'EPISODE 96 · ARTEMIS II', f_kick, YELLOW, 7)
# soft dark halo behind the headline so the Earth's bright limb cannot
# cut through the letters
from PIL import ImageFilter
halo = Image.new('L', (W, H), 0)
hd = ImageDraw.Draw(halo)
hy = 430
for line in ('40 MINUTES', 'NO RADIO.', 'BEHIND THE MOON.'):
    hd.text((180, hy), line, font=f_head, fill=210)
    hy += 258
halo = halo.filter(ImageFilter.GaussianBlur(46))
base = Image.composite(Image.new('RGB', (W, H), (4, 7, 14)), base, halo)

d = ImageDraw.Draw(base)
y = 430
for line in ('40 MINUTES', 'NO RADIO.', 'BEHIND THE MOON.'):
    d.text((180, y), line, font=f_head, fill=WHITE)
    y += 258
d.line([190, y + 26, 690, y + 26], fill=YELLOW, width=12)
y += 86
d.text((185, y), 'FOUR PEOPLE, 252,756 MILES', font=f_sub, fill=(236, 242, 250))

d.ellipse([W - 470, H - 400, W - 190, H - 120], outline=YELLOW, width=14)
f_ur = ImageFont.truetype(FB, 118)
tw = d.textlength('UR', font=f_ur)
d.text((W - 330 - tw / 2, H - 305), 'UR', font=f_ur, fill=WHITE)
tracked((190, H - 190), 'UNSEEN REALITY', f_word, GREY, 9)

base.save('/home/user/ep96_thumbnail.jpg', quality=94, subsampling=1)
print('thumbnail written', base.size)
