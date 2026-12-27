#!/usr/bin/env python3
"""EP85 thumbnail — 3840x2160 (4K). Bennu surface + TAGSAM canister inset."""
from PIL import Image, ImageDraw, ImageFont

FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
CYAN, PEACH, WHITE, MUTED, GOLD = (137, 231, 242), (247, 197, 132), (255, 255, 255), (158, 176, 200), (255, 214, 120)
W, H = 3840, 2160
PL = '/home/user/.cache/ep85/plate'

bg = Image.open(f'{PL}/bennusurf.jpg').convert('RGB')
sc = max(W / bg.width, H / bg.height)
bg = bg.resize((int(bg.width * sc + 1), int(bg.height * sc + 1)), Image.LANCZOS)
l, t = (bg.width - W) // 2, (bg.height - H) // 2
bg = bg.crop((l, t, l + W, t + H))
from PIL import ImageEnhance
bg = ImageEnhance.Brightness(bg).enhance(0.62)   # mute the MapCam annotation boxes

sh = Image.new('RGBA', (W, H), (0, 0, 0, 0))
d = ImageDraw.Draw(sh)
for x in range(0, int(W * 0.88)):
    a = int(252 * max(0.0, 1 - x / (W * 0.88)) ** 1.02)
    d.line([(x, 0), (x, H)], fill=(3, 7, 16, a))
for y in range(int(H * 0.50), H):
    a = int(185 * max(0.0, (y - H * 0.50) / (H * 0.50)) ** 1.2)
    d.line([(0, y), (W, y)], fill=(3, 7, 16, a))
bg = Image.alpha_composite(bg.convert('RGBA'), sh)

ins = Image.open(f'{PL}/canister.jpg').convert('RGB')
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
d2.text((x0 + 30, y0 + ih - 86), 'TAGSAM · 121.6 GRAM SAMPLE',
        font=ImageFont.truetype(FB, 54), fill=PEACH)

d2.rectangle([160, 148, 160 + 1000, 148 + 124], fill=(3, 7, 16, 238))
d2.text((206, 172), 'NASA OSIRIS-REx · EPISODE 85', font=ImageFont.truetype(FB, 76), fill=CYAN)

f = ImageFont.truetype(FB, 300)
y = 352
for line in ['121 GRAM', 'ASTEROID KA', 'MAAL']:
    d2.text((156, y), line, font=f, fill=WHITE, stroke_width=8, stroke_fill=(3, 7, 16))
    y += int(300 * 0.96)
d2.line([(168, y + 10), (168 + 700, y + 10)], fill=CYAN, width=18)
d2.text((160, y + 66), 'ZINDAGI KE SAARE INGREDIENTS', font=ImageFont.truetype(FB, 96), fill=GOLD,
        stroke_width=6, stroke_fill=(3, 7, 16))
d2.text((166, H - 104), 'UNSEEN REALITY', font=ImageFont.truetype(FB, 62), fill=MUTED)

bg.convert('RGB').save('/home/user/ep85_thumbnail.jpg', quality=92, subsampling=1)
print('ok', bg.size)
