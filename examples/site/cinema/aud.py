import json
W,H=300,330
who=[("gran",{"as":"grandma","seed":5},560,None),("man",{"as":"man","seed":4,"wear":"hoodie"},600,None),("bot",{"as":"robot","seed":1},600,None),("girl",{"as":"girl","seed":2,"hair":"pigtails"},560,None),
 ("boy",{"as":"boy","seed":3,"hair":"spiky"},560,None),("prof",{"as":"scientist","seed":4},600,None),("boss",{"as":"boss","seed":2},620,None),("teen",{"as":"teen","seed":5,"extra":"cap","wear":"hoodie"},580,None),("cat",{"as":"ginger","seed":2},230,"cat"),("dog","corgi",260,"dog")]
SHADE="#1a0a26"
for i,(id,kind,size,beast) in enumerate(who):
    a,b,c=24,27,75
    y=H+ (size-300 if not beast else -40)
    x=150
    base=lambda n,view,keys,acts=(): {"id":n,"cast":kind,"layer":"s","size":size,**({"view":view} if not beast else {}),"keys":[{"t":0,"x":x,"y":y,**keys[0]},*keys[1:]],"actions":list(acts)}
    vis=lambda *spans:[{"t":0,"opacity":spans[0]}]+[k for t,v in spans[1:] for k in ({"t":t-1,"ease":"hold","opacity":1-v},{"t":t,"ease":"hold","opacity":v})]
    act={"gran":[{"type":"shake_head","start":36,"duration":28}],"man":[{"type":"facepalm","start":34,"duration":30}],"boss":[{"type":"stop","start":32,"duration":34}],"girl":[{"type":"wave","start":32}]}.get(id,[])
    if beast:
        actors=[{**base("dark",None,[{"gaze":{"camera":True}}],[{"type":"sit","start":0}]),"ahead":60}|{}, {**base("lit",None,[{"gaze":{"camera":True}}],[{"type":"sit","start":0}]),"ahead":60}]
    else:
        actors=[base("dark","front",[{"gaze":{"x":150,"y":-300}}]),base("side","side",[{}]),base("lit","front",[{"gaze":{"camera":True},"face":{"anger":.5} if i%2 else {"surprise":.6}}],act)]
    sp={"dark":(1,(a,0),(c+3,1)),"side":(0,(a,1),(b,0),(c,1),(c+3,0)),"lit":(0,(b,1),(c,0))}
    if beast: sp["dark"]=(1,(a+1,0),(c+1,1)); sp["lit"]=(0,(a+1,1),(c+1,0))
    e=60 if beast else 0
    for A in actors:
        ks=[k|{"t":k["t"]+(e if k["t"] else 0)} for k in vis(*sp[A["id"]])]
        A["keys"][0]|={"opacity":ks[0]["opacity"],"ease":"hold"}
        A["keys"]+=ks[1:]
    fx=[{"id":"t_dark","start":0,"duration":100,"target":{"actor":"dark"},"layer":"s","kind":{"type":"filter","filter":{"type":"tint","color":SHADE,"mix":1}}},
        {"id":"r_dark","start":0,"duration":100,"target":{"actor":"dark"},"layer":"s","kind":{"type":"filter","filter":{"type":"shadow","mode":"inner","color":"#ffe9c4","radius":3,"offset_x":0,"offset_y":6,"opacity":.8}}}]
    if not beast: fx+=[{"id":"t_side","start":0,"duration":100,"target":{"actor":"side"},"layer":"s","kind":{"type":"filter","filter":{"type":"tint","color":SHADE,"mix":.55}}}]
    json.dump({"bm":1,"canvas":{"width":W,"height":H,"fps":24},"duration":100,"layers":[{"id":"s"}],"actors":actors,"effects":fx},open(f"out/cinema/s/{id}.json","w"))
