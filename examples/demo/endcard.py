"""Print a standalone bm scene for the YouTube ending of site-demo.

Replace the original picture at frame 3178. The last burned caption clears
at frame 3327; hold the clean card for 285 frames. Keep the original mix.
"""
import json
from pathlib import Path

BASE = Path(__file__).parent
START = 3178
CLEAN = 3327
HOLD = 285


def card():
    film = json.loads((BASE / 'site-demo.json').read_text())
    cast = json.loads((BASE / 'launch-cast.json').read_text())
    actors = {a['id']: a for a in film['actors']}
    rigs = {r['id']: r for r in film['rigs'] + cast['rigs']}
    scene = dict(bm=1, canvas=film['canvas'], duration=CLEAN - START + HOLD,
                 assets=[a for a in film['assets'] if a['id'] in ('sans', 'serif')],
                 layers=[dict(id='card')], rigs=[], actors=[])

    def place(rig, keys):
        scene['rigs'].append(rig)
        scene['actors'].append(dict(id=rig['id'], rig=rig['id'], layer='card', keys=keys))

    # Leave 704 x 396 clear at (1096, 338), with space for player controls.
    def box(x, y, w, h, color):
        return dict(d=f'M{x} {y}h{w}v{h}h-{w}Z', fill=dict(type='solid', color=color))

    frame = dict(type='shape', parts=[box(1082, 326, 742, 434, '#e4ceab'),
                                      box(1077, 319, 742, 434, '#142324'),
                                      box(1081, 323, 734, 426, '#fffbf1')])
    place(dict(id='frame', bones=[dict(id='o')], slots=[dict(id='s', bone='o', shape=frame)]),
          [dict(t=0, x=0, y=0)])

    logo = actors['logo']['keys'][2:]
    for key in logo:
        key['t'] -= START
    logo[0].update(x=91, y=140, scale=.335)
    place(rigs['wordmark'], logo)

    def line(name, x, y, size, start=None, end=None):
        rig = rigs[name]
        rig['slots'][0]['shape']['size'] = size
        if start is None:
            start = actors[name]['keys'][1]['t']
        keys = [dict(t=0, visible=False), dict(t=start-START, x=x, y=y, visible=True)]
        if end is not None:
            keys.append(dict(t=end-START, visible=False))
        place(rig, keys)

    line('sign', 544, 448, 67)
    line('agentCall', 544, 558, 55)
    line('verdict', 544, 627, 58)
    line('site', 544, 774, 94)
    line('creditVoice', 350, 879, 34)
    line('creditSound', 745, 879, 34)
    line('licence', 544, 929, 34)
    # Keep the two spoken captions clear of the falling wordmark.
    line('sub_warning', 1448, 145, 51, 3187, 3259)
    line('sub_birth', 1448, 145, 51, 3264, CLEAN)
    rigs['voices'] = dict(id='voices', bones=[dict(id='o')], slots=[dict(
        id='s', bone='o', shape=dict(type='text', asset='sans', align='center',
                                    text='The voices: Vois Studio', fill=dict(type='solid', color='#142324')))])
    line('voices', 1448, 289, 43, START+6)
    return scene


if __name__ == '__main__':
    print(json.dumps(card()))
