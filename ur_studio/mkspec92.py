#!/usr/bin/env python3
"""EP92 spec — 'Where Did Mars' Water Go?' (Mars water inventory, loss, MAVEN).
English on-screen text, Hinglish voice-over, 4K."""
import json, subprocess
from pathlib import Path

W = Path('/home/user/.cache/ep92')
AU, PL = W / 'audio', W / 'plate'
AU.mkdir(parents=True, exist_ok=True)

for i in (1, 2, 3, 4):
    f = AU / f'X{i}.mp3'
    if not f.exists():
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo',
                        '-t', '70.0', '-c:a', 'libmp3lame', '-b:a', '96k', str(f)], check=True)

CR = {
    'mars_hubble':       'NASA/ESA/Hubble',
    'mars_topo':         'NASA/JPL/MOLA',
    'mars_ice_north':    'NASA/ESA/Hubble',
    'mars_south_layers': 'NASA/JPL-Caltech/ASI',
    'swim_map':          'NASA/JPL-Caltech/PSI',
    'ice_crater':        'NASA/JPL-Caltech/UArizona',
    'jezero_kodiak':     'NASA/JPL-Caltech/UArizona',
    'route_delta':       'NASA/JPL-Caltech/UArizona',
    'mawrth_vallis':     'NASA/JPL',
    'kasei_vallis':      'NASA/JPL/ASU',
    'clouds':            'NASA/JPL-Caltech/MSSS',
    'curiosity_selfie':  'NASA/JPL-Caltech/MSSS',
    'perseverance_selfie': 'NASA/JPL-Caltech/MSSS',
    'sample_tube':       'NASA/JPL-Caltech',
    'maven_hardware':    'NASA/GSFC/Lockheed Martin',
    'sun_rays':          'NASA/JPL-Caltech/MSSS',
}


def hero(img, cap, note, stat=None, kicker=None, flash=False):
    return {'type': 'hero', 'img': str(PL / f'{img}.jpg'), 'caption': cap, 'credit': CR[img],
            'note': note, 'stat': stat, 'dim': None, 'kicker': kicker, 'flash': flash}


TITLES = {
    'S00': 'A Planet That Had Water', 'S01': 'The Rivers Were Real',
    'S02': 'A Delta Under the Delta', 'S03': 'How Big Was the Ocean',
    'X1': 'The Inventory', 'S04': 'Water Only Has Three Exits',
    'S05': 'The Leak, Measured', 'X2': 'The Loss', 'S06': 'The Fingerprint',
    'S07': 'What Is Left', 'X3': 'Present Day', 'S08': 'Why It Matters',
    'X4': 'The Numbers', 'S09': 'Still Drying',
}
SUBS = {
    'S00': 'And one spacecraft just stopped watching', 'S01': 'Deltas, valleys, clay',
    'S02': 'RIMFAX, 2026', 'S03': '100 to 1,500 metres, planet-wide',
    'X1': 'Four numbers', 'S04': 'Space. Crust. Ice.', 'S05': 'MAVEN, 2014-2026',
    'X2': 'Metres of global ocean', 'S06': 'Deuterium tells the story',
    'S07': '3.7 km of ice at the pole', 'X3': '20 to 40 metres',
    'S08': 'For life, and for us', 'X4': 'The numbers', 'S09': 'Still drying, slowly',
}

CH = []


def chap(cid, shots):
    CH.append({'id': cid, 'num': len(CH) + 1, 'audio': str(AU / f'{cid}.mp3'),
               'title': TITLES[cid], 'sub': SUBS[cid], 'shots': shots})


chap('S00', [
    hero('mars_hubble', 'MARS HAD AN OCEAN.', 'Warm, wet, with rivers and lakes. Then it dried out.', ['4.3 Gyr ago', 'wet Mars'], 'MARS · 2026', True),
    hero('mars_topo', 'AND ALMOST ALL OF THE WATER IS GONE.', 'Estimates put the loss at most of the early inventory.', ['~87%', 'lost'], 'MARS · 2026', True),
    hero('maven_hardware', 'THE SPACECRAFT THAT MEASURED THE LEAK IS DEAD.', 'MAVEN: last contact 6 December 2025, mission ended 3 June 2026.', ['2014-2026', 'MAVEN'], 'MARS · 2026', True),
    hero('jezero_kodiak', 'SO WHERE DID THE WATER GO?', 'Three destinations. And none of them is "nowhere".', ['3', 'exits'], 'MARS · 2026'),
])

chap('S01', [
    hero('kasei_vallis', 'THE FLOOD CHANNELS ARE REAL.', 'Kasei Valles: carved by water moving in enormous volumes.', ['Kasei', 'Valles'], '01 · EVIDENCE'),
    hero('clouds', 'THE LAYERS ARE SEDIMENT.', 'Mount Mercou, Gale Crater: stacked mudstone, laid down in water.', ['stacked', 'mudstone'], '01 · EVIDENCE'),
    hero('mawrth_vallis', 'AND THE CLAY IS STILL THERE.', 'Mawrth Vallis: phyllosilicates, minerals that only form in water.', ['clay', 'minerals'], '01 · EVIDENCE'),
])

chap('S02', [
    hero('route_delta', 'JEZERO HAD A RIVER DELTA.', 'A lake, fed by a channel, about 3.7 billion years ago.', ['3.7 Gyr', 'delta'], '02 · THE DELTA', True),
    hero('sample_tube', 'PERSEVERANCE DRILLED IT.', 'Rock cores from the delta are sealed in tubes, waiting for a ride home.', ['cores', 'sealed'], '02 · THE DELTA'),
    hero('jezero_kodiak', 'AND IN 2026, RADAR FOUND AN OLDER ONE.', 'Under the visible delta: a buried delta at least 85 to 90 metres thick.', ['85-90 m', 'buried'], '02 · THE DELTA', True),
])

chap('S03', [
    hero('mars_topo', 'HOW MUCH WATER WAS THERE?', 'Estimates start around a planet-wide layer of 100 metres, and go far higher.', ['100-1500 m', 'global layer'], '03 · THE OCEAN'),
    hero('mars_hubble', 'MAYBE AN OCEAN OVER THE NORTH.', 'A northern sea covering nearly half the planet is still debated.', ['half the', 'planet'], '03 · THE OCEAN'),
    hero('swim_map', 'AND MOST OF IT WAS SHALLOW.', 'Ice-rich ground and shallow seas, not one deep world ocean.', ['shallow', 'water'], '03 · THE OCEAN'),
])

chap('X1', [
    hero('mars_hubble', '4.3 Gyr.', 'The wet period, roughly.', ['4.3 Gyr', 'ago'], 'DATA · 1'),
    hero('mars_topo', '100 to 1,500 m.', 'Early water, as a planet-wide layer.', ['100-1500 m', 'layer'], 'DATA · 1'),
    hero('swim_map', '20 to 40 m.', 'All the water Mars still has, as a layer.', ['20-40 m', 'today'], 'DATA · 1'),
])

chap('S04', [
    hero('maven_hardware', 'EXIT ONE: SPACE.', 'Water splits into hydrogen and oxygen up high. The hydrogen leaves.', ['space', 'escape'], '04 · THREE EXITS', True),
    hero('sun_rays', 'EXIT TWO: THE CRUST.', 'Water reacts with rock and is locked into minerals. It stays there.', ['crust', 'minerals'], '04 · THREE EXITS'),
    hero('ice_crater', 'EXIT THREE: ICE.', 'Frozen into polar caps, glaciers and buried sheets of dirty ice.', ['ice', 'caps'], '04 · THREE EXITS'),
])

chap('S05', [
    hero('maven_hardware', 'MAVEN MEASURED THE LEAK FOR 11 YEARS.', 'Hydrogen escaping Mars, season by season, solar storm by solar storm.', ['11 yrs', 'of data'], '05 · THE LEAK', True),
    hero('mars_hubble', 'AND FOUND THAT STORMS ACCELERATE IT.', 'In the 2018 global dust storm, Mars lost in 45 days what it loses in a year.', ['45 days', '= 1 Mars year'], '05 · THE LEAK'),
    hero('clouds', 'THE LOSS IS SMALL. THE TOTAL IS NOT.', 'Oxygen escape alone could account for 110 to 570 metres of global water.', ['110-570 m', 'to space'], '05 · THE LEAK'),
])

chap('X2', [
    hero('maven_hardware', '110 to 570 m.', 'Water lost to space, in global-layer terms.', ['110-570 m', 'space'], 'DATA · 2'),
    hero('mars_topo', '130 to 260 m.', 'Water now locked in crustal minerals.', ['130-260 m', 'crust'], 'DATA · 2'),
    hero('ice_crater', '20 to 30 m.', 'Water still exchangeable: caps, ice, adsorbed.', ['20-30 m', 'left'], 'DATA · 2'),
])

chap('S06', [
    hero('mars_south_layers', 'DEUTERIUM IS THE CLUE.', 'Heavy hydrogen escapes less easily than light hydrogen.', ['D/H', 'ratio'], '06 · FINGERPRINT'),
    hero('mars_hubble', 'MARS IS 5 TO 10 TIMES RICHER IN DEUTERIUM.', 'Compared with Earth. That is the fingerprint of a long leak.', ['5-10x', 'vs Earth'], '06 · FINGERPRINT'),
    hero('sample_tube', 'AND 4 BILLION YEARS AGO IT WAS ONLY 2 TO 4 TIMES.', 'Measured in Martian meteorites. So most of the loss happened early.', ['2-4x', 'at 4 Gyr'], '06 · FINGERPRINT'),
])

chap('S07', [
    hero('mars_ice_north', 'WHAT IS LEFT IS STILL ENORMOUS.', 'The north polar cap changes with the seasons, every single year.', ['seasonal', 'ice'], '07 · WHAT REMAINS'),
    hero('mars_south_layers', 'THE SOUTH POLE IS 3.7 KILOMETRES DEEP.', 'Layered ice, more than 90% water, covering an area larger than Texas.', ['3.7 km', 'ice'], '07 · WHAT REMAINS', True),
    hero('swim_map', 'AND THERE IS ICE UNDER THE GROUND.', 'Mapped at mid-latitudes, buried shallow enough to dig.', ['buried', 'ice'], '07 · WHAT REMAINS'),
])

chap('X3', [
    hero('mars_ice_north', '3.7 km.', 'South polar ice thickness.', ['3.7 km', 'thick'], 'DATA · 3'),
    hero('swim_map', '6 millibar.', 'Surface pressure today, about 0.6% of Earth.', ['6 mbar', 'surface'], 'DATA · 3'),
    hero('ice_crater', '20-40 m.', 'Present-day water, as a global layer.', ['20-40 m', 'water'], 'DATA · 3'),
])

chap('S08', [
    hero('clouds', 'MARS IS NOT DRY. IT IS FREEZE-DRIED.', 'The water is still there, mostly as ice and rock-bound minerals.', ['ice', 'and clay'], '08 · WHY IT MATTERS'),
    hero('curiosity_selfie', 'THAT MATTERS FOR THE SEARCH FOR LIFE.', 'Wet sedimentary rock is where the evidence would be preserved.', ['habitable', 'rocks'], '08 · WHY IT MATTERS'),
    hero('perseverance_selfie', 'AND IT MATTERS FOR US.', 'Ice means water for crews, and fuel made from water.', ['ice', '= resources'], '08 · WHY IT MATTERS'),
])

chap('X4', [
    hero('perseverance_selfie', '2026.', 'Buried delta dated 4.2 to 3.7 billion years.', ['4.2-3.7 Gyr', 'delta'], 'DATA · 4'),
    hero('sample_tube', 'Rock cores.', 'Sealed, awaiting a return mission.', ['tubes', 'sealed'], 'DATA · 4'),
    hero('mars_hubble', '87%.', 'Share of early water that is no longer liquid on the surface.', ['~87%', 'gone'], 'DATA · 4'),
])

chap('S09', [
    hero('mars_hubble', 'MARS IS STILL LOSING WATER.', 'Right now, today, a few kilograms per second.', ['today', 'still losing'], '09 · THE POINT', True),
    hero('clouds', 'IT JUST TOOK BILLIONS OF YEARS.', 'No single catastrophe. A slow leak, and a lot of time.', ['slow', 'leak'], '09 · THE POINT'),
    hero('perseverance_selfie', 'AND SOUTH OF HERE, THE EVIDENCE IS IN A TUBE.', 'The answer is probably a rock that has not been opened yet.', ['one', 'rock'], '09 · THE POINT'),
    hero('mars_topo', 'WHAT WOULD YOU ASK MARS?', 'Tell us below: ocean, or just lakes?', ['your', 'question'], '09 · THE POINT'),
])

SPEC = {
    'ep': 92,
    'title': "Where Did Mars' Water Go?",
    'tagline': 'Three exits, one leak, and a lake that is now rock',
    'cta': 'What would you ask Mars? Tell us below.',
    'outro_sub': 'Sources, image credits and music attribution are in the description.',
    'chapter_cards': False,
    'motion': True,
    'workdir': str(W),
    'music': '/home/user/.cache/ep92/music/bed.mp3',
    'music_vol': 1.0,
    'duck': True,
    'lead': 11.0,
    'outro': 30.0,
    'gap': 5.0,
    'out': '/home/user/ep92_where_did_mars_water_go.mp4',
    'short_prefix': '/home/user/ep92_short',
    'short_chapters': ['S00', 'S07', 'S04'],
    'chapters': CH,
}

Path('/home/user/ur_studio/ep92_spec.json').write_text(json.dumps(SPEC, indent=1, ensure_ascii=False))
print('chapters', len(CH), 'shots', sum(len(c['shots']) for c in CH))
