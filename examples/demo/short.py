"""Thirty-second X cut, made of the same live actors, not a splice of movie files."""
from copy import deepcopy
from build import k

# The added 19 frames of number-reading time in the long cut are gone here.
# The camera goes from the first wave of horses to the critic at the high point.
SHOTS = [(0,84), (456,696), (1200,1317), (2085,2142), (2161,2252),
         (2282,2465), (2561,2634), (2634,2689)]


def trailer(scene):
    result = deepcopy(scene)
    cuts = []
    total = 0
    for a,b in SHOTS:
        cuts.append((a,b,total-a))
        total+=b-a
    assert total == 30*scene['canvas']['fps']
    result['duration']=total
    def include(t):
        return next(((a,b,delta) for a,b,delta in cuts if a<=t<b),None)
    def move(sequence,field):
        return [{**item,field:item[field]+cut[2]} for item in sequence if (cut:=include(item[field]))]
    def limited(sequence):
        return [dict(item,start=item['start']+cut[2],duration=min(item['duration'],cut[1]-item['start']))
                for item in sequence if (cut:=include(item['start']))]
    keep={'stop','blood','drama','language','ofcourse','punch','hero','sneak','ask','less','brand'}
    result['lines']=move([line for line in result['lines'] if line['id'] in keep],'start')
    result['audio']['sounds']=move(result['audio']['sounds'],'start')
    score=result['audio']['music']
    score['notes']=move(score['notes'],'t')
    score['duration']=cuts[5][1]+cuts[5][2]
    camera=result['camera']
    camera['motion']=limited(camera['motion'])
    camera['keys']=move(camera.get('keys',[]),'t')
    result['effects']=limited(result['effects'])
    actors=[]
    for actor in result['actors']:
        name=actor['id']
        if actor['layer']=='caption':
            if name.split('_',1)[1] in keep:actors.append(actor)
            continue
        if name=='paper':
            actor['keys'][-1]['t']=total-55
        elif name=='critic':
            # One speaker across all the cuts: no overlapping mouths at edit points.
            keys=move(actor['keys'],'t')
            # The reverse angle starts partway through a reaction, not on its first key.
            a,_,d=next(cut for cut in cuts if cut[0]==2561)
            opening=next(p for p in actor['keys'] if p['t']==2539 and 'x' in p)
            keys.append(dict(opening,t=a+d))
            for _,b,d in cuts:
                end=b+d
                if end<total and not any(p['t']==end and 'visible' in p for p in keys):
                    keys.append(k(end,visible=False))
            actor['keys']=sorted(keys,key=lambda p:p['t'])
        elif name in ('tag','url'):
            start=total-(41 if name=='tag' else 36)
            actor['keys']=[k(0,visible=False),k(start,visible=True),dict(actor['keys'][-1],t=start)]
        else:
            if name=='stampede':
                # The last delayed horse must leave before the reverse angle.
                actor['repeat']['delay']=7
            first=next((p['t'] for p in actor['keys'] if p.get('visible')),0)
            # Carry the print and the last hanging drop across the two jump cuts.
            cut=include({2142:2161,2540:2561}.get(first,first))
            if not cut: continue
            a,b,d=cut
            keys=[]
            for p in actor['keys']:
                t=p['t']
                if t==0 and a>0:
                    keys.append(p)
                elif t<b:
                    keys.append(dict(p,t=max(a,t)+d))
            if b+d<total and not any(p.get('visible') is False and p['t'] for p in keys):
                keys.append(k(b+d,visible=False))
            actor['keys']=keys
            for field in ('play','actions'):
                if field in actor:actor[field]=move(actor[field],'start')
        actors.append(actor)
    result['actors']=actors
    needed={actor.get('rig') for actor in actors}
    result['rigs']=[rig for rig in result['rigs'] if rig['id'] in needed or rig['id']=='performer']
    for rig in result['rigs']:
        if rig['id']=='row2':
            delay=next(a['repeat']['delay'] for a in actors if a['id']=='stampede')
            rig['slots'][0]['shape']['text']=f'  "delay": {delay},'
        if rig['id']=='file':
            rig['slots'][0]['shape']['text']='studio-x.json'
    return result
