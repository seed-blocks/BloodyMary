"""Cut-paper and ink rigs. Coordinates are in the original paintings, not screen space."""
from math import cos, sin, tau, atan2, degrees


def sprite(asset, x=0, y=0, scale=1, px=0, py=0):
    return dict(type='sprite', asset=asset, x=x, y=y, scale_x=scale, scale_y=scale, pivot_x=px, pivot_y=py)


def slot(name, shape, bone='o', **kwargs):
    return dict(id=name, bone=bone, shape=shape, **kwargs)


def solid(color):
    return dict(type='solid', color=color)


def shape(d, color):
    return dict(type='shape', parts=[dict(d=d, fill=solid(color))])


def breeze(asset, rect, columns, rows):
    # The right edge stays pinned. Each vertical pair stretches a strip of paint
    # between two waves, so that the scarf and the hair do not move in unison.
    x, y, w, h = rect
    bones, weights, vertices, uvs, triangles = [], [], [], [], []
    for i in range(columns + 1):
        for j in range(rows + 1):
            u, v = i / columns, j / rows
            vertices.append([round(x + u*w, 2), round(y + v*h, 2)])
            uvs.append([u, v])
            b = f'{asset}{i}_{j}'
            bones.append(dict(id=b, parent='o'))
            weights.append([dict(bone=b, weight=1)])
            if i and j:
                k = len(vertices)-1
                triangles += [[k-rows-2, k-1, k], [k-rows-2, k, k-rows-1]]
    return bones, slot(asset, dict(type='mesh', asset=asset, vertices=vertices, uvs=uvs,
                                  weights=weights, triangles=triangles))


def wind(asset, cols, rows, t, period, amplitude, pin=1):
    return {f'{asset}{i}_{j}': dict(y=round(amplitude * (1 - i/cols/pin) *
                sin(tau * (t/period + i/cols * 1.18) + j/rows * 1.8), 2))
            for i in range(cols+1) if i/cols < pin for j in range(rows+1)}


def wonder():
    bones, cloth = breeze('wonder', (-1135, -1024, 1536, 1024), 16, 5)
    keys = [dict(t=t, bones=wind('wonder', 16, 5, t, 32, 78, .61)) for t in range(0, 33, 4)]
    return dict(id='delight', bones=[dict(id='o'), *bones], slots=[cloth],
                clips=[dict(id='gust', duration=32, keys=keys)])


def gallop():
    # Pairs of world angles at suspension, reach, plant, gather, flight. The
    # leading side is three frames late. The hocks fold opposite to the wrists.
    front = [(16, 35), (28, 45), (50, 58), (71, 75), (91, 98), (108, 131),
             (117, 161), (108, 189), (86, 173), (57, 139), (20, 88), (8, 52)]
    hind = [(158, 144), (167, 155), (153, 150), (116, 129), (82, 104), (66, 74),
            (61, 46), (70, 34), (93, 44), (115, 63), (133, 94), (148, 123)]
    bones, slots, poses = [dict(id='o')], [], []
    # A longer plume trails the rump and a separate veil of pigment streams off the neck.
    mane, veil = breeze('plume', (-730, -440, 1050, 350), 10, 2)
    bones.extend(mane)
    bones.append(dict(id='tail', parent='o', x=-332, y=-28))
    slots.append(slot('tail', sprite('plume', -825, -132, .86), 'tail', opacity=.85))
    slots.append(veil)
    legs = [('fore', 'hoof', front, (1013, 441), (1264, 527), (930, 350), (1230, 482), 1),
            ('rear', 'heel', hind, (497, 444), (272, 535), (238, 320), (0, 484), -1)]
    for side in ['far', 'near']:
        if side == 'near':
            slots.append(slot('chest', sprite('chest', -390, -150-290)))
        for name, hoof, angles, (x,y), (u,v), (px,py), (qx,qy), sign in legs:
            a, b = side + name, side + hoof
            bones.extend([dict(id=a, parent='o', x=x-780, y=y-440),
                          dict(id=b, parent=a, x=u-x, y=v-y)])
            shade = dict(opacity=.68) if side=='far' else {}
            slots.extend([slot(b, sprite(hoof, qx-u, qy-v), b, **shade),
                          slot(a, sprite(name, px-x, py-y), a, **shade)])
            poses.append((a,b,angles, degrees(atan2(v-y, u-x)), 38 if sign==1 else 149,
                          0 if side=='near' else 3*sign))
    keys = []
    for t in range(25):
        p = t/24 * tau
        parts = dict(o=dict(y=round(-23*cos(2*p),2), angle=round(4*sin(p-.9),2)),
                     tail=dict(angle=round(15 + 12*sin(p+.6),2)))
        for a,b,cycle,aa,bb,offset in poses:
            k,mid = divmod((t+offset)%24, 2)
            upper,lower = cycle[k]
            if mid:
                upper,lower = [(r+s)*.5 for r,s in zip(cycle[k],cycle[(k+1)%12])]
            parts[a] = dict(angle=round(upper-aa,2))
            parts[b] = dict(angle=round(lower-bb-upper+aa,2))
        parts.update(wind('plume',10,2,t,24,64,.85))
        keys.append(dict(t=t,bones=parts))
    return dict(id='ink', bones=bones, slots=slots, clips=[dict(id='stride',duration=24,keys=keys)])


def critic():
    # Local (0,0) is the little mark of a mouth. Leave the upper lids alone.
    slots = [slot('face', sprite('critic', -192,-186)),dict(id='eyes',bone='o'),
             dict(id='mouth',bone='o',attachment='rest')]
    parts = [dict(slot='eyes',name=eye,shape=sprite('eyes_'+eye,-192,-186)) for eye in ['right','shut']]
    lips = dict(rest='M-16 -3H16 A3 3 0 0 1 16 3H-16 A3 3 0 0 1 -16 -3Z',
                a='M-17 -3 Q0 -5 17 -3 Q12 15 2 14 Q-13 14 -17 -3Z',
                e='M-19 -3H19 Q20 6 0 7 Q-19 7 -19 -3Z',
                o='M-7 2 A7 8 0 1 1 7 2 A7 8 0 1 1 -7 2Z',
                m='M-13 -2H13 V2H-13Z', f='M-15 -3H15L10 4H-10Z')
    for sound,d in lips.items():
        lip = shape(d,'#441915')
        lip['rotation']=-5
        parts.append(dict(slot='mouth',name=sound,shape=lip))
    return dict(id='judge', bones=[dict(id='o')],slots=slots,skins=[dict(id='default',parts=parts)],
                speech=dict(slot='mouth',shapes={name:name for name in lips}))
