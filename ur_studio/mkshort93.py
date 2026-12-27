#!/usr/bin/env python3
"""Build the three EP93 vertical shorts (1080x1920) from clean 4K plates.

Each short = 2 scenes. Scene = plate (slow zoom) + baked text overlay + its
narration clip.  Scenes are crossfaded, music bed sits underneath.
Text is rendered with PIL so nothing depends on ffmpeg drawtext escaping.
"""
import json, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = Path('/home/user/.cache/ep93')
OUT = Path('/home/user')
W, H = 1080, 1920
FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
FR = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
YELLOW = (244, 185, 66)
WHITE = (255, 255, 255)
GREY = (150, 166, 186)

def font(path, size):
    return ImageFont.truetype(path, size)

def durs(p):
    return float(subprocess.check_output(
        ['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
         '-of', 'csv=p=0', str(p)]).strip())

def tracked(draw, xy, text, fnt, fill, track=0.0, anchor_left=True):
    """Draw text with letter tracking; returns width."""
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += draw.textlength(ch, font=fnt) + track
    return x - xy[0] - track

def wrap(draw, text, fnt, maxw):
    words, lines, cur = text.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if draw.textlength(t, font=fnt) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines

def gradient_overlay():
    """Transparent top -> near-solid bottom panel."""
    img = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    px = img.load()
    start, end = 820, 1620
    for y in range(start, H):
        if y < end:
            a = int(232 * ((y - start) / (end - start)) ** 1.5)
        else:
            a = 232
        for x in range(W):
            px[x, y] = (6, 9, 17, a)
    return img

GRAD = gradient_overlay()

def top_scrim():
    img = Image.new('RGBA', (W, 320), (0, 0, 0, 0))
    px = img.load()
    for y in range(320):
        a = int(150 * (1 - y / 320) ** 1.4)
        for x in range(W):
            px[x, y] = (4, 7, 14, a)
    return img

SCRIM = top_scrim()

def build_overlay(scene, idx, total):
    base = GRAD.copy()
    base.alpha_composite(SCRIM, (0, 0))
    d = ImageDraw.Draw(base)
    f_word = font(FB, 27)
    f_kick = font(FB, 30)
    f_sub = font(FR, 42)
    f_cred = font(FR, 26)

    # auto-fit the hook to the safe width, never below 60 px
    size = 92
    while size > 60:
        f_try = font(FB, size)
        widest = max(sum(d.textlength(c, font=f_try) + 1.0
                         for c in line) for line in scene['hook'])
        if widest <= 900:
            break
        size -= 2
    f_hook = font(FB, size)

    # top wordmark
    x = 80
    x += tracked(d, (x, 92), 'UNSEEN', f_word, WHITE, 5)
    d.ellipse([x + 14, 104, x + 26, 116], fill=YELLOW)
    tracked(d, (x + 38, 92), 'REALITY', f_word, WHITE, 5)
    d.line([80, 148, 1000, 148], fill=(255, 255, 255, 60), width=2)

    y = 1080
    tracked(d, (80, y), scene['kicker'], f_kick, YELLOW, 3.5)
    y += 62
    for line in scene['hook']:
        tracked(d, (80, y), line, f_hook, WHITE, 1.0)
        y += int(size * 1.14)
    y += 22
    d.line([80, y, 168, y], fill=YELLOW, width=5)
    y += 26
    for line in wrap(d, scene['sub'], f_sub, 900):
        d.text((80, y), line, font=f_sub, fill=(232, 238, 246))
        y += 56
    d.text((80, H - 150), scene['credit'], font=f_cred, fill=GREY)
    if idx == total - 1:
        tracked(d, (80, H - 100), 'FULL EPISODE · EP 93', f_kick,
                (255, 255, 255, 220), 3.0)
    return base

def render_scene(plate, overlay, audio, dur, out):
    """1080x1920 plate (portrait crop) with slow zoom + overlay + narration."""
    frames = max(2, int(round(dur * 30)))
    vf = (
        f"[0:v]scale=1728:3072:force_original_aspect_ratio=increase,"
        f"crop=1728:3072,zoompan=z='1.02+0.075*on/{frames}':x='iw/2-(iw/zoom/2)':"
        f"y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,"
        f"trim=duration={dur:.3f},setpts=PTS-STARTPTS[bg];"
        f"[bg][1:v]overlay=0:0:format=auto,format=yuv420p[v]"
    )
    cmd = ['ffmpeg', '-y', '-hide_banner', '-loglevel', 'error',
           '-loop', '1', '-t', f'{dur:.3f}', '-i', str(plate),
           '-loop', '1', '-t', f'{dur:.3f}', '-i', str(overlay),
           '-i', str(audio),
           '-filter_complex', vf,
           '-map', '[v]', '-map', '2:a',
           '-t', f'{dur:.3f}', '-r', '30',
           '-c:v', 'libx264', '-preset', 'medium', '-crf', '20',
           '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k',
           '-ar', '48000', str(out)]
    subprocess.run(cmd, check=True)
    return durs(out)

SHORTS = [
    dict(name='ep93_short1', tag='short1',
         scenes=[dict(plate='sun_venus', audio='S00', kicker='THE SUN · EP 93',
                      hook=['THE SUN IS MOVING.'],
                      sub='It does not sit still, and its orbit is outside itself.',
                      credit='NASA/SDO · Solar Dynamics Observatory'),
                 dict(plate='jupiter_marble', audio='S02', kicker='THE BALANCE POINT',
                      hook=['743,000 KM', 'FROM THE CENTRE.'],
                      sub='The Sun-Jupiter barycentre is outside the Sun. Jupiter is the pull.',
                      credit='NASA/JPL-Caltech/SwRI/MSSS')]),
    dict(name='ep93_short2', tag='short2',
         scenes=[dict(plate='galaxy_strip', audio='S04', kicker='THE BIG MOTION',
                      hook=['230 KM/S.'],
                      sub='One lap of the Milky Way: 225-250 million years. About 20 so far.',
                      credit='NASA/JPL-Caltech/Spitzer'),
                 dict(plate='city_iss', audio='S08', kicker='AND YOU',
                      hook=['YOU FEEL', 'NOTHING.'],
                      sub='230 km/s + 30 km/s + 465 m/s. Everything near you shares the motion.',
                      credit='ISS Expedition 40 crew / NASA')]),
    dict(name='ep93_short3', tag='short3',
         scenes=[dict(plate='prom', audio='S07', kicker='MYTH CHECK',
                      hook=['THAT VORTEX', 'ANIMATION', 'IS WRONG.'],
                      sub='The planets do not trail the Sun like a comet tail.',
                      credit='NASA/SDO · Solar Dynamics Observatory'),
                 dict(plate='earth', audio='S09', kicker='WHAT IS TRUE',
                      hook=['NO HELIX.'],
                      sub='They orbit near one plane. The Sun moves through that plane.',
                      credit='NASA/NOAA/GSFC · Blue Marble 2012')]),
]

def main(only=None):
    seg = ROOT / 'seg_short'
    seg.mkdir(exist_ok=True)
    report = {}
    for sh in SHORTS:
        if only and sh['tag'] != only:
            continue
        parts, audios = [], []
        for i, sc in enumerate(sh['scenes']):
            ov = seg / f"{sh['tag']}_ov{i}.png"
            build_overlay(sc, i, len(sh['scenes'])).save(ov)
            ad = durs(ROOT / 'audio' / f"{sc['audio']}.mp3")
            sdur = ad + (0.45 if i < len(sh['scenes']) - 1 else 1.5)
            clip = seg / f"{sh['tag']}_s{i}.mp4"
            d = render_scene(ROOT / 'plate' / f"{sc['plate']}.jpg", ov,
                             ROOT / 'audio' / f"{sc['audio']}.mp3", sdur, clip)
            print(f"  {sh['tag']} scene{i} {sc['plate']} {d:.2f}s")
            parts.append(clip); audios.append(sdur)
        # xfade the scenes together
        if len(parts) == 2:
            d0 = durs(parts[0]); xf = 0.5
            fc = (f"[0:v][1:v]xfade=transition=fade:duration={xf}:"
                  f"offset={d0 - xf:.3f},format=yuv420p[v];"
                  f"[0:a][1:a]acrossfade=d={xf}[a]")
            body = seg / f"{sh['tag']}_body.mp4"
            subprocess.run(['ffmpeg', '-y', '-hide_banner', '-loglevel', 'error',
                            '-i', str(parts[0]), '-i', str(parts[1]),
                            '-filter_complex', fc, '-map', '[v]', '-map', '[a]',
                            '-r', '30', '-c:v', 'libx264', '-preset', 'medium',
                            '-crf', '20', '-pix_fmt', 'yuv420p',
                            '-c:a', 'aac', '-b:a', '192k', '-ar', '48000',
                            str(body)], check=True)
        else:
            body = parts[0]
        bd = durs(body)
        bed = ROOT / 'music' / 'bed.mp3'
        final = OUT / f"{sh['name']}.mp4"
        fc = (f"[1:a]atrim=0:{bd:.3f},volume=0.30,afade=t=out:st={bd - 1.2:.3f}:d=1.2[bed];"
              f"[0:a]volume=1.0[vo];[vo][bed]amix=inputs=2:duration=first:"
              f"dropout_transition=0,alimiter=limit=0.95,aresample=48000[a]")
        subprocess.run(['ffmpeg', '-y', '-hide_banner', '-loglevel', 'error',
                        '-i', str(body), '-i', str(bed),
                        '-filter_complex', fc, '-map', '0:v', '-map', '[a]',
                        '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k',
                        '-shortest', '-movflags', '+faststart', str(final)],
                       check=True)
        report[sh['tag']] = round(durs(final), 2)
        print(f"{sh['name']}.mp4  {report[sh['tag']]}s  "
              f"{final.stat().st_size / 1e6:.1f} MB")
    Path(ROOT / 'short_durations.json').write_text(json.dumps(report, indent=1))

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else None)
