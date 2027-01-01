#!/usr/bin/env python3
"""EP95 spec — 'Venus Was Never Earth's Twin'.
Size, pressure, a day longer than its year, the 150-million-year-old surface,
fifty kilometres up where it is livable, and the phosphine claim that never
became a life detection.
English on-screen text, Hinglish voice-over, 4K.
"""
import json, subprocess
from pathlib import Path

W = Path('/home/user/ep95_assets')
AU, PL = W / 'audio', W / 'plate'
AU.mkdir(parents=True, exist_ok=True)

for i in (1, 2, 3, 4):
    f = AU / f'X{i}.mp3'
    if not f.exists():
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi',
                        '-i', 'anullsrc=r=48000:cl=stereo', '-t', '70.0',
                        '-c:a', 'libmp3lame', '-b:a', '96k', str(f)], check=True)

CR = {
    'venus_global':    'NASA/JPL',
    'venus_north':     'NASA/JPL',
    'venus_npole':     'NASA/JPL',
    'venus_3d':        'NASA/JPL',
    'venus_gula':      'NASA/JPL',
    'venus_sif':       'NASA/JPL',
    'venus_craters':   'NASA/JPL',
    'venus_crater':    'NASA/JPL',
    'venus_coronae':   'NASA/JPL',
    'venus_transit171': 'NASA/SDO',
    'venus_transit304': 'NASA/SDO',
    'earth':           'NASA/JPL-Caltech',
    'earth_moon':      'NASA/JPL',
    'sun_xray':        'NASA/JPL-Caltech/NuSTAR',
}


def hero(img, cap, note, stat=None, kicker=None, flash=False):
    return {'type': 'hero', 'img': str(PL / f'{img}.jpg'), 'caption': cap,
            'credit': CR[img], 'note': note, 'stat': stat, 'dim': None,
            'kicker': kicker, 'flash': flash}


TITLES = {
    'S00': 'The Twin', 'S01': 'The Pressure',
    'S02': 'The Slow Planet', 'S03': 'The Runaway',
    'X1': 'The Numbers: The Surface', 'S04': 'What We Sent',
    'S05': 'Fifty Kilometres Up', 'X2': 'The Numbers: The Clouds',
    'S06': 'The Phosphine', 'S07': 'What Would Count',
    'X3': 'The Numbers: The Claim', 'S08': 'Why It Matters',
    'X4': 'The Numbers: The Sky', 'S09': 'Evening Star',
}
SUBS = {
    'S00': 'Same size, different planet', 'S01': '930 metres underwater',
    'S02': 'A day longer than a year', 'S03': 'How the water went',
    'X1': 'Three numbers', 'S04': 'Soviet landers to radar mappers',
    'S05': 'Where the numbers get friendly', 'X2': 'Three numbers',
    'S06': 'One gas, still disputed', 'S07': 'No detection has passed',
    'X3': 'Three numbers', 'S08': 'A failure mode, not a prophecy',
    'X4': 'Three numbers', 'S09': 'The third brightest thing',
}

CH = []


def chap(cid, shots):
    CH.append({'id': cid, 'num': len(CH) + 1, 'audio': str(AU / f'{cid}.mp3'),
               'title': TITLES[cid], 'sub': SUBS[cid], 'shots': shots})


chap('S00', [
    hero('venus_north', 'VENUS IS THE SAME SIZE AS EARTH.', '12,104 km across against Earth\'s 12,756. Same rock, same kind of core.', ['12,104 km', 'across'], 'VENUS · 2026', True),
    hero('earth', 'THAT IS WHY WE CALL IT OUR TWIN.', 'Nearly identical in size and structure, and built from the same material.', ['the', 'twin'], 'VENUS · 2026', True),
    hero('venus_3d', 'AND THEN EVERYTHING ELSE IS WRONG.', 'The surface sits at 467 degrees Celsius.', ['467 C', 'surface'], 'VENUS · 2026', True),
    hero('sun_xray', 'MERCURY IS CLOSER TO THE SUN. VENUS IS STILL HOTTER.', 'Venus is the hottest planet in the solar system, and it is not the nearest one.', ['hottest', 'planet'], 'VENUS · 2026'),
])

chap('S01', [
    hero('venus_global', 'THE AIR WEIGHS 93 TIMES WHAT OURS DOES.', 'Surface pressure equal to standing 930 metres under Earth\'s ocean.', ['93x', 'pressure'], '01 · THE PRESSURE', True),
    hero('venus_sif', 'THE SOVIET UNION SENT TEN PROBES THAT LANDED.', 'Venera, between 1961 and 1984. A few worked after touchdown.', ['10', 'landers'], '01 · THE PRESSURE'),
    hero('venus_gula', 'THE LONGEST SURVIVED TWO HOURS. THE SHORTEST, 23 MINUTES.', 'Heat and pressure killed them. Nothing has landed since 1984.', ['2 hours', 'maximum'], '01 · THE PRESSURE', True),
])

chap('S02', [
    hero('venus_crater', 'VENUS SPINS BACKWARDS, AND SLOWLY.', 'One rotation takes 243 Earth days. A Venus year is 225.', ['243 days', 'per spin'], '02 · THE SLOW PLANET', True),
    hero('venus_npole', 'SO A DAY IS LONGER THAN A YEAR.', 'Sunrise to sunset alone takes 117 Earth days.', ['117 days', 'of daylight'], '02 · THE SLOW PLANET', True),
    hero('venus_global', 'AND THE SUN RISES IN THE WEST.', 'Venus is tilted only 3 degrees, so there are no real seasons either.', ['3 degrees', 'of tilt'], '02 · THE SLOW PLANET'),
])

chap('S03', [
    hero('venus_north', 'THE ATMOSPHERE IS ALMOST ALL CARBON DIOXIDE.', 'With clouds of sulphuric acid above it, and no water left on the ground.', ['CO2', '+ sulphuric acid'], '03 · THE RUNAWAY', True),
    hero('earth_moon', 'EARTH HOLDS ITS HEAT DIFFERENTLY, AND LOSES IT DIFFERENTLY.', 'A magnetic field and plate tectonics are part of why.', ['a different', 'machine'], '03 · THE RUNAWAY'),
    hero('venus_craters', 'VENUS RESURFACED ITSELF.', 'Few impact craters survive; the average surface may be 150 million years old.', ['150 Myr', 'young surface'], '03 · THE RUNAWAY', True),
])

chap('X1', [
    hero('venus_3d', '467 C.', 'Surface temperature on Venus.', ['467 C', 'surface'], 'DATA · 1'),
    hero('venus_global', '93x.', 'Surface pressure compared with Earth at sea level.', ['93x', 'pressure'], 'DATA · 1'),
    hero('venus_npole', '243 days.', 'One rotation. The year is 225 days.', ['243 days', 'per spin'], 'DATA · 1'),
])

chap('S04', [
    hero('venus_transit171', 'WE HAVE BEEN LOOKING FOR A LONG TIME.', 'Venus crosses the Sun twice a century. The 2012 transit was the last one.', ['2012', 'last transit'], '04 · WHAT WE SENT', True),
    hero('venus_global', 'MAGELLAN MAPPED THE SURFACE WITH RADAR.', '1990 to 1994. You cannot see the ground through those clouds.', ['radar', 'mapping'], '04 · WHAT WE SENT'),
    hero('venus_coronae', 'VENUS EXPRESS AND AKATSUKI STILL WATCH IT NOW.', 'And DAVINCI, VERITAS and EnVision are the missions being built.', ['next', 'missions'], '04 · WHAT WE SENT', True),
])

chap('S05', [
    hero('venus_north', 'FIFTY KILOMETRES UP, THE NUMBERS CHANGE.', 'Pressure near Earth\'s at sea level, temperature 30 to 70 Celsius.', ['50 km', 'up'], '05 · THE CLOUDS', True),
    hero('venus_global', 'THAT IS THE ONLY PLACE ON VENUS A HUMAN COULD SURVIVE.', 'Not the surface. The cloud deck.', ['the only', 'livable layer'], '05 · THE CLOUDS'),
    hero('venus_coronae', 'WINDS THERE REACH 360 KM/H, AND THE DARK STREAKS ARE UNEXPLAINED.', 'Something in the clouds absorbs ultraviolet light, and nobody knows what.', ['360 km/h', '+ a mystery'], '05 · THE CLOUDS', True),
])

chap('X2', [
    hero('venus_north', '50 km.', 'Altitude where the pressure and temperature turn reasonable.', ['50 km', 'altitude'], 'DATA · 2'),
    hero('venus_sif', '30-70 C.', 'Temperature at that altitude.', ['30-70 C', 'there'], 'DATA · 2'),
    hero('venus_coronae', '360 km/h.', 'Peak wind speed measured at the cloud tops.', ['360 km/h', 'winds'], 'DATA · 2'),
])

chap('S06', [
    hero('venus_npole', 'IN 2020, A TEAM REPORTED PHOSPHINE.', 'About 20 parts per billion in the clouds. On Earth, microbes make it.', ['20 ppb', 'reported'], '06 · THE CLAIM', True),
    hero('venus_coronae', 'THE SIGNAL DID NOT SURVIVE CLEANLY.', 'Other teams found no phosphine, or set limits below 1 part per billion.', ['<1 ppb', 'limits'], '06 · THE CLAIM'),
    hero('venus_global', 'NEW OBSERVING RUNS STILL DISAGREE.', 'Telescope ripples are larger than the line being measured.', ['still', 'contested'], '06 · THE CLAIM', True),
])

chap('X3', [
    hero('venus_npole', '20 ppb.', 'The original 2020 phosphine claim.', ['20 ppb', '2020'], 'DATA · 3'),
    hero('venus_coronae', '<1 ppb.', 'Where independent upper limits sit.', ['<1 ppb', 'limits'], 'DATA · 3'),
    hero('venus_global', '0.', 'Confirmed detections of life at Venus.', ['0', 'life detections'], 'DATA · 3'),
])

chap('S07', [
    hero('venus_3d', 'NOBODY HAS FOUND LIFE ON VENUS.', 'Not in 2020, not since. A gas is not an organism.', ['no life', 'found'], '07 · THE STANDARD', True),
    hero('venus_sif', 'A SINGLE SIGNAL IS THE LOWEST RUNG OF EVIDENCE.', 'Even a real detection of a gas would only start the argument.', ['a signal', 'is not life'], '07 · THE STANDARD'),
    hero('venus_transit171', 'THE NEXT MISSION MEASURES THE AIR DIRECTLY.', 'That is how a claim like this gets settled.', ['measure', 'the air'], '07 · THE STANDARD', True),
])

chap('S08', [
    hero('earth', 'VENUS PROBABLY HAD OCEANS EARLY ON.', 'Same starting material as Earth. A different ending.', ['oceans', 'then'], '08 · WHY IT MATTERS', True),
    hero('venus_north', 'A RUNAWAY GREENHOUSE IS A REAL OUTCOME.', 'Not a science fiction device. A measured state of a rocky planet.', ['runaway', 'greenhouse'], '08 · WHY IT MATTERS'),
    hero('earth_moon', 'EARTH IS NOT ON THAT PATH TODAY.', 'But Venus is the closest example we have of the other branch.', ['the other', 'branch'], '08 · WHY IT MATTERS', True),
])

chap('X4', [
    hero('venus_npole', '108 M km.', 'Venus\'s distance from the Sun.', ['108 M km', 'from the Sun'], 'DATA · 4'),
    hero('venus_global', '38 M km.', 'Closest it gets to Earth.', ['38 M km', 'closest'], 'DATA · 4'),
    hero('venus_transit171', '584 days.', 'One full cycle of Venus\'s phases, seen from Earth.', ['584 days', 'phases'], 'DATA · 4'),
])

chap('S09', [
    hero('venus_north', 'TONIGHT, LOOK WEST AFTER SUNSET.', 'Venus is the third brightest object in our sky, after the Sun and the Moon.', ['third', 'brightest'], '09 · EVENING STAR', True),
    hero('venus_transit171', 'THROUGH A TELESCOPE, IT HAS PHASES.', 'Like the Moon. Galileo used them as evidence for a Sun-centred system.', ['phases', 'like the Moon'], '09 · EVENING STAR'),
    hero('venus_3d', 'THE SAME OBJECT. A DIFFERENT PLANET.', 'Same size as Earth, and nothing like it.', ['not our', 'twin'], '09 · EVENING STAR', True),
    hero('earth', 'WHICH PART SURPRISED YOU?', 'Tell us below, and what you would send to Venus.', ['your', 'answer'], '09 · EVENING STAR'),
])

SPEC = {
    'ep': 95,
    'title': "Venus Was Never Earth's Twin",
    'tagline': 'Same size, same rock, and a 467-degree warning',
    'cta': 'Which part surprised you? Tell us below.',
    'outro_sub': 'Sources, image credits and music attribution are in the description.',
    'chapter_cards': False,
    'motion': True,
    'workdir': str(W),
    'music': '/home/user/ep95_assets/music/bed.mp3',
    'music_vol': 1.0,
    'duck': True,
    'lead': 11.0,
    'outro': 30.0,
    'gap': 5.0,
    'out': '/home/user/ep95_venus_not_our_twin.mp4',
    'short_prefix': '/home/user/ep95_short',
    'short_chapters': ['S00', 'S02', 'S05'],
    'chapters': CH,
}

Path('/home/user/ur_studio/ep95_spec.json').write_text(json.dumps(SPEC, indent=1, ensure_ascii=False))
print('chapters', len(CH), 'shots', sum(len(c['shots']) for c in CH))
