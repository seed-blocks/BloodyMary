"""Launch edit. Run with bm on PATH, after festival.py. No video input."""
from copy import deepcopy
import json
from subprocess import check_output
from build import BASE, INK, RED, rig, k, load, save, oval
from ink import solid, sprite, slot
from performance import VOICE, TOMATO, say
from studio import add_captions


def totals():
    table = check_output(['bm','features'],text=True).split('## Scene and time',1)[1]
    rows = [r.split('|')[1] for r in table.splitlines() if r.startswith('| ') and ' More |' not in r]
    kinds = json.loads(check_output(['bm','schema','--part','Action']))['oneOf']
    def entries(prefix):
        return next(line for line in rows if line.strip().startswith(prefix)).count('`')//2
    return len(rows), len({v['properties']['type']['const'] for v in kinds}), entries('a pose:'), entries('an animal:')+entries('a breed:')


def script():
    n,verbs,poses,animals = totals()
    dry = dict(TOMATO, direction='A cultivated British male film critic, elegantly unimpressed. Speak with brisk, clear, ironic precision as if these numbers were utterly excessive. No extra words.')
    origin = dict(direction='Intimate English female storyteller. A quick, playful anecdote in one flowing sentence. Crisp and conversational. Blood is the name of a language. Say the model numbers clearly.')
    return [say('film',0,'He wanted to make a video and try Blood,',origin),
            say('first',0,'so he built the character animation and rigging engine first, in under twenty-four hours,',origin),
            say('team',0,'with Claude Opus five point six and Astra six point three working together.',origin),
            say('features',0,f'{n} features.',dry),say('actions',0,f'{verbs} actions.',dry),
            say('poses',0,f'{poses} poses.',dry),say('animals',0,f'{animals} animals.',dry),
            say('round',0,'I’m already round.',dict(TOMATO,direction='Dry English male voice. A bored tomato registering a personal objection. Stress already slightly. Deadpan.')),
            say('warning',0,'Caution: pre-release.',TOMATO),say('birth',0,'It was born yesterday.',TOMATO)]


def record():
    lines = [dict({key:value for key,value in line.items() if key!='actor'},start=180*i) for i,line in enumerate(script())]
    save('session.json',dict(bm=1,canvas=dict(width=1920,height=1080,fps=30),duration=3600,voice=VOICE,lines=lines))


def find(s, name, group='actors'):
    return next(ob for ob in s[group] if ob['id']==name)


def add(s, name, model, start, end, keys, layer='players', **props):
    if isinstance(model,dict):
        s['rigs'].append(rig(name,model))
        model=name
    keys=[k(0,visible=False),k(start,visible=True),*keys,k(end,visible=False)]
    actor=dict(id=name,rig=model,layer=layer,keys=keys,**props)
    s['actors'].append(actor)
    return actor


def title(s,name,line,x,y,size,a,b,color=INK,face='sans',align='center',edge=False):
    art=dict(type='text',text=line,size=size,asset=face,align=align,fill=solid(color))
    add(s,name,art,a,b,[k(a,x,y)],'titles')
    if edge: outline(s,name,a,b)


def outline(s,name,a,b):
    s['effects'].append(dict(id=name+'Edge',layer='titles',start=a,duration=b-a,
        target=dict(actor=name),kind=dict(type='filter',filter=dict(type='outline',
        width=7,color='#fff2dd',mode='outside'))))


def art(s,name):
    s['assets'].append(dict(type='image',id=name,path=f'launch-art/{name}.png'))


def portrait(s):
    # Both paintings are registered about the centre of the closed lips. Only
    # eyes and lips swap – the light on the fruit does not jump between takes.
    actor=find(s,'critic')
    model=find(s,actor['rig'],'rigs')
    for name,x,y,ex,ey,unit in [('full',1248,887,826,624,.22),('close',1439,1298,600,755,.102)]:
        for suffix in ('','_aside','_shut'):
            art(s,name+suffix)
        base=sprite(name,-x*unit,-y*unit,unit)
        if name=='full':
            model['slots'][0]['shape']=base
        else:
            model['skins'][0]['parts'].append(dict(slot='face',name='macro',shape=base))
        for state,src in [('right','aside'),('shut','shut')]:
            plate=sprite(name+'_'+src,(ex-x)*unit,(ey-y)*unit,unit)
            if name=='full':
                next(p for p in model['skins'][0]['parts'] if p['name']==state)['shape']=plate
            else:
                model['skins'][0]['parts'].append(dict(slot='eyes',name='macro'+state,shape=plate))
    start=2989 if s['duration']>900 else 772
    for key in actor['keys']:
        if key['t']<start: continue
        if key.get('visible'):
            key.setdefault('slots',{})['face']=dict(attachment='macro')
        if 'eyes' in key.get('slots',{}):
            eye=key['slots']['eyes']
            if eye['attachment']:eye['attachment']='macro'+eye['attachment']
        if 'scale' in key:
            # The frame edge always cuts inside the painted plate, never through
            # the lower margin or the gloved fist.
            factor=1 if key['t']==start else 1.035
            if s['canvas']['height']>1080:
                key.update(x=638,y=1180,scale=9.44*factor,rotation=-.65)
            else:
                key.update(x=1371,y=748,scale=9.52*factor,rotation=-.65)


def fight(s):
    # Articulated raglan and cuff, in the two local arm frames. A bent weighted
    # mesh used to invert at the elbow. Keep the guard in the ribs, not the jaw.
    costume=deepcopy(find(s,'gesture','rigs'))
    costume['id']='boxer'
    costume['bones']=[dict(id='guardArm',parent='chest',x=-30,y=24,length=70,angle=160),
                      dict(id='guardWrist',parent='guardArm',length=67,angle=-66),
                      dict(id='guardFist',parent='guardWrist',length=43,angle=-58)]
    def sleeve(length,cuff=False):
        d=length
        bands=[(f'M-9 -18 Q-21 -16 -19 3 Q-17 22 3 21 L{d} 17 Q{d+14} 8 {d} -14Z','#6f2630'),
               (f'M-8 -17 Q-17 -13 -16 0 Q-14 13 2 14 L{d-3} 12 Q{d+11} -1 {d} -14Z','#b53a36'),
               (f'M-7 -12 L{d-2} -10 L{d-1} -7 L-9 -9Z','#ffd7a2'),
               (f'M-9 -6 L{d-2} -4 L{d} -1 L-9 -3Z','#fff1ce')]
        if cuff:bands.extend([(f'M{d-13} -14h15v30h-15Z','#751f2a'),(f'M{d-10} -14h4v30h-4Z','#f4b380')])
        return dict(type='shape',parts=[dict(d=path,fill=solid(color)) for path,color in bands])
    for arm in costume['slots']:
        if arm['id'] in ('arm_l','arm_r'):arm.update(opacity=0)
        if arm['id']=='grip_r':arm.update(bone='guardFist',z=-1)
        if arm['id']=='grip_l':arm.update(z=3)
    costume['slots'] += [slot('jacket_l',sleeve(83),'upper_arm_l',z=1),
                         slot('jacket_r',sleeve(70),'guardArm',z=-3),
                         slot('cuff_l',sleeve(81,True),'forearm_l',z=2),
                         slot('cuff_r',sleeve(67,True),'guardWrist',z=-2)]
    s['rigs'].append(costume)
    for obj in s['actors']:
        if obj['id'] in ('paintBoxer','act0','act3'):
            obj.update(rig='boxer',guard=False)
            obj['keys'][2].setdefault('slots',{}).update(head=dict(z=7),ring=dict(z=6),ends=dict(z=5))
        if obj['id']=='paintBoxer':
            # These are the performer's local ticks; the stop adds fifteen
            # display frames to all subsequent movement, including the exit.
            a=obj['keys'][1]['t']
            for dt,angle,elbow,wrist in [(18,-139,-11,-6),(21,-152,-21,-29),
                                        (23,-162,-15,27),(25,-159,-31,-22),
                                        (27,-168,-29,16),(29,-161,-32,-7)]:
                if dt>=obj['keys'][-1]['t']-a: break
                obj['keys'].insert(-1,k(a+dt,bones=dict(upper_arm_l=dict(angle=angle),
                       forearm_l=dict(angle=elbow),hand_l=dict(angle=wrist)),
                       slots=dict(grip_l=dict(attachment='palm')),ease='inout'))
        if obj['id'] in ('boutLabel','boutSnippet'):
            obj['layer']='titles'
            outline(s,obj['id'],obj['keys'][1]['t'],obj['keys'][-1]['t'])


def sculpture(s,a,b):
    tall=s['canvas']['height']>1080
    x,y=(540,533) if tall else (681,454)
    vx,vy=(540,1090) if tall else (1605,467)
    s['light']=dict(yaw=-39,pitch=34,ambient=.35,color='#fff6e0')
    depth=b-a
    def spin(name,form,px,py,front,side,tilt,turn):
        body=dict(type='solid',form=form,fill=solid(front),side=solid(side),shine=.54)
        keys=[]
        for t,yaw,pitch,rotation in [(0,-69,-19,-9),(depth//3,24,14,5),(2*depth//3,-24,5,-3),(depth-1,6,-6,0)]:
            keys.append(k(a+t,px,py,bones=dict(o=dict(yaw=yaw*turn,pitch=pitch*tilt,angle=rotation*tilt)),ease='inout'))
        if name!='marquee':
            for key in keys:
                if key['t']>=a+2*depth//3:
                    key.update(x=px+1090)
        if not tall and name in ('vessel','marquee'):
            # A second surface half a sample behind the first fills any
            # subpixel coverage gaps along the shared edges of adjacent faces.
            backing=deepcopy(body)
            backing.update(x=.62,y=.49)
            add(s,name+'Back',backing,a,b,deepcopy(keys))
        add(s,name,body,a,b,keys)
    add(s,'typeShadow',sprite('shade',px=.5,py=.5),a,b,[k(a,x,y+280,.97)],'mid')
    add(s,'potShadow',sprite('shade',px=.5,py=.5),a,b,[k(a,vx,vy+300,.61)],'mid')
    spin('marquee',dict(type='prism',text='BLOOD',asset='poster',size=372 if tall else 477,depth=142),
         x,y,'#f4452c','#891f1b',1,1)
    profile=[[0,269],[112,269],[122,260],[115,233],[123,217],[152,196],[194,158],[225,96],
             [231,39],[222,-8],[206,-45],[175,-78],[127,-110],[91,-140],[80,-166],[79,-213],
             [95,-244],[119,-257],[124,-269],[116,-281],[94,-277],[61,-239],[60,-180],[64,-150],[0,-90]]
    spin('vessel',dict(type='lathe',profile=profile,sides=64),vx,vy,'#177377','#167574',1.25,-.24)
    for i,(radius,sy) in enumerate(((118,-270),(75,-207),(113,252))):
        spin('band'+str(i),dict(type='lathe',profile=[[radius+6,sy+5],[radius+9,sy+2],[radius+9,sy-3],[radius+5,sy-8]],sides=64),
             vx,vy,'#ffc763','#ffc763',1.25,-.24)
    s['audio']['sounds'] += [dict(type='whoosh',start=a,volume=.42),dict(type='chime',start=a+depth//3,volume=.28)]
    label=1580 if tall else 843
    title(s,'solidTitle','3D',81,label,69,a,b,RED,'serif','left',True)
    title(s,'solidLine','"type": "prism"',206,label,53,a,b,INK,'sans','left',True)
    t=a+depth//3
    keys=find(s,'critic')['keys']
    keys[:]=[key for key in keys if not a<=key['t']<b or key.get('visible') is False]
    if any('visible' in k1 for k1 in keys if k1['t']==b):
        end=[]
    else:
        end=[k(b,visible=False)]
    keys.extend([k(t,vx+1060,vy+98,1.81,visible=True,rotation=-17,ease='out',slots=dict(eyes=dict(attachment='right'))),
                 k(t+12,vx+54,vy+49,1.94,rotation=1,ease='inout'),
                 k(t+14,slots=dict(eyes=dict(attachment='shut'))),
                 k(t+18,slots=dict(eyes=dict(attachment=''))),
                 k(b-1,vx+45,vy+47,1.93,rotation=-3,ease='hold'),*end])
    keys.sort(key=lambda p:p['t'])


def pearl(s):
    # Infinite resolution through the lens wipe. Do not grow a bitmap by 27x.
    drop=dict(type='shape',parts=[
        dict(d=oval(0,0,59,64),fill=dict(type='radial',cx=-16,cy=-22,r=84,
              stops=[dict(at=p,color=c) for p,c in [(0,'#ff6a44'),(.51,'#de301f'),(.94,'#911411'),(1,'#6e1113')]])),
        dict(d='M-43 -9 Q-42 -47 -7 -49 Q-35 -34 -43 -9Z',fill=solid('#ffe3a8')),
        dict(d=oval(-29,-32,4,7),fill=solid('#fff7eb'))])
    for r in s['rigs']:
        for p in r.get('slots',[]):
            if p.get('shape',{}).get('asset')=='bead':p['shape']=drop


def delivery_art(s):
    # Crop positions are in the original actor atlas. Mesh UVs are normalized,
    # so a larger plate changes their sampling density, not their joint anchors.
    sizes=load(BASE/'plates.json')
    pack=load(BASE/'cast.json')
    pack['rigs']=[r for r in pack['rigs'] if r['id']!='judge']
    for obj in s['assets']:
        name='print_'+obj['id']
        if name in sizes:obj['path']='launch-art/'+name+'.png'
    for name in sizes:
        if name.startswith('bust_'):art(s,name)
    for model in s['rigs']+pack['rigs']:
        parts=model.get('slots',[])+[p for sk in model.get('skins',[]) for p in sk['parts']]
        for p in parts:
            q=p.get('shape',{})
            if q.get('type')!='sprite':continue
            asset=q['asset'];name='print_'+asset
            if model['id']=='speaking' and asset.startswith('mary'):
                name='bust_'+asset
                q['asset']=name
            if name not in sizes:continue
            x,y,w,h,W,H=sizes[name]
            q.update(x=q.get('x',0)+x,y=q.get('y',0)+y,scale_x=q.get('scale_x',1)*w/W,
                     scale_y=q.get('scale_y',1)*h/H)
    s['use']=['launch-cast.json']
    s['assets']=[p for p in s['assets'] if p['id'] not in ('critic','eyes_shut','eyes_right','bead')]
    return pack


def captions(s,tall,short):
    # Keep the spoken words verbatim, except for typesetting the model numbers.
    add_captions(s,tall)
    for line in s['lines']:
        cue=line['id']
        if cue in ('brand','job','built'):continue
        if cue in ('first','team','film'):
            txt={'first':'so he built the character animation and rigging engine first,\nin under 24 hours,',
                 'film':'He wanted to make a video and try Blood,',
                 'team':'with Claude Opus 5.6 and Astra 6.3\nworking together.'}[cue]
            if tall:
                txt={'film':'He wanted to make a video\nand try Blood,',
                     'first':'so he built the character\nanimation and rigging engine\nfirst, in under 24 hours,',
                     'team':'with Claude Opus 5.6 and\nAstra 6.3 working together.'}[cue]
            longest=max(map(len,txt.splitlines()))
            size=min(55 if tall else 56,int(s['canvas']['width']*1.58/longest))
            find(s,'sub_'+cue,'rigs')['slots'][0]['shape'].update(text=txt,size=size)
            rows=len(txt.splitlines())
            find(s,'slip_'+cue,'rigs')['slots'][0]['shape'].update(scale_x=size*(longest*.535+3.5)/1440,scale_y=.94+.61*(rows-1))
            y=s['canvas']['height']-(203 if tall else 73)-(rows-1)*size
            find(s,'sub_'+cue)['keys'][1]['y']=y
            find(s,'slip_'+cue)['keys'][1]['y']=y+size*(.55*(rows-1)-.36)
        # Feature labels and the actor's caption occupy opposite edges.
        if cue in ('order','animals','poses','actions','features') or (short and cue=='team'):
            for prefix in ('slip_','sub_'):
                key=find(s,prefix+cue)['keys'][1]
                if short:
                    # The spider's code reaches x=746. Keep the torn edge
                    # of the team caption clear of its closing quote.
                    key.update(x=1324,scale=.87)
                    key['y']-=14
                elif not tall and cue in ('poses','actions','features','animals'):
                    key['x']=1542
                    key['y']-=855
                else:
                    key['y']-=1510 if tall else 855
        if cue in ('warning','birth'):
            for prefix in ('slip_','sub_'):
                obj=find(s,prefix+cue)
                obj['keys'][1]['y']-=1504 if tall else 860
                if not short and prefix=='slip_':
                    obj['keys'][1]['opacity']=0


def end_card(s,tall,short):
    start=845 if short else 3084
    h=s['duration'];cx=540 if tall else 960
    logo=find(s,'logo')
    logo['keys'][2]['y']=436 if tall else 129
    def line(name,text,big,small,y,py,color=INK,face='sans',delay=0):
        title(s,name,text,cx,py if tall else y,small if tall else big,start+delay,h,color,face)
    line('sign','Animation for AI agents.',79,73,620,830,INK,'sans',6)
    line('agentCall','Ask your agent to make something.',64,52,713,988,RED,'serif',12)
    line('verdict','He’ll have notes.',65,65,794,1076,RED,'serif',14)
    line('site','bloodymary.dev',77,82,897,1250,INK,'sans',15)
    line('creditVoice','Narration: Vois Studio.',43,48,973,1425,INK,'sans',6)
    line('creditSound','Sound and music: bm',43,48,1030,1494,INK,'sans',6)
    line('licence','Modified MIT',42,46,1030,1620,INK,'sans',6)
    if not tall:
        for idx,name in enumerate(('creditVoice','creditSound','licence')):
            key=find(s,name)['keys'][2]
            key.update(y=1004,x=(396,1025,1596)[idx])


def origin(s,tall):
    # The to-do list turns into an enormous clock. Two pencil lines meet on
    # one page at the end of the origin, as the pair of model names are read.
    insert=166
    from festival import retime
    retime(s,lambda t:t+insert if t>=882 else t)
    find(s,'joints','lines')['start']+=insert
    s['duration']+=insert
    x=540 if tall else 960;y=805 if tall else 405
    a=882;b=a+insert
    for j in range(12):
        hand=rig('tick'+str(j),dict(type='shape',parts=[dict(d='M-4 -343h8v33h-8Z',fill=solid('#8c5f39'))]))
        s['rigs'].append(hand)
        add(s,hand['id'],hand['id'],a+j,b,[k(a+j,x,y,rotation=j*30)],'mid')
    for i,(angle,length,width) in enumerate([(720,279,9),(60,181,15)]):
        ink=dict(type='shape',parts=[dict(d=f'M{-width} 26V-{length}H{width}V26Z',fill=solid(RED))])
        add(s,'dial'+str(i),ink,a,a+55,[k(a,x,y,rotation=0,turn='exact',ease='inout'),k(a+54,rotation=angle)],'back')
    title(s,'clock','< 24 hours',x,y+456,110,a+8,a+55,INK,'serif',edge=True)
    title(s,'opus','Claude Opus 5.6',x,y-84,92,a+55,b,INK,'serif',edge=True)
    title(s,'duet','+',x,y+29,99,a+66,b,RED,'serif')
    title(s,'astra','Astra 6.3',x,y+143,97,a+75,b,INK,'serif',edge=True)
    for i,sign in enumerate((-1,1)):
        add(s,'leadIn'+str(i),sprite('pencil',px=.03,py=1),a+52,b,
            [k(a+52,x+sign*990,y-390,1.45,rotation=sign*18,ease='out'),
             k(a+88,x+sign*334,y-223,1.37,rotation=sign*24,ease='inout'),
             k(b-1,x+sign*281,y-233,1.39,rotation=sign*27)],'mid',)
    for j in range(12):
        s['audio']['sounds'].append(dict(type='click',volume=.13,start=a+j*4,pitch=-5+j))
    for j,name in enumerate(('E4','G4','C5','D5','E5','G5','B5','C6')):
        s['audio']['music']['notes'].append(dict(t=a+52+j*13,note=name,length=19,instrument='pluck',velocity=.39))


def cut(s,start,end):
    from festival import retime
    gone={a['id'] for a in s['actors'] if a['id']!='critic' and any(
        k1.get('visible') and isinstance(k1['t'],int) and start<=k1['t']<end for k1 in a['keys'])}
    s['actors']=[a for a in s['actors'] if a['id'] not in gone]
    s['effects']=[p for p in s['effects'] if p['target'].get('actor') not in gone]
    retime(s,lambda t:t if t<start else t-end+start if t>=end else None)
    s['duration']-=end-start


def picture(tall=False,short=False,site=False):
    suffix='-phone' if tall else '-x' if short else ''
    name='launch'+suffix
    s=load(BASE/('studio3'+suffix+'.json'))
    s['layers'].append(dict(id='titles',space='screen'))
    remove={'writtenIn','tag','notes','url','credit0','credit1','prop2','sound0','sound1','sound2','command'}
    if short:remove.update(('listening','lastDrop'))
    for group in ('actors','rigs'):
        s[group]=[p for p in s[group] if p['id'] not in remove and not p['id'].startswith(('slip_','sub_'))]
    find(s,'file','rigs')['slots'][0]['shape']['text']=name+'.json'
    portrait(s);fight(s);pearl(s)
    sculpture(s,454 if short else 2443,511 if short else 2535)
    end_card(s,tall,short)
    words={p['id']:p for p in script()}
    if short:
        s['lines']=[p for p in s['lines'] if p['id']=='stop']
        timing=dict(film=85,first=152,team=295,round=463,warning=754,birth=828)
        # The origin caption now spans the bottom of the turn shot.
        for name in ('spinLabel','spinSnippet'):
            find(s,name)['keys'][2]['y']=136
        # Begin the line just as his enormous face enters, not over the vase.
        key=next(p for p in find(s,'critic')['keys'] if p['t']==473)
        key['t']=458
        s['audio']['music']['duration']=745
    else:
        if site:
            find(s,'agent','lines')['text']='An AI agent was asked to make a video.'
            find(s,'opinion','rigs')['slots'][0]['shape']['text']='His opinion of the demo'
        s['lines']=[p for p in s['lines'] if p['id'] not in ('origin','todo','studio','soundtrack','brand','job','built')]
        timing=dict(features=1296,actions=1365,poses=1488,animals=1756,round=2477,warning=3093,birth=3170)
        title(s,'syncTitle','Lip sync',77,156 if tall else 137,71,2088,2142,RED,'serif','left',True)
        title(s,'syncLine','"actor": "speaker"',77,227 if tall else 207,52,2088,2142,INK,'sans','left',True)
    s['lines'] += [dict(words[n],start=t) for n,t in timing.items()]
    if not short:
        cut(s,1413,1485)
        origin(s,tall)
        # Give the longer origin line room at the narrator's own pace.
        find(s,'joints','lines')['start']+=5
        s['lines'] += [dict(words[n],start=t) for n,t in dict(film=694,first=761,team=904).items()]
    s['lines'].sort(key=lambda x:x['start'])
    s['audio']['music']['notes'].sort(key=lambda q:q['t'])
    s['audio']['sounds'].sort(key=lambda q:q['start'])
    captions(s,tall,short)
    pack=delivery_art(s)
    if not (short or tall or site):
        save('launch-cast.json',pack)
        one=deepcopy(s)
        n=next(i for i,a in enumerate(one['actors']) if a['id']=='stampede')
        one['actors'][n]['repeat']['count']=1
        save('launch-one.json',one)
        save('launch.patch.json',[dict(op='replace',path=f'/actors/{n}/repeat/count',value=12)])
    save(('site-demo'+suffix if site else name)+'.json',s)


if __name__=='__main__':
    picture();picture(tall=True);picture(short=True)
    picture(site=True);picture(tall=True,site=True)
