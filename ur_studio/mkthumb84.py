#!/usr/bin/env python3
"""EP84 thumbnail — 3840x2160 (4K). Titan lakes plate + Dragonfly hardware inset."""
from PIL import Image, ImageDraw, ImageFilter, ImageFont

FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
CYAN, PEACH, WHITE, MUTED, GOLD = (137, 231, 242), (247, 197, 132), (255, 255, 255), (158, 176, 200), (255, 214, 120)
W, H = 3840, 2160
PL = '/home/user/.cache/ep84/plate'

bg = Image.open(f'{PL}/titannorth.jpg').convert('RGB')
sc = max(W / bg.width, H / bg.height)
bg = bg.resize((int(bg.width * sc + 1), int(bg.height * sc + 1)), Image.LANCZOS)
l, t = (bg.width - W) // 2, (bg.height - H) // 2
bg = bg.crop((l, t, l + W, t + H))

sh = Image.new('RGBA', (W, H), (0, 0, 0, 0))
d = ImageDraw.Draw(sh)
for x in range(0, int(W * 0.74)):
    a = int(242 * max(0.0, 1 - x / (W * 0.74)) ** 1.10)
    d.line([(x, 0), (x, H)], fill=(3, 7, 16, a))
for y in range(int(H * 0.52), H):
    a = int(180 * max(0.0, (y - H * 0.52) / (H * 0.48)) ** 1.2)
    d.line([(0, y), (W, y)], fill=(3, 7, 16, a))
bg = Image.alpha_composite(bg.convert('RGBA'), sh)

# Dragonfly hardware inset (bottom right)
ins = Image.open(f'{PL}/tap.jpg').convert('RGB')
iw = 1180
ins = ins.resize((iw, int(ins.height * iw / ins.width)), Image.LANCZOS)
ih = int(iw * 9 / 16)
top = max(0, (ins.height - ih) // 2)
ins = ins.crop((0, top, iw, top + ih))
x0, y0 = W - iw - 120, H - ih - 118
bg.alpha_composite(ins.convert('RGBA'), (x0, y0))
d2 = ImageDraw.Draw(bg)
d2.rectangle([x0, y0, x0 + iw, y0 + ih], outline=(*CYAN, 255), width=10)
d2.rectangle([x0, y0 + ih - 96, x0 + iw, y0 + ih], fill=(3, 7, 16, 238))
d2.text((x0 + 30, y0 + ih - 86), 'NASA DRAGONFLY · 8 ROTORS · 875 KG',
        font=ImageFont.truetype(FB, 54), fill=PEACH)

f_kick = ImageFont.truetype(FB, 76)
d2.rectangle([160, 148, 160 + 980, 148 + 124], fill=(3, 7, 16, 238))
d2.text((206, 172), 'NASA DRAGONFLY · EPISODE 84', font=f_kick, fill=CYAN)

head = ['TITAN PAR', 'HELICOPTER']
y = 344
f = ImageFont.truetype(FB, 344)
for line in head:
    d2.text((156, y), line, font=f, fill=WHITE, stroke_width=9, stroke_fill=(3, 7, 16))
    y += int(344 * 0.95)
d2.line([(168, y + 12), (168 + 660, y + 12)], fill=CYAN, width=18)

f_sub = ImageFont.truetype(FB, 104)
d2.text((160, y + 74), '2028 LAUNCH · 2034 LANDING', font=f_sub, fill=GOLD,
        stroke_width=6, stroke_fill=(3, 7, 16))
f_br = ImageFont.truetype(FB, 62)
d2.text((166, H - 108), 'UNSEEN REALITY', font=f_br, fill=MUTED)

bg.convert('RGB').save('/home/user/ep84_thumbnail.jpg', quality=92, subsampling=1)
print('ok', bg.size)
