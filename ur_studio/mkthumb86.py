#!/usr/bin/env python3
"""EP86 thumbnail — 3840x2160. Cheyava Falls drill site + rover selfie inset."""
from PIL import Image, ImageDraw, ImageEnhance, ImageFont

FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
CYAN, PEACH, WHITE, MUTED, GOLD = (137, 231, 242), (247, 197, 132), (255, 255, 255), (158, 176, 200), (255, 214, 120)
W, H = 3840, 2160
PL = '/home/user/.cache/ep86/plate'

bg = Image.open(f'{PL}/selfie_cheyava.jpg').convert('RGB')
sc = max(W / bg.width, H / bg.height)
bg = bg.resize((int(bg.width * sc + 1), int(bg.height * sc + 1)), Image.LANCZOS)
l, t = (bg.width - W) // 2, (bg.height - H) // 2
bg = bg.crop((l, t, l + W, t + H))
bg = ImageEnhance.Brightness(bg).enhance(0.72)

sh = Image.new('RGBA', (W, H), (0, 0, 0, 0))
d = ImageDraw.Draw(sh)
for x in range(0, int(W * 0.80)):
    a = int(250 * max(0.0, 1 - x / (W * 0.80)) ** 1.02)
    d.line([(x, 0), (x, H)], fill=(4, 8, 16, a))
for y in range(int(H * 0.52), H):
    a = int(190 * max(0.0, (y - H * 0.52) / (H * 0.48)) ** 1.2)
    d.line([(0, y), (W, y)], fill=(4, 8, 16, a))
bg = Image.alpha_composite(bg.convert('RGBA'), sh)

# rover selfie inset (bottom right)
ins = Image.open(f'{PL}/cheyava_ws.jpg').convert('RGB')
iw = 1160
ins = ins.resize((iw, int(ins.height * iw / ins.width)), Image.LANCZOS)
ih = int(iw * 9 / 16)
top = max(0, (ins.height - ih) // 2)
ins = ins.crop((0, top, iw, top + ih))
x0, y0 = W - iw - 118, H - ih - 116
bg.alpha_composite(ins.convert('RGBA'), (x0, y0))
d2 = ImageDraw.Draw(bg)
d2.rectangle([x0, y0, x0 + iw, y0 + ih], outline=(*CYAN, 255), width=10)
d2.rectangle([x0, y0 + ih - 92, x0 + iw, y0 + ih], fill=(4, 8, 16, 240))
d2.text((x0 + 28, y0 + ih - 82), 'CHEYAVA FALLS · JEZERO', font=ImageFont.truetype(FB, 52), fill=PEACH)

d2.rectangle([160, 150, 160 + 1010, 150 + 122], fill=(4, 8, 16, 240))
d2.text((206, 174), 'NASA PERSEVERANCE · EPISODE 86', font=ImageFont.truetype(FB, 74), fill=CYAN)

f = ImageFont.truetype(FB, 312)
y = 348
for line in ['MARS', 'KEPT IT']:
    d2.text((154, y), line, font=f, fill=WHITE, stroke_width=9, stroke_fill=(4, 8, 16))
    y += int(312 * 0.95)
d2.line([(166, y + 12), (166 + 620, y + 12)], fill=CYAN, width=18)
d2.text((158, y + 70), "AND CAN'T BRING IT HOME", font=ImageFont.truetype(FB, 92), fill=GOLD,
        stroke_width=6, stroke_fill=(4, 8, 16))
d2.text((164, H - 102), 'UNSEEN REALITY', font=ImageFont.truetype(FB, 60), fill=MUTED)

bg.convert('RGB').save('/home/user/ep86_thumbnail.jpg', quality=92, subsampling=1)
print('ok', bg.size)
