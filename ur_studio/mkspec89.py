#!/usr/bin/env python3
"""EP89 spec — 'The Camera That Films the Sky' (Vera C. Rubin Observatory, LSST).
English on-screen text, Hinglish voice-over, 4K."""
import json, subprocess
from pathlib import Path

W = Path('/home/user/.cache/ep89')
AU, PL = W / 'audio', W / 'plate'
AU.mkdir(parents=True, exist_ok=True)

for i in (1, 2, 3, 4):
    f = AU / f'X{i}.mp3'
    if not f.exists():
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo',
                        '-t', '55.0', '-c:a', 'libmp3lame', '-b:a', '96k', str(f)], check=True)

CR = {
    'rubin_twilight':  'RubinObs/NOIRLab/SLAC/AURA',
    'rubin_milkyway':  'RubinObs/NOIRLab/SLAC/AURA',
    'dome_night':      'RubinObs/NOIRLab/SLAC/AURA',
    'asteroid_globe':  'RubinObs/NOIRLab/SLAC/AURA',
    'asteroid_dist':   'RubinObs/NOIRLab/SLAC/AURA',
    'asteroid_info':   'RubinObs/NOIRLab/SLAC/AURA',
    'ed138_mosaic':    'RubinObs/NOIRLab/SLAC/AURA',
    'ed138_orbit':     'RubinObs/NOIRLab/SLAC/AURA',
    'trifid':          'RubinObs/NOIRLab/SLAC/AURA',
    'trifid_ex':       'RubinObs/NOIRLab/SLAC/AURA',
    'supernova':       'RubinObs/NOIRLab/SLAC/AURA',
    'sn_ann':          'RubinObs/NOIRLab · Blanco/DECam',
    'daytime':         'RubinObs/NOIRLab/SLAC/AURA',
    'camera':          'RubinObs/NOIRLab/SLAC/AURA',
    'lens':            'RubinObs/NOIRLab/SLAC/AURA',
    'virgo':           'RubinObs/NOIRLab/SLAC/AURA',
}


def hero(img, cap, note, stat=None, kicker=None, flash=False):
    return {'type': 'hero', 'img': str(PL / f'{img}.jpg'), 'caption': cap, 'credit': CR[img],
            'note': note, 'stat': stat, 'dim': None, 'kicker': kicker, 'flash': flash}


TITLES = {
    'S00': '3.2 Gigapixels', 'S01': 'The Camera',
    'S02': 'The Mountain', 'S03': 'The Haul',
    'X1': 'The Hardware', 'S04': 'The Distant One',
    'S05': 'Finding Them', 'X2': 'What It Found',
    'S06': 'The Fast One', 'S07': 'Alerts',
    'X3': 'Every Night', 'S08': 'Dark Matter',
    'X4': 'Ten Years', 'S09': 'A Movie, Not a Photo',
}
SUBS = {
    'S00': 'Rubin, and the sky it is filming', 'S01': '3,200 megapixels, 189 sensors',
    'S02': 'Cerro Pachón, 2,682 m', 'S03': '50,000 asteroids in months',
    'X1': 'Eight metres, three gigapixels', 'S04': 'A dwarf planet candidate',
    'S05': 'Software does the searching', 'X2': 'Asteroids, near and far',
    'S06': 'One spin every 1.9 minutes', 'S07': '10 million a night',
    'X3': '20 TB, 1,000 images, 10M alerts', 'S08': 'Vera Rubin, and the missing mass',
    'X4': '800 visits per patch of sky', 'S09': 'What a decade buys',
}

CH = []


def chap(cid, shots):
    CH.append({'id': cid, 'num': len(CH) + 1, 'audio': str(AU / f'{cid}.mp3'),
               'title': TITLES[cid], 'sub': SUBS[cid], 'shots': shots})


chap('S00', [
    hero('rubin_milkyway', 'THIS CAMERA IS 3,200 MEGAPIXELS.', 'The largest digital camera ever built for astronomy, on Cerro Pachón in Chile.', ['3,200', 'megapixels'], 'RUBIN · 2026', True),
    hero('asteroid_globe', 'IT FOUND 50,000 ASTEROIDS.', 'Nearly all of them new. Count from 8 December 2026.', ['50,000', 'asteroids'], 'RUBIN · 2026', True),
    hero('rubin_twilight', 'IN SIX MONTHS.', 'The survey began in June 2026 and runs for ten years.', ['6', 'months'], 'RUBIN · 2026', True),
    hero('trifid', 'AND IT HAS BARELY STARTED.', 'The Trifid and Lagoon nebulae, first Rubin images, June 2025.', ['first', 'look'], 'RUBIN · 2026'),
])

chap('S01', [
    hero('lens', 'A 1.5-METRE LENS.', 'Three mirrors, one lens, and a filter wheel that swaps in seconds.', ['1.5 m', 'lens'], '01 · THE CAMERA'),
    hero('camera', '189 SENSORS. 3.2 GIGAPIXELS.', 'The focal plane is the size of a car.', ['189', 'CCDs'], '01 · THE CAMERA'),
    hero('virgo', 'ONE IMAGE, 400 ULTRA HD SCREENS.', 'That is how much sky goes into a single exposure.', ['400', 'TVs'], '01 · THE CAMERA'),
    hero('dome_night', 'AND 20 TERABYTES EVERY NIGHT.', 'About the size of five million songs, filmed through a hole in a dome.', ['20 TB', 'per night'], '01 · THE CAMERA'),
])

chap('S02', [
    hero('daytime', 'CERRO PACHÓN, 2,682 METRES.', 'Chile. Built for about 800 million dollars.', ['2,682 m', 'Chile'], '02 · THE MOUNTAIN'),
    hero('rubin_twilight', 'AN 8.4-METRE MIRROR.', 'The Simonyi Survey Telescope. Two mirrors and a camera that auto-focuses itself.', ['8.4 m', 'mirror'], '02 · THE MOUNTAIN'),
    hero('dome_night', '40 FULL MOONS PER SHOT.', 'That is the field of view, every 30 seconds.', ['40×', 'full Moon'], '02 · THE MOUNTAIN'),
    hero('rubin_milkyway', 'AND IT CAN MOVE IN SECONDS.', 'Point, shoot, move, repeat. All night, every clear night.', ['seconds', 'to move'], '02 · THE MOUNTAIN'),
])

chap('S03', [
    hero('asteroid_dist', 'THE FIRST SIX WEEKS FOUND 11,000.', 'Summer 2025 test data. 1.5 months of the sky.', ['11,000', 'asteroids'], '03 · THE HAUL', True),
    hero('asteroid_globe', 'BY DECEMBER, 50,000.', 'A map of new asteroid discoveries, 8 December 2026.', ['50,000', 'new'], '03 · THE HAUL'),
    hero('asteroid_info', '33 OF THEM COME NEAR EARTH.', 'The largest is about 500 metres across. None is a threat.', ['33', 'near-Earth'], '03 · THE HAUL'),
    hero('ed138_orbit', 'AND 380 ARE BEYOND NEPTUNE.', 'Trans-Neptunian objects, in orbits nobody had mapped.', ['380', 'TNOs'], '03 · THE HAUL'),
])

chap('X1', [
    hero('camera', 'One camera, 189 sensors.', 'The largest focal plane astronomy has ever flown or built.', ['189', 'CCDs'], 'DATA · 1'),
    hero('rubin_twilight', '8.4-metre mirror.', 'A mountain in Chile, a mirror the size of a living room.', ['8.4 m', 'mirror'], 'DATA · 1'),
    hero('lens', '3,200 megapixels.', 'One image is bigger than a wall of screens.', ['3.2', 'gigapixels'], 'DATA · 1'),
])

chap('S04', [
    hero('ed138_mosaic', 'A DWARF PLANET CANDIDATE.', '2026 ED138, found in Rubin data in 2026. Not yet confirmed.', ['2026', 'ED138'], '04 · FAR OUT', True),
    hero('ed138_orbit', 'FURTHER OUT THAN ANYTHING FINDS US.', 'Its orbit keeps it in the cold outer dark, for thousands of years at a time.', ['beyond', 'Neptune'], '04 · FAR OUT'),
    hero('dome_night', 'AND ONE THAT TAKES 8,000 YEARS.', '2025 NQ585: a 10-kilometre object on an 8,000-year orbit, from near the Oort Cloud.', ['8,000', 'years'], '04 · FAR OUT'),
])

chap('S05', [
    hero('supernova', 'A SKY THIS FULL CANNOT BE SEARCHED BY EYE.', 'Hundreds of thousands of galaxies in one field. The moving dots matter.', ['hundreds', 'of thousands'], '05 · FINDING', True),
    hero('asteroid_dist', 'SOFTWARE FINDS THE MOTION.', 'THOR fits orbits instead of pairs of pictures — even a single night is enough.', ['THOR', 'orbits'], '05 · FINDING'),
    hero('asteroid_globe', '648 MILLION DETECTIONS.', 'Narrowed to 96 million that could be moving. 4,825 confirmed new asteroids.', ['648M', 'detections'], '05 · FINDING'),
    hero('dome_night', '35 YEARS OF COMPUTING. DONE IN 5 DAYS.', 'Run on cloud machines, because a single processor would still be going.', ['5', 'days'], '05 · FINDING'),
])

chap('X2', [
    hero('asteroid_globe', '50,000 asteroids.', 'New discoveries, as of 8 December 2026.', ['50,000', 'new'], 'DATA · 2'),
    hero('asteroid_info', '33 near-Earth objects.', 'All new. None currently a threat.', ['33', 'NEOs'], 'DATA · 2'),
    hero('ed138_orbit', '380 beyond Neptune.', 'Including one dwarf planet candidate.', ['380', 'TNOs'], 'DATA · 2'),
])

chap('S06', [
    hero('supernova', 'ONE ASTEROID SPINS EVERY 1.9 MINUTES.', 'A large asteroid. Being that fast should tear it apart.', ['1.9', 'min per spin'], '06 · FAST ONE', True),
    hero('asteroid_dist', 'IT IS THE FASTEST KNOWN OF ITS SIZE.', 'Found by a team at the University of Washington, in the first Rubin data.', ['fastest', 'known'], '06 · FAST ONE'),
    hero('trifid', 'AND IT IS STILL IN ONE PIECE.', 'Which tells us how strong a pile of rubble can be.', ['one', 'piece'], '06 · FAST ONE'),
])

chap('S07', [
    hero('sn_ann', 'EVERY NIGHT, 10 MILLION ALERTS.', 'Each one: something in the sky changed since last time.', ['10M', 'alerts a night'], '07 · ALERTS', True),
    hero('supernova', 'SENT OUT IN ABOUT A MINUTE.', 'Fast enough that other telescopes can swing round and watch.', ['60 s', 'to alert'], '07 · ALERTS'),
    hero('sn_ann', 'A SUPERNOVA, BEFORE AND AFTER.', 'SN 2026gzf: the same galaxy, months apart, and a new point of light.', ['SN 2026gzf', 'before/after'], '07 · ALERTS'),
    hero('dome_night', 'AND SOMETIMES, A RIDDLE.', 'In 2025 Rubin joined the hunt for a gravitational-wave source, and helped rule out 450 candidates. It is still unexplained.', ['450', 'ruled out'], '07 · ALERTS'),
])

chap('X3', [
    hero('camera', '20 TB a night.', 'Written, processed and shipped to astronomers.', ['20 TB', 'per night'], 'DATA · 3'),
    hero('dome_night', 'Up to 1,000 images a night.', 'Each one 3.2 gigapixels.', ['1,000', 'images'], 'DATA · 3'),
    hero('asteroid_globe', '10 million alerts a night.', 'The sky as a live feed.', ['10M', 'alerts'], 'DATA · 3'),
])

chap('S08', [
    hero('virgo', 'VERA RUBIN FOUND THE MISSING MASS.', 'Galaxies spin too fast for the matter we can see. Something else is there.', ['dark', 'matter'], '08 · DARK MATTER', True),
    hero('trifid', 'HER TELESCOPE MAPS 20 BILLION GALAXIES.', 'Over ten years, in six colours, from one mountain.', ['20 bn', 'galaxies'], '08 · DARK MATTER'),
    hero('trifid_ex', 'AND 200 MILLION STARS IN OUR GALAXY.', 'A 3D map of the Milky Way, built one exposure at a time.', ['200 M', 'stars'], '08 · DARK MATTER'),
    hero('rubin_milkyway', 'TO SEE HOW DARK ENERGY WORKS.', 'By measuring how the expansion of the universe has changed.', ['dark', 'energy'], '08 · DARK MATTER'),
])

chap('X4', [
    hero('rubin_twilight', '800 visits per patch of sky.', 'Over ten years. The same ground, filmed again and again.', ['800', 'visits'], 'DATA · 4'),
    hero('dome_night', '10 years.', 'One decade, then the survey ends and the archive stays.', ['10', 'years'], 'DATA · 4'),
    hero('virgo', '20 billion galaxies.', 'The largest map of the sky ever attempted.', ['20 bn', 'galaxies'], 'DATA · 4'),
])

chap('S09', [
    hero('rubin_milkyway', 'SO IT IS NOT TAKING PHOTOS.', 'It is filming.', ['filming', 'the sky'], '09 · THE POINT', True),
    hero('asteroid_globe', 'WHAT IT FOUND IS THE FIRST SIX MONTHS.', '50,000 asteroids, and one possible dwarf planet.', ['6', 'months'], '09 · THE POINT'),
    hero('trifid', 'WHAT IT WILL FIND IS THE NEXT TEN YEARS.', 'Anything that moves, brightens, or fades — twice a week.', ['10', 'years'], '09 · THE POINT'),
    hero('rubin_twilight', 'WHAT WOULD YOU POINT IT AT?', 'Tell us below — and we will look at the answers.', ['your', 'turn'], '09 · THE POINT'),
])

SPEC = {
    'ep': 89,
    'title': 'The Camera That Films the Sky',
    'tagline': '3,200 megapixels, 10 years, and one very large map of the universe',
    'cta': 'What would you point it at? Tell us below.',
    'outro_sub': 'Sources, image credits and music attribution are in the description.',
    'chapter_cards': False,
    'motion': True,
    'workdir': str(W),
    'music': '/home/user/.cache/ep89/music/bed.mp3',
    'music_vol': 1.0,
    'duck': True,
    'lead': 11.0,
    'outro': 30.0,
    'gap': 5.0,
    'out': '/home/user/ep89_camera_that_films_the_sky.mp4',
    'short_prefix': '/home/user/ep89_short',
    'short_chapters': ['S00', 'S03', 'S06'],
    'chapters': CH,
}

Path('/home/user/ur_studio/ep89_spec.json').write_text(json.dumps(SPEC, indent=1, ensure_ascii=False))
print('chapters', len(CH), 'shots', sum(len(c['shots']) for c in CH))
