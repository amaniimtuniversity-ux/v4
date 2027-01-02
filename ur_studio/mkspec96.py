#!/usr/bin/env python3
"""EP96 spec — 'Artemis II: The 40 Minutes Behind the Moon'.
Four people, 252,756 miles, a forty-minute radio blackout, Earthset over the
lunar limb, and a 23,864 mph ride home.
English on-screen text, Hinglish voice-over, 4K.
"""
import json, subprocess
from pathlib import Path

W = Path('/home/user/ep96_assets')
AU, PL = W / 'audio', W / 'plate'
AU.mkdir(parents=True, exist_ok=True)

for i in (1, 2, 3, 4):
    f = AU / f'X{i}.mp3'
    if not f.exists():
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi',
                        '-i', 'anullsrc=r=48000:cl=stereo', '-t', '75.0',
                        '-c:a', 'libmp3lame', '-b:a', '96k', str(f)], check=True)

CR = {k: 'NASA' for k in (
    'sls_launch', 'sls_liftoff', 'crew', 'earth_window', 'earth_crescent',
    'earth_from_orion', 'earthset', 'moon_scar', 'moon_vavilov',
    'moon_birkhoff', 'moon_terminator', 'moon_limb', 'splash', 'recovery',
    'heat_shield', 'moon_window')}


def hero(img, cap, note, stat=None, kicker=None, flash=False):
    return {'type': 'hero', 'img': str(PL / f'{img}.jpg'), 'caption': cap,
            'credit': CR[img], 'note': note, 'stat': stat, 'dim': None,
            'kicker': kicker, 'flash': flash}


TITLES = {
    'S00': 'The 40 Minutes', 'S01': 'Four Names',
    'S02': 'Eight Point Eight Million Pounds', 'S03': 'Two Minutes At The Record',
    'X1': 'The Numbers: The Distance', 'S04': 'The Free Return',
    'S05': 'Earthset', 'X2': 'The Numbers: The Flyby',
    'S06': 'What They Photographed', 'S07': 'The Silence',
    'X3': 'The Numbers: The Ride Home', 'S08': 'The Wall Of Fire',
    'S09': 'What It Proves', 'X4': 'The Numbers: The Mission',
}
SUBS = {
    'S00': 'Behind the Moon, no radio', 'S01': 'Wiseman, Glover, Koch, Hansen',
    'S02': 'Pad 39B, 1 April 2026', 'S03': 'Farther than Apollo 13',
    'X1': 'Three numbers', 'S04': 'Gravity does the driving',
    'S05': 'Earth below the horizon', 'X2': 'Three numbers',
    'S06': '7,000 images of the far side', 'S07': 'Geometry, not emergency',
    'X3': 'Three numbers', 'S08': '23,864 miles an hour',
    'S09': 'A test flight, not a landing', 'X4': 'Three numbers',
}

CH = []


def chap(cid, shots):
    CH.append({'id': cid, 'num': len(CH) + 1, 'audio': str(AU / f'{cid}.mp3'),
               'title': TITLES[cid], 'sub': SUBS[cid], 'shots': shots})


chap('S00', [
    hero('earthset', 'ON THE SIXTH OF APRIL, THEY WENT BEHIND THE MOON.', 'Earth, setting over the lunar horizon, photographed by the crew.', ['40', 'minutes'], 'ARTEMIS II · 2026', True),
    hero('crew', 'FOUR PEOPLE IN A CAPSULE CALLED INTEGRITY.', 'Artemis II was the first crewed flight of NASA\'s Orion spacecraft.', ['4', 'aboard'], 'ARTEMIS II · 2026'),
    hero('earth_crescent', 'NO RADIO. NO TELEMETRY. NO WAY TO ASK HOW THEY WERE.', 'The Moon itself blocks the signal. The blackout was planned and timed.', ['0', 'signals'], 'ARTEMIS II · 2026'),
    hero('moon_limb', 'THEN, ON SCHEDULE, THEY CAME OUT THE OTHER SIDE.', 'Communications were reacquired at 7:24 p.m. EDT.', ['19:24', 'signal back'], 'ARTEMIS II · 2026'),
])

chap('S01', [
    hero('crew', 'REID WISEMAN COMMANDED IT.', 'A Navy test pilot, and commander of the first crewed lunar flight since 1972.', ['Wiseman', 'commander'], '01 · THE CREW'),
    hero('earth_window', 'VICTOR GLOVER PILOTED IT.', 'The first person of colour to fly beyond low Earth orbit.', ['Glover', 'pilot'], '01 · THE CREW'),
    hero('moon_scar', 'KOCH AND HANSEN FLEW AS SPECIALISTS.', 'First woman to lunar distance, and the first non-American to make the trip.', ['2', 'specialists'], '01 · THE CREW'),
])

chap('S02', [
    hero('sls_launch', 'EIGHT POINT EIGHT MILLION POUNDS OF THRUST.', 'SLS Block 1: four RS-25 engines and two five-segment solid boosters.', ['8.8 M lb', 'thrust'], '02 · THE LAUNCH', True),
    hero('sls_liftoff', 'PAD 39B, SIX THIRTY-FIVE IN THE EVENING, FIRST OF APRIL.', 'The same pad that launched Apollo 10 in 1969.', ['39B', 'pad'], '02 · THE LAUNCH'),
    hero('heat_shield', 'TWENTY-FOUR HOURS IN EARTH ORBIT BEFORE LEAVING.', 'Systems check, then a hand-flown approach to the spent upper stage.', ['24 h', 'checkout'], '02 · THE LAUNCH'),
])

chap('S03', [
    hero('earth_from_orion', 'THE RECORD BELONGED TO APOLLO 13 SINCE 1970.', '248,655 miles, set by a crew that never landed on the Moon.', ['248,655', 'miles before'], '03 · THE RECORD'),
    hero('earth_crescent', 'THE SIXTH OF APRIL, 1:56 IN THE AFTERNOON: BROKEN.', 'They kept going. The farthest point was still ahead of them.', ['1:56', 'record broken'], '03 · THE RECORD'),
    hero('moon_scar', 'AND THE MOON WAS GETTING BIGGER IN THE WINDOW.', 'The far side was about to come into view.', ['far side', 'ahead'], '03 · THE RECORD'),
    hero('moon_window', 'TWO MINUTES AFTER CLOSEST APPROACH, THEY WERE ON THE WAY HOME.', 'Farthest distance from Earth: 252,756 miles.', ['252,756', 'miles'], '03 · THE RECORD'),
])

chap('X1', [
    hero('earthset', '252,756 miles.', 'Farthest any human has been from Earth.', ['252,756', 'miles'], 'DATA · 1'),
    hero('moon_window', '4,067 miles.', 'Closest approach to the lunar surface.', ['4,067', 'miles'], 'DATA · 1'),
    hero('moon_limb', '40 minutes.', 'How long the Moon blocked the radio link.', ['40', 'minutes'], 'DATA · 1'),
])

chap('S04', [
    hero('earth_from_orion', 'THEY NEVER FIRED AN ENGINE TO COME HOME.', 'A free-return trajectory uses Earth and Moon gravity to bend the path back.', ['0', 'engine burns home'], '04 · THE PATH'),
    hero('moon_terminator', 'THE SAME GEOMETRY THAT SAVED APOLLO 13.', 'In 1970 it was the only way home after the oxygen tank failed.', ['1970', 'Apollo 13'], '04 · THE PATH'),
    hero('earth_crescent', 'ONE LOOP, AND THE PATH ITSELF POINTS AT EARTH.', 'No capture burn, no lunar orbit, no stopping.', ['1', 'loop'], '04 · THE PATH'),
])

chap('S05', [
    hero('earthset', 'SIX FORTY-ONE IN THE EVENING: EARTHSET.', 'Earth dropped below the lunar horizon, day side over Australia.', ['18:41', 'earthset'], '05 · EARTHSET', True),
    hero('moon_birkhoff', 'THE SHADOW LINE WAS JAGGED, NOT SMOOTH.', 'Terrain relief, crater rims and slopes, all standing in long shadows.', ['jagged', 'terminator'], '05 · EARTHSET'),
    hero('moon_terminator', 'THEN THE MOON COVERED THE SUN FOR FIFTY-FOUR MINUTES.', 'First crew to watch a total solar eclipse from the Moon, in eclipse glasses.', ['54 min', 'totality'], '05 · EARTHSET'),
])

chap('X2', [
    hero('moon_vavilov', '7,000 images.', 'Photographs of the lunar surface returned by the crew.', ['7,000+', 'images'], 'DATA · 2'),
    hero('moon_window', '54 minutes.', 'Totality of the solar eclipse, seen from Orion.', ['54 min', 'eclipse'], 'DATA · 2'),
    hero('moon_birkhoff', '6 flashes.', 'Meteoroid impacts the crew reported on the Moon\'s night side.', ['6', 'impacts'], 'DATA · 2'),
])

chap('S06', [
    hero('moon_vavilov', 'THE FAR SIDE, SEEN DIRECTLY BY HUMAN EYES.', 'Parts of the far side had never been observed by anyone before.', ['far side', 'first'], '06 · THE PHOTOGRAPHS'),
    hero('moon_scar', 'TWO CRATERS GOT NAMES ON THE WAY PAST.', 'The crew proposed Integrity and Carroll while flying past.', ['2', 'craters named'], '06 · THE PHOTOGRAPHS'),
    hero('moon_birkhoff', 'BIRKHOFF, AND THE TERMINATOR BEHIND IT.', 'Low sun, long shadows, and four people describing what they saw out loud.', ['Birkhoff', 'crater'], '06 · THE PHOTOGRAPHS'),
])

chap('S07', [
    hero('moon_limb', 'BEHIND THE MOON, THE RADIO STOPPED.', 'The lunar body blocks the Deep Space Network link. This was planned.', ['40 min', 'blackout'], '07 · THE SILENCE'),
    hero('moon_terminator', 'NO SIGNAL IS NOT AN EMERGENCY. IT IS GEOMETRY.', 'Behind the Moon, no radio path exists to Earth at all.', ['planned', 'not lost'], '07 · THE SILENCE'),
    hero('earth_window', 'EARTHRISE AT SEVEN TWENTY-FOUR, AND THE LINK CAME BACK.', 'Forty minutes after Earthset, Earth rose on the other limb.', ['19:24', 'earthrise'], '07 · THE SILENCE'),
])

chap('X3', [
    hero('earth_window', '23,864 mph.', 'Speed at atmospheric entry.', ['23,864', 'mph'], 'DATA · 3'),
    hero('heat_shield', '5,000 F.', 'Peak heat on the shield during re-entry.', ['5,000 F', 'heat'], 'DATA · 3'),
    hero('crew', '3.9 g.', 'Peak load on the crew during descent.', ['3.9 g', 'load'], 'DATA · 3'),
])

chap('S08', [
    hero('splash', 'TEN APRIL, FIVE OH SEVEN IN THE AFTERNOON, PACIFIC OCEAN.', 'Splashdown off San Diego, under three main parachutes.', ['10 Apr', 'splashdown'], '08 · THE RETURN', True),
    hero('recovery', 'ELEVEN PARACHUTES, DOWN TO SEVENTEEN MILES AN HOUR.', 'Drogues, three mains, then airbags and a raft.', ['11', 'parachutes'], '08 · THE RETURN'),
    hero('heat_shield', 'THE SHIELD WAS THE THING EVERYONE WAS WATCHING.', 'It came back charred, intact, and recoverable for inspection.', ['intact', 'heat shield'], '08 · THE RETURN'),
])

chap('S09', [
    hero('recovery', 'NOBODY LANDED. THAT WAS NOT THE JOB.', 'This was a test flight: life support, navigation, heat shield, crew.', ['0', 'landings'], '09 · WHAT IT PROVES'),
    hero('crew', 'LIFE SUPPORT IN DEEP SPACE CAME BACK WORKING.', 'Orion kept four people alive for nine days beyond Earth orbit.', ['9 days', 'crewed'], '09 · WHAT IT PROVES'),
    hero('earth_crescent', 'THE NEXT STEP IS THE SURFACE. WHICH PART SURPRISED YOU?', 'Tell us below.', ['your', 'answer'], '09 · WHAT IT PROVES'),
])

chap('X4', [
    hero('recovery', '695,081 miles.', 'Total distance flown, launch to splashdown.', ['695,081', 'miles flown'], 'DATA · 4'),
    hero('sls_liftoff', '9 days, 1 hour, 32 minutes.', 'Time from launch to splashdown.', ['9 d 1 h', 'flown'], 'DATA · 4'),
    hero('splash', '406,771 km.', 'The distance record, in kilometres.', ['406,771', 'km'], 'DATA · 4'),
])

SPEC = {
    'ep': 96,
    'title': 'Artemis II: The 40 Minutes Behind the Moon',
    'tagline': 'Four people, 252,756 miles, and no signal at all',
    'cta': 'Which part surprised you? Tell us below.',
    'outro_sub': 'Sources, image credits and music attribution are in the description.',
    'chapter_cards': False,
    'motion': True,
    'workdir': str(W),
    'music': '/home/user/ep96_assets/music/bed.mp3',
    'music_vol': 1.0,
    'duck': True,
    'lead': 11.0,
    'outro': 30.0,
    'gap': 5.0,
    'out': '/home/user/ep96_artemis2_40_minutes.mp4',
    'short_prefix': '/home/user/ep96_short',
    'short_chapters': ['S00', 'S05', 'S08'],
    'chapters': CH,
}

Path('/home/user/ur_studio/ep96_spec.json').write_text(json.dumps(SPEC, indent=1, ensure_ascii=False))
print('chapters', len(CH), 'shots', sum(len(c['shots']) for c in CH))
