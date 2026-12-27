#!/usr/bin/env python3
"""EP91 spec — 'The Moon Is Leaving Us' (lunar recession, laser ranging, eclipses).
English on-screen text, Hinglish voice-over, 4K."""
import json, subprocess
from pathlib import Path

W = Path('/home/user/.cache/ep91')
AU, PL = W / 'audio', W / 'plate'
AU.mkdir(parents=True, exist_ok=True)

for i in (1, 2, 3, 4):
    f = AU / f'X{i}.mp3'
    if not f.exists():
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo',
                        '-t', '64.0', '-c:a', 'libmp3lame', '-b:a', '96k', str(f)], check=True)

CR = {
    'full_moon':       'NASA/GRC',
    'laser_goddard':   'NASA/GSFC',
    'retro_apollo11':  'NASA',
    'retro_apollo14':  'NASA',
    'aldrin':          'NASA',
    'apollo11_site':   'NASA/GSFC/ASU',
    'earthset':        'NASA',
    'eclipse_orion':   'NASA',
    'eclipse_corona':  'NASA/AFRC',
    'earthrise':       'NASA',
    'apollo17':        'NASA',
    'far_side':        'NASA/GSFC',
    'grail':           'NASA/JPL-Caltech/MIT',
    'libration':       'NASA/GSFC',
}


def hero(img, cap, note, stat=None, kicker=None, flash=False):
    return {'type': 'hero', 'img': str(PL / f'{img}.jpg'), 'caption': cap, 'credit': CR[img],
            'note': note, 'stat': stat, 'dim': None, 'kicker': kicker, 'flash': flash}


TITLES = {
    'S00': 'The Moon Came Closest', 'S01': 'Mirrors on the Moon',
    'S02': 'Millimetres', 'X1': 'The Measurement',
    'S03': 'Why It Recedes', 'S04': 'The Day Gets Longer',
    'X2': 'Earth Slows Down', 'S05': 'The Last Total Eclipse',
    'S06': 'What a Supermoon Is', 'X3': '8% Bigger',
    'S07': 'One Face Only', 'S08': 'In Your Lifetime',
    'X4': 'Three Metres', 'S09': 'Still Measuring',
}
SUBS = {
    'S00': '23-24 December 2026', 'S01': 'Five arrays, still working',
    'S02': '3.83 cm per year, measured', 'X1': '3.83 cm',
    'S03': 'Tides, and angular momentum', 'S04': '1.8 ms per century',
    'X2': '17 hours, 2.46 billion years ago', 'S05': '600 million years left',
    'S06': 'Perigee, apogee, and a marketing word', 'X3': '356,740 km',
    'S07': 'Libration shows 59%', 'S08': 'About 3 metres',
    'X4': '230 metres in 6,000 years', 'S09': 'Since 1969',
}

CH = []


def chap(cid, shots):
    CH.append({'id': cid, 'num': len(CH) + 1, 'audio': str(AU / f'{cid}.mp3'),
               'title': TITLES[cid], 'sub': SUBS[cid], 'shots': shots})


chap('S00', [
    hero('full_moon', 'THE CLOSEST FULL MOON SINCE 2018.', '23-24 December 2026: full at 01:28 UTC on 24 December, 356,740 km away.', ['356,740 km', '23 Dec 2026'], 'THE MOON · 2026', True),
    hero('laser_goddard', 'AND WE KNOW THAT TO THE KILOMETRE.', 'Because we fire lasers at it, and time the return.', ['lasers', 'since 1969'], 'THE MOON · 2026', True),
    hero('retro_apollo11', 'MIRRORS LEFT THERE BY ASTRONAUTS.', 'Apollo 11, 14, 15, and two Soviet rovers. Five arrays.', ['5', 'mirrors'], 'THE MOON · 2026', True),
    hero('earthset', 'AND THEY PROVED THE MOON IS LEAVING.', '3.83 cm every year, measured, not modelled.', ['3.83 cm', 'per year'], 'THE MOON · 2026'),
])

chap('S01', [
    hero('retro_apollo11', '1969: THE FIRST ARRAY.', 'Apollo 11 left a panel of corner-cube reflectors on the Sea of Tranquility.', ['1969', 'Apollo 11'], '01 · MIRRORS'),
    hero('retro_apollo14', '1971: TWO MORE, AND BIGGER.', 'Apollo 14 and 15. The Apollo 15 array is 105 by 65 cm and is still the primary target.', ['105 x 65 cm', 'Apollo 15'], '01 · MIRRORS'),
    hero('aldrin', 'A CORNER CUBE SENDS LIGHT BACK.', 'Whatever the angle, the pulse returns parallel to where it came from.', ['corner', 'cube'], '01 · MIRRORS'),
    hero('apollo11_site', 'WE CAN SEE WHERE THEY LEFT THEM.', 'Apollo 11 landing site, imaged by LRO. The reflectors are still there.', ['LRO', 'landing site'], '01 · MIRRORS'),
])

chap('S02', [
    hero('laser_goddard', 'FIRE A PULSE. TIME THE RETURN.', 'Round trip: about 2.5 seconds. Timing precision: a few picoseconds.', ['2.5 s', 'round trip'], '02 · MEASURING', True),
    hero('grail', 'RESULT: MILLIMETRE PRECISION.', 'Distance to the Moon, known to about one millimetre.', ['1 mm', 'precision'], '02 · MEASURING'),
    hero('full_moon', '3.83 CENTIMETRES A YEAR.', '38.30 ± 0.08 mm per year, from 45 years of ranging.', ['3.83 cm', 'per year'], '02 · MEASURING'),
])

chap('X1', [
    hero('retro_apollo14', 'Five arrays.', 'Apollo 11, 14, 15, Lunokhod 1 and 2.', ['5', 'arrays'], 'DATA · 1'),
    hero('laser_goddard', 'Four stations.', 'New Mexico, France, Italy, Germany.', ['4', 'stations'], 'DATA · 1'),
    hero('full_moon', '3.83 cm a year.', 'Measured continuously since 1969.', ['3.83 cm', 'a year'], 'DATA · 1'),
])

chap('S03', [
    hero('earthset', 'THE MOON PULLS THE OCEANS.', 'Two tidal bulges: one facing the Moon, one on the far side.', ['tides', 'two bulges'], '03 · WHY', True),
    hero('grail', 'EARTH SPINS FASTER THAN THE MOON ORBITS.', '24 hours against 27.3 days, so the bulge is dragged ahead of the Moon.', ['24 h', 'vs 27.3 d'], '03 · WHY'),
    hero('libration', 'THE AHEAD BULGE PULLS THE MOON FORWARD.', 'That adds orbital energy. A wider orbit is the result.', ['orbital', 'energy'], '03 · WHY'),
    hero('full_moon', 'THE MOON CLIMBS. THE EARTH SLOWS.', 'Angular momentum is conserved: what the Moon gains, Earth loses.', ['momentum', 'budget'], '03 · WHY'),
])

chap('S04', [
    hero('earthrise', 'SO THE DAY IS GETTING LONGER.', 'About 1.8 milliseconds per century, from ancient eclipse records.', ['1.8 ms', 'per century'], '04 · THE DAY', True),
    hero('apollo17', '2.46 BILLION YEARS AGO: A 17-HOUR DAY.', 'Banded iron formations in Western Australia record it, and a Moon about 321,800 km away.', ['17 h', '2.46 bn yr ago'], '04 · THE DAY'),
    hero('far_side', '620 MILLION YEARS AGO: 21.9 HOURS.', 'Tidal rhythmites in South Australia count the days in the rock.', ['21.9 h', '620 Myr ago'], '04 · THE DAY'),
])

chap('X2', [
    hero('earthrise', '1.8 ms per century.', 'Measured from eclipses recorded since 720 BC.', ['1.8 ms', 'per century'], 'DATA · 2'),
    hero('grail', 'About 2.5 cm a year, on average.', 'The long-term rate is slower than today\'s.', ['2.5 cm', 'long term'], 'DATA · 2'),
    hero('apollo17', '3 metres per lifetime.', 'The Moon in your lifetime versus your grandparents\'.', ['3 m', 'per lifetime'], 'DATA · 2'),
])

chap('S05', [
    hero('eclipse_corona', 'THE MOON AND SUN LOOK THE SAME SIZE.', 'The Sun is 400 times wider, and 400 times farther away. It cancels.', ['400 x', 'coincidence'], '05 · ECLIPSES', True),
    hero('eclipse_orion', 'THAT IS WHY TOTALITY WORKS.', 'A total solar eclipse, photographed from Orion during Artemis II, April 2026.', ['totality', '2026'], '05 · ECLIPSES'),
    hero('earthrise', 'THE MOON IS SHRINKING IN OUR SKY.', 'Every year, slightly less of the Sun is covered at the best possible alignment.', ['smaller', 'each year'], '05 · ECLIPSES'),
    hero('eclipse_corona', 'THE LAST TOTAL ECLIPSE: ~600 MILLION YEARS.', 'After that, only annular eclipses. The ring, never the corona.', ['600 Myr', 'then rings'], '05 · ECLIPSES'),
])

chap('S06', [
    hero('full_moon', 'A SUPERMOON IS GEOMETRY, NOT MAGIC.', 'The orbit is an ellipse. A full Moon near perigee is called a supermoon.', ['perigee', '+ full moon'], '06 · SUPERMOON', True),
    hero('libration', 'ABOUT 8% WIDER, 16% BRIGHTER.', 'Compared with an average full Moon. Noticeable next to a photo, not to the eye.', ['8% / 16%', 'vs average'], '06 · SUPERMOON'),
    hero('far_side', 'THE CLOSEST SINCE JANUARY 2018.', '356,740 km at full phase; perigee 356,650 km seven hours later.', ['356,740 km', '2026'], '06 · SUPERMOON'),
])

chap('X3', [
    hero('full_moon', '356,740 km.', 'Full Moon distance, 24 December 2026, 01:28 UTC.', ['356,740 km', 'full phase'], 'DATA · 3'),
    hero('libration', '384,400 km.', 'The average Earth-Moon distance.', ['384,400 km', 'average'], 'DATA · 3'),
    hero('far_side', '8% wider.', 'Supermoon versus an average full Moon.', ['+8%', 'diameter'], 'DATA · 3'),
])

chap('S07', [
    hero('far_side', 'WE ONLY EVER SEE ONE SIDE.', 'Tidal locking: the Moon rotates once per orbit, so the same face stays toward us.', ['one', 'face'], '07 · ONE FACE', True),
    hero('libration', 'BUT WE SEE 59% OF IT.', 'The orbit is elliptical and tilted, so the Moon rocks gently. That is libration.', ['59%', 'visible'], '07 · ONE FACE'),
    hero('apollo11_site', 'THE OTHER 41% NEEDED SPACECRAFT.', 'The far side was first photographed in 1959, and mapped properly by orbiters.', ['41%', 'far side'], '07 · ONE FACE'),
])

chap('S08', [
    hero('earthset', 'IN YOUR LIFETIME: ABOUT 3 METRES.', 'At 3.83 cm a year, over 80 years.', ['3 m', '80 years'], '08 · YOUR LIFE', True),
    hero('eclipse_orion', 'SINCE 1969: ABOUT 2 METRES.', 'The whole of the crewed space age is 2 metres of lunar drift.', ['2 m', 'since 1969'], '08 · YOUR LIFE'),
    hero('laser_goddard', 'AND WE CAN MEASURE THAT.', 'A drift smaller than a person, measured across 384,400 km.', ['mm', 'across 384,400 km'], '08 · YOUR LIFE'),
])

chap('X4', [
    hero('apollo17', '230 metres in 6,000 years.', 'Since the first cities, the Moon has moved this far.', ['230 m', '6,000 yr'], 'DATA · 4'),
    hero('retro_apollo11', 'Five mirrors, 57 years.', 'Still returning pulses to observatories on Earth.', ['1969', '-> 2026'], 'DATA · 4'),
    hero('full_moon', '3.83 cm.', 'Every year. Measured, not guessed.', ['3.83 cm', 'per year'], 'DATA · 4'),
])

chap('S09', [
    hero('earthset', 'NEXT TIME YOU LOOK AT THE MOON:', 'It is further away than it was this time last year.', ['+3.83 cm', 'since last year'], '09 · THE POINT', True),
    hero('retro_apollo11', 'AND IT IS STILL TELLING US.', 'Because somebody left a mirror there, and somebody kept firing at it.', ['still', 'measuring'], '09 · THE POINT'),
    hero('apollo17', 'IT WILL NOT LEAVE.', 'It will just keep getting a little more distant, for a very long time.', ['not', 'leaving'], '09 · THE POINT'),
    hero('full_moon', 'WHAT WOULD YOU ASK IT?', 'Tell us below — and say whether you would keep the mirrors running.', ['your', 'question'], '09 · THE POINT'),
])

SPEC = {
    'ep': 91,
    'title': 'The Moon Is Leaving Us',
    'tagline': '3.83 centimetres a year, measured with mirrors left in 1969',
    'cta': 'What would you ask the Moon? Tell us below.',
    'outro_sub': 'Sources, image credits and music attribution are in the description.',
    'chapter_cards': False,
    'motion': True,
    'workdir': str(W),
    'music': '/home/user/.cache/ep91/music/bed.mp3',
    'music_vol': 1.0,
    'duck': True,
    'lead': 11.0,
    'outro': 30.0,
    'gap': 5.0,
    'out': '/home/user/ep91_moon_is_leaving_us.mp4',
    'short_prefix': '/home/user/ep91_short',
    'short_chapters': ['S00', 'S05', 'S03'],
    'chapters': CH,
}

Path('/home/user/ur_studio/ep91_spec.json').write_text(json.dumps(SPEC, indent=1, ensure_ascii=False))
print('chapters', len(CH), 'shots', sum(len(c['shots']) for c in CH))
