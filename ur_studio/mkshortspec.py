#!/usr/bin/env python3
"""EP84 shorts spec: same beats as the master, with the vertical opens re-cut
so a Short does not open on a bright full-frame map (readability on phones)."""
import json
from pathlib import Path

src = json.load(open('/home/user/ur_studio/ep84_spec.json'))
short = dict(src)
short['short_chapters'] = ['S02', 'S04', 'S05']
short['short_prefix'] = '/home/user/ep84_short'
PL = '/home/user/.cache/ep84/plate'

chs = []
for c in src['chapters']:
    c = dict(c)
    c['shots'] = [dict(s) for s in c['shots']]
    if c['id'] == 'S02':
        # open on the colorized north-polar mosaic instead of the white-background map
        c['shots'][0] = dict(c['shots'][0])
        c['shots'][0]['img'] = f'{PL}/titannorth.jpg'
        c['shots'][0]['caption'] = 'Itni badi zameen — ek jagah se nahi dikhti.'
        c['shots'][0]['credit'] = 'NASA/JPL-Caltech/ASI/USGS'
        c['shots'][0]['note'] = 'Cassini radar mosaic: Titan ke uttar ke jheel aur samundar.'
    chs.append(c)
short['chapters'] = chs
Path('/home/user/ur_studio/ep84_short_spec.json').write_text(json.dumps(short, indent=1, ensure_ascii=False))
print('short spec written', [c['id'] for c in chs if c['id'] in short['short_chapters']])
