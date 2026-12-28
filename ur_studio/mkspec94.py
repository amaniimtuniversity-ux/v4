#!/usr/bin/env python3
"""EP94 spec — 'Europa Clipper Is Coming Back to Earth'.
The 3 Dec 2026 Earth gravity assist, why a flyby can speed a spacecraft up,
and what is actually waiting at Europa.
English on-screen text, Hinglish voice-over, 4K.
"""
import json, subprocess
from pathlib import Path

W = Path('/home/user/ep94_assets')
AU, PL = W / 'audio', W / 'plate'
AU.mkdir(parents=True, exist_ok=True)

for i in (1, 2, 3, 4):
    f = AU / f'X{i}.mp3'
    if not f.exists():
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi',
                        '-i', 'anullsrc=r=48000:cl=stereo', '-t', '70.0',
                        '-c:a', 'libmp3lame', '-b:a', '96k', str(f)], check=True)

CR = {
    'europa_galileo': 'NASA/JPL-Caltech/SETI Institute',
    'europa_juno':    'NASA/JPL-Caltech/SwRI/MSSS/Kevin M. Gill',
    'europa_chaos':   'NASA/JPL-Caltech/SETI Institute',
    'europa_bands':   'NASA/JPL-Caltech/SETI Institute',
    'jupiter_grs':    'NASA/JPL-Caltech/SwRI/MSSS',
    'jupiter_far':    'NASA/JPL/University of Arizona',
    'jupiter_far_scrim': 'NASA/JPL/University of Arizona',
    'jupiter_limb':   'NASA/JPL/University of Arizona',
    'io':             'NASA/JPL/University of Arizona',
    'ganymede':       'NASA/JPL',
    'mars':           'NASA/JPL',
    'clipper_room':   'NASA/JPL-Caltech',
    'clipper_arrays': 'NASA/JPL-Caltech',
    'earth_africa':   'NASA/ISS Expedition 40',
    'earth_limb':     'NASA/ISS Expedition 40',
}


def hero(img, cap, note, stat=None, kicker=None, flash=False):
    return {'type': 'hero', 'img': str(PL / f'{img}.jpg'), 'caption': cap,
            'credit': CR[img], 'note': note, 'stat': stat, 'dim': None,
            'kicker': kicker, 'flash': flash}


TITLES = {
    'S00': 'It Is Coming Back', 'S01': 'Why Come Back',
    'S02': 'Free Speed', 'S03': 'Earth Pays the Bill',
    'X1': 'The Numbers: The Flyby', 'S04': 'The Mars Rehearsal',
    'S05': 'Nine Instruments, One Day', 'X2': 'The Numbers: The Payload',
    'S06': 'What Is Waiting There', 'S07': 'The Ocean Is the Point',
    'X3': 'The Numbers: Europa', 'S08': 'What Happens After',
    'X4': 'The Numbers: The Mission', 'S09': 'Look Up on 3 December',
}
SUBS = {
    'S00': 'And nothing is wrong', 'S01': 'Fuel is the problem',
    'S02': 'Borrowed from a planet', 'S03': 'Nothing is free',
    'X1': 'Three numbers', 'S04': 'A flyby that slowed it down',
    'S05': 'Earth as a test range', 'X2': 'Three numbers',
    'S06': 'An ocean under ice', 'S07': 'Not a claim of life',
    'X3': 'Three numbers', 'S08': 'Jupiter, April 2030',
    'X4': 'Three numbers', 'S09': 'Barely visible, briefly',
}

CH = []


def chap(cid, shots):
    CH.append({'id': cid, 'num': len(CH) + 1, 'audio': str(AU / f'{cid}.mp3'),
               'title': TITLES[cid], 'sub': SUBS[cid], 'shots': shots})


chap('S00', [
    hero('earth_africa', 'A SPACECRAFT IS ON ITS WAY BACK TO EARTH.', 'Launched in 2024. It never stopped going away. Now it returns.', ['coming', 'back'], 'EUROPA CLIPPER · 2026', True),
    hero('clipper_room', 'NOTHING HAS GONE WRONG.', 'The spacecraft is healthy. This is the plan, written years ago.', ['on', 'schedule'], 'EUROPA CLIPPER · 2026', True),
    hero('earth_limb', '3 DECEMBER. ABOUT 3,200 KILOMETRES UP.', 'Closest over the Atlantic, west of Africa, at 20:14 UTC.', ['3 Dec', '20:14 UTC'], 'EUROPA CLIPPER · 2026', True),
    hero('jupiter_limb', 'AND IT WILL LEAVE FASTER THAN IT ARRIVED.', 'Not from its own engine. From Earth\'s gravity.', ['faster', 'for free'], 'EUROPA CLIPPER · 2026'),
])

chap('S01', [
    hero('clipper_arrays', 'THE PROBLEM IS FUEL, NOT DISTANCE.', 'Two point nine billion kilometres to Jupiter, and every kilo matters.', ['2.9 bn km', 'to Jupiter'], '01 · THE PROBLEM'),
    hero('clipper_room', 'THE SPACECRAFT WEIGHS ABOUT 6,000 KG.', 'Nearly half of that is propellant, and most of it is saved for Jupiter orbit.', ['6,000 kg', 'at launch'], '01 · THE PROBLEM'),
    hero('mars', 'SO NASA DOES NOT BUY ALL THE SPEED FROM A ROCKET.', 'It borrows momentum from planets on the way.', ['borrowed', 'momentum'], '01 · THE PROBLEM'),
])

chap('S02', [
    hero('earth_africa', 'A GRAVITY ASSIST IS A FALL THAT MISSES.', 'Fall toward Earth, follow the curve, and leave on a new heading.', ['fall', 'and bend'], '02 · THE MECHANICS', True),
    hero('jupiter_far_scrim', 'MEASURED FROM EARTH, ITS SPEED BARELY CHANGES.', 'It comes in at one speed and leaves at almost the same one.', ['same', 'speed'], '02 · THE MECHANICS'),
    hero('clipper_arrays', 'MEASURED FROM THE SUN, IT GAINS REAL SPEED.', 'The bent path lines up with Earth\'s own 30 km/s around the Sun.', ['+3.5 km/s', 'frame of the Sun'], '02 · THE MECHANICS', True),
])

chap('S03', [
    hero('io', 'THIS IS NOT FREE ENERGY.', 'The spacecraft gains exactly what the planet loses.', ['no', 'free lunch'], '03 · THE BILL', True),
    hero('europa_galileo', 'EARTH LOSES SO LITTLE THAT IT CANNOT BE MEASURED.', 'The planet is 10^24 kg. The spacecraft is 6,000 kg.', ['unmeasurably', 'small'], '03 · THE BILL'),
    hero('earth_limb', 'BUT THE TRICK IS REAL, AND IT IS HOW WE TRAVEL.', 'Voyager used it. Every outer-planet mission since has leaned on it.', ['standard', 'practice'], '03 · THE BILL'),
])

chap('X1', [
    hero('earth_africa', '3,140 km.', 'Altitude above Earth at closest approach on 3 December.', ['3,140 km', 'altitude'], 'DATA · 1'),
    hero('clipper_arrays', '27 degrees.', 'How far Earth\'s gravity bends the spacecraft\'s path.', ['27', 'degrees'], 'DATA · 1'),
    hero('jupiter_far', '3.5 km/s.', 'Speed gained in the Sun\'s frame, worked out from JPL\'s trajectory.', ['3.5 km/s', 'Sun frame'], 'DATA · 1'),
])

chap('S04', [
    hero('mars', 'IN MARCH 2025 IT DID THE SAME TRICK AT MARS.', 'But that time NASA wanted the opposite result.', ['March', '2025'], '04 · THE REHEARSAL', True),
    hero('clipper_room', 'IT PASSED 884 KILOMETRES ABOVE MARS.', 'Closer than the Earth pass will be.', ['884 km', 'above Mars'], '04 · THE REHEARSAL'),
    hero('jupiter_grs', 'AND THE FLYBY SLOWED IT DOWN.', 'A flyby can steal speed too. It depends which side you pass.', ['slower', 'on purpose'], '04 · THE REHEARSAL', True),
])

chap('S05', [
    hero('clipper_room', 'ALL NINE INSTRUMENTS RUN DURING THE FLYBY.', 'The only chance to test the whole payload against a planet we know.', ['9', 'instruments'], '05 · THE TEST', True),
    hero('europa_chaos', 'THE MAGNETOMETER GETS ITS ONE TRUE CALIBRATION.', 'Earth gives an absolute reference; Europa will give questions.', ['absolute', 'calibration'], '05 · THE TEST'),
    hero('earth_africa', 'AND ONE INSTRUMENT SCANS EARTH EVERY 8 HOURS.', 'A thermal camera practising on the only living planet we can check.', ['every', '8 hours'], '05 · THE TEST'),
])

chap('X2', [
    hero('clipper_room', '9 instruments.', 'Plus a gravity experiment using the radio.', ['9', 'instruments'], 'DATA · 2'),
    hero('earth_limb', '8 hours.', 'How often E-THEMIS scans Earth on approach.', ['8', 'hours'], 'DATA · 2'),
    hero('io', '45 minutes.', 'How long sunlight takes to reach Europa.', ['45 min', 'light time'], 'DATA · 2'),
])

chap('S06', [
    hero('europa_juno', 'EUROPA IS ABOUT THE SIZE OF OUR MOON.', '3,100 km across, and it reflects 5.5 times more light.', ['3,100 km', 'across'], '06 · THE TARGET', True),
    hero('europa_galileo', 'THE ICE SHELL IS 15 TO 25 KILOMETRES THICK.', 'Below it, an ocean 60 to 150 kilometres deep.', ['15-25 km', 'of ice'], '06 · THE TARGET'),
    hero('europa_bands', 'AND THAT OCEAN MAY HOLD TWICE EARTH\'S WATER.', 'A moon a quarter of Earth\'s width, with more water than Earth.', ['2x', 'Earth\'s oceans'], '06 · THE TARGET', True),
])

chap('S07', [
    hero('europa_chaos', 'GALILEO FOUND THE OCEAN WITHOUT SEEING IT.', 'Jupiter\'s magnetic field bends around Europa. Something conducts inside.', ['induced', 'magnetic field'], '07 · THE OCEAN', True),
    hero('io', 'TIDES FROM JUPITER KEEP THE DEEP WARM.', 'Every Ganymede orbit, Europa does two, and Io does four.', ['tidal', 'heating'], '07 · THE OCEAN'),
    hero('jupiter_grs', 'BUT NOTHING HAS BEEN FOUND DOWN THERE.', 'No life claim. Europa Clipper is going to check the conditions.', ['no life', 'claim'], '07 · THE OCEAN', True),
])

chap('X3', [
    hero('europa_galileo', '15-25 km.', 'Estimated thickness of Europa\'s ice shell.', ['15-25 km', 'ice'], 'DATA · 3'),
    hero('europa_chaos', '60-150 km.', 'Estimated depth of the ocean below.', ['60-150 km', 'ocean'], 'DATA · 3'),
    hero('europa_bands', '2x.', 'Water compared with all of Earth\'s oceans.', ['2x', 'Earth water'], 'DATA · 3'),
])

chap('S08', [
    hero('jupiter_limb', 'IT ARRIVES AT JUPITER IN APRIL 2030.', 'Four more years, then orbit insertion.', ['April', '2030'], '08 · THE PLAN', True),
    hero('ganymede', 'GANYMEDE\'S GRAVITY IS THE BRAKE.', 'The same trick in reverse, near the end of the journey.', ['slow', 'down'], '08 · THE PLAN'),
    hero('europa_juno', 'THEN 49 FLYBYS OF EUROPA.', 'Some as low as 25 km. Never orbiting the moon itself, because of radiation.', ['49', 'flybys'], '08 · THE PLAN', True),
])

chap('X4', [
    hero('jupiter_limb', 'April 2030.', 'Jupiter orbit insertion.', ['2030', 'arrival'], 'DATA · 4'),
    hero('europa_juno', '49 flybys.', 'Planned close passes of Europa.', ['49', 'flybys'], 'DATA · 4'),
    hero('europa_galileo', '25 km.', 'Closest planned pass over the ice.', ['25 km', 'closest'], 'DATA · 4'),
])

chap('S09', [
    hero('earth_africa', 'ON 3 DECEMBER, LOOK UP FROM AFRICA OR SOUTHERN EUROPE.', 'A large hobby telescope can catch it near closest approach.', ['3 Dec', 'look up'], '09 · LOOK UP', True),
    hero('clipper_arrays', 'IT WILL BE GONE IN MINUTES.', 'A dot crossing the sky, heading for a moon with an ocean.', ['minutes', 'only'], '09 · LOOK UP'),
    hero('europa_galileo', 'THE QUESTION IS STILL OPEN.', 'Is Europa habitable? Nothing has answered that yet.', ['habitable', '?'], '09 · LOOK UP', True),
    hero('earth_limb', 'WHICH PART SURPRISED YOU?', 'Tell us below, and say where you are watching from.', ['your', 'answer'], '09 · LOOK UP'),
])

SPEC = {
    'ep': 94,
    'title': 'Europa Clipper Is Coming Back to Earth',
    'tagline': 'A flyby that steals speed from a planet, and an ocean nobody has seen',
    'cta': 'Which part surprised you? Tell us below.',
    'outro_sub': 'Sources, image credits and music attribution are in the description.',
    'chapter_cards': False,
    'motion': True,
    'workdir': str(W),
    'music': '/home/user/ep94_assets/music/bed.mp3',
    'music_vol': 1.0,
    'duck': True,
    'lead': 11.0,
    'outro': 30.0,
    'gap': 5.0,
    'out': '/home/user/ep94_europa_clipper_earth.mp4',
    'short_prefix': '/home/user/ep94_short',
    'short_chapters': ['S00', 'S02', 'S06'],
    'chapters': CH,
}

Path('/home/user/ur_studio/ep94_spec.json').write_text(json.dumps(SPEC, indent=1, ensure_ascii=False))
print('chapters', len(CH), 'shots', sum(len(c['shots']) for c in CH))
