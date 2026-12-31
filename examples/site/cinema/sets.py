import sys,json
sys.path.insert(0,'examples/launch'); from art import *
def save(n,w,h,*parts,rigs=(),actors=(),**m):
    json.dump({"bm":1,"canvas":{"width":w,"height":h,"fps":24},"duration":1,"layers":[{"id":"l"}],"rigs":[prop("s",("s",shape(*parts))),*rigs],"actors":[{"id":"s","rig":"s","layer":"l"},*actors],**m},open(f"out/cinema/s/set_{n}.json","w"))
A,WINE,DW="#3b1a4f","#7d1540","#4a0d2a"
# proscenium 2600x1400, opening 1500x844 at 550,150
ox,oy,ow,oh=550,170,1500,844
ring=lambda x,y,w,h,m:f"M{x-m} {y-m}h{w+2*m}v{h+2*m}h{-(w+2*m)}ZM{x} {y}v{h}h{w}v{-h}Z"
flutes=[part(rect(x,oy-60,26,oh+150),c) for bx in (ox-190,ox+ow+60) for i in range(5) for x in [bx+i*26] for c in [("#c98a2b","#ffc247","#e0a53a","#ffc247","#a86a1c")[i]]]
wall=[part(ring(ox,oy,ow,oh,2000).replace(f"M{ox-2000} {oy-2000}h{ow+4000}v{oh+4000}h{-(ow+4000)}Z","M0 0H2600V1400H0Z"),radial(1300,560,1500,(0,"#6a1238"),(.6,"#45102f"),(1,"#1f0a26")),rule="evenodd")]
arch=[part(ring(ox,oy,ow,oh,46).replace("Z","Z"),"#a86a1c",rule="evenodd"),part(ring(ox,oy,ow,oh,34),"#ffc247",rule="evenodd"),part(ring(ox,oy,ow,oh,12),"#7d4a14",rule="evenodd")]
crest=[part("M1300 20C1380 20 1420 70 1500 78C1470 120 1420 124 1300 128C1180 124 1130 120 1100 78C1180 70 1220 20 1300 20Z","#ffc247","#7d4a14",6),part(circle(1300,78,30),RED,"#7d4a14",6)]
panels=[part(rounded(x,220,190,620,95),None,"#a86a1c",7) for x in (60,2350)]
sconce=[p for x in (155,2445) for p in (part(circle(x,470,200),radial(x,470,200,(0,"#ffe9c488"),(1,"#ffe9c400"))),part(f"M{x-30} 470h60l-14 60h-32Z","#ffc247"))]
stage=[part(rect(ox-240,oy+oh+46,ow+480,60),"#8c4a2a"),part(rect(ox-240,oy+oh+46,ow+480,10),"#ffc247"),part(rect(ox-240,oy+oh+106,ow+480,300),"#2a0a1c"),*[part(circle(ox-200+i*90,oy+oh+70,9),"#ffe9c4") for i in range(22)]]
save("arch",2600,1400,*wall,*panels,*sconce,*flutes,*arch,*crest,*stage)
# curtain half 800x900
n=10
folds=[part(f"M{i*80} 0h80V{880}q-40 26 -80 0Z",linear(i*80,0,i*80+80,0,(0,"#7a1226"),(.35,"#f0403a"),(.6,"#c9303f"),(1,"#6a0f22"))) for i in range(n)]
fr=[part(f"M{i*80} 850q40 26 80 0v26q-40 26 -80 0Z","#ffc247") for i in range(n)]
save("curtain",800,900,*folds,*fr)
# half a row: 4 seats from behind, 880x300
seat=[p for i in range(4) for x in [10+i*217] for p in (part(f"M{x} 300V70Q{x} 8 {x+62} 8H{x+146}Q{x+208} 8 {x+208} 70V300Z",linear(0,0,0,300,(0,"#8a1c3c"),(1,"#2a0716"))),part(f"M{x+4} 90V70Q{x+4} 11 {x+62} 11H{x+146}Q{x+204} 11 {x+204} 70V90",None,"#ff8a70",5),part(rounded(x+34,52,140,200,36),None,"#4a0d2a",6),part(rect(x+206,150,12,150),"#1c0614"))]
save("seats",880,300,*seat)
# facade 1800x1200, opening 504x520 at 648,560 (bottom 1080), marquee board 1080x270 at 360,210
fx,fy,fw,fh=648,560,504,520
hole=f"M{fx} {fy}v{fh}h{fw}v{-fh}Z"
bulbs=[part(circle(x,y,8),"#fff4dc") for x in range(352,1460,40) for y in (196,494)]+[part(circle(x,y,8),"#fff4dc") for y in range(236,480,40) for x in (344,1456)]
win=lambda x,y,c:[part(rounded(x,y,120,170,60),c),part(f"M{x+60} {y}v170M{x} {y+90}h120",None,"#1f0a26",7)]
save("facade",1800,1200,
 part("M0 0H1800V1200H0Z"+hole,linear(0,0,0,1200,(0,"#2a1040"),(.55,"#4a1546"),(1,"#2a0a26")),rule="evenodd"),
 part("M0 0H1800V70H0Z","#7d1540"),part("M0 70H1800V84H0Z","#ffc247"),
 *win(110,180,"#ffc247"),*win(110,400,"#5a2a5e"),*win(1570,180,"#5a2a5e"),*win(1570,400,"#ffc247"),
 part(circle(900,600,760),radial(900,560,760,(0,"#ffc24766"),(1,"#ffc24700"))) if False else part("M200 520H1600V1080H1152V560H648V1080H200Z",radial(900,520,760,(0,"#ffb84780"),(1,"#ffb84700"))),
 part("M300 150H1500L1540 520H260Z","#7d1540"),part(rounded(330,182,1140,326,22),"#ffc247"),part(rounded(360,210,1080,270,10),"#fff3dc"),*bulbs,
 part("M260 520H1540L1500 556H300Z","#4a0d2a"),*[part(circle(330+i*60,538,9),"#ffe9c4") for i in range(20)],
 *[q for x in (300,1290) for q in (part(rounded(x,640,210,330,10),"#ffc247"),part(rounded(x+14,654,182,302,6),"#12333c"))],
 part(ringd:=f"M{fx-26} {fy}V1080H{fx}V{fy}ZM{fx+fw} {fy}V1080h26V{fy}Z","#ffc247"),
 part(rect(0,1080,1800,120),linear(0,1080,0,1200,(0,"#123f4c"),(1,"#061a22"))),part("M560 1080H1240L1420 1200H380Z",linear(0,1080,0,1200,(0,"#ffc24788"),(1,"#ffc24711"))),part("M0 1080H1800",None,"#5fb3a6",5))
# end wall of the foyer 1600x1000: opening 512x580 at 544,330 (bottom 910)
ex,ey,ew,eh=544,330,512,580
save("end",1600,1000,part("M0 0H1600V1000H0Z"+f"M{ex} {ey}v{eh}h{ew}v{-eh}Z",radial(800,420,1000,(0,"#a3243f"),(.7,"#6a1238"),(1,"#4a0d2a")),rule="evenodd"),part(rect(0,620,544,290),"#4a0d2a"),part(rect(1056,620,544,290),"#4a0d2a"),part("M0 620H544M1056 620H1600",None,"#ffc247",9),
 *[p for x in (250,1350) for p in (part(circle(x,430,190),radial(x,430,190,(0,"#ffe9c499"),(1,"#ffe9c400"))),part(f"M{x-34} 430h68l-16 66h-36Z","#ffc247"))],
 part(f"M{ex-30} {ey-30}H{ex+ew+30}V910h-30V{ey}H{ex}V910h-30Z","#ffc247"),part(rounded(560,150,480,110,16),"#1f0a26"),part(rounded(560,150,480,110,16),None,"#ffc247",8),part(rect(0,910,1600,90),"#3a0a20"))
