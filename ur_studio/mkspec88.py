#!/usr/bin/env python3
"""EP88 spec — 'Saturn Has 293 Moons' (Saturn's moons, Cassini imagery).
English on-screen text, Hinglish voice-over, 4K."""
import json, subprocess
from pathlib import Path

W = Path('/home/user/.cache/ep88')
AU, PL = W / 'audio', W / 'plate'
AU.mkdir(parents=True, exist_ok=True)

for i in (1, 2, 3, 4):
    f = AU / f'X{i}.mp3'
    if not f.exists():
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo',
                        '-t', '55.0', '-c:a', 'libmp3lame', '-b:a', '96k', str(f)], check=True)

CR = {
    'saturn_equinox':     'NASA/JPL/SSI',
    'dione_mosaic':       'NASA/JPL/SSI/LPI',
    'rhea_globe':         'NASA/JPL/SSI',
    'mimas':              'NASA/JPL/SSI',
    'iapetus_glob':       'NASA/JPL/SSI',
    'hyperion_fc':        'NASA/JPL/SSI',
    'pan':                'NASA/JPL/SSI',
    'phoebe_close':       'NASA/JPL/SSI',
    'titan_lakes':        'NASA/JPL/ASI/Univ. Arizona',
    'titan_haze':         'NASA/JPL/SSI',
    'enceladus':          'NASA/JPL/SSI',
    'enceladus_geysers':  'NASA/JPL/SSI',
    'enceladus_crescent': 'NASA/JPL/SSI',
    'ring_moons':         'NASA/JPL/SSI',
    'saturn_rings':       'NASA/JPL/SSI',
}


def hero(img, cap, note, stat=None, kicker=None, flash=False):
    return {'type': 'hero', 'img': str(PL / f'{img}.jpg'), 'caption': cap, 'credit': CR[img],
            'note': note, 'stat': stat, 'dim': None, 'kicker': kicker, 'flash': flash}


TITLES = {
    'S00': '293 Moons', 'S01': 'The Count',
    'S02': 'How You Find One', 'X1': 'By the Numbers',
    'S03': 'Titan', 'S04': 'Enceladus',
    'X2': 'Ocean Worlds', 'S05': 'Mimas',
    'S06': 'The Weird Ones', 'X3': 'Three Odd Shapes',
    'S07': 'Where They Came From', 'S08': 'The Number Will Change',
    'X4': 'Still Counting', 'S09': 'Rocks or Worlds?',
}
SUBS = {
    'S00': 'Saturn, and everything circling it', 'S01': 'Saturn 293, Jupiter 115',
    'S02': 'Magnitude 27, three kilometres wide', 'X1': 'Two numbers that matter',
    'S03': 'Bigger than Mercury', 'S04': 'A plume you can fly through',
    'X2': 'Oceans under ice', 'S05': 'The Death Star with an ocean',
    'S06': 'Two faces, a sponge, a ravioli', 'X3': 'Iapetus, Hyperion, Pan',
    'S07': 'Captured, then shattered', 'S08': 'No definition of a moon',
    'X4': 'Where the search stops', 'S09': 'What gets counted',
}

CH = []


def chap(cid, shots):
    CH.append({'id': cid, 'num': len(CH) + 1, 'audio': str(AU / f'{cid}.mp3'),
               'title': TITLES[cid], 'sub': SUBS[cid], 'shots': shots})


chap('S00', [
    hero('saturn_equinox', 'SATURN HAS 293 MOONS.', 'Confirmed by the IAU, as counted in June 2026.', ['293', 'moons'], 'SATURN · 2026', True),
    hero('ring_moons', 'EARTH HAS ONE.', 'Mars has 2. Jupiter has 115. Saturn has 293.', ['1', 'Earth'], 'SATURN · 2026', True),
    hero('mimas', 'ONLY EIGHT ARE BIG.', 'The other 285 are fragments, a few kilometres across.', ['8', 'big moons'], 'SATURN · 2026', True),
    hero('enceladus_geysers', 'AND ONE OF THEM IS SHOOTING WATER INTO SPACE.', 'Enceladus, seen from Cassini, backlit by the Sun.', ['plumes', 'Enceladus'], 'SATURN · 2026'),
])

chap('S01', [
    hero('saturn_equinox', '293. 115. 29. 16. 2. 1.', 'Saturn, Jupiter, Uranus, Neptune, Mars, Earth.', ['293', 'Saturn'], '01 · THE COUNT', True),
    hero('dione_mosaic', 'ONLY 25 SATELLITES ARE REGULAR.', 'They orbit close, in Saturn\'s equatorial plane, and formed with the planet.', ['25', 'regular'], '01 · THE COUNT'),
    hero('phoebe_close', '268 ARE IRREGULAR.', 'Far out, tilted, and often orbiting backwards.', ['268', 'irregular'], '01 · THE COUNT'),
    hero('rhea_globe', 'SATURN ALONE HAS MORE MOONS THAN EVERY OTHER PLANET COMBINED.', '293 against 163 for all the other planets.', ['293', 'vs 163'], '01 · THE COUNT'),
])

chap('S02', [
    hero('ring_moons', 'THE NEW ONES ARE BARELY THERE.', 'Apparent magnitude 25 to 27. A few kilometres wide.', ['mag 25-27', 'faint'], '02 · FINDING THEM', True),
    hero('saturn_rings', 'SO ASTRONOMERS STACK THE SKY.', 'Many long exposures, shifted to follow Saturn, then added together.', ['shift', 'and stack'], '02 · FINDING THEM'),
    hero('pan', 'MARCH 2025: 128 MOONS IN ONE DAY.', 'The IAU confirmed them all at once. The count reached 274.', ['128', 'one day'], '02 · FINDING THEM'),
])

chap('X1', [
    hero('saturn_equinox', '293 confirmed moons.', 'NASA\'s figure, as of August 2026.', ['293', 'confirmed'], 'DATA · 1'),
    hero('dione_mosaic', '25 regular. 268 irregular.', 'Two different families, two different histories.', ['25 / 268', 'families'], 'DATA · 1'),
    hero('rhea_globe', 'Only 63 have names.', '67 carry permanent numbers. The rest are still S/ labels.', ['63', 'named'], 'DATA · 1'),
])

chap('S03', [
    hero('titan_haze', 'TITAN: 5,150 KILOMETRES.', 'Wider than Mercury, and second only to Ganymede.', ['5,150 km', 'Titan'], '03 · TITAN', True),
    hero('titan_lakes', 'THE ONLY MOON WITH A REAL ATMOSPHERE.', '95% nitrogen, surface pressure about 1.5 times Earth\'s.', ['95% N2', 'atmosphere'], '03 · TITAN'),
    hero('titan_haze', 'AND LAKES ON THE SURFACE.', 'Methane and ethane. It rains methane there, not water.', ['CH4', 'lakes'], '03 · TITAN'),
    hero('titan_lakes', 'RADAR SAW THEM FIRST.', 'Cassini mapped dark, flat, liquid-filled basins near the poles.', ['lakes', 'radar'], '03 · TITAN'),
])

chap('S04', [
    hero('enceladus_geysers', 'ENCELADUS: 504 KILOMETRES.', 'And it is venting its ocean straight into space.', ['504 km', 'Enceladus'], '04 · ENCELADUS', True),
    hero('enceladus_crescent', 'CASSINI FLEW THROUGH THE PLUMES.', 'It tasted the spray without ever landing.', ['fly', 'through'], '04 · ENCELADUS'),
    hero('enceladus', '961 SALT GRAINS, FIVE KINDS OF SALT.', 'Sodium chloride, carbonate, phosphate, hydroxide, potassium.', ['5', 'salt types'], '04 · ENCELADUS'),
    hero('saturn_rings', 'AND FRESHLY MADE ORGANICS.', 'Grains minutes old, carrying carbon chemistry from the ocean.', ['minutes', 'old'], '04 · ENCELADUS'),
])

chap('X2', [
    hero('enceladus_crescent', 'An ocean 26-31 km deep.', 'Under an ice shell, over a rocky core.', ['26-31 km', 'deep'], 'DATA · 2'),
    hero('mimas', 'And Mimas has one too.', '20-30 km below the ice, found in 2024.', ['20-30 km', 'below'], 'DATA · 2'),
    hero('enceladus', 'Both have the ingredients.', 'Water, salt, carbon, and an energy source.', ['water', 'carbon'], 'DATA · 2'),
])

chap('S05', [
    hero('mimas', 'MIMAS LOOKS LIKE THE DEATH STAR.', 'A 130-kilometre crater: one third of its own diameter.', ['130 km', 'crater'], '05 · MIMAS', True),
    hero('rhea_globe', 'AND NOTHING ELSE ON ITS SURFACE.', 'No cracks, no smooth plains, no sign of an ocean.', ['no', 'signs'], '05 · MIMAS'),
    hero('dione_mosaic', 'UNTIL THE ORBIT GAVE IT AWAY.', 'Small wobbles in its motion required a hidden, liquid layer.', ['wobble', 'libration'], '05 · MIMAS'),
    hero('saturn_equinox', 'ITS OCEAN IS 5-15 MILLION YEARS OLD.', 'So young the surface has not had time to react.', ['5-15 Myr', 'young'], '05 · MIMAS'),
])

chap('S06', [
    hero('iapetus_glob', 'IAPETUS HAS TWO FACES.', 'One hemisphere near-white, the other almost black.', ['2', 'colours'], '06 · WEIRD ONES', True),
    hero('iapetus_glob', 'AND A RIDGE 1,300 KILOMETRES LONG.', 'A wall of ice running along its equator.', ['1,300 km', 'ridge'], '06 · WEIRD ONES'),
    hero('hyperion_fc', 'HYPERION IS A SPONGE.', 'Deep pits everywhere, and a density lower than water ice.', ['porous', 'Hyperion'], '06 · WEIRD ONES'),
    hero('pan', 'PAN IS A RAVIOLI.', 'A ridge of ring material piled up around its equator.', ['ravioli', 'Pan'], '06 · WEIRD ONES'),
    hero('phoebe_close', 'PHOEBE ORBITS BACKWARDS.', 'Dark, cratered, and probably not born at Saturn at all.', ['retrograde', 'Phoebe'], '06 · WEIRD ONES'),
])

chap('X3', [
    hero('iapetus_glob', 'One moon, two hemispheres.', 'Iapetus: a boundary you can see from Earth.', ['Iapetus', 'dichotomy'], 'DATA · 3'),
    hero('hyperion_fc', 'A moon that is mostly holes.', 'Hyperion\'s craters have flat floors and no rims.', ['Hyperion', 'sponge'], 'DATA · 3'),
    hero('pan', 'A moon shaped by its own ring.', 'An equatorial ridge, built from ring debris.', ['Pan', 'equator'], 'DATA · 3'),
])

chap('S07', [
    hero('phoebe_close', 'MOST OF THE 293 WERE NOT BORN AT SATURN.', 'They were captured, then broken apart.', ['captured', 'then shattered'], '07 · ORIGINS', True),
    hero('ring_moons', '210 ORBIT THE WRONG WAY.', 'Retrograde. Against the direction Saturn spins.', ['210', 'retrograde'], '07 · ORIGINS'),
    hero('saturn_rings', 'ONE COLLISION, A FEW HUNDRED MILLION YEARS AGO.', 'The fragments scatter, and keep scattering.', ['1', 'collision'], '07 · ORIGINS'),
    hero('dione_mosaic', 'THE COUNT IS A FOSSIL RECORD.', 'Each number is a piece of one old break-up.', ['fossil', 'record'], '07 · ORIGINS'),
])

chap('S08', [
    hero('saturn_rings', 'THERE IS NO OFFICIAL DEFINITION OF A MOON.', 'The IAU has never drawn the line.', ['no', 'definition'], '08 · THE COUNT', True),
    hero('saturn_equinox', '150 MOONLETS ARE EMBEDDED IN THE RINGS.', 'They are not counted. Nobody agrees where a particle ends.', ['150+', 'moonlets'], '08 · THE COUNT'),
    hero('ring_moons', 'THE SEARCH IS NOT FINISHED.', 'Complete to 3 km at Saturn. 8 km at Uranus. 14 km at Neptune.', ['3 km', 'limit'], '08 · THE COUNT'),
    hero('titan_haze', 'SO 293 IS A DATE, NOT A FACT.', 'The next survey will change it again.', ['293', 'June 2026'], '08 · THE COUNT'),
])

chap('X4', [
    hero('saturn_equinox', 'Saturn: 293. Jupiter: 115.', 'Both are still growing.', ['293 / 115', 'counts'], 'DATA · 4'),
    hero('rhea_globe', 'Rhea: 1,527 km across.', 'The second-largest moon of Saturn, and almost all ice.', ['1,527 km', 'Rhea'], 'DATA · 4'),
    hero('dione_mosaic', 'Dione: bright ice cliffs.', 'Wispy terrain, and a possible ocean deep inside.', ['Dione', 'ice'], 'DATA · 4'),
])

chap('S09', [
    hero('saturn_equinox', 'SO WHICH NUMBER MATTERS?', 'The 293, or the eight you could stand on?', ['293', 'or 8'], '09 · NOW', True),
    hero('mimas', 'MIMAS HIDES AN OCEAN NOBODY EXPECTED.', 'Because its orbit wobbled.', ['hidden', 'ocean'], '09 · NOW'),
    hero('enceladus_geysers', 'ENCELADUS IS ALREADY THROWING ITS OCEAN AT US.', 'All we have to do is catch it.', ['free', 'sample'], '09 · NOW'),
    hero('iapetus_glob', 'AND THE REST ARE STILL WAITING FOR NAMES.', '226 of the 293 have a label, not a name.', ['226', 'unnamed'], '09 · NOW'),
])

SPEC = {
    'ep': 88,
    'title': 'Saturn Has 293 Moons',
    'tagline': "One planet, 293 moons — and only eight you would call a world",
    'cta': 'Which moon would you visit? Tell us below.',
    'outro_sub': 'Sources, image credits and music attribution are in the description.',
    'chapter_cards': False,
    'motion': True,
    'workdir': str(W),
    'music': '/home/user/.cache/ep88/music/bed.mp3',
    'music_vol': 1.0,
    'duck': True,
    'lead': 11.0,
    'outro': 30.0,
    'gap': 5.0,
    'out': '/home/user/ep88_saturn_293_moons.mp4',
    'short_prefix': '/home/user/ep88_short',
    'short_chapters': ['S00', 'S04', 'S06'],
    'chapters': CH,
}

Path('/home/user/ur_studio/ep88_spec.json').write_text(json.dumps(SPEC, indent=1, ensure_ascii=False))
print('chapters', len(CH), 'shots', sum(len(c['shots']) for c in CH))
