#!/usr/bin/env python3
"""EP93 spec — 'The Sun Does Not Stay Still' (barycentre, the Sun's wobble,
and the solar system's 230 km/s orbit of the galaxy).
English on-screen text, Hinglish voice-over, 4K."""
import json, subprocess
from pathlib import Path

W = Path('/home/user/.cache/ep93')
AU, PL = W / 'audio', W / 'plate'
AU.mkdir(parents=True, exist_ok=True)

for i in (1, 2, 3, 4):
    f = AU / f'X{i}.mp3'
    if not f.exists():
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo',
                        '-t', '70.0', '-c:a', 'libmp3lame', '-b:a', '96k', str(f)], check=True)

CR = {
    'sun_venus':     'NASA/SDO',
    'sun_eclipse':   'NASA/SDO',
    'prom':          'NASA/SDO',
    'earth':         'NASA/NOAA/GSFC',
    'city_iss':      'NASA/ISS',
    'jupiter':       'NASA/JPL-Caltech/SwRI/MSSS',
    'jupiter_marble': 'NASA/JPL-Caltech/SwRI/MSSS',
    'jupiter2':      'NASA/JPL-Caltech/SwRI/MSSS',
    'saturn':        'NASA/JPL-Caltech/SSI',
    'neptune':       'NASA/JPL',
    'mercury':       'NASA/JHUAPL/Carnegie',
    'venus':         'NASA/JPL-Caltech',
    'galaxy_core':   'NASA/JPL-Caltech/Spitzer',
    'galaxy_strip':  'NASA/JPL-Caltech/Spitzer',
    'pale_blue_dot': 'NASA/JPL-Caltech/SSI',
}


def hero(img, cap, note, stat=None, kicker=None, flash=False):
    return {'type': 'hero', 'img': str(PL / f'{img}.jpg'), 'caption': cap, 'credit': CR[img],
            'note': note, 'stat': stat, 'dim': None, 'kicker': kicker, 'flash': flash}


TITLES = {
    'S00': 'The Sun Is Moving', 'S01': 'One Planet Does Most of It',
    'S02': 'Both Orbit a Point', 'S03': 'The Wobble Finds Worlds',
    'X1': 'The Numbers', 'S04': 'The Bigger Motion',
    'S05': 'Our Address', 'X2': 'The Numbers',
    'S06': 'Why It Matters', 'S07': 'The Animation Is Wrong',
    'X3': 'The Numbers', 'S08': 'You Are Moving',
    'X4': 'The Numbers', 'S09': 'Look Again',
}
SUBS = {
    'S00': 'And you have never felt it', 'S01': 'Jupiter, mostly',
    'S02': 'A barycentre, not a planet', 'S03': 'Radial velocity',
    'X1': 'Four numbers', 'S04': '230 km/s around the galaxy',
    'S05': '26,000 light-years out', 'X2': 'Four numbers',
    'S06': 'Stability, and where to look', 'S07': 'The vortex is a myth',
    'X3': 'Four numbers', 'S08': 'Three motions at once',
    'X4': 'Four numbers', 'S09': 'The sky is a snapshot',
}

CH = []


def chap(cid, shots):
    CH.append({'id': cid, 'num': len(CH) + 1, 'audio': str(AU / f'{cid}.mp3'),
               'title': TITLES[cid], 'sub': SUBS[cid], 'shots': shots})


chap('S00', [
    hero('sun_venus', 'THE SUN IS MOVING.', 'Not just spinning. The whole star is being pulled around.', ['moving', 'right now'], 'THE SUN · 2026', True),
    hero('jupiter_marble', 'MOSTLY BY JUPITER.', 'One planet, 318 Earth masses, dragging the Sun in a small circle.', ['318', 'Earth masses'], 'THE SUN · 2026', True),
    hero('sun_eclipse', 'THE PULL IS SO STRONG THE CENTRE OF THE ORBIT IS OUTSIDE THE SUN.', 'The point the Sun orbits sits above its own surface.', ['barycentre', 'outside'], 'THE SUN · 2026', True),
    hero('earth', 'AND EVERYTHING YOU KNOW IS RIDING ALONG.', 'The Earth is not standing still either. Nothing here is.', ['nothing', 'is still'], 'THE SUN · 2026'),
])

chap('S01', [
    hero('jupiter_marble', 'JUPITER IS 2.5 TIMES THE REST OF THE PLANETS COMBINED.', 'Every other planet together is about 129 Earth masses. Jupiter alone is 318.', ['2.5x', 'all the rest'], '01 · THE TUG'),
    hero('saturn', 'SATURN IS THE SECOND-LARGEST, AND STILL SMALL.', '95 Earth masses. It pulls the Sun, but far less.', ['95', 'Earth masses'], '01 · THE TUG'),
    hero('sun_venus', 'THE SUN HOLDS 99.86% OF THE MASS.', 'And that remaining 0.14% is enough to make it wobble.', ['99.86%', 'of the mass'], '01 · THE TUG'),
])

chap('S02', [
    hero('mercury', 'NO PLANET ORBITS A PLANET.', 'Two bodies orbit the point where they balance. That point is the barycentre.', ['barycentre', 'not a planet'], '02 · THE POINT', True),
    hero('earth', 'EARTH AND MOON SHARE ONE, INSIDE THE EARTH.', 'It sits about 4,671 km from Earth\'s centre, well under the 6,371 km surface.', ['4,671 km', 'from centre'], '02 · THE POINT'),
    hero('neptune', 'THE SUN AND JUPITER SHARE ONE OUTSIDE THE SUN.', 'About 743,000 km from the Sun\'s centre, past its 696,000 km radius.', ['743,000 km', 'vs 696,000'], '02 · THE POINT', True),
])

chap('S03', [
    hero('galaxy_core', 'THAT WOBBLE IS HOW WE FIND OTHER PLANETS.', 'A star moves toward us, then away. Its light shifts, and we measure it.', ['wobble', 'detection'], '03 · THE METHOD', True),
    hero('galaxy_strip', 'THE SUN WOBBLES AT ABOUT 12.5 METRES PER SECOND.', 'Jupiter\'s doing. A fast walk, measured across 149 million kilometres.', ['12.5 m/s', 'from Jupiter'], '03 · THE METHOD'),
    hero('pale_blue_dot', 'THE SAME TRICK FOUND 51 PEGASI b IN 1995.', 'The first planet around a Sun-like star, found from a stellar wobble.', ['1995', 'first exoplanet'], '03 · THE METHOD'),
])

chap('X1', [
    hero('sun_venus', '12.5 m/s.', 'The Sun\'s reflex motion from Jupiter.', ['12.5 m/s', 'wobble'], 'DATA · 1'),
    hero('jupiter_marble', '318.', 'Jupiter, in Earth masses.', ['318', 'Earth masses'], 'DATA · 1'),
    hero('earth', '4,671 km.', 'Where the Earth-Moon barycentre sits.', ['4,671 km', 'from centre'], 'DATA · 1'),
])

chap('S04', [
    hero('galaxy_strip', 'AND ALL OF THAT IS THE SMALL MOTION.', 'The Sun orbits the centre of the Milky Way at about 230 km/s.', ['230 km/s', 'around the galaxy'], '04 · THE BIG MOTION', True),
    hero('galaxy_core', 'ONE ORBIT TAKES 225 TO 250 MILLION YEARS.', 'The Sun has completed roughly 20 laps since it formed.', ['~20', 'laps so far'], '04 · THE BIG MOTION'),
    hero('earth', 'EARTH IS STILL DOING 29.8 KM/S ON ITS OWN.', 'Its orbit adds to the Sun\'s motion, forward half the year, back half.', ['29.8 km/s', 'plus or minus'], '04 · THE BIG MOTION'),
])

chap('X2', [
    hero('galaxy_strip', '230 km/s.', 'The Sun\'s speed around the galaxy.', ['230 km/s', 'galactic orbit'], 'DATA · 2'),
    hero('galaxy_core', '225-250 Myr.', 'One galactic year.', ['225-250', 'Myr'], 'DATA · 2'),
    hero('earth', '29.8 km/s.', 'Earth\'s orbital speed.', ['29.8 km/s', 'Earth'], 'DATA · 2'),
])

chap('S05', [
    hero('galaxy_strip', 'WE LIVE 26,000 LIGHT-YEARS FROM THE CENTRE.', 'In the Orion Arm, about halfway out, on a quiet stretch of the disc.', ['26,000 ly', 'from centre'], '05 · OUR ADDRESS', True),
    hero('galaxy_core', 'THE GALACTIC CENTRE IS 26,000 YEARS AWAY IN LIGHT.', 'What we see there is the past, and it is packed with stars.', ['look back', '26,000 yr'], '05 · OUR ADDRESS'),
    hero('pale_blue_dot', 'ALL OF IT IS INSIDE ONE PIXEL.', 'Cassini, from 1.4 billion km, caught Earth as a dot under Saturn\'s rings.', ['one', 'pixel'], '05 · OUR ADDRESS'),
])

chap('S06', [
    hero('sun_venus', 'THE MOTION IS WHY THE SOLAR SYSTEM IS STABLE.', 'Orbits keep their shape because everything shares the same balance point.', ['stable', 'orbits'], '06 · WHY IT MATTERS', True),
    hero('city_iss', 'IT IS ALSO WHY OUR CLIMATE HAS BEEN BORING.', 'No close passes to other stars for billions of years.', ['no close', 'encounters'], '06 · WHY IT MATTERS'),
    hero('mercury', 'AND IT SETS WHERE WE LOOK FOR OTHER EARTHS.', 'A wobbling star is the cheapest way to find a planet we cannot see.', ['wobble', 'as a tool'], '06 · WHY IT MATTERS'),
])

chap('S07', [
    hero('jupiter2', 'THE VIRAL "SOLAR SYSTEM VORTEX" IS WRONG.', 'The famous spiral animation of planets trailing the Sun is not real.', ['viral', 'and wrong'], '07 · THE MYTH', True),
    hero('saturn', 'PLANETS DO NOT TRAIL BEHIND THE SUN.', 'They orbit almost in the same plane, and the Sun moves through it.', ['same', 'plane'], '07 · THE MYTH'),
    hero('pale_blue_dot', 'THE REAL PATH IS A WOBBLY LINE, NOT A COMET TAIL.', 'No spiral. Just orbits, and a star being tugged by its own planets.', ['no', 'spiral'], '07 · THE MYTH'),
])

chap('X3', [
    hero('sun_eclipse', '99.86%.', 'The Sun\'s share of the system\'s mass.', ['99.86%', 'mass'], 'DATA · 3'),
    hero('neptune', '743,000 km.', 'Sun-Jupiter barycentre from the Sun\'s centre.', ['743,000 km', 'barycentre'], 'DATA · 3'),
    hero('jupiter_marble', '2.5x.', 'Jupiter vs every other planet combined.', ['2.5x', 'Jupiter'], 'DATA · 3'),
])

chap('S08', [
    hero('earth', 'RIGHT NOW YOU ARE MOVING AT ABOUT 230 KM/S.', 'Around the galaxy, carried by the Sun.', ['230 km/s', 'you'], '08 · YOU', True),
    hero('city_iss', 'PLUS 30 KM/S AROUND THE SUN, PLUS 465 M/S SPINNING.', 'At the equator, Earth\'s rotation adds another 465 metres per second.', ['+30 km/s', '+465 m/s'], '08 · YOU'),
    hero('venus', 'AND YOU FEEL NONE OF IT.', 'Because everything around you is moving the same way.', ['no', 'sensation'], '08 · YOU'),
])

chap('X4', [
    hero('earth', '230 km/s.', 'Your galactic speed, roughly.', ['230 km/s', 'you'], 'DATA · 4'),
    hero('venus', '29.8 km/s.', 'Your orbital speed around the Sun.', ['29.8 km/s', 'orbit'], 'DATA · 4'),
    hero('sun_venus', '12.5 m/s.', 'The Sun\'s wobble under your feet.', ['12.5 m/s', 'Sun'], 'DATA · 4'),
])

chap('S09', [
    hero('galaxy_strip', 'EVERY PHOTO OF THE SKY IS A SNAPSHOT.', 'We are moving, and so is everything we photograph.', ['moving', 'frame'], '09 · THE POINT', True),
    hero('pale_blue_dot', 'THAT IS THE POINT.', 'Our whole world, carried around a galaxy at 230 km/s.', ['230 km/s', 'one dot'], '09 · THE POINT'),
    hero('prom', 'AND THE ENGINE IS THE SUN.', 'Still burning, still pulling, still moving.', ['still', 'moving'], '09 · THE POINT'),
    hero('city_iss', 'WHAT WOULD YOU ASK AN ASTRONOMER?', 'Tell us below, and say which number surprised you.', ['your', 'question'], '09 · THE POINT'),
])

SPEC = {
    'ep': 93,
    'title': 'The Sun Does Not Stay Still',
    'tagline': "Jupiter pulls it, the galaxy carries it, and you are riding along",
    'cta': 'Which number surprised you? Tell us below.',
    'outro_sub': 'Sources, image credits and music attribution are in the description.',
    'chapter_cards': False,
    'motion': True,
    'workdir': str(W),
    'music': '/home/user/.cache/ep93/music/bed.mp3',
    'music_vol': 1.0,
    'duck': True,
    'lead': 11.0,
    'outro': 30.0,
    'gap': 5.0,
    'out': '/home/user/ep93_sun_does_not_stay_still.mp4',
    'short_prefix': '/home/user/ep93_short',
    'short_chapters': ['S00', 'S04', 'S07'],
    'chapters': CH,
}

Path('/home/user/ur_studio/ep93_spec.json').write_text(json.dumps(SPEC, indent=1, ensure_ascii=False))
print('chapters', len(CH), 'shots', sum(len(c['shots']) for c in CH))
