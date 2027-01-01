"""New performances for the studio cut, in the local coordinates of Mary's art."""
from copy import deepcopy
from build import RED, INK, BONE, stroke, oval
from ink import sprite, slot, solid, shape, critic


def director():
    tomato = critic()
    tomato['id'] = 'director'
    # Keep both corners of the mouth down, even on his open vowels.
    contours = {'a':'M-16 3 Q-13 -6 0 -6 Q13 -6 16 3 Q14 7 0 6 Q-14 7 -16 3Z',
                'e':'M-18 2 Q-19 -4 0 -4 Q19 -4 18 2 Q16 4 0 3 Q-16 4 -18 2Z'}
    for p in tomato['skins'][0]['parts']:
        if p['name'] in contours:
            p['shape']['parts'][0]['d'] = contours[p['name']]
    return tomato


def speaking_mary():
    # All the pieces share her 1024 x 1536 atlas, except the tight face and lip crops.
    # Use one head pivot for the eyes, jaw and lip sync, not five separate viseme heads.
    bones = [dict(id='o'), dict(id='head', parent='o', x=500, y=350),
             dict(id='hair', parent='head', x=-70, y=-220)]
    slots = [slot('tail', sprite('mary_tail',-430,-130),'hair'),
             slot('right',sprite('mary_arm_r')), slot('body',sprite('mary')),
             slot('left',sprite('mary_arm_l')), dict(id='face',bone='head',attachment='m_rest'),
             dict(id='mouth',bone='head',attachment='rest'),
             slot('ends',sprite('mary_ends')),slot('collar',sprite('mary_ring'))]
    parts = [dict(slot='face', name=name, shape=sprite(name,-105,-285))
             for name in ('m_rest','e_wide','e_blink','e_happy','e_sad','e_angry')]
    parts += [dict(slot='mouth', name=s, shape=sprite('m_'+s,42,-103)) for s in 'aeof']
    parts.append(dict(slot='mouth',name='rest',shape=dict(type='point')))
    return dict(id='speaking',bones=bones,slots=slots,skins=[dict(id='default',parts=parts)],
                speech=dict(slot='mouth',shapes=dict(rest='rest',m='rest',a='a',e='e',o='o',f='f')))


def gestures(mary):
    # Cut the open fingers off at the two actual wrist pivots. Keep the sleeve meshes
    # and original weights, so the fists don't shear away when a forearm bends.
    slots = []
    for s in mary['slots']:
        if s['id'] not in ('arm_l','arm_r'):
            continue
        arm = deepcopy(s)
        side = s['id'][-1]
        arm['shape']['asset'] = 'sleeve_'+side
        slots += [arm,dict(id='grip_'+side,bone='hand_'+side,attachment='fist',z=1)]
    parts = []
    for side in 'lr':
        for name, scale, py in [('fist',.395,.60),('palm',.38,.85)]:
            parts.append(dict(slot='grip_'+side,name=name,shape=sprite(name,-6,0,scale,0,py)))
    return dict(id='gesture',extends='mary',slots=slots,skins=[dict(id='default',parts=parts)])


def radiograph(mary):
    # The actual bones drive the diagnostic artwork, including both foot targets.
    # No baked screen positions to slip off the joints when a stride changes.
    slots = []
    for b in mary['bones']:
        name = b['id']
        spring = name.startswith(('tail_', 'end_'))
        if name == 'ring':
            continue
        width = 6 if spring else 9
        color = RED if spring else INK
        if b.get('length',0):
            slots.append(slot('link_'+name,dict(type='capsule',width=width,color=color,cap='round'),name,z=4))
        dot = shape(oval(0,0,8,8),BONE)
        dot['parts'][0].update(stroke=solid(color),stroke_width=4)
        slots.append(slot('joint_'+name,dot,name,z=5))
        if name.startswith('foot_'):
            target = stroke('M-22 -22H22V22H-22ZM-29 0H29M0 -29V29',4,RED)
            slots.append(slot('ik_'+name,target,name,z=6))
        if name == 'shin_l':
            slots.append(slot('range',stroke('M38 0A38 38 0 0 0 -32.91 -19M0 0L-32.91 -19',4,RED),name,z=6))
    return dict(id='radiograph',extends='mary',slots=slots)
