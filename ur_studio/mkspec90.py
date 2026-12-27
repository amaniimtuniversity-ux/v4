#!/usr/bin/env python3
"""EP90 spec — 'Voyager 1: One Light-Day' (Voyager 1 interstellar mission).
English on-screen text, Hinglish voice-over, 4K."""
import json, subprocess
from pathlib import Path

W = Path('/home/user/.cache/ep90')
AU, PL = W / 'audio', W / 'plate'
AU.mkdir(parents=True, exist_ok=True)

for i in (1, 2, 3, 4):
    f = AU / f'X{i}.mp3'
    if not f.exists():
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo',
                        '-t', '58.0', '-c:a', 'libmp3lame', '-b:a', '96k', str(f)], check=True)

CR = {
    'pale_blue_dot':   'NASA/JPL-Caltech',
    'pale_dot_zoom':   'NASA/JPL-Caltech',
    'dsn_goldstone':   'NASA/JPL-Caltech',
    'dsn_34m':         'NASA/JPL-Caltech',
    'vibration':       'NASA/JPL-Caltech',
    'launch':          'NASA/JPL-Caltech',
    'encapsulation':   'NASA/JPL-Caltech',
    'rtg':             'NASA/JPL-Caltech',
    'jupiter_grs':     'NASA/JPL',
    'io_pele':         'NASA/JPL/USGS',
    'uranus':          'NASA/JPL',
    'neptune':         'NASA/JPL',
    'triton':          'NASA/JPL/USGS',
    'triton_geyser':   'NASA/JPL/USGS',
    'golden_record':   'NASA/JPL-Caltech',
    'golden_etch':     'NASA/JPL-Caltech',
}


def hero(img, cap, note, stat=None, kicker=None, flash=False):
    return {'type': 'hero', 'img': str(PL / f'{img}.jpg'), 'caption': cap, 'credit': CR[img],
            'note': note, 'stat': stat, 'dim': None, 'kicker': kicker, 'flash': flash}


TITLES = {
    'S00': 'One Light-Day', 'S01': 'How Far',
    'S02': 'The Grand Tour', 'S03': 'What It Found',
    'X1': 'The Numbers', 'S04': 'Interstellar Space',
    'S05': 'Running Out of Power', 'X2': 'Every Watt',
    'S06': 'The Silence', 'S07': 'The Link',
    'X3': 'Two Days', 'S08': 'The Long Goodbye',
    'X4': 'What Is Left', 'S09': 'A Very Small Voice',
}
SUBS = {
    'S00': '16.1 billion km from home', 'S01': '173 AU, and still moving',
    'S02': 'Jupiter, Saturn, Uranus, Neptune', 'S03': 'Volcanoes, geysers, rings',
    'X1': '1977 to 2026', 'S04': 'Across the heliopause',
    'S05': '210 watts and falling', 'X2': 'Four watts a year',
    'S06': 'November to December 2026', 'S07': 'Forty-eight hours round trip',
    'X3': 'Send Monday, hear Wednesday', 'S08': 'Gliese 445, in 40,000 years',
    'X4': 'Two instruments, one record', 'S09': '23 watts across a light-day',
}

CH = []


def chap(cid, shots):
    CH.append({'id': cid, 'num': len(CH) + 1, 'audio': str(AU / f'{cid}.mp3'),
               'title': TITLES[cid], 'sub': SUBS[cid], 'shots': shots})


chap('S00', [
    hero('pale_dot_zoom', 'ONE SIGNAL TAKES 24 HOURS.', 'And the reply takes another 24 hours to come back.', ['24 h', 'each way'], 'VOYAGER 1 · 2026', True),
    hero('dsn_goldstone', 'THIS IS THE FURTHEST ANYTHING HUMAN HAS GONE.', '16.1 billion km. One light-day. First reached 18 November 2026.', ['16.1 bn km', 'from Earth'], 'VOYAGER 1 · 2026', True),
    hero('vibration', 'IT LEFT IN 1977.', 'Voyager 1 launched 5 September 1977. Voyager 2 went first.', ['1977', 'launched'], 'VOYAGER 1 · 2026', True),
    hero('pale_blue_dot', 'AND IT IS STILL TALKING.', 'Two science instruments, one radio carrier, one receiver on Earth.', ['still', 'talking'], 'VOYAGER 1 · 2026'),
])

chap('S01', [
    hero('dsn_34m', 'ONE LIGHT-DAY: 25.9 BILLION KM.', 'The distance light travels in 24 hours. Voyager 1 crossed it on 18 November 2026, at 10:16 UTC.', ['25.9 bn km', 'one light-day'], '01 · HOW FAR'),
    hero('launch', 'IT TOOK 49 YEARS TO GET THERE.', 'Launched September 1977, one light-day in November 2026.', ['49', 'years'], '01 · HOW FAR'),
    hero('rtg', 'RIGHT NOW: 173 AU FROM THE SUN.', 'Moving at about 61,000 km per hour. Still accelerating slightly outward.', ['173 AU', 'from the Sun'], '01 · HOW FAR'),
])

chap('S02', [
    hero('jupiter_grs', 'JUPITER, 1979.', 'The Great Red Spot, and storms that had never been seen close up.', ['1979', 'Jupiter'], '02 · GRAND TOUR'),
    hero('io_pele', 'IO HAD VOLCANOES.', 'The first active volcanism found anywhere except Earth. Voyager 1, March 1979.', ['first', 'volcanoes'], '02 · GRAND TOUR', True),
    hero('uranus', 'URANUS, 1986.', 'Voyager 2 found new moons and two more rings.', ['1986', 'Uranus'], '02 · GRAND TOUR'),
    hero('triton', 'TRITON, 1989.', 'A frozen world at the edge, with a surface younger than its craters.', ['1989', 'Triton'], '02 · GRAND TOUR'),
])

chap('S03', [
    hero('triton_geyser', 'TRITON HAS GEYSERS.', 'Dark plumes rising kilometres above a surface at -235 C.', ['geysers', 'at -235 C'], '03 · WHAT IT FOUND', True),
    hero('neptune', 'NEPTUNE HAS THE FASTEST WINDS MEASURED.', 'Up to about 2,000 km per hour, seen by Voyager 2 in 1989.', ['2,000', 'km/h'], '03 · WHAT IT FOUND'),
    hero('encapsulation', 'FOUR PLANETS, ONE SPACECRAFT.', 'The only mission to visit all four giant planets. It has not been repeated.', ['4', 'giant planets'], '03 · WHAT IT FOUND'),
])

chap('X1', [
    hero('pale_dot_zoom', '16.1 billion km.', 'One light-day from Earth, reached 18 November 2026.', ['16.1 bn', 'km'], 'DATA · 1'),
    hero('launch', '49 years, 2 months, 11 days.', 'The time between launch and one light-day.', ['49', 'years'], 'DATA · 1'),
    hero('dsn_34m', '173 AU from the Sun.', 'Roughly four times Neptune\'s distance, and still climbing.', ['173', 'AU'], 'DATA · 1'),
])

chap('S04', [
    hero('dsn_goldstone', 'AUGUST 2012: OUT OF THE HELIOSPHERE.', 'Voyager 1 crossed the heliopause at about 122 AU. No solar wind beyond.', ['2012', 'heliopause'], '04 · INTERSTELLAR', True),
    hero('triton', 'NOVEMBER 2018: VOYAGER 2 FOLLOWED.', 'Both probes are now in interstellar space, on different paths.', ['2018', 'Voyager 2'], '04 · INTERSTELLAR'),
    hero('neptune', 'ONLY TWO INSTRUMENTS ARE LEFT ON.', 'The magnetometer and the plasma wave subsystem, on Voyager 1.', ['2', 'instruments'], '04 · INTERSTELLAR'),
])

chap('S05', [
    hero('rtg', 'POWER FALLS BY 4 WATTS A YEAR.', 'Three radioisotope generators: 470 watts at launch, about 210 now.', ['470 W', 'to 210 W'], '05 · POWER', True),
    hero('vibration', 'EVERY WATT IS BUDGETED.', 'Heaters and instruments are switched off in a careful order.', ['watts', 'budgeted'], '05 · POWER'),
    hero('encapsulation', 'SEPTEMBER 2026: THE "BIG BANG" SWAP.', 'Three devices off, three weaker ones on — 10 watts saved, about two and a half years bought.', ['10 W', 'saved'], '05 · POWER'),
    hero('golden_record', 'NOTHING ON BOARD LANDS OR DOCK OR RETURNS.', 'It just keeps going, and keeps being pointed at Earth.', ['one way', 'only'], '05 · POWER'),
])

chap('X2', [
    hero('rtg', '210 watts.', 'About two light bulbs, fifty years from home.', ['210 W', 'today'], 'DATA · 2'),
    hero('dsn_34m', '4 watts a year.', 'The plutonium is decaying. Nothing can stop it.', ['-4 W', 'per year'], 'DATA · 2'),
    hero('pale_blue_dot', 'Two instruments left.', 'Magnetometer: on. Plasma wave: on. The rest: off.', ['2', 'of 10'], 'DATA · 2'),
])

chap('S06', [
    hero('dsn_goldstone', '14 NOVEMBER 2026: THE DATA STOPPED.', 'Not the signal. Just the data inside it.', ['14 Nov', 'silence'], '06 · THE FIX', True),
    hero('dsn_34m', 'THE CARRIER KEPT ARRIVING.', 'A carrier with nothing on it. The team knew it was alive, not what it was doing.', ['carrier', 'only'], '06 · THE FIX'),
    hero('encapsulation', 'THE FIX CAME FROM 1981.', 'Documentation from a similar failure 45 years earlier.', ['1981', 'notes'], '06 · THE FIX'),
    hero('launch', '8 DECEMBER: TELEMETRY. 19 DECEMBER: SCIENCE.', 'The flight data subsystem was reset, its state vectors corrected.', ['Dec 8', 'Dec 19'], '06 · THE FIX'),
])

chap('S07', [
    hero('dsn_34m', 'THE 70-METRE DISHES LISTEN.', 'NASA\'s Deep Space Network: Goldstone, Madrid, Canberra.', ['70 m', 'antennas'], '07 · THE LINK'),
    hero('dsn_goldstone', 'THE TRANSMITTER IS 23 WATTS.', 'A fridge light, aimed across a light-day.', ['23 W', 'transmitter'], '07 · THE LINK'),
    hero('rtg', 'SO THERE IS NO REAL-TIME CONTROL.', 'Send Monday, hear Wednesday. Every command is checked twice.', ['no', 'real time'], '07 · THE LINK'),
])

chap('X3', [
    hero('launch', 'One day out.', 'A command takes 24 hours to arrive.', ['24 h', 'out'], 'DATA · 3'),
    hero('pale_dot_zoom', 'One day back.', 'The reply takes another 24 hours.', ['24 h', 'home'], 'DATA · 3'),
    hero('golden_record', 'A record, for whoever finds it.', 'The Golden Record: 55 languages, 90 minutes of music.', ['55', 'languages'], 'DATA · 3'),
])

chap('S08', [
    hero('golden_record', 'COMMUNICATIONS UNTIL ABOUT THE EARLY 2030s.', 'That is the team\'s own estimate, and it keeps being revised.', ['early', '2030s'], '08 · THE FUTURE', True),
    hero('golden_etch', 'ENGINEERING DATA TO ABOUT 2036.', 'Then the transmitter can no longer reach us.', ['2036', 'maybe'], '08 · THE FUTURE'),
    hero('pale_blue_dot', 'IN 40,000 YEARS: GLIESE 445.', 'Closest approach about 1.7 light-years. It will not arrive; it will pass.', ['40,000', 'years'], '08 · THE FUTURE'),
    hero('dsn_goldstone', 'AND IT HAS NO PROGRAMME TO RETURN.', 'No camera, no way home, nobody inside.', ['no', 'return'], '08 · THE FUTURE'),
])

chap('X4', [
    hero('dsn_34m', 'Gliese 445.', '17 light-years away, and moving toward us.', ['17 ly', 'away'], 'DATA · 4'),
    hero('golden_etch', '55 greetings.', 'On a gold-plated copper disc, with a stylus.', ['55', 'greetings'], 'DATA · 4'),
    hero('neptune', 'One spacecraft.', 'Four planets. Forty-nine years. One light-day.', ['1', 'light-day'], 'DATA · 4'),
])

chap('S09', [
    hero('pale_dot_zoom', 'ONE SCIENTIST CALLED IT A NON-MILESTONE.', 'Alan Cummings: no scientific first happened on 18 November.', ['not', 'science'], '09 · THE POINT', True),
    hero('triton_geyser', 'HE IS RIGHT. NOTHING CHANGED.', 'The spacecraft did not know it had crossed a number we invented.', ['nothing', 'changed'], '09 · THE POINT'),
    hero('golden_etch', 'WHAT CHANGED IS THE DISTANCE.', 'A machine from 1977 is out there, still answering.', ['1977', 'still here'], '09 · THE POINT'),
    hero('pale_blue_dot', 'HOW LONG WOULD YOU KEEP LISTENING?', 'Tell us below — and say which instrument you would keep on.', ['your', 'answer'], '09 · THE POINT'),
])

SPEC = {
    'ep': 90,
    'title': 'Voyager 1: One Light-Day',
    'tagline': 'The first machine to be 24 hours of light away from home',
    'cta': 'How long would you keep listening? Tell us below.',
    'outro_sub': 'Sources, image credits and music attribution are in the description.',
    'chapter_cards': False,
    'motion': True,
    'workdir': str(W),
    'music': '/home/user/.cache/ep90/music/bed.mp3',
    'music_vol': 1.0,
    'duck': True,
    'lead': 11.0,
    'outro': 30.0,
    'gap': 5.0,
    'out': '/home/user/ep90_voyager_one_light_day.mp4',
    'short_prefix': '/home/user/ep90_short',
    'short_chapters': ['S00', 'S06', 'S05'],
    'chapters': CH,
}

Path('/home/user/ur_studio/ep90_spec.json').write_text(json.dumps(SPEC, indent=1, ensure_ascii=False))
print('chapters', len(CH), 'shots', sum(len(c['shots']) for c in CH))
