"""A Little More, cut three. Recut the checked studio timelines, never the films."""
from textwrap import dedent

from build import BASE, k, load, save, rig
from ink import solid
from performance import TOMATO, say
from studio import add_captions
from players import speaking_mary
from runaway import show


# A single insertion leaves the inherited actor-relative durations and voice cues alone.
START = 1485
LENGTH = 450


def retime(s, when):
    for seq,field in [(s['lines'],'start'), (s['effects'],'start'), (s['audio']['sounds'],'start'),
                      (s['audio']['music']['notes'],'t'), (s['camera']['motion'],'start'), (s['camera']['keys'],'t')]:
        seq[:]=[dict(p,**{field:when(p[field])}) for p in seq if when(p[field]) is not None]
    for actor in s['actors']:
        for field,channel in [('t','keys'),('start','play'),('start','actions')]:
            for p in actor.get(channel,[]):
                if not isinstance(p[field],int):continue
                if field=='t' and p.get('visible') is False and p['t']:
                    # Out points belong to the shot on their left.
                    p['t']=when(p['t']-1)+1
                else:p[field]=when(p[field])
    score=s['audio']['music']
    score['duration']=when(score['duration']-1)+1


def fresh_titles(s,tall):
    # Type only a short passage from the solver, without commenting on the syntax.
    text=(BASE.parents[1]/'engine/ik.blood').read_text()
    line=text.index('    let n = lengths.len()\n    let base = points[0]')
    lines=dedent('\n'.join(text[line:].splitlines()[:4])).splitlines()
    for group in ('rigs','actors'):
        s[group]=[obj for obj in s[group] if not (obj['id'].startswith('source') and obj['id'].endswith('_1'))
                  and not obj['id'].startswith('source4_')]
    for r in s['rigs']:
        if r['id']=='filename':r['slots'][0]['shape'].update(text='engine/ik.blood',size=60 if tall else 76)
        if r['id'].startswith('source'):
            i=int(r['id'][6]);r['slots'][0]['shape'].update(text=lines[i],size=56 if tall else 81)
    for a in s['actors']:
        if a['id'].startswith('source'):
            i=int(a['id'][6]);y=(680+114*i) if tall else (374+121*i)
            for p in a['keys']:
                if 'y' in p:p['y']=y+(0 if p['scale']==1 else 18)
                if p.get('visible') is False and p['t']:p['t']=753
        if a['id']=='filename':a['keys'][-1]['t']=753
        if a['id']=='period':
            for p in a['keys']:
                if p['t']==745:p['t']=737
                if p['t']==760:p['t']=752
    # Twelve large silhouettes in two tiers instead of a field of tiny figures.
    keep=[0,1,2,3,4,5,6,7,9,10,11,14]
    s['actors']=[a for a in s['actors'] if not a['id'].startswith('wall') or int(a['id'][4:]) in keep]
    w=s['canvas']['width'];cols=3 if tall else 6
    for a in s['actors']:
        if not a['id'].startswith('wall'):continue
        i=keep.index(int(a['id'][4:]));x=(i%cols+.5)*(w-72)/cols+36
        y=(459+i//cols*377) if tall else (468+i//cols*411)
        dy=y-a['keys'][2]['y']
        for p in a['keys']:
            if 'x' in p:p['x']=x
            if 'y' in p:p['y']+=dy
            if 'scale' in p:p['scale']*=1.24


def trailer():
    # The six acts cost 180 frames. Buy them from the old audition, the critic’s
    # second answer and the tail of the herd; keep the last reaction intact.
    s=load(BASE/'studio-x.json')
    s['actors']=[a for a in s['actors'] if a['id']=='critic' or (a['layer']!='caption' and not any(
        p.get('visible') and (324<=p['t']<441 or 759<=p['t']<772) for p in a['keys']))]
    critics=next(a for a in s['actors'] if a['id']=='critic')
    critics['keys']=[p for p in critics['keys'] if not 274<=p['t']<441]
    critics['keys'].extend([k(273,438,562,2.54,rotation=-2,ease='hold'),k(274,visible=False)])
    for a in s['actors']:
        if a['id']=='critic':continue
        for p in a['keys']:
            if 274<=p['t']<=324:p['t']=274 if p.get('visible') is False else 273
            if 759<=p['t']<=772 and p.get('visible') is False:p['t']=759
        a['keys']=[p for p in a['keys'] if not (759<=p['t']<772 and p.get('visible') is not False)]
    def edit(t):
        if t<274:return t
        if t<441:return None
        if t<759:return t+13
        if t<772:return None
        return t
    s['audio']['music']['duration']=743
    s['audio']['music']['notes']=[p for p in s['audio']['music']['notes'] if p['t']<743]
    next(line for line in s['lines'] if line['id']=='less')['volume']=1.26
    retime(s,edit)
    for cue in s['audio']['sounds']:
        if cue['type']=='cloth' and cue['start']==557:cue['start']-=1
    for a in s['actors']:
        if a['id']=='stampede':a['repeat']['delay']=6
        if a['id']=='url':a['keys'][-1]['y']=783
    s['rigs'].append(speaking_mary())
    used={a['rig'] for a in s['actors']}|{'speaking','performer','gesture'}
    s['rigs']=[r for r in s['rigs'] if r['id'] in used]
    for r in s['rigs']:
        if r['id']=='row2':r['slots'][0]['shape']['text']='  "delay": 6,'
    return s


def picture(tall=False,short=False):
    title='studio3'+('-x' if short else '-phone' if tall else '')
    if short:s=trailer()
    else:
        s=load(BASE/('studio-phone.json' if tall else 'studio.json'))
        for group in ('rigs','actors'):
            s[group]=[obj for obj in s[group] if not obj['id'].startswith(('sub_','slip_'))]
        fresh_titles(s,tall)
        for cue in s['audio']['sounds']:
            if cue['type']=='whoosh' and cue['start']==740:cue['start']=737
        retime(s,lambda t:t+LENGTH if t>=START else t)
        s['duration']+=LENGTH
        for line in s['lines']:
            if line['id']=='joints':line.update(start=878,text='One picture. Now it takes direction.')
            if line['id']=='spring':line.update(start=961)
        s['lines'].append(say('order',START+207,'Who ordered animals?',TOMATO))
    for r in s['rigs']:
        if r['id']=='file':r['slots'][0]['shape']['text']=title+'.json'
        if r['id']=='command':
            r['slots'][0]['shape'].update(text='bm render '+title+'.json -o film.mp4',size=43 if tall else 74)
    show(s,274 if short else START,tall,short)
    s['lines'].sort(key=lambda line:line['start'])
    add_captions(s,tall)
    for a in s['actors']:
        if a['id'] in ('sub_order','slip_order'):
            a['keys'][1]['y']-=1530 if tall else 866
    # Let the production credit sit below the title, clear of its animation.
    s['actors']=[a for a in s['actors'] if a['id']!='voices']
    s['rigs']=[r for r in s['rigs'] if r['id']!='voices']
    for i,line in enumerate(('Seed Blocks, makers of Vois Studio','© Seed Blocks Pty Ltd')):
        name='credit'+str(i)
        part=dict(type='text',text=line,asset='sans',align='center',size=(49 if tall else 43)-i*6,fill=solid('#643e2b'))
        s['rigs'].append(rig(name,part))
        cue=845 if short else 3156
        s['actors'].append(dict(id=name,rig=name,layer='type',keys=[k(0,visible=False),
              k(cue,540 if tall else 960,1542+i*76 if tall else 970+i*53,visible=True)]))
    save(title+'.json',s)
    if not short and not tall:
        n=next(i for i,a in enumerate(s['actors']) if a['id']=='stampede')
        count=s['actors'][n]['repeat']['count'];s['actors'][n]['repeat']['count']=1
        save('studio3-one.json',s)
        save('studio3.patch.json',[dict(op='replace',path=f'/actors/{n}/repeat/count',value=count)])


if __name__=='__main__':
    picture();picture(tall=True);picture(short=True)
