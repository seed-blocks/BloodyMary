"""Write the picture, the review copy and the one-number patch. Run with Python 3."""
import json
import math
from copy import deepcopy
from pathlib import Path
from random import Random

from ink import sprite, slot, solid, shape, gallop, wonder, critic
from voice import VOICE, LINES, DURATION

BASE = Path(__file__).resolve().parent
PAPER = BASE.parent / 'site/art'
INK, RED, BONE = '#142324', '#cf3023', '#fcebd4'
HERD = 12


def load(path):
    return json.loads(path.read_text())


def save(name, data):
    (BASE/name).write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')


def k(t, x=None, y=None, scale=None, **kw):
    return {a:b for a,b in dict(t=t, x=x, y=y, scale=scale, **kw).items() if b is not None}


def between(start, end, keys):
    keys = deepcopy(keys)
    if start:
        keys[:0] = [k(0,visible=False), k(start,visible=True)]
    if end != DURATION:
        keys.append(k(end,visible=False))
    return keys if isinstance(start,str) else sorted(keys,key=lambda p:p['t'])


def rig(name, art):
    return dict(id=name,bones=[dict(id='o')],slots=[slot('s',art)])


def stroke(d, width, color):
    return dict(type='shape',parts=[dict(d=d,stroke=solid(color),stroke_width=width,cap='round',join='round')])


def oval(x,y,r,h):
    return f'M{x-r} {y}a{r} {h} 0 1 1 {2*r} 0a{r} {h} 0 1 1 {-2*r} 0Z'


def wire():
    p = [(x,y,z) for x in (-75,75) for y in (-75,75) for z in (-75,75)]
    bones, slots = [dict(id='o')], []
    for i,a in enumerate(p):
        for b in p[:i]:
            if math.dist(a,b) != 150:
                continue
            name=f'edge{len(slots)}'
            bones.append(dict(id=name,parent='o',x=a[0],y=a[1],z=a[2],length=150,
                              angle=180 if a[0]!=b[0] else -90 if a[1]!=b[1] else 0,
                              yaw=90 if a[2]!=b[2] else 0))
            slots.append(slot(name,dict(type='capsule',width=2.3,cap='round',color=INK),name))
    return dict(id='wire',bones=bones,slots=slots,perspective=dict(strength=1,distance=700))


def film(tall):
    w,h = (1080,1920) if tall else (1920,1080)
    cx,cy=w//2,h//2
    def at(wide,phone): return phone if tall else wide
    random=Random(80)
    mary=load(BASE.parent/'mary/mary.json')
    logo=load(BASE.parent/'logo.json')
    assets=[dict(id=f,type='font',path='lib:'+f) for f in ('sans','serif')]
    assets += [dict(a,path='../mary/'+a['path']) for a in mary['assets']]
    background='deckle_'+at('wide','tall')
    assets += [dict(id=f.stem,type='image',path='art/'+f.name) for f in sorted((BASE/'art').glob('*.png'))]
    assets.append(dict(id=background,type='image',path=f'art/{background}.jpg'))
    sizes=load(PAPER/'sizes.json')
    rigs=[]
    actors,fx,sounds=[],[],[]
    shared=set()
    layers=['sheet','far','mid','back','sketch','players','foreground','lens','type','annotation','caption']
    lines=[dict(line,actor='critic') if 'voice' in line else line for line in LINES]

    def actor(name, model, layer, start, end, keys, **kw):
        a=dict(id=name,rig=model,layer=layer,keys=between(start,end,keys),**kw)
        actors.append(a)
        return a

    def single(name, art, layer, start, end, keys, **kw):
        rigs.append(rig(name,art))
        return actor(name,name,layer,start,end,keys,**kw)

    def image(name, asset, layer, start, end, keys, pivot=(.5,.5), **kw):
        if asset in sizes: shared.add(asset)
        return single(name,sprite(asset,px=pivot[0],py=pivot[1]),layer,start,end,keys,**kw)

    def words(name, text, x, y, size, start, end, color=INK, font='sans', align='center', layer='type', **style):
        art=dict(type='text',asset=font,text=text,size=size,align=align,fill=solid(color),**style)
        return single(name,art,layer,start,end,[k(start,x,y)])

    def sound(name,t,vol=.55,pitch=0,pan=0,**kw):
        sounds.append(dict(type=name,start=t,volume=vol,pitch=pitch,pan=pan,seed=len(sounds)+21,**kw))

    def shadow(name,start,end,layer,blur=13,depth=14,opacity=.28):
        fx.append(dict(id=f'shade_{name}_{start}',layer=layer,start=start,duration=end-start,target=dict(actor=name),
                       kind=dict(type='filter',filter=dict(type='shadow',color='#582708',
                                                           radius=blur,offset_x=depth,offset_y=depth,opacity=opacity))))

    def horse(name,start,end,keys,speed=1,layer='players',**kw):
        return actor(name,'ink',layer,start,end,keys,play=[dict(clip='stride',start=start,speed=speed)],**kw)

    def dust(name,start,end,x,y,scale):
        spots=''.join(oval(random.randrange(-480,480),random.randrange(-180,180),random.randrange(4,17),random.randrange(3,10)) for _ in range(17))
        single(name,shape(spots,RED+'b5'),'back',start,end,[k(start,x,y,.03,rotation=8,ease='out'),k(start+13,x-85,y-25,scale,rotation=-16,opacity=1),k(end-1,x-282,y+78,scale*1.3,opacity=0)])

    def town(id,start,end,floor,travel,fold=False):
        def paper(i,art,x,y,s,z,depth,delay):
            last=start+delay+21
            keys=[k(start,x,y,s)]
            if travel: keys.append(k(end-1,x-travel*depth))
            if fold:
                keys[0]['opacity']=0
                keys += [k(start+delay,bones=dict(o=dict(pitch=88)),ease='inout',opacity=0),
                         k(start+delay+5,opacity=1),k(last-5,bones=dict(o=dict(pitch=-8)),ease='inout'),k(last,bones=dict(o=dict(pitch=0)))]
            if id=='valley' and i.isdigit():
                t=start+25+int(i)*8
                tree=art.startswith('tree')
                for j in range(3):
                    t0=t+j*42
                    keys += [k(t0,y=y,rotation=0,ease='out'),k(t0+6,y=y-(3 if tree else 31),rotation=-19 if tree else 4,ease='in'),
                             k(t0+15,y=y,rotation=5 if tree else -2,ease='out'),k(t0+24,y=y,rotation=0)]
            image(id+i,art,z,start,end,keys,(.5,1))
        paper('arches','town_back',cx+230,floor-110,at(1.98,1.7),'far',.16,2)
        for i in range(13):
            house=i%3!=1
            model=f'house_{(i*3)%4}' if house else f'tree_{i%7}'
            x=cx-1100+i*218
            y=floor+random.randrange(-95,-38)
            s=random.randrange(69,128)/100
            plane='mid'
            if id=='valley' and i in (1,3,6,7,10):
                plane='foreground'
                model={1:'tree_1',3:'house_3',6:'tree_1',7:'house_2',10:'house_3'}[i]
                s=at(1.51,2.24)
                y=floor+52
            paper(str(i),model,x,y,s,plane,.47,9+3*i)
        for i in range(3):
            paper(f'r{i}','ridge_'+str(i%2),cx-1350+1420*i,floor+58,1.35,'mid',.69,4+i)
        if id=='valley':
            for i in range(3):
                paper(f'hill{i}','ridge_1',cx-1300+i*1480,floor+206,1.58,'foreground',.72,0)

    # Cold open: start inside the action. The pencil is the critic's brake.
    image('paper',background,'sheet',0,1290,[k(0,cx,cy)])
    horse('rush',0,46,[k(0,cx-410,cy+120,1.4,rotation=-11,ease='out'),k(26,cx-90,cy-46,at(.91,.62),rotation=-4),k(45,cx+125,cy-80,at(.98,.67),rotation=-7)],1.3)
    for i in range(3): dust(f'fleck{i}',i*8,40+i*2,260,cy+40*i,.8)
    sound('whoosh',0,.7,-8);sound('hit',43,.9,-6)
    for i in range(3):sound('click',i*8+1,.29,-17,pan=-.6+i*.36)
    image('brake','pencil','lens',35,46,[k(35,w+130,-160,3.5,rotation=-2,ease='in'),k(44,cx+415,cy+190,3.5,rotation=-11)],(.03,1))

    # Reuse the same speaking actor in all three review shots. Eyes lead every turn.
    shared.update(['eyes_shut','eyes_right'])
    judge=[]
    def glance(t,a):return k(t,slots=dict(eyes=dict(attachment=a)))
    for i,(a,b,s,x,y) in enumerate([(46,99,at(3.67,3.27),cx+173,cy+101),
                                   (637,798,at(1.78,1.89),at(567,413),cy-at(134,464)),
                                   (1195,1290,at(6.32,4.53),cx+58,cy+174)]):
        angle=[-4,1,-3][i]
        judge += [k(a,x,y,s,visible=True,rotation=angle,ease='inout'), k(b-1,x+8,y+8,s*1.046,rotation=angle+2,ease='hold'), k(b,visible=False)]
        judge += [glance(a,'right'),glance(a+18,'shut'),glance(a+22,''),glance(b-16,'right')]
        if i==1:
            judge += [glance(715,'right'),glance(751,'shut'),glance(755,'')]
            image('expectation','smile','mid',637,798,[k(637,at(1470,878),h+55,at(.97,1.29),flip_x=True,rotation=-5,ease='out'),
                  k(681,at(1507,789),h+69,rotation=4,ease='inout'),k(745,at(1482,839),h+44,rotation=0,ease='inout'),k(797,at(1428,785),h+68,rotation=6)],(.5,1))
            image('contact','shade','back',a,b,[k(a,x-66*s,y+242*s,s*.61)])
        px,py=x-179*s,y+245*s
        keys=[k(a,px,py,.85*s,rotation=-angle,ease='inout')]
        if i<2:
            for t in ([77] if i==0 else [646,657,730]):
                keys += [k(t-5,y=py),k(t-2,y=py-32,rotation=-angle+3,ease='in'),k(t,y=py,rotation=-angle,ease='out')]
                sound('click',t,.38,-4)
        keys.append(k(b-1,px-2,py+10,.884*s,rotation=-angle))
        image('prop'+str(i),'pencil','back',a,b,keys,(.03,1))
    actor('critic','judge','players',0,DURATION,[k(0,visible=False),*judge])
    shadow('critic',46,99,'players')
    shadow('critic',637,798,'players')

    # Fingers join on a bead. The two page halves have independent timing.
    seam=at(1.997,1.26)
    touch=cy+at(218,157)
    if tall:
        town('meeting',99,208,1580,120)
        image('torn','ridge_1','foreground',99,208,[k(99,cx,590,1.1,rotation=180)])
    for side,img in [(-1,'graphite'),(1,'paint')]:
        off=side*10
        image(img+'Side',img,'players',99,208,[k(99,cx+side*93,touch+16,seam,ease='inout'),
              k(159+side*3,cx+off,touch,seam),k(178,cx+off,touch,seam,ease='in'),
              k(207,cx+side*94,touch+6,seam*1.12)],(.905 if side<0 else .0975,467/660))
    bead=sprite('bead',px=.5,py=.5)
    single('touch',bead,'lens',144,208,[k(144,cx,touch,.01),k(161,cx,touch,.36,ease='inout'),k(183,cx,touch,.72,ease='in'),k(207,cx,cy+60,27)])
    sound('cloth',102,.42);sound('chime',161,.44,6);sound('whoosh',189,.62,-3)

    # A pencil stroke becomes a road. Mary walks out of her line test.
    floor=at(870,1460)
    inkline=stroke(f'M-100 {floor} Q300 {floor-5} 600 {floor} T1300 {floor} T2300 {floor}',5,'#69544c')
    single('road',inkline,'back',208,456,[k(208,slots=dict(s=dict(trim=dict(to=0)))),k(248,slots=dict(s=dict(trim=dict(to=1))))])
    image('lead','pencil','lens',208,250,[k(208,-100,floor,3.3),k(249,2350,floor,3.3)],(.03,1))
    sound('cloth',209,.5,6,length=39)
    town('village',290,456,floor,700,True)
    for i in range(8):sound('pop',303+6*i,.14,3+i)
    for i,name in enumerate(['study','hero']):
        start=235
        offset=at(245,201)
        emerge=239+i*28
        end=at(1150,624)+i*at(365,247)
        keys=[k(0,offset,floor,at(1.04,1.32),opacity=0),k(emerge,opacity=0),k(emerge+15,opacity=1),k(392,opacity=1),k(441,opacity=i)]
        actor(name,'mary','players' if i else 'sketch',start,456,keys,skins=[] if i else ['sketch'],actions=[dict(type='move',start=start,to=end,duration=212,style='walk')])
        image(name+'Shade','shade','back',emerge,456,[k(emerge,offset+(end-offset)*(emerge-start)/212,floor+4,.56,opacity=0),k(emerge+15,opacity=.71),k(392,opacity=.71),k(447,end,opacity=.71*i)])
    # Study the shape, then let gravity pull a single bead from the spout.
    for i in range(3):
        x,y=cx-419+i*328,cy+109-i*152
        actor('geometry'+str(i),'wire','mid',456,558,[k(456,x,y,.06,bones=dict(o=dict(pitch=12,yaw=-20)),ease='out'),k(485,x,y,.76+i*.24),k(557,x-240,y+42,1,bones=dict(o=dict(pitch=130,yaw=86)))])
    bx,by=cx+53,cy-at(84,168)
    image('inkwell','bottle','players',456,558,[k(456,bx+220,by-136,at(2.38,1.96),rotation=70,ease='inout'),k(503,bx,by,at(2.74,2.12),rotation=-17),k(557,bx-10,by+16,at(2.85,2.23),rotation=-20)],(.275,.59))
    shadow('inkwell',456,558,'players',23,38,.43)
    single('drop',bead,'lens',492,558,[k(492,bx,by,.04),k(523,bx,by+33,.93,ease='in'),k(553,bx,cy+352,.69),k(557,bx,cy+388,.09)])
    sound('click',497,.48,-4);sound('pop',528,.44,-12);sound('boom',557,.65,-6)
    town('run',558,637,at(974,1550),1580)
    horse('first',558,637,[k(558,cx,cy+334,.04,rotation=-34,ease='out'),k(580,cx-52,cy-122,at(.7,.54),rotation=-10,ease='inout'),k(614,cx+43,cy-160,at(.88,.63),rotation=-1,ease='in'),k(636,cx+w,cy-292,1.27,rotation=-17)],.84)
    for i in range(6):dust(f'spray{i}',558+8*i,590+8*i,cx-118-i*98,cy+251-47*i,.86)
    sound('whoosh',550,.65,1);sound('whoosh',616,.74,-4)

    # The shot is a typeset excerpt, not a picture of an editor. Print exactly the
    # keys and values of the actual repeated actor below.
    repeat=dict(count=HERD,delay=14,scale=1.124,x=at(-32,-15),y=at(-42,-55),order='random',seed=24)
    size=at(113,101)
    x=cx-size*at(3.97,4.07); y=cy-1.53*size
    words('file','more.json',x,y-1.22*size,at(76,77),798,938,RED,align='left')
    code=['"repeat": {', '  "count": ',f'  "delay": {repeat["delay"]},',f'  "scale": {repeat["scale"]},']
    for i,text in enumerate(code):
        words('row'+str(i),text,x,y+size*i*1.19,size,798,938,align='left')
    dx,dy=x+size*4.77,y+size*1.19
    words('old','1,',dx,dy,size,798,938,align='left')
    gestures=[(841,-.15,-.07),(848,.76,-.71),(852,1.06,-.52),(856,1.36,-.73),(862,1.36,-.02),(866,1.64,-.59),(871,2.04,-.64),(877,1.65,-.02),(880,2.22,-.02)]
    motion=[k(817,w+85,cy+53,1.62,rotation=32,ease='out')]
    for t,u,v in gestures:motion.append(k(t,dx+size*u,dy+size*v))
    motion.append(k(905,w+175,cy-49,1.62,rotation=47))
    image('edit','pencil','annotation',817,906,motion,(.03,1))
    shadow('edit',817,906,'annotation')
    for j,(d,a,b) in enumerate([('M-15 -7 L76 -71',841,848),('M106 -52L136 -73V-2',852,862),('M164 -59 Q180 -91 204 -64 Q223 -42 165 -2 H222',866,880)]):
        single(f'mark{j}',stroke(d,10,RED),'type',a,938,[k(a,dx,dy,size/100,slots=dict(s=dict(trim=dict(to=0)))),k(b,slots=dict(s=dict(trim=dict(to=1))))])
    words('comma',',',dx+size*2.28,dy,size,880,938,RED,align='left')
    sound('cloth',863,.3,8,length=14);sound('click',877,.41);sound('sub_drop',927,.42,-9);sound('boom',934,.5,-7)

    # A single delayed trail. Depth, parallax and phase all come from this actor.
    town('valley',938,1195,at(970,1540),1490)
    trail=[k(939,-510,cy+220,.11,rotation=-28),k(962,w*.13,cy+72,.185,rotation=-12),
           k(980,w*.46,cy+70,.20,rotation=2),k(1004,w*.80,cy-25,.22,rotation=-17),
           k(1039,w+1260,cy-375,.33,rotation=-14)]
    herd=horse('stampede',939,1040,trail,1.18,repeat=repeat)
    for i in range(HERD):
        dust(f'fine{i}',954+i*14,1002+i*14,w*.34,cy-192+i*14,.68)
        sound('click',956+i*14,.52,-18+i%3,pan=-.8+i*.12)
        sound('click',960+i*14,.42,-20+i%2,pan=-.5+i*.11)
    for i in range(38):
        a=959+i*4
        x=random.randrange(50,w);y=random.randrange(cy+103,cy+407)
        scrap=shape('M-16 -4L18 -12L10 12L-12 7Z',random.choice(['#ba4733','#d9b891','#8a834b','#fff6e0']))
        single(f'scrap{i}',scrap,'foreground',a,a+59,[k(a,x,y,.03,rotation=0,ease='out',turn='exact'),k(a+19,x+58,y-180-i%6*54,.58+i%3*.25,rotation=240,ease='in',turn='exact'),k(a+58,x-230,y+145,.12,rotation=562,opacity=0)])
    actor('maryClose','delight','foreground',1014,1149,[k(1014,cx-125,h+407,.82,rotation=9,ease='out'),k(1031,cx+22,h+45,at(.71,.92),rotation=-3,ease='inout'),k(1060,cx-86,h+38,at(.69,.89),rotation=3),k(1102,cx+14,h+17,at(.77,1.09),rotation=-2,ease='inout'),k(1148,cx+59,h+85,at(.84,1.16),rotation=-6)],play=[dict(clip='gust',start=1014)])
    sound('wind',950,.37,length=229);sound('riser',1054,.57,length=96)
    horse('pass',1136,1195,[k(1136,-1560,cy+272,1.4,rotation=-9),k(1166,cx,cy-74,1.82,rotation=-5),k(1194,w+2450,cy-456,2.62,rotation=-12)],1.12,layer='lens')
    sound('whoosh',1143,.74,-11,length=48)
    sound('hit',1154,.62,-10)
    # A final droplet, late. Let the silence do the work.
    single('lastDrop',bead,'lens',1196,1290,[k(1196,cx-65,-99,.61,ease='in'),k(1223,cx-65,cy-316,.68),k(1227,cx-65,cy-305,.48),k(1289,cx-65,cy-217,.56)])
    sound('pop',1223,.31,5)

    # Original wordmark choreography, with breathing room on a plain field.
    s=at(1.46,.867)
    base=cx-560*s
    keys=deepcopy(logo['actors'][0]['keys'])
    for key in keys: key['t']+=1290
    keys[0].update(x=base,y=cy-234*s,scale=.4136*s)
    actor('logo','wordmark','players',1290,DURATION,keys)
    words('tag','Animation for AI agents.',cx,cy+at(186,137),at(78,71),1352,DURATION)
    words('notes','He has notes.',cx,cy+at(281,240),at(73,69),1408,DURATION,RED,'serif')
    words('url','bloodymary.dev',cx,cy+at(413,492),at(65,72),1431,DURATION)
    sound('chime',1291,.12,-5)

    # Captions in a steady zone. The wordmark and tagline are their own captions.
    for c in lines[:-2]:
        a=c['id']
        text=c['text']
        size=min(at(57,59),int(w*1.61/len(text)))
        yy=h-at(76,215)
        band=sprite('strip',px=.5,py=.5)
        band.update(scale_x=(size*(len(text)*.535+3.5))/1440,scale_y=.93)
        single('slip_'+a,band,'caption',a,a+'.end',[k(a,cx,yy-size*.35)])
        words('sub_'+a,text,cx,yy,size,a,a+'.end',INK,layer='caption')
    assets += [dict(id=name,type='image',path=f'../site/art/{name}.png') for name in sorted(shared)]
    score=dict(notes=music(),volume=.44,start=0,duration=1194,fade_out=5,hits=False,duck=dict(under='lines',amount=.63))
    scene=dict(bm=1,canvas=dict(width=w,height=h,fps=30,background=solid('#fff3df')),duration=DURATION,
               assets=assets,layers=[dict(id=l,space='screen' if l=='caption' else 'world') for l in layers],
               use=['cast.json'],rigs=rigs,actors=actors,effects=fx,voice=VOICE,lines=lines,audio=dict(music=score,sounds=sounds,auto=True,auto_volume=.14),
               camera=dict(motion=[dict(type='impact',start=43,duration=12,strength=.48),dict(type='shake',start=925,duration=33,strength=1.1),dict(type='impact',start=1154,duration=22,strength=.74)]))
    return scene,actors.index(herd)


def music():
    # A short original motif, first a question in glass, then a galloping six.
    notes=[]
    def add(t,pitches,length,voice,velocity):
        notes.extend(dict(t=t,note=p,length=length,instrument=voice,velocity=velocity) for p in pitches.split())
    for t,chord in [(99,'D3 A3 E4'),(208,'G2 D3 B3'),(275,'A2 E3 C4'),(343,'F2 C3 A3'),(406,'G2 D3 B3'),(465,'A2 E3 C4'),(558,'D3 A3 F4')]:
        add(t,chord,58,'pad',.49)
    for i,p in enumerate('D5 A4 E5 F5 G5 E5 A4'.split()): add(103+i*14,p,19,'bell',.38)
    for i,p in enumerate('D4 F4 A4 D5 B4 G4 C5 E4 A4 G4 F4 E4'.split()*2):
        add(240+i*9,p,14,'pluck',.5 if i%3 else .72)
    for i,p in enumerate('A3 C4 E4 G4 A4 D5'.split()):add(465+13*i,p,25,'bell',.46)
    for i,p in enumerate('D4 F4 A4 D5 E5 F5'.split()):add(558+9*i,p,26,'pluck',.72)
    for i,chord in enumerate(['D3 F3 A3','Bb2 D3 G3','G2 D3 A3','A2 E3 C4','D3 A3 E4','G2 B3 D4','A2 E3 C4','D3 A3 D4']):
        t=943+30*i
        add(t,chord,32,'pad',.69)
        add(t,chord.split()[0],24,'bass',.91)
        add(t,'kick',7,'drum',.84)
        add(t+19,'tom',6,'drum',.62)
        for j,p in enumerate('D4 A4 E5 F5 A4 E5'.split() if i%2==0 else 'C5 D5 A4 G4 E4 G4'.split()):
            add(t+5*j,p,12,'pluck',.6+j*.041)
    return notes


if __name__=='__main__':
    cast=[*load(BASE.parent/'mary/mary.json')['rigs'],*load(BASE.parent/'logo.json')['rigs'],gallop(),wonder(),critic(),wire()]
    (BASE/'cast.json').write_text(json.dumps(dict(bm=1,canvas=dict(width=1920,height=1080),duration=1,rigs=cast),separators=(',',':'))+'\n')
    scene,index=film(False)
    save('more.json',scene)
    scene['actors'][index]['repeat']['count']=1
    save('one.json',scene)
    save('more.patch.json',[dict(op='replace',path=f'/actors/{index}/repeat/count',value=HERD)])
    phone,_=film(True)
    save('phone.json',phone)
