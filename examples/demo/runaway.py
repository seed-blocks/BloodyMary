"""The audition gets out of hand. All numbers below are picture frames at 30 fps."""
import math
from build import BASE, INK, RED, load, k, rig, oval, stroke
from ink import shape, sprite, solid


def show(s,start,tall,short):
    w,h=s['canvas']['width'],s['canvas']['height']
    cx,cy=w//2,h//2
    def at(wide,phone):return phone if tall else wide
    x=cx; y=cy-at(60,120)
    foot=cy+at(320,479)
    actors,rigs=s['actors'],s['rigs']
    judge=next(a for a in actors if a['id']=='critic')['keys']
    camera=s['camera']
    camera['keys'].append(k(start,cx,cy,zoom=1,ease='hold'))
    def actor(name,model,a,b,keys,layer='players',**attrs):
        cues=[k(0,visible=False),k(a,visible=True),*keys,k(b,visible=False)]
        item=dict(id=name,layer=layer,keys=sorted(cues,key=lambda p:p['t']),**attrs)
        if model:item['rig']=model
        actors.append(item);return item
    def prop(name,art,a,b,keys,layer='players',**attrs):
        rigs.append(rig(name,art))
        return actor(name,name,a,b,keys,layer,**attrs)
    def image(name,asset,a,b,keys,layer='mid',pivot=(.5,.5),**attrs):
        return prop(name,sprite(asset,px=pivot[0],py=pivot[1]),a,b,keys,layer,**attrs)
    def sound(t,name,volume=.45,pitch=0,**extras):
        s['audio']['sounds'].append(dict(type=name,start=t,volume=volume,pitch=pitch,seed=t,**extras))
    def tone(t,note,voice='pluck',length=10,level=.57):
        s['audio']['music']['notes'].append(dict(t=t,note=note,length=length,instrument=voice,velocity=level))
    def text(name,txt,a,b,px,py,size,font='sans',color=INK,layer='readout',**style):
        part=dict(type='text',text=txt,size=size,asset=font,align='center',fill=solid(color),**style)
        return prop(name,part,a,b,[k(a,px,py)],layer)
    def label(name,title,line,a,b):
        py=h-at(86,229)
        # The labels ride up with the spill, then float in cream on the ink.
        wet=name.startswith('gait')
        if name=='rush':
            s['layers'].append(dict(id='cameraTitles',space='screen'))
        for suffix,txt,font,color,left,size in [('Label',title,'serif',RED,at(80,83),at(59,65)),
                ('Snippet',line,'sans',INK,at(355,382),at(46,51))]:
            if suffix=='Snippet':size=min(size,at(830,972)//len(txt))
            # The wave passes behind the type. Reverse it to paper at the crest.
            if wet:color='#fff3db'
            style=dict(type='text',text=txt,size=size,asset=font,align='left')
            if name=='spill':
                turn=a+at(19,20)
                prop(name+suffix+'Dry',dict(style,fill=solid(color)),a,turn,[k(a,left,py)],'readout')
                prop(name+suffix,dict(style,fill=solid('#fff3db')),turn,b,[k(turn,left,py)],'readout')
            elif name=='rush':
                # Lift the lettering off the wolf's feet and the passing trees.
                prop(name+suffix,dict(style,fill=solid(color)),a,b,[k(a,left,py)],'cameraTitles')
                s['effects'].append(dict(id=name+suffix+'Edge',layer='cameraTitles',start=a,
                    duration=b-a,target=dict(actor=name+suffix),kind=dict(type='filter',
                    filter=dict(type='outline',width=6,color='#fff2dd',mode='outside'))))
            else:
                prop(name+suffix,dict(style,fill=solid(color)),a,b,[k(a,left,py)],'readout')
    def shadow(name,a,b,x,y,size):image(name+'Ground','shade',a,b,[k(a,x,y,size)],'back')
    def react(a,b,x,y,scale,tilt=0):
        if judge[-1]==k(a,visible=False):judge.pop()
        judge.extend([k(a,x,y,scale,rotation=tilt,ease='out',visible=True,slots=dict(eyes=dict(attachment='right'))),
                      k(a+7,slots=dict(eyes=dict(attachment='shut'))),k(a+11,slots=dict(eyes=dict(attachment=''))),
                      k(b-1,x+4,y+6,scale*1.03,rotation=tilt+2,ease='hold'),k(b,visible=False)])
    def burst(r,R,count=10):
        pts=[]
        for i in range(2*count):
            angle=i*math.pi/count-math.pi/2;d=r if i%2 else R
            pts.append(f'{d*math.cos(angle):.1f} {d*math.sin(angle):.1f}')
        return 'M'+' L'.join(pts)+'Z'
    def beat(i,j):return start+i,start+j
    def wind(a,b,ox,oy):
        for n,span in enumerate((310,650,430,585)):
            t=a+n*3
            prop('breeze'+str(a)+'_'+str(n),stroke(f'M0 0 q{span*.4} -58 {span} 0',5,'#765f485f'),t,b,
                 [k(t,ox-257,oy+n*97,slots=dict(s=dict(trim=dict(to=0)))),
                  k(t+10,ox,slots=dict(s=dict(trim=dict(to=1)))),k(b-1,ox+410,opacity=0)],'mid')
    # A single folding landscape. As the chase approaches, near scenery crosses
    # the camera faster than the aqueduct. The same wolf runs on into the matte.
    length=180 if short else 450
    q=start+length
    gate=start+(150 if short else 390)
    s['layers'].insert(-2,dict(id='cutLetters',space='screen'))
    s['layers'].insert(-2,dict(id='cutScene',matte=dict(by='cutLetters',mode='alpha')))
    def setpiece(name,asset,ox,oy,size,drift,plane='far'):
        a,b=start,q
        keys=[k(a,ox,oy,size,opacity=.52,ease='inout'),
              k(a+(95 if short else 172),ox-76,oy,opacity=.71,ease='inout'),
              k(gate-49,ox-93,oy,opacity=1),k(gate,ox-drift,oy,ease='out'),
              k(b-1,ox-drift-157,oy)]
        image(name,asset,a,b,keys,plane,(.5,1))
    for i in range(3):
        setpiece('aqueduct'+str(i),'town_back',cx+(i-1)*1440,foot-70,1.63,327)
        setpiece('chalk'+str(i),'ridge_0',cx+(i-1)*1436,foot+14,1.28,614,'mid')
    for j in range(9):
        off=(j-3)*427
        if abs(off)<at(691,453):continue
        setpiece('paperHouse'+str(j),'house_'+str(j%4),cx+off,foot,(1.45,.94,1.36)[j%3],1220,'mid')
        setpiece('cypress'+str(j),'tree_4',cx+off+127,foot+7,1.37,1314,'mid')
    # The actress steps out of a flat page and revolves under the same spotlight.
    source=load(BASE.parent/'turn.json')
    s['assets'] += [dict(a,path='../'+a['path']) for a in source['assets']]
    rigs.append(dict(source['rigs'][0],id='roundMary'))
    a,b=beat(0,30 if short else 45)
    height=at(.91,1.43)
    shadow('spin',a,b,x,foot,.96)
    prop('stageRing',stroke(oval(0,0,at(382,411),67),6,'#bb765c'),a,b,[k(a,x,foot-3)],'mid')
    actor('spin','roundMary',a,b,[k(a,x,foot,height,turn=0,ease='in'),k(a+(b-a)//4,turn=90),
          k(a+(b-a)//2,turn=180),k(a+3*(b-a)//4,turn=270,ease='out'),k(b-3,turn=360)],settle=True)
    wind(a,b,x-310,y-130)
    label('spin','Turn','"turn": 180',a,b)
    sound(a,'whoosh',.56,1)
    # Eye-line match. The artist asks for too many expressions and earns a long glare.
    a,b=beat(30,60) if short else beat(45,90)
    scale=at(2.57,2.76)
    xx=x-514*scale;yy=y-at(253,200)*scale
    states=['e_happy','e_blink','e_wide','e_sad','e_angry']
    frames=[0,5,8,11,15] if short else [0,8,11,20,27]
    keys=[k(a,xx,yy,scale,rotation=0,ease='inout')]
    for m,(offset,head) in enumerate(zip(frames,states)):
        keys.append(k(a+offset,slots=dict(face=dict(attachment=head)),bones=dict(head=dict(angle=[0,-4,-6,5,-2][m]),hair=dict(angle=[0,4,5,-6,2][m]))))
    actor('glare','speaking',a,b,keys)
    for j in frames[1:]:sound(a+j,'pop',.35,5-j*.39)
    # Her own pencil study answers. Stop both performers on the same contact.
    a,b=beat(60,90) if short else beat(90,135)
    scale=at(1.13,1.42)
    left=cx-229*scale;same=381*scale
    impact=a+9;hold=15
    for n,xx in enumerate((left,left+same)):shadow('bout'+str(n),a,b,xx,foot,.56)
    actor('paintBoxer','gesture',a,b-hold,[k(a,left,foot,scale)],ahead=0,guard=True,
          actions=[dict(type='punch',id='wallop',start=a,duration=19,stop=hold,stops=['graphiteBoxer','graphiteBoxerShade'])])
    rest=next(r for r in load(BASE/'cast.json')['rigs'] if r['id']=='mary')
    pose={j['id']:dict(angle=j.get('angle',0)) for j in rest['bones']
          if j['id'] in ('spine','head','upper_arm_l','forearm_l','thigh_l','shin_l')}
    for i in range(2):
        actor('graphiteBoxer'+('Shade' if i else ''),'performer',a,b-hold,[
            k(a,left+same,foot,scale*.84,flip_x=True,rotation=-7,ease='in'),
            k(impact,left+same,foot,rotation=-7,ease='out',bones=pose),
            k(b-hold-1,left+same+309,foot-48,rotation=25,
              bones=dict(spine=dict(angle=-108),head=dict(angle=-13),
                         upper_arm_l=dict(angle=-115),forearm_l=dict(angle=-48),
                         thigh_l=dict(angle=78),shin_l=dict(angle=32)))],skins=['sketch'],ahead=0,guard=False)
    label('bout','Impact','"stop": 15',a,b)
    starx=left+317*scale;stary=foot-389*scale
    mouthx=cx+at(239,128);mouthy=foot-at(346,484)
    high=mouthy-at(267,383)
    prop('pow',shape(burst(101,219),RED),impact,b,[k(impact,starx,stary,.24,rotation=0,ease='out'),
          k(impact+4,starx,stary,.58,rotation=12,ease='hold'),k(impact+15,starx,stary,.58,rotation=12,ease='out'),
          k(b-1,mouthx,high,.8,rotation=0)],'back')
    for j in range(9):
        ang=(j-4)*.33
        prop('chip'+str(j),stroke('M0 0h'+str(23+7*j),6,'#664e3e'),impact,b,
             [k(impact,starx,stary,.05,rotation=57*ang,ease='out'),
              k(impact+7,starx+math.cos(ang)*230,stary+math.sin(ang)*230,.97),
              k(b-1,starx+math.cos(ang)*570,stary+math.sin(ang)*570+65,opacity=0)],'back')
    camera['motion'].append(dict(type='impact',start=impact,duration=9,strength=.59))
    camera['keys'] += [k(a,cx,y,zoom=1,ease='in'),k(impact,starx-26,stary-29,zoom=at(1.52,1.23),ease='hold'),
                       k(impact+15,starx-26,stary-29,zoom=at(1.52,1.23),ease='inout'),k(b,cx,cy,zoom=1,ease='hold')]
    sound(impact,'hit',.92,-4)
    # The contact star softens into one drop.
    a,b=beat(90,120) if short else beat(135,165)
    drop='M0 -292 C-66 -139 -197 -2 -197 102 C-197 351 197 351 197 102 C197 -2 66 -139 0 -292Z'
    forms=[dict(slot='s',name=n,shape=shape(path,RED)) for n,path in [('star',burst(134,299)),('drop',drop)]]
    rigs.append(dict(id='change',bones=[dict(id='o')],slots=[dict(id='s',bone='o',attachment='star')],skins=[dict(id='default',parts=forms)]))
    actor('change','change',a,b,[k(a,mouthx,high,.59,slots=dict(s=dict(morph=dict(to='drop'))),ease='inout'),
          k(a+16,mouthx,high+14,.43,slots=dict(s=dict(morph=dict(at=1))),ease='in'),k(b-1,mouthx,mouthy,.11)])
    label('change','Morph','"to": "drop"',a,b);sound(a+11,'magic',.33,1)
    if not short:
        a,b=beat(165,225)
        size=at(1.46,1.97)
        # Pivot the glass around its painted lip. Catch and tip it before the spill.
        image('overturned','bottle',a-35,b,[k(a-35,mouthx,foot+222,size,rotation=63,ease='out'),
              k(a-13,mouthx,mouthy,size,rotation=63,ease='hold'),k(a,mouthx,mouthy,rotation=63,ease='in'),
              k(a+16,cx-138,foot-99,rotation=-27,ease='out'),k(a+25,cx-159,foot-134,rotation=-18),
              k(b-1,cx-377,foot-126,rotation=-22)],'back',(.26,.52))
        sound(a,'chime',.5,-7);sound(a+16,'hit',.52,-8)
        s['effects'].append(dict(id='spill',layer='foreground',start=a+14,duration=136,target=dict(x=0,y=0),
              kind=dict(type='liquid',fill=solid('#bd3327e5'),smoothing=.53,
                surface=dict(y=h+15,to=foot+14,duration=15,ease='out',waves=[dict(height=36,length=601,speed=9)],
                    splashes=[dict(t=a+29,x=cx-234,strength=185),dict(t=b+44,x=cx-122,strength=79),dict(t=b+74,x=cx+183,strength=95)]))))
        label('spill','Liquid','"type": "liquid"',a,b);sound(a+16,'wind',.41,-2,length=22)
        # With the inkwell over, even the director has to get his feet out of the way.
        a,b=beat(225,315)
        react(start+205,start+315,at(1449,788),foot-at(354,457),at(1.67,1.46),-6)
        for i,(kind,gait,sz) in enumerate([('bird','fly',404),('cat','stalk',508)]):
            t=a+30*i;end=t+30
            if i==0:
                keys=[k(t,-152,foot-172,1.9),k(t+15,scale=2.67,ease='in'),k(end-1,scale=5.25)]
                move=dict(type='fly',to=w+538,duration=30,start=t,height=232)
            else:
                # Enter already stalking: keep the head clear of the torn edge.
                keys=[k(t-8,at(187,194),foot,2.14)]
                move=dict(type='move',style=gait,to=cx+at(91,19),duration=40,start=t-8)
            actor('animal'+str(i),None,t,end,keys,cast=kind,size=sz,look='paper',actions=[move],ahead=0)
            label('gait'+str(i),'Flight' if i==0 else 'Stalk',f'\"cast\": \"{kind}\"',t,end)
            sound(t,'whoosh' if not i else 'cloth',.42,6-i*5)
        t=start+285
        label('gait2','Bound','"cast": "wolf"',t,t+30)
        sound(t,'cloth',.48,-6)
        # One wolf runs through the village and the live letter stencil, with no reset.
        actor('escape',None,t,gate+30,[k(t,-70,foot-134,1.23),k(t+30,scale=2.08),
            k(t+75,scale=2.27),k(gate-1,scale=at(2.82,2.65)),k(gate+29,scale=3.54)],'cutScene',cast='wolf',size=at(568,612),look='paper',
            actions=[dict(type='move',style='bound',start=t,duration=137,to=w+at(907,716),
                          path=[dict(x=-70,y=foot-134),dict(x=cx-163,y=foot),dict(x=w+at(907,716),y=foot-74)])])
    # The smallest creature gets the most time. Do not cut away before he notices.
    a,b=beat(120,150) if short else beat(315,360)
    critic_x=cx+at(437,194);critic_y=foot-408
    scale=at(1.86,1.75);target=critic_y-157*scale
    react(a,b,critic_x,critic_y,scale)
    stop=a+(12 if short else 17)
    actor('unexpected',None,a,b,[k(a,critic_x,0,ease='in'),k(stop,critic_x,target,ease='out'),k(stop+2,critic_x,target+11),k(b-1,critic_x+7,target+1)],cast='spider',look='paper',size=at(118,139))
    prop('silk',stroke('M0 0V'+str(target),4,'#513e36'),a,stop+4,[k(a,critic_x,0,slots=dict(s=dict(trim=dict(to=0))),ease='in'),
        k(stop,slots=dict(s=dict(trim=dict(to=1)))),k(stop+3,opacity=0)],'back')
    label('silk','Visitors','"cast": "spider"',a,b);sound(stop,'pop',.69,-6)
    if not short:
        a,b=beat(360,390)
        follow_x=cx+at(1240,864)
        follow_y=foot-378
        camera['keys'] += [k(a,cx,cy,zoom=1,ease='out'),
                           k(b-1,follow_x,follow_y,zoom=1.65,ease='hold'),
                           k(b+29,follow_x,follow_y,zoom=1.65,ease='hold'),
                           k(b+30,cx,cy,zoom=1,ease='hold')]
        label('rush','Camera','"zoom": 1.65',a,b);sound(a,'riser',.65,-1,length=29)
    a,b=beat(150,180) if short else beat(390,420)
    prop('wholeWindow',shape(f'M0 0H{w}V{h}H0Z',INK),start,a,[k(start)],'cutLetters')
    text('titleCut','RUN',a,b,cx,y+at(341,184),at(862,535),'poster',layer='cutLetters')
    prop('inside',shape('M-500 -500H4000V2600H-500Z',INK),a,b,[k(a,z=-1)],'cutScene')
    ox,oy,zoom=(cx,cy,1) if short else (follow_x,follow_y,1.65)
    actor('racing','ink',a,b,[k(a,ox-.64*w/zoom,oy+11,at(.91,.63)/zoom),
          k(b-1,ox+.55*w/zoom,oy-65,at(1.26,.77)/zoom)],'cutScene',play=[dict(clip='stride',start=a)])
    label('mask','Matte','"by": "cutLetters"',a,b);sound(a,'whoosh',.57,-4)
    if not short:
        a,b=beat(420,450)
        react(a,b,x+33,y+86,1.33)
        image('reviewCircle','pencil',a,b,[k(a,x,y,.08,rotation=0,ease='out'),k(a+15,x,y,.47,rotation=13),k(b-1,x,y,.49,rotation=28)],'mid',(.5,.5),
             repeat=dict(count=12,radius=332,rotation=30))
        label('copies','Copies','"count": 12',a,b)
        text('tally','',a,b,at(1570,cx),cy+at(-113,-664),198,'poster',RED,count={'from':1,'to':12,'start':a,'duration':18})
        sound(a,'cloth',.48,4);sound(a+20,'click',.61,-4)
    for i in range(length//15):
        t=start+15*i
        c=.35 if not short and 195<=15*i<270 else 1
        tone(t,'D3 A3 C4 D4 A3 F3 A3 C4'.split()[i%8],'bass',13,.61*c)
        tone(t+2,'D5 E5 F5 A5 D5 A4 C5 G4 F4 G4 A4 E5'.split()[i%12],'pluck',11,.61*c)
        tone(t+8,'tom' if i%2 else 'kick','drum',6,.39*c)
    camera['keys'].sort(key=lambda p:p['t']);judge.sort(key=lambda p:p['t'])
