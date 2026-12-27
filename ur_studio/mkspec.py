#!/usr/bin/env python3
"""EP87 spec — 'The Spy Glass' (Roman Space Telescope, NRO mirror, first images).
English on-screen text, Hinglish voice-over, 4K."""
import json, subprocess
from pathlib import Path

W = Path('/home/user/.cache/ep87')
AU, PL = W / 'audio', W / 'plate'
AU.mkdir(exist_ok=True)

for i in (1, 2, 3, 4):
    f = AU / f'X{i}.mp3'
    if not f.exists():
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo',
                        '-t', '55.0', '-c:a', 'libmp3lame', '-b:a', '96k', str(f)], check=True)

CR = {
    'mw_core':    'NASA/STScI/Caltech-IPAC',
    'carina':     'NASA/STScI/Caltech-IPAC',
    'abell':      'NASA/STScI/Caltech-IPAC',
    'fornax':     'NASA/STScI/Caltech-IPAC',
    'galcenter':  'NASA/STScI/Caltech-IPAC',
    'goddard':    'NASA/Chris Gunn',
    'launch_sun': 'NASA/SpaceX',
    'pad':        'NASA/SpaceX',
    'transport':  'NASA/KSC',
    'solar':      'NASA/KSC',
    'plaque':     'NASA/KSC',
    'cgi_masks':  'NASA/JPL-Caltech',
    'cgi_panel':  'NASA/JPL-Caltech',
    'arrival':    'NASA/Joel Kowsky',
    'cgi_ship':   'NASA/JPL-Caltech',
}


def hero(img, cap, note, stat=None, kicker=None, flash=False):
    return {'type': 'hero', 'img': str(PL / f'{img}.jpg'), 'caption': cap, 'credit': CR[img],
            'note': note, 'stat': stat, 'dim': None, 'kicker': kicker, 'flash': flash}


TITLES = {
    'S00': 'A Spy Glass', 'S01': 'The Gift',
    'S02': 'What Was Missing', 'S03': 'The Mirror, Rebuilt',
    'X1': 'By the Numbers', 'S04': 'The Camera',
    'S05': 'Nearly Cancelled', 'X2': 'What the Rocket Carried',
    'S06': 'Launch Day', 'S07': 'Two Weeks Ago',
    'X3': 'No Service Calls', 'S08': 'The Dark Universe',
    'X4': 'The Data Is Yours', 'S09': 'So, What Now?',
}
SUBS = {
    'S00': 'Roman, first light', 'S01': 'Two assemblies, free',
    'S02': 'No camera, no bus, no rocket', 'S03': '2.4 m, 1.2 nm, 186 kg',
    'X1': 'Ten billion pixels', 'S04': '300 megapixels, 100x the sky',
    'S05': 'Three zero-dollar budgets', 'X2': '1,350,144 names',
    'S06': '30 August 2026', 'S07': 'Seven images, 7 December 2026',
    'X3': '1.5 million km away', 'S08': 'Dark energy and 100,000 planets',
    'X4': 'Open on day one', 'S09': 'The question we should ask',
}

CH = []


def chap(cid, shots):
    CH.append({'id': cid, 'num': len(CH) + 1, 'audio': str(AU / f'{cid}.mp3'),
               'title': TITLES[cid], 'sub': SUBS[cid], 'shots': shots})


chap('S00', [
    hero('mw_core', '300 MILLION STARS.', 'One mosaic, 28 fields of view, 10 billion pixels.', ['10 Gpx', 'one image'], 'ROMAN · FIRST LIGHT', True),
    hero('carina', '1.3 BILLION PIXELS IN 9 HOURS.', 'A swath of the Carina Nebula older telescopes would have needed a month for.', ['9 h', 'Carina'], 'ROMAN · FIRST LIGHT', True),
    hero('goddard', 'THIS IS THE MACHINE.', 'The Nancy Grace Roman Space Telescope, assembled at NASA Goddard.', ['2.4 m', 'mirror'], 'ROMAN · FIRST LIGHT', True),
    hero('launch_sun', 'AND IT ALMOST NEVER FLEW.', 'Launched 30 August 2026, after four attempts to cancel it.', ['2026', 'launch'], 'ROMAN · FIRST LIGHT'),
])

chap('S01', [
    hero('cgi_ship', 'A GIFT FROM A SPY AGENCY.', 'The National Reconnaissance Office offered NASA two unused 2.4-metre telescope assemblies.', ['2', 'assemblies'], '01 · THE GIFT', True),
    hero('transport', 'THEY WERE BUILT FOR SOMETHING ELSE.', 'Part of a reconnaissance programme scrapped in 2005; the optics sat unused.', ['2005', 'programme cut'], '01 · THE GIFT'),
    hero('arrival', 'NASA SAID YES.', 'Announced publicly on 4 June 2012: optics, supports, a steerable secondary.', ['2012', 'announced'], '01 · THE GIFT'),
    hero('cgi_panel', 'IT WAS NOT A TELESCOPE YET.', 'More than a thousand technicians and engineers then built everything else.', ['2012', 'to 2026'], '01 · THE GIFT'),
])

chap('S02', [
    hero('cgi_masks', 'NO CAMERA. NO BUS. NO ROCKET.', 'Optics, mirror supports and thermal control arrived. Nothing else.', ['0', 'instruments'], '02 · MISSING', True),
    hero('plaque', '$75K TO $100K A YEAR.', 'Storage cost for surplus hardware sitting in Rochester, New York.', ['storage', 'cost'], '02 · MISSING'),
    hero('solar', 'THE GLASS WAS THE CHEAP PART.', 'Reusing the optics saved money; the instruments and launch did not.', ['$4.3B', 'total'], '02 · MISSING'),
])

chap('S03', [
    hero('goddard', 'THEY DID NOT JUST CLEAN IT.', 'The primary mirror was reshaped and refigured for Roman\'s science.', ['rebuilt', 'not reused'], '03 · THE MIRROR', True),
    hero('cgi_masks', 'SILVER, 400 NANOMETRES THICK.', 'A coating chosen for near-infrared reflectivity.', ['400 nm', 'silver'], '03 · THE MIRROR'),
    hero('goddard', 'AVERAGE BUMP: 1.2 NANOMETRES.', 'Enlarge the mirror to Earth\'s diameter and the bump would be 6 millimetres.', ['1.2 nm', 'smooth'], '03 · THE MIRROR'),
    hero('cgi_panel', '186 KG. UNDER A QUARTER OF HUBBLE\'S.', 'The same 2.4-metre diameter, at a fraction of the mass.', ['186 kg', 'mass'], '03 · THE MIRROR'),
])

chap('X1', [
    hero('mw_core', '10 billion pixels.', 'The largest image NASA released on 7 December 2026.', ['10 Gpx', 'largest'], 'DATA · 1'),
    hero('carina', '1.3 billion pixels, 9 hours.', 'Three fields of the Carina Nebula Complex, stitched.', ['9 h', 'Carina'], 'DATA · 1'),
    hero('abell', '800 million light-years.', 'Abell 3128: the only first image that also carries spectra.', ['spectra', 'included'], 'DATA · 1'),
])

chap('S04', [
    hero('solar', '18 DETECTORS. EACH ONE A 4K SENSOR.', 'Roughly the size of a saltine cracker, wired into one camera.', ['300 MP', 'camera'], '04 · THE CAMERA', True),
    hero('mw_core', '100 TIMES HUBBLE\'S FIELD OF VIEW.', 'Same sharpness, at least 100 times more sky in every frame.', ['100x', 'field'], '04 · THE CAMERA'),
    hero('galcenter', 'AND SURVEYS A THOUSAND TIMES FASTER.', 'Sky that would take Hubble decades, Roman covers in a year.', ['1,000x', 'speed'], '04 · THE CAMERA'),
    hero('cgi_masks', 'TWO INSTRUMENTS, ONE TELESCOPE.', 'The Wide Field Instrument and the Coronagraph Instrument share the optics.', ['2', 'instruments'], '04 · THE CAMERA'),
])

chap('S05', [
    hero('pad', 'THREE TIMES THE ANSWER WAS ZERO.', 'The FY2019, FY2020 and FY2021 budget requests proposed no funding.', ['3', 'zero budgets'], '05 · NEARLY CANCELLED', True),
    hero('transport', 'APRIL 2025: ON THE CANCELLATION LIST.', 'A finished observatory, listed for cuts weeks before shipping.', ['2025', 'listed'], '05 · NEARLY CANCELLED'),
    hero('cgi_panel', 'MAY 2025: IT SURVIVED.', 'The revised budget kept the mission alive.', ['survived', 'budget'], '05 · NEARLY CANCELLED'),
    hero('goddard', '$4.316 BILLION, LIFE-CYCLE.', 'GAO\'s replanned cost; the Falcon Heavy contract was about $255 million.', ['$4.3B', 'cost'], '05 · NEARLY CANCELLED'),
])

chap('X2', [
    hero('cgi_panel', 'A thousand people. Millions of parts.', 'Roman was assembled from components built and tested in parallel.', ['team', 'Goddard'], 'DATA · 2'),
    hero('plaque', '1,350,144 names.', 'A memory card bonded to the spacecraft holds names submitted by the public.', ['plaque', 'July 2026'], 'DATA · 2'),
    hero('solar', 'Six panels, one sunshade.', 'The array doubles as a thermal shield for the instruments.', ['6', 'panels'], 'DATA · 2'),
])

chap('S06', [
    hero('pad', '30 AUGUST 2026, 7:26 A.M. EDT.', 'Falcon Heavy, Launch Complex 39A, Kennedy Space Center.', ['Falcon Heavy', '27 engines'], '06 · LAUNCH', True),
    hero('launch_sun', '31 MINUTES TO SEPARATION.', 'Then a three-month cruise to the second Sun-Earth Lagrange point.', ['31 min', 'separation'], '06 · LAUNCH'),
    hero('goddard', 'NINE MONTHS EARLY.', 'The commitment was May 2027; the hardware was ready in 2026.', ['9 months', 'early'], '06 · LAUNCH'),
    hero('pad', 'ONE AND A HALF MILLION KILOMETRES.', 'At L2 there is no servicing mission. Not ever.', ['1.5M km', 'L2'], '06 · LAUNCH'),
])

chap('S07', [
    hero('carina', 'CARINA: 19,000 SQUARE LIGHT-YEARS.', 'Three fields stitched in 9 hours, more than a billion pixels.', ['9 h', 'Carina'], '07 · FIRST IMAGES', True),
    hero('galcenter', 'THE GALACTIC CORE: 300 MILLION STARS.', '28 fields, 10 billion pixels, the largest image of the release.', ['300 M', 'stars'], '07 · FIRST IMAGES'),
    hero('mw_core', 'LARGE MAGELLANIC CLOUD: 2.5 TERABYTES.', '28 hours with all eight filters, 10 to 15 million stars.', ['2.5 TB', 'data'], '07 · FIRST IMAGES'),
    hero('fornax', 'FORNAX A AND NGC 1317.', 'Two galaxies in one frame, 9 hours — shells from an ancient merger.', ['9 h', '2 galaxies'], '07 · FIRST IMAGES'),
    hero('abell', 'ABELL 3128: THE DEEP FIELD.', 'Hundreds of thousands of galaxies behind a handful of foreground stars.', ['spectra', 'included'], '07 · FIRST IMAGES'),
])

chap('X3', [
    hero('goddard', 'L2 is 1.5 million km away.', 'Far enough that no astronaut will ever reach it.', ['1.5M km', 'L2'], 'DATA · 3'),
    hero('cgi_ship', 'Nothing can be fixed.', 'Every deployment has to work the first time.', ['no', 'repairs'], 'DATA · 3'),
    hero('carina', 'So it has to be right.', 'Which is why the mirror was tested for a month in vacuum.', ['vacuum', 'tested'], 'DATA · 3'),
])

chap('S08', [
    hero('mw_core', 'DARK ENERGY: MAP IT, THEN EXPLAIN IT.', 'The high-latitude survey traces how cosmic expansion changed.', ['5 yr', 'primary mission'], '08 · WHY', True),
    hero('cgi_masks', 'THE CORONAGRAPH CANCELLED A STAR.', 'Beta Carinae, 113 light-years away, its light suppressed on purpose.', ['dark hole', 'Beta Car'], '08 · WHY'),
    hero('abell', 'MICROLENSING: CLOSE TO 100,000 PLANETS.', 'Roman is expected to find about 100,000 exoplanets.', ['~100,000', 'planets'], '08 · WHY'),
    hero('fornax', 'EVERY IMAGE IS A SURVEY.', 'Not a postcard — a slice of sky measured, not just photographed.', ['survey', 'not postcard'], '08 · WHY'),
])

chap('X4', [
    hero('plaque', 'Science operations begin 1 January 2027.', 'Commissioning ends; the surveys start.', ['2027', 'science ops'], 'DATA · 4'),
    hero('carina', 'The data goes public.', 'Images and every transient found during commissioning, released.', ['open', 'data'], 'DATA · 4'),
    hero('abell', 'Billions of galaxies.', 'That is the plan: the sky in bulk, not in postcards.', ['billions', 'galaxies'], 'DATA · 4'),
])

chap('S09', [
    hero('mw_core', 'SO: WHAT SHOULD WE POINT IT AT NEXT?', 'The surveys are planned. The questions are ours.', ['choice', 'question'], '09 · NOW', True),
    hero('goddard', 'A SPY MIRROR. A CANCELLED MISSION. SEVEN IMAGES.', 'Built from surplus hardware nobody wanted.', ['2012', 'to 2026'], '09 · NOW'),
    hero('fornax', 'AND A TEN-YEAR SURVEY AHEAD.', 'Five years of prime mission, with fuel for more.', ['10 yr', 'planned'], '09 · NOW'),
    hero('cgi_panel', 'SOURCES AND CREDITS: DESCRIPTION.', 'Every number in this episode is referenced.', ['sources', 'linked'], '09 · NOW'),
])

SPEC = {
    'ep': 87,
    'title': 'The Spy Glass',
    'tagline': "A spy agency's spare mirror just took the biggest picture of the sky",
    'cta': 'What should Roman point at first? Tell us below.',
    'outro_sub': 'Sources, image credits and music attribution are in the description.',
    'chapter_cards': False,
    'motion': True,
    'workdir': str(W),
    'music': '/home/user/.cache/ep87/music/bed.mp3',
    'music_vol': 1.0,
    'duck': True,
    'lead': 11.0,
    'outro': 30.0,
    'gap': 5.0,
    'out': '/home/user/ep87_the_spy_glass.mp4',
    'short_prefix': '/home/user/ep87_short',
    'short_chapters': ['S01', 'S04', 'S07'],
    'chapters': CH,
}

Path('/home/user/ur_studio/ep87_spec.json').write_text(json.dumps(SPEC, indent=1, ensure_ascii=False))
print('chapters', len(CH), 'shots', sum(len(c['shots']) for c in CH))
