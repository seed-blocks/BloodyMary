"""A Little More: studio cut. Rebuild with bm on PATH and Python 3.10+."""
import json
import math
import re
from copy import deepcopy
from subprocess import check_output

from build import BASE, INK, RED, BONE, HERD, film, k, load, save, rig, stroke, oval
from ink import sprite, shape, solid
from performance import LINES, DURATION, OFFSET
from players import director, speaking_mary, gestures, radiograph
from short import trailer


def bm(*args):
    return check_output(['bm', *args], cwd=BASE, text=True)


def evidence():
    actions = {a['properties']['type']['const'] for a in json.loads(bm('schema','--part','Action'))['oneOf']}
    row = next(line for line in bm('features','pose').splitlines() if line.startswith('| a pose:'))
    poses = set(re.findall('`([^`]+)`',row.split('|')[1]))
    print(f'{len(actions)} action types, {len(poses)} library poses')
    source = (BASE.parents[1]/'engine/pose.blood').read_text()
    code = next(p for p in source.split('\n\n') if 'pub fn arc(' in p).splitlines()[-5:]
    # The offending scene is distributed alongside the film. Its real coordinates,
    # keys, measured foot track and diagnostic all go into the close-up.
    slip = load(BASE/'slip.json')
    slip['assets'] = [dict(a,path='../mary/'+a['path']) for a in load(BASE.parent/'mary/mary.json')['assets']]
    save('slip.json',slip)
    report = json.loads(bm('critique','slip.json','--full','--json'))
    error = next(e for e in report['findings'] if e['code']=='foot_slide' and e['part']=='foot_l')
    frames = json.loads(bm('pose','slip.json','--frames','0:72'))['frames']
    foot = [next(b for b in f['actors'][0]['bones'] if b['id']==error['part'])['start'] for f in frames]
    return actions, poses, code, slip, error, foot


def after(kf, shift):
    return dict(kf,t=kf['t']+shift)


def import_cut(tall):
    # Only the retained shots: cold open to falling ink, then the edit and its result.
    # Keep the first cut and its cache independently renderable.
    s,_ = film(tall)
    s['duration'] = DURATION
    s['lines'] = deepcopy(LINES)
    actors = []
    for a in s['actors']:
        name = a['id']
        if name.startswith(('sub_', 'slip_', 'run', 'spray')) or name in ('expectation','contact','prop1','first','tag','notes','url'):
            continue
        if name == 'critic':
            a['rig']='director'
            a['keys'] = [p if p['t']<100 else after(p,OFFSET) for p in a['keys'] if p['t']<100 or p['t']>=1195]
        else:
            for p in a['keys']:
                if p['t'] >= 798: p['t'] += OFFSET
                if name=='logo' and 'y' in p: p['y']-=78
            for play in a.get('play',[]):
                if play['start']>=798: play['start']+=OFFSET
        actors.append(a)
    s['actors'] = actors
    used = {a['rig'] for a in actors}
    s['rigs'] = [r for r in s['rigs'] if r['id'] in used]
    for r in s['rigs']:
        if r['id']=='file': r['slots'][0]['shape']['text']='studio.json'
    for collection,key in [(s,'effects'),(s['audio'],'sounds'),(s['camera'],'motion')]:
        collection[key] = [e if e['start']<558 else dict(e,start=e['start']+OFFSET)
                           for e in collection[key] if e['start']<558 or e['start']>=798]
    score=s['audio']['music']
    score['duration'] += OFFSET
    score['notes']=[n if n['t']<558 else after(n,OFFSET) for n in score['notes'] if n['t']<558 or n['t']>=938]
    return s


def studio(tall, data):
    actions,poses,code,slip,error,foot = data
    s=import_cut(tall)
    w,h=s['canvas']['width'],s['canvas']['height']
    cx,cy=w//2,h//2
    def at(a,b): return b if tall else a
    mary=load(BASE.parent/'mary/mary.json')['rigs'][0]
    actors,rigs,sounds=s['actors'],s['rigs'],s['audio']['sounds']
    # The first cut keeps its original pack. Apply the current shared hair physics
    # once at the rig, not per action, and inherit them in both the close studies.
    rigs.extend([dict(id='performer',extends='mary',locks=mary['locks'],springs=mary['springs']),
                 director(),speaking_mary(),gestures(mary),radiograph(mary)])
    for r in rigs:
        if r.get('extends')=='mary' and r['id']!='performer':r['extends']='performer'
    s['layers'][0]['space']='screen'
    s['layers'].insert(-1,dict(id='readout',space='screen'))
    s['assets'] += [dict(id=p.stem,type='image',path='studio-art/'+p.name) for p in sorted((BASE/'studio-art').glob('*.png'))]
    s['assets'] += [dict(id='poster',type='font',path='lib:poster')]
    judge=next(a for a in actors if a['id']=='critic')['keys']
    def actor(name,model,a,b,keys,layer='players',**extra):
        timed=[k(0,visible=False),k(a,visible=True),*keys]
        if b<DURATION:timed.append(k(b,visible=False))
        result=dict(id=name,rig=model,layer=layer,keys=sorted(timed,key=lambda p:p['t']),**extra)
        actors.append(result)
        return result
    def prop(name,art,a,b,keys,layer='players',**extra):
        rigs.append(rig(name,art))
        return actor(name,name,a,b,keys,layer,**extra)
    def image(name,asset,a,b,keys,layer='players',pivot=(.5,.5)):
        return prop(name,sprite(asset,px=pivot[0],py=pivot[1]),a,b,keys,layer)
    def words(name,text,a,b,x,y,size,color=INK,font='sans',align='center',layer='type',keys=None):
        glyphs=dict(type='text',text=text,asset=font,size=size,align=align,fill=solid(color))
        return prop(name,glyphs,a,b,keys or [k(a,x,y)],layer)
    def draw(name,d,a,b,x,y,length=16,width=7,color=RED,layer='annotation'):
        return prop(name,stroke(d,width,color),a,b,[k(a,x,y,slots=dict(s=dict(trim=dict(to=0)))),
                k(a+length,slots=dict(s=dict(trim=dict(to=1))))],layer)
    def sound(name,t,vol=.32,pitch=0,**extra):
        sounds.append(dict(type=name,start=t,volume=vol,pitch=pitch,seed=len(sounds)+1,**extra))
    def chord(t,pitches,length=15,voice='pluck',strength=.5):
        s['audio']['music']['notes'].extend(dict(t=t,note=p,length=length,instrument=voice,velocity=strength) for p in pitches.split())
    def reaction(a,b,x,y,scale,tilt=0,blink=13):
        judge.extend([k(a,x,y,scale,rotation=tilt,visible=True,ease='out',slots=dict(eyes=dict(attachment='right'))),
                      k(a+blink,slots=dict(eyes=dict(attachment='shut'))),k(a+blink+4,slots=dict(eyes=dict(attachment=''))),
                      k(b-1,x+8,y-8,scale*1.05,rotation=tilt+3,ease='hold'),k(b,visible=False)])
    camera={}
    def zoom(a,b,x,y,factor,initial=None):
        x0,y0,z0=initial or (cx,cy,1)
        camera[a]=k(a,x0,y0,zoom=z0,ease='inout')
        camera[b-1]=k(b-1,x,y,zoom=factor,ease='hold')
        camera[b]=k(b,cx,cy,zoom=1,ease='hold')
    def remnant(name,asset,a,b,x,y,scale,angle=0):
        image(name,asset,a,b,[k(a,x,y,scale,rotation=angle),k(b-1,x-53,y+17,scale*1.035,rotation=angle-2)],'mid')
    # The drop acquires a meaning. The code under it really is from bm.pose.
    reaction(558,697,at(430,595),cy+at(30,241),at(2.42,2.06),-5,32)
    tx,ty=at(1307,cx),cy-at(50,405)
    words('written','Written in',558,697,tx,ty-114,at(106,96),INK,'serif')
    words('bloodtype','Blood',558,697,tx,ty+102,at(255,238),RED,'serif',keys=[k(558,tx,ty+139,.76,ease='back'),k(571,tx,ty+102,1)])
    draw('underline','M-305 0Q-132 -17 302 7',580,697,tx,ty+145,14,8,RED)
    sound('cloth',580,.32,7)
    code_x=cx-at(788,482)
    code_y=cy-at(213,369)
    words('filename','engine/pose.blood',697,765,code_x,code_y-85,at(58,48),RED,'sans','left')
    y=code_y
    for i,line in enumerate(code):
        segments=[line]
        if tall and len(line)>38:
            split=line.rfind(' ',0,37)
            segments=[line[:split], '    '+line[split+1:]]
        for j,text in enumerate(segments):
            a=697+3*i+j
            words(f'source{i}_{j}',text,a,765,code_x,y,at(46,44),RED if 'let r' in text else INK,'sans','left',
                  keys=[k(a,code_x,y+18,.98,ease='out'),k(a+6,code_x,y,1)])
            y+=at(84,72)
        sound('type',697+3*i,.16,3)
    image('period','bead',721,777,[k(721,code_x+319,code_y+185,.09,ease='in'),k(745,cx,cy,.85),k(760,cx,cy,23),k(776,cx,cy,.02)],'lens')
    sound('whoosh',740,.48,2)
    # A to-do list with precisely one item. The horse tears out of the tick.
    remnant('marginPen','pencil',558,765,w-93,h-174,1.58,-13)
    remnant('inkpot','bottle',765,882,51,cy+289,1.17,-12)
    words('todohead','To do',765,847,cx,cy-at(166,310),at(127,116),INK,'serif',layer='back')
    words('task','Try Blood',765,847,cx+76,cy+6,at(124,120),layer='back')
    draw('box','M0 0v-93h93v93H0',765,847,cx-368,cy,9,6,INK,'back')
    draw('checkmark','M15 -48l27 29Q100 -118 139 -128',789,847,cx-368,cy,9,14,RED,'back')
    sound('click',798,.45,4)
    actor('runaway','ink',799,882,[k(799,cx-311,cy-68,.025,rotation=-34,ease='out'),k(821,cx-202,cy-52,at(.54,.46),rotation=-10),
          k(858,cx+116,cy+68,at(1.03,.89),rotation=3,ease='in'),k(881,cx+w,cy-152,1.72,rotation=-8)],'lens',play=[dict(clip='stride',start=799,speed=1.12)])
    for i,n in enumerate('D4 F4 A4 D5 E5 F5 A5'.split()):
        chord(800+10*i,n,13,'pluck',.64);sound('click',806+i*10,.33,-13)
    sound('whoosh',861,.7,-6)
    # Live X-ray. The paper picture lifts away; under it the pencil skin,
    # registered atlas pieces and bone/limit overlay share the same moving rig.
    a,b=882,1153
    floor=cy+at(350,444)
    x0=cx-at(614,246)
    speed=at(3.07,1.92)
    def walk_x(t):return x0+speed*(t-a)
    size=at(1.13,1.51)
    original={sl['id']:dict(opacity=.22) for sl in mary['slots']}
    diagram=next(r['slots'] for r in rigs if r['id']=='radiograph')
    hidden={sl['id']:dict(opacity=0) for sl in diagram}
    exposed={sl['id']:dict(opacity=1) for sl in diagram}
    keys=[k(a,x0,floor,size,skins=['sketch'],slots=hidden),k(926,slots=hidden),k(943,skins=[],slots={**exposed,**original}),
          k(1021,slots=original),k(1040,slots={**{n:dict(opacity=.75) for n in original},**{n:dict(opacity=1 if 'tail_' in n or 'end_' in n else .27) for n in exposed}}),
          k(1091,slots=exposed),k(1125,slots={n:dict(opacity=.14) for n in original})]
    moving=[dict(type='move',to=walk_x(b),start=a,duration=b-a,style='walk')]
    actor('xray','radiograph',a,b,keys,actions=moving,ahead=0,guard=False)
    image('walkshade','shade',a,b,[k(a,x0,floor+8,.65),k(b-1,walk_x(b),floor+8,.65)],'mid')
    draw('baseline',f'M0 0H{w}',882,b,0,floor,18,4,'#957658','mid')
    # The page and its illustrated Mary come up together, pivoting at her heel.
    front=[k(a,x0,floor,size,rotation=0,pose='@walk'),k(901,walk_x(901),floor,rotation=0,opacity=1,ease='in'),
           k(923,walk_x(923)-177,floor-304,rotation=-48,opacity=0)]
    actor('lift','performer',a,924,front,'foreground',guard=False)
    image('pinch','glove',882,926,[k(882,-104,cy-215,1.35,rotation=4,ease='out'),k(901,walk_x(901)-26,floor-473*size,1.42,rotation=0,ease='in'),
            k(925,walk_x(925)-695,floor-703*size,1.41,rotation=-11)],'lens',(.94,.41))
    sound('cloth',903,.48,3,length=20)
    for i,sl in enumerate(mary['slots']):
        angle=i*2.4
        dx,dy=at(371,268)*math.cos(angle),at(175,274)*math.sin(angle)
        image('layer'+str(i),sl['shape']['asset'],913,960,[k(913,walk_x(913),floor,.431*size,opacity=0,rotation=0,ease='out'),
            k(928,walk_x(928)+dx,floor+dy,.431*size,opacity=.94,rotation=(i-4)*4,ease='inout'),
            k(943,walk_x(943)+dx,floor+dy,.431*size,opacity=1,rotation=(i-4)*4,ease='inout'),k(959,walk_x(959),floor,.431*size,rotation=0,opacity=0)],
            'foreground',(495/1024,1505/1536))
    tx=at(1433,cx);ty=cy-at(216,662)
    words('riglabel','bm rig',882,963,tx,ty,at(126,96),INK,'serif')
    words('joints',f'{len(mary["bones"])} bones',916,963,tx,ty+103,at(76,61),RED)
    words('lock','Foot IK',963,1036,tx,ty,at(97,82),INK,'serif')
    words('jointlimit','Knee limit: 150°',963,1036,tx,ty+93,at(69,58),RED)
    draw('trace','M-164 0Q-90 -9 151 1',969,1036,tx,ty+130,19,4)
    words('springlabel','Springs',1036,1100,at(1460,cx),ty,at(106,86),INK,'serif')
    words('springparts','Ponytail + scarf',1036,1100,at(1460,cx),ty+88,at(65,54),RED)
    reaction(1036,1152,at(223,162),cy+at(210,468),at(1.28,1.16),-7,22)
    reaction(1153,1200,cx+109,cy+156,at(4.2,3.54),-4,8)
    zoom(1090,1152,walk_x(1144),floor-size*343,at(1.26,1.15))
    for i,n in enumerate('A4 E4 B4 D5 C5 G4 B4 G4 A4 D5 E5 A5'.split()):
        chord(892+17*i,n,20,'bell',.37)
    chord(1111,'A2 E3 C4',37,'pad',.58)
    # Audition: time enough for a readable silhouette, not a slideshow of thumbnails.
    # Each displayed fragment is serialized from the action or pose that drives it.
    def label(kind):
        if kind.startswith('@'):
            assert kind[1:] in poses
            return json.dumps(dict(pose=kind))[1:-1]
        if kind=='sneak': return '"style": "sneak"'
        assert kind in actions
        return json.dumps(dict(type=kind))
    def perform(name,kind,a,b,x,y,scale,wall=False):
        model='gesture' if kind in ('punch','kick','wave') else 'performer'
        keys=[k(a,x,y,scale)]
        attrs=dict(ahead=0,guard=False)
        if kind.startswith('@'):
            keys[0].update(pose=kind,ease='out')
            if wall:
                keys[0].update(rotation=0,ease='inout')
                keys += [k(a+8,y=y-27,scale=scale*1.06,rotation=-3,ease='inout'),
                         k(a+16,y=y+4,scale=scale*.99,rotation=1,ease='out'),k(b-1,y=y,scale=scale,rotation=0)]
            else:
                keys.append(k(b-1,scale=scale*1.04,rotation=-2))
        else:
            act=dict(type=kind,start=a,duration=b-a)
            if kind=='sneak':
                travel=at(392,357)*scale
                keys[0]['x']-=travel*.45
                act.update(type='move',style='sneak',to=x+travel*.55,duration=b-a+5)
            if kind=='laugh':act['intensity']=.76
            if kind in ('punch','kick'):
                act.update(stop=6,duration=b-a-6)
                # Hit stop delays all subsequent keys of that actor, including its exit.
            if kind=='jump': act['height']=95*scale
            if kind=='wave': keys[0]['slots']=dict(grip_l=dict(attachment='palm'),grip_r=dict(attachment='palm'))
            attrs['actions']=[act]
        actor(name,model,a,b-(6 if kind in ('punch','kick') else 0),keys,'players',**attrs)
        if wall:return
        if name!='sadCue':
            zoom(a,b,cx-at(45,0),cy+at(9,8),at(1.075,1.045))
        if kind=='punch':
            # Staggered paper bricks, with the crack travelling out from the fist.
            for j in range(7):
                x0=x+274*scale; y0=y-(112+j*76)*scale
                hit=a+10+abs(4-j)
                tile=shape('M-2 -48L120 -45L127 43L0 47Z',['#b74933','#dc7b57','#b9563c'][j%3])
                prop('brick'+str(j),tile,a,b,[k(a,x0,y0,scale*.78,rotation=0),k(hit,x0,y0,rotation=0,ease='out'),
                    k(b-1,x0+(358-abs(4-j)*51)*scale,y0+(3-j)*108*scale,.51,rotation=86-43*j,opacity=0)],'back')
            sound('hit',a+10,.46,-7)
        if kind=='@hero':
            image('crest','ridge_1',a,b,[k(a,x,y+128,1.5),k(b-1,x-82,y+123,1.55)],'back')
            for j in range(4):
                draw('air'+str(j),'M0 14q210 -63 532 -14',a+j*3,b,x-538,y-(320+68*j)*scale,10,5,'#b19777','back')
        if kind=='kick':
            seat_x=x+at(388,288)*scale
            image('kicked','chair',a,b,[k(a,seat_x,y-231*scale,.54*scale,rotation=-3,ease='hold'),
                k(a+7,seat_x,y-231*scale,rotation=-3,ease='out'),
                k(a+14,seat_x+104,y-574*scale,.53*scale,rotation=86),
                k(b-1,seat_x+341,y-738*scale,.49*scale,rotation=142)],'back')
            sound('hit',a+7,.59,2)
        if kind=='@bow':
            image('wing','curtain',a,b,[k(a,-16,0,at(1.64,2.3),rotation=-7),k(b-1,109,0,at(1.64,2.3),rotation=2)],'back',(.5,0))
        if kind=='@salute':
            image('banner','flag',a,b,[k(a,x-181*scale,y,1.14*scale,rotation=-7,ease='out'),k(b-1,x-158*scale,y,1.14*scale,rotation=1)],'back',(.91,1))
        if kind=='wave':
            image('helloHouse','house_1',a,b,[k(a,x-219*scale,y,1.2*scale),k(b-1,x-240*scale,y,1.31*scale)],'mid',(.5,1))
        if kind=='jump':
            image('fence','house_0',a,b,[k(a,x+433,y,.76*scale),k(b-1,x-455,y,.76*scale)],'back',(.5,1))
        if kind in ('@dance','laugh','cry'):
            image(name+'Bough','tree_4',a,b,[k(a,x-222*scale,y,1.44*scale,rotation=-6),k(b-1,x-201*scale,y,1.5*scale,rotation=7)],'back',(.5,1))
        if kind=='sneak':
            prop('moonlight',shape(f'M0 0H{w}V{h}H0Z','#182b39'),a,b,[k(a)],'far')
            prop('moon',shape(oval(0,0,164,164),'#fff1d6'),a,b,[k(a,x-96,cy-257),k(b-1,x-116,cy-266)],'mid')
            for j in range(3):
                image('nightfall'+str(j),'ridge_1',a,b,[k(a,cx+(j-1)*1134,y+at(74,-33),1.14),k(b-1,cx+(j-1)*1134-167,y+at(74,-33),1.14)],'back')
        if kind=='sit':
            image('seat','stool',a,b,[k(a,x-430,y,.51*scale,ease='out'),k(a+9,x-87*scale,y,.51*scale)],'back',(.5,1))
        image(name+'Shadow','shade',a,b,[k(a,x,y,.57*scale)],'back')
        xx,yy=at(1459,cx),cy+at(329 if kind=='kick' else 40,615)
        tone=BONE if kind=='sneak' else INK
        words(name+'Code',label(kind),a,b,xx,yy,at(72,74),tone)
        words(name+'Form','POSE' if kind.startswith('@') else 'ACTION',a,b,xx,yy-107,at(64,68),
              '#f79a72' if kind=='sneak' else RED,'poster')
        draw(name+'Rule','M-211 0Q-50 -11 200 4',a,b,xx,yy+42,8,4,'#ee7555')
    audition=['punch','@hero','sneak','kick','sit','wave','@bow','jump','@salute','@dance','laugh']
    starts=[1200,1231,1262,1293,1317,1341,1365,1389,1413,1437,1461,1485]
    for i,(a,b,kind) in enumerate(zip(starts,starts[1:],audition)):
        size=at(1.31,1.72) if kind!='jump' else at(1.08,1.43)
        perform('act'+str(i),kind,a,b,at(596,cx-66),cy+at(386,390),size)
        gain=.35 if kind=='sneak' else 1
        chord(a,'D3 A3' if i%2==0 else 'A2 E3',21,'bass',.52*gain)
        chord(a+3,'D4 F4 A4 C5 E5 F5 A5 D5 A4 C5 E5'.split()[i],14,'pluck',.72*gain)
        chord(a+12,'tom',8,'drum',.46*gain)
        if i!=2:sound('cloth' if i%2 else 'click',a,.23,2)
    # This wall is live. All the poses and spring evaluations run together.
    mosaic=['@triumph','@hero','@bow','@dance','@crouch','@facepalm','@wave',
            '@sit_floor','@think','@star','@salute','@kneel','@point','@cower','@run','@ready']
    cols=4 if tall else 8
    cell=at(225,249)
    for i,kind in enumerate(mosaic):
        x=cx+(i%cols-(cols-1)/2)*cell
        y=cy+at(-51,-379)+i//cols*at(363,322)
        perform('wall'+str(i),kind,1485+2*(i%cols)+i//cols,1526,x,y,at(.476,.447),True)
    for i,txt in enumerate([f'{len(actions)} action types',f'{len(poses)} library poses']):
        words('count'+str(i),txt,1485,1526,cx+at((2*i-1)*413,0),cy+at(443,712+i*78),at(83,76),INK if i else RED,'serif')
    chord(1485,'D3 A3 D4 F4 A4',29,'bell',.54)
    perform('sadCue','cry',1526,1557,at(559,cx),cy+at(360,418),at(1.26,1.72))
    remnant('direction','pencil',1526,1557,w-61,cy-286,1.29,-14)
    image('worried','sob0',1557,1572,[k(1557,cx-80,h+132,at(1.05,1.23),rotation=-6,ease='out'),
           k(1571,cx-23,h+115,at(1.12,1.31),rotation=1)],'players',(.45,1))
    image('weep','sob1',1572,1638,[k(1572,cx-9,h+138,at(1.14,1.34),rotation=1,ease='out'),
           k(1582,cx-85,h+174,at(1.27,1.64),rotation=-4),k(1610,cx-108,h+126,at(1.21,1.55),rotation=1),
           k(1637,cx-165,h+210,at(1.24,1.65),rotation=-4)],'players',(.45,1))
    s['effects'].append(dict(id='flood',start=1578,duration=60,layer='foreground',target=dict(x=0,y=0),
         kind=dict(type='liquid',fill=solid('#426a7cf3'),smoothing=.64,surface=dict(y=h+29,to=cy+at(46,123),duration=29,ease='out',
              waves=[dict(height=27,length=583,speed=6),dict(height=13,length=251,speed=-4)]))))
    chord(1558,'F3 A3 C4',19,'pad',.62);sound('pop',1573,.4,6);sound('wind',1577,.4,3,length=23)
    # Pause after "Too sad." No sting on the cut. Then give her one line.
    speaker=[k(1638,at(25,-633),cy-at(523,549),at(1.76,2.42),slots=dict(face=dict(attachment='e_blink')),bones=dict(head=dict(angle=2)),ease='inout'),
             k(1643,slots=dict(face=dict(attachment='m_rest'))),k(1654,bones=dict(head=dict(angle=-7),hair=dict(angle=5))),
             k(1662,slots=dict(face=dict(attachment='e_wide'))),k(1671,bones=dict(head=dict(angle=1),hair=dict(angle=-2))),
             k(1680,slots=dict(face=dict(attachment='e_blink'))),k(1684,slots=dict(face=dict(attachment='e_angry')))]
    actor('speaker','speaking',1638,1693,speaker)
    reaction(1638,1692,at(1592,771),cy+at(31,-622),at(1.63,.96),5,30)
    zoom(1638,1692,cx,cy,1.07)
    words('opinion','His opinion of the film',1693,1750,cx,cy-at(308,446),at(104,87),INK,'serif')
    gx=cx-at(631,383);gy=cy-at(207,211)
    width=at(1260,766)
    draw('axis',f'M0 0V460H{width}',1693,1750,gx,gy,8,6,'#88735c')
    line=f'M0 33L{width*.19} 96L{width*.34} 75L{width*.49} 241L{width*.69} 193L{width} 421'
    draw('opinionLine',line,1697,1750,gx,gy,23,15,RED)
    image('opinionPoint','bead',1719,1750,[k(1719,gx+width,gy+421,.02,ease='back'),k(1727,gx+width,gy+421,.49)],'lens')
    words('opinionBefore','Opening',1693,1750,gx,gy+552,at(59,61),INK,align='left')
    words('opinionAfter','Now',1693,1750,gx+width,gy+552,at(59,61),INK,align='right')
    sound('cloth',1697,.35,-2,length=23);sound('pop',1720,.26,-6)
    # Light the same shot twice. The actor's look is the only artistic change.
    ball=dict(type='solid',form=dict(type='box',width=183,height=183,depth=183),fill=solid(RED),front=solid('#ffdf9c'),shine=.34)
    rigs.append(rig('block',ball))
    for i,style in enumerate(['paper','night']):
        a,b=1750+51*i,1801+51*i
        s['layers'].insert(5,dict(id=style+'Scene',look=dict(style=style,volume=.33,shadow=.64,rim=1.35)))
        plane=style+'Scene'
        image('vista'+str(i),'town_back',a,b,[k(a,cx,cy+at(287,267),2),k(b-1,cx-72,cy+at(287,267),2)],plane,(.5,1))
        image('terrace'+str(i),'ridge_0',a,b,[k(a,cx,cy+at(343,337),1.78)],plane,(.5,1))
        actor('pony'+str(i),'ink',a,b,[k(a,at(967,549),cy-92,.24,rotation=-14),k(b-1,at(1530,858),cy-126,.38,rotation=-3)],
              plane,play=[dict(clip='stride',start=a)])
        point=k(a,at(510,303),cy+at(222,226),at(1.01,.92),pose='@point')
        actor('trainer'+str(i),'performer',a,b,[point],plane)
        # Same soft front light on her face in both looks, registered to her head mesh.
        face={sl['id']:dict(opacity=.53 if sl['id']=='head' else 0) for sl in mary['slots']}
        actor('keylight'+str(i),'performer',a,b,[dict(point,slots=face)])
        actor('box'+str(i),'block',a,b,[k(a,at(827,521),cy-89,.61,bones=dict(o=dict(yaw=-15,pitch=12)),ease='in'),
              k(a+26,at(1317,775),cy+191,.9,bones=dict(o=dict(yaw=88,pitch=135)),ease='out'),
              k(b-1,at(1655,944),cy+68,.65,bones=dict(o=dict(yaw=150,pitch=219)))],plane)
        words(style+'Look','"style": "'+style+'"',a,b,cx,cy+at(376,534),at(69,85),INK)
        sound('pop',a+26,.39,-7)
        chord(a,'F3 A3 D4' if not i else 'F3 Ab3 D4',36,'pad',.6)
    # A reproducible failure. Track the measured point, not the apparent centre
    # of a boot. Keep the test scene unscaled when placing it into the shot.
    first=1852
    badkeys=[after(p,first) for p in slip['actors'][0]['keys']]
    actor('slide','mary',first,1941,badkeys)
    zoom(first,1941,at(745,547),at(546,749),at(2.07,1.95),initial=(at(745,547),at(546,749),at(1.91,1.8)))
    words('diagnose','bm critique slip.json --full',first,1941,at(1429,cx),cy-at(205,630),at(53,57),INK,layer='readout')
    note=error['message'].replace('`','').replace(' (','\n(').replace(' while','\nwhile')
    for i,text in enumerate(note.splitlines()):
        words('fault'+str(i),text,1873+i*3,1941,at(1438,cx),cy-at(62,-309)+i*at(98,87),at(64,70),RED if i==0 else INK,'serif',layer='readout')
    tipkeys=[k(first+t,f['x'],f['y']+22) for t,f in enumerate(foot) if t>=18 and t%2==0]
    prop('circle',stroke(oval(30,0,65,49),5,RED),first+18,1941,tipkeys,'lens')
    draw('slipDistance',f'M0 0h{error["value"]}',1872,1941,foot[18]['x'],706,23,4)
    sound('type',1873,.32);sound('click',1896,.38,-3)
    reaction(1941,1993,cx+at(40,87),cy+129,at(3.38,3.06),4,26)
    # A line of type releases its voice, notes and foley.
    words('command','bm render studio.json -o studio.mp4',1993,2085,cx,cy-at(206,431),at(74,51),INK)
    for i,name in enumerate(('VOICE','FOLEY','SCORE')):
        a=1999+i*12
        x=cx+at((i-1)*478,0);y=cy+at(113,(i-1)*211)
        text=dict(type='solid',form=dict(type='prism',text=name,asset='poster',size=at(154,172),depth=29),
                  fill=solid('#833d2b'),front=solid(RED if i!=1 else INK),shine=.15)
        prop('sound'+str(i),text,a,2085,[k(a,x,y,.7,bones=dict(o=dict(pitch=87)),ease='back'),
                k(a+18,x,y,1,bones=dict(o=dict(pitch=-5,yaw=-6))),k(2084,x,y,1,bones=dict(o=dict(pitch=3,yaw=6)))])
        chord(a,'D4 F4 A4'.split()[i],21,'bell',.43)
    reaction(2085,2142,at(476,301),cy+at(83,-331),at(1.99,1.31),-4,32)
    image('listening','smile',2085,2142,[k(2085,at(1500,696),h+160,at(.96,1.16),flip_x=True,rotation=4,ease='out'),
        k(2110,at(1425,718),h+57,at(1.,1.24),rotation=-3),k(2141,at(1434,732),h+68,rotation=0)],'mid',(.5,1))
    # The title is its own caption. The credit is visible long enough to read.
    words('tag','Animation for AI agents.',2692,DURATION,cx,cy+at(110,76),at(73,72))
    words('writtenIn','Written in Blood.',2721,DURATION,cx,cy+at(196,165),at(75,77),RED,'serif')
    words('notes','He has notes.',2750,DURATION,cx,cy+at(276,260),at(62,69),INK,'serif')
    words('url','bloodymary.dev',2767,DURATION,cx,cy+at(359,423),at(67,72))
    words('voices','Voices by Vois Studio',2714,DURATION,cx,cy+at(457,631),at(47,52),'#684939')
    judge.sort(key=lambda p:p['t'])
    s['camera']['keys']=[camera[t] for t in sorted(camera)]
    edit_index=next(i for i,a in enumerate(actors) if a['id']=='stampede')
    add_captions(s,tall)
    return s,edit_index


def add_captions(s,tall):
    w,h=s['canvas']['width'],s['canvas']['height']
    for line in s['lines']:
        cue=line['id']
        if cue in ('brand','job','built'): continue
        txt=line['text']
        rows=[txt]
        if tall and len(txt)>27:
            split=min((i for i,ch in enumerate(txt) if ch==' '),key=lambda i:abs(i-len(txt)/2))
            rows=[txt[:split],txt[split+1:]]
        txt='\n'.join(rows)
        longest=max(map(len,rows))
        size=min(64 if tall else 57,int(w*1.58/longest))
        y=h-(203 if tall else 73)-(len(rows)-1)*size
        strip=sprite('strip',px=.5,py=.5)
        strip.update(scale_x=(size*(longest*.535+3.5))/1440,scale_y=.94+.61*(len(rows)-1))
        text=dict(type='text',asset='sans',text=txt,size=size,align='center',fill=solid(INK))
        for prefix,art,offset in [('slip_',strip,size*(.55*(len(rows)-1)-.36)),('sub_',text,0)]:
            name=prefix+cue
            s['rigs'].append(rig(name,art))
            s['actors'].append(dict(id=name,rig=name,layer='caption',keys=[k(0,visible=False),
                   k(cue,w//2,y+offset,visible=True),k(cue+'.end',visible=False)]))


if __name__=='__main__':
    data=evidence()
    wide,index=studio(False,data)
    save('studio.json',wide)
    save('studio-x.json',trailer(wide))
    wide['actors'][index]['repeat']['count']=1
    save('studio-one.json',wide)
    save('studio.patch.json',[dict(op='replace',path=f'/actors/{index}/repeat/count',value=HERD)])
    save('studio-phone.json',studio(True,data)[0])
