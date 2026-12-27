#!/usr/bin/env python3
"""EP83 thumbnail — 1280x720. Blue Hall-thruster plate + metal meteorite inset."""
from PIL import Image, ImageDraw, ImageFilter, ImageFont

FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
CYAN, PEACH, WHITE, MUTED, GOLD = (137, 231, 242), (247, 197, 132), (255, 255, 255), (158, 176, 200), (255, 214, 120)
W, H = 1280, 720

bg = Image.open('/home/user/.cache/ep83/plate/thruster.jpg').convert('RGB')
sc = max(W / bg.width, H / bg.height)
bg = bg.resize((int(bg.width * sc + 1), int(bg.height * sc + 1)), Image.LANCZOS)
l, t = (bg.width - W) // 2, (bg.height - H) // 2
bg = bg.crop((l, t, l + W, t + H))

# push the ring to the right third
shift = Image.new('RGB', (W, H), (3, 7, 16))
bg = bg.crop((0, 0, int(W * 0.78), H)).resize((W, H), Image.LANCZOS)

sh = Image.new('RGBA', (W, H), (0, 0, 0, 0))
d = ImageDraw.Draw(sh)
for x in range(0, int(W * 0.72)):
    a = int(240 * max(0.0, 1 - x / (W * 0.72)) ** 1.10)
    d.line([(x, 0), (x, H)], fill=(3, 7, 16, a))
for y in range(int(H * 0.58), H):
    a = int(170 * max(0.0, (y - H * 0.58) / (H * 0.42)) ** 1.2)
    d.line([(0, y), (W, y)], fill=(3, 7, 16, a))
bg = Image.alpha_composite(bg.convert('RGBA'), sh)

# metal meteorite inset
ins = Image.open('/home/user/.cache/ep83/plate/meteorite.jpg').convert('RGB')
iw, ih = 400, 260
ins = ins.resize((iw, int(ins.height * iw / ins.width)), Image.LANCZOS)
top = max(0, (ins.height - ih) // 2)
ins = ins.crop((0, top, iw, top + ih))
x0, y0 = W - iw - 46, H - ih - 44
bg.alpha_composite(ins.convert('RGBA'), (x0, y0))
d2 = ImageDraw.Draw(bg)
d2.rectangle([x0, y0, x0 + iw, y0 + ih], outline=(*CYAN, 255), width=4)
d2.rectangle([x0, y0 + ih - 36, x0 + iw, y0 + ih], fill=(3, 7, 16, 235))
d2.text((x0 + 12, y0 + ih - 33), 'METAL · 226 KM · 2029', font=ImageFont.truetype(FB, 21), fill=PEACH)

f_kick = ImageFont.truetype(FB, 29)
d2.rectangle([62, 56, 62 + 356, 56 + 48], fill=(3, 7, 16, 235))
d2.text((82, 65), 'NASA PSYCHE · EPISODE 83', font=f_kick, fill=CYAN)

head = ['SONE KA', 'PATHAR?']
y = 130
for i, line in enumerate(head):
    f = ImageFont.truetype(FB, 132)
    d2.text((60, y), line, font=f, fill=WHITE, stroke_width=3, stroke_fill=(3, 7, 16))
    y += int(132 * 0.95)
d2.line([(64, y + 4), (64 + 250, y + 4)], fill=CYAN, width=7)

f_sub = ImageFont.truetype(FB, 40)
d2.text((62, y + 26), 'NAHI — YEH EK GRAH KA DIL HAI', font=f_sub, fill=GOLD,
        stroke_width=2, stroke_fill=(3, 7, 16))
f_br = ImageFont.truetype(FB, 24)
d2.text((64, H - 42), 'UNSEEN REALITY', font=f_br, fill=MUTED)

bg.convert('RGB').save('/home/user/ep83_thumbnail.jpg', quality=90, subsampling=1)
print('ok', bg.size)
