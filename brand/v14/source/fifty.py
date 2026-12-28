"""Fifty symbols. Each entry: key, name, meaning, group, shape. y down, roughly 200 units across."""
from arumugam import *
PG=Polygon
def ln(P,w,r=0): return LineString(P).buffer(w/2,cap_style=1 if r else 2,join_style=1 if r else 2,quad_segs=Q)
def arcp(x,y,r,a,b,n=90): return [(x+r*math.cos(math.radians(a+(b-a)*i/n)),y+r*math.sin(math.radians(a+(b-a)*i/n))) for i in range(n+1)]
def arc(x,y,r,w,a,b,c=0): return LineString(arcp(x,y,r,a,b)).buffer(w/2,cap_style=1 if c else 2,quad_segs=Q)
def ring(x,y,r,w): return circ(x,y,r).difference(circ(x,y,r-w))
def rr(x,y,X,Y,r): return box(x,y,X,Y).buffer(-r).buffer(r,quad_segs=Q)
def half(x,y,r,up=1): return circ(x,y,r).intersection(box(x-r,y-r,x+r,y) if up else box(x-r,y,x+r,y+r))
def wedge(x,y,R,a,b): return PG([(x,y)]+arcp(x,y,R,a,b))
def off(g,d): return g.buffer(-d,join_style=2)
T=af.translate
def turn6(g,n,o=0): return U([rot(g,o+i*360/n) for i in range(n)])
# ---- letters
def interlock():
    u=50;g=9
    a=U([box(0,0,u,200),box(0,0,200,u),box(0,100,200,150)])
    b=T(rot(a,180),250,200)
    a=a.difference(b.buffer(g,join_style=2)) if 0 else a
    return U([box(0,0,u-0,200),box(0,0,200-g,u-g),box(0,100,200-g,150-g),box(200,0,250,200),box(u+g,u,250,100-g),box(u+g,150,250,200)])
def pillar():
    a=U([box(6,0,40,250),PG([(6,0),(118,0),(97,36),(6,36)]),PG([(6,72),(92,72),(71,108),(6,108)])]); return U([a,mir(a)])
def petal():
    q=lambda x,y,r:circ(x,y,r).intersection(box(x,y,x+r,y+r))
    return U([box(0,0,46,240),q(56,0,132),q(56,142,98)])
def swift():
    g=U([box(0,0,44,240),box(56,0,190,44),box(56,88,156,132)]); g2=U([g]); return af.skew(g2,-22)
def bars():
    f=lambda x,k:[box(x,0,x+k*108,36),box(x,54,x+k*76,90),box(x,108,x+k*36,144),box(x,162,x+k*36,198)]
    return U(f(0,1)+f(126,1))
def gate():
    w=30;R=76
    a=U([ln(arcp(0,0,R,180,270),w),ln([(-R,-1),(-R,140)],w),box(-R-46,34,-9,34+w)]); a=a.difference(box(-7,-200,50,200)); return U([a,mir(a)])
def coin():
    d=circ(0,0,120); f=U([box(-42,-62,-12,130),box(-42,-62,130,-32),box(-42,-6,42,24)]); return d.difference(f)
def dotf():
    on={(0,r) for r in range(5)}|{(c,0) for c in range(4)}|{(c,2) for c in range(3)}
    return U([circ(c*46,r*46,20 if (c,r) in on else 6) for c in range(4) for r in range(5)])
def arrow():
    w=42; g=U([PG([(0,200),(0,200-w*1.42),(200-w*2.42,0),(200,0),(200,w*2.42-0),(200-w,w*2.42),(200-w,w*1.42),(w*.42+0,200)])])
    s=PG([(0,240),(0,0),(200,0),(158,42),(42,42),(42,198)]); a=PG([(54,186),(54,94),(150,94),(108,136),(104,136)]); return U([s,a])
def longf():
    w=30;r=44
    s=U([ln([(0,-70),(0,70)],w),arc(r,-70,r,w,180,315,0),arc(-r,70,r,w,0,135,0)])
    return U([s,box(-62,-34,62,-10),box(-62,10,62,34)])
def key():
    return U([ring(0,0,62,28),box(-15,58,15,232),box(14,128,84,156),box(14,178,62,206)])
def pennant():
    return U([box(0,0,30,250),PG([(42,0),(190,48),(42,96)]),PG([(42,108),(140,140),(42,172)])])
# ---- tamil
def ayt(): return U([ring(0,-62,54,24),circ(-62,46,54),circ(62,46,54)])
def tile():
    s=100;g=5; o=box(-s,-s,s,s); c=U([circ(x*s,y*s,s).difference(circ(x*s,y*s,s-0)) for x in(1,-1) for y in(1,-1)])
    l=[rot(lens(2*s*math.sqrt(2)/2*.94,62),45+90*i) for i in range(4)]
    return o.buffer(8).difference(U(l)).union(circ(0,0,0.1)).difference(U([circ(x*s,0,20) for x in(1,-1)]+[circ(0,x*s,20) for x in(1,-1)]))
def olai():
    out=[]
    for i,(a,b) in enumerate([(-104,104),(-120,112),(-112,122),(-122,108),(-106,116)]):
        out.append(rr(a,i*40,b,i*40+30,5).difference(U([circ(-52,i*40+15,6.5),circ(52,i*40+15,6.5)])))
    return U(out)
def lamp():
    return U([T(lens(64,34),0,-66),half(0,-54,76,0),box(-8,28,8,120),box(-26,56,26,68),half(0,150,54,1),box(-54,158,54,172)])
def mango():
    o=U([PG(bez((-88,20),(-88,-70),(-10,-110),(70,-140))+bez((70,-140),(20,-90),(88,-50),(88,20))[1:]+arcp(0,20,88,0,180)[1:]).buffer(0)])
    i=af.scale(o,.68,.68,origin=(0,34)); j=af.scale(o,.36,.36,origin=(0,40)); return U([o.difference(i),j])
def tank():
    out=[]
    for i,r in enumerate((116,84,52)):
        s=PG([cs(r,90*k) for k in range(4)]); k=box(-r,-r,r,r).buffer(0); n=20
        q=box(-r,-r,r,r).difference(box(-r+n,-r+n,r-n,r-n)); 
        out.append(q.difference(U([box(-17+0,0,17,r+9)])) if i<2 else q.difference(box(-17,0,17,r+9)))
    return U(out+[rot(box(-13,-13,13,13),45)])
# ---- fable
def booksun():
    pg=lambda k:PG(bez((5,k),(40,k-34),(84,k-30),(120,k-14))+[(120,k+18)]+bez((120,k+18),(84,k+2),(40,k-2),(5,k+32))); P=[pg(0),pg(46)]
    return U([half(0,-46,62,1)]+P+[mir(p) for p in P])
def page():
    s=PG([(0,0),(112,0),(180,68),(180,240),(0,240)]); f=PG([(124,-4),(184,56),(124,56)])
    return U([s.difference(U([box(112,-9,190,68)])).difference(U([box(36,92,120,116),box(36,140,92,164)])),f])
def story():
    o=circ(0,0,112); t=PG(bez((-96,56),(-92,90),(-104,116),(-128,128))+bez((-128,128),(-90,134),(-50,122),(-26,106))[1:]); s=U([o,t.buffer(1)])
    return s.difference(circ(0,0,74)).union(circ(0,0,30))
def moon(): return U([circ(0,0,112).difference(circ(40,-22,88)),circ(46,-26,25)])
def maze():
    rs=(112,82,52);w=17;gp=[90,270,90];d=[ring(0,0,r,w).difference(rot(box(-13,0,13,140),0 if a==90 else 180)) for r,a in zip(rs,gp)]
    return U(d+[circ(0,0,20)])
def road():
    d=circ(0,0,116); L=bez((-34,120),(-60,40),(70,36),(4,-34))+bez((4,-34),(-14,-52),(-4,-60),(10,-66))[1:]; Rr=bez((52,120),(30,60),(116,30),(24,-36))+bez((24,-36),(8,-50),(8,-58),(14,-66))[1:]
    low=d.intersection(box(-200,-66,200,200)).difference(PG(L+Rr[::-1]).buffer(0)); return U([low,half(0,-76,58,1).intersection(circ(0,0,116))])
def boat():
    return U([PG([(-4,-100),(-4,28),(-78,28)]),PG([(8,-64),(8,28),(66,28)]),PG([(-128,42),(128,42),(80,100),(-80,100)])])
def volumes():
    b=[box(0,30,30,240),box(40,0,70,240),box(80,48,110,240),box(120,16,150,240)]; l=rot(box(0,-200,30,0),17,(0,0)); l=T(l,163,231); l=T(l,0,240-l.bounds[3]); return U(b+[l]).difference(U([box(-1,58,31,66),box(39,40,71,48),box(79,76,111,84),box(119,44,151,52)]))
# ---- fortune
def sprout():
    a=T(rot(lens(150,74),52),6,16); b=mir(a); return U([a,b,half(0,112,84,1).difference(box(-6,0,6,70)),]).difference(box(-5,-200,5,40))
def coins():
    r=62;w=22;o=[ring(0,y,r,w) for y in(-74,0,74)]; g=7
    a,b,c=o; R=box(0,-300,300,300);Lf=box(-300,-300,0,300)
    cut=lambda p,q,h:p.difference(q.buffer(g).intersection(h))
    b=cut(b,a,R);a=cut(a,o[1],Lf);c=cut(c,o[1],R);b=cut(b,o[2],Lf); return U([a,b,c])
def sunrise():
    n=9;o=[]
    for i in range(n):
        a=-90+i*180/(n-1); L=128 if i%2==0 else 104; o.append(rot(PG([(-6,-62),(6,-62),(12,-L),(0,-L-13),(-12,-L)]),a*.93))
    return U(o+[half(0,2,50,1),box(-128,14,128,26)])
def steps():
    d=circ(0,0,118);o=[]
    for i in range(5):
        x=-118+i*48.4; o.append(box(x if i else -130,46-i*37,x+42,200))
    return d.intersection(U(o))
def peaks():
    a=PG([(-130,80),(-34,-90),(62,80)]);b=PG([(-14,80),(62,-34),(138,80)]); a2=a.difference(b.buffer(10,join_style=2)); return U([a2,b,circ(66,-82,20)])
def paddy():
    o=[T(lens(62,30),0,-118)]
    for i in range(4):
        g=T(rot(lens(66,30),36),8,-66+i*46-30); o+=[g,mir(g)]
    return U(o+[box(-4,-112,4,130)])
def banyan():
    o=[];w=16
    for i,(r,l,m) in enumerate([(112,64,96),(84,110,70),(56,86,110),(28,110,110)]): o+=[arc(0,0,r,w,180,360),ln([(-r,-.5),(-r,l)],w),ln([(r,-.5),(r,m)],w)]
    return U(o+[box(-6,-2,6,110)])
def pearl(): return U([circ(0,0,112).difference(circ(0,-34,79)),circ(0,-34,60)]).difference(box(-300,-300,300,-112+0)) 
# ---- group
def five(): return turn6(T(lens(104,66),0,-16),5)
def basket():
    w=46;g=9;p=w+g+9;o=[];n=3
    for i in range(n):
        for j in range(n):
            x=(i-1)*p*1.0;y=(j-1)*p
            if (i+j)%2==0: o.append(rr(x-w/2-27+0,y-w/2,x+w/2+27,y+w/2,3) if 1 else 0)
            else: o.append(rr(x-w/2,y-w/2-27,x+w/2,y+w/2+27,3))
    h=[o[k] for k in range(9)]; return h
def rings5():
    s=PG([(0,0)]).buffer(0) if 0 else None
    for i in range(5):
        c=ring(*cs(50,-90+72*i),66,12); s=c if s is None else s.symmetric_difference(c)
    return s
def keystone():
    o=[]
    for i in range(5):
        a=180+i*36; o.append(wedge(0,0,300,a+1.1,a+34.9).intersection(circ(0,0,124 if i!=2 else 140)).difference(circ(0,0,62 if i!=2 else 54)))
    return U(o+[box(-124,8,-62,92),box(62,8,124,92)])
def court():
    u=66;g=9;L=2*u; a=box(-u-g/2-33,-u-g-33,33,-33-g); b=turn6(a,4); return U([b,box(-24,-24,24,24)])
def links():
    a=rr(-112,-62,38,62,44).difference(rr(-86,-36,12,36,20)); b=rr(-38,-62,112,62,44).difference(rr(-12,-36,86,36,20)); g=8
    A=a.difference(b.buffer(g).intersection(box(-60,-90,60,0))); B=b.difference(a.buffer(g).intersection(box(-60,0,60,90))); return rot(U([A,B]),-45)
def globe():
    R=116;o=None
    for k in (1,.72,.38): 
        e=af.scale(circ(0,0,R),k,1); o=e if o is None else o.symmetric_difference(e)
    return o.difference(box(-200,-5,200,5))
# ---- six
def lotus6():
    return turn6(T(lens(108,56),0,-16),6)
def hills():
    r=40;o=[];w=80
    for row,n in enumerate((1,2,3)):
        for i in range(n):
            x=(i-(n-1)/2)*(w+9); y=row*50; o.append(half(x,y,r,1).difference(half(x,y,16,1)))
    return U(o)
def kavadi():
    return U([arc(0,0,96,30,180,360),box(-128,12,128,34),T(lens(60,40),0,-14),half(-81,46,30,0),half(81,46,30,0)])
def ash():
    d=circ(0,0,116); c=[box(-200,y-6,200,y+6) for y in(-48,-14,20)]; return d.difference(U(c)).difference(circ(0,-14,34)).union(circ(0,-14,22))
def weave3():
    w=44;p=62;o=[]
    for i in range(3):
        for j in range(3):
            x=(i-1)*p;y=(j-1)*p;h=(i+j)%2==0
            L=p-w/2-7 if True else 0
            o.append(box(x-L,y-w/2,x+L,y+w/2) if h else box(x-w/2,y-L,x+w/2,y+L))
    return U(o)
def kol4(): return kolam(.6,17,6,92,[(0,0,15)]+[(*cs(112,45+90*i),13) for i in range(4)],0)

# ---- second drawing
def bookff():
    a=U([box(6,0,38,220),box(6,0,132,34),box(6,72,104,106)]); a=af.skew(a,0,-24,origin=(6,0)); return U([a,mir(a)])
def tales():
    g=None
    for r in (116,92,70,49,29): c=circ(0,116-r-(116-r)*.16,r); g=c if g is None else g.symmetric_difference(c)
    return g
def spiral():
    w=15;p=30;a=U([arc(0,0,r,w,180,360) for r in (22,52,82,112)]); b=U([arc(p/2,0,r,w,0,180) for r in (7,37,67,97)]); return rot(U([a,b,ln([(-112,-1),(-112,26)],w)]),-30)
def river():
    d=circ(0,0,116); w=lambda y:[(x,y+20*math.sin((x+20)/40)+x*-.18) for x in range(-150,151,3)]
    return d.difference(U([ln(w(y),9) for y in(-58,-20,18,56)]))
def boat2():
    q=lambda r,sx:af.scale(circ(0,0,r).intersection(box(0,-r,r,0)),sx,1,origin=(0,0))
    return U([T(q(128,.8),7,20),T(af.scale(q(92,.72),-1,1,origin=(0,0)),-7,20),half(0,-22,118,0).intersection(box(-200,34,200,200))])
def kumbham():
    pot=af.scale(circ(0,0,78),1,.86); neck=U([box(-34,-84,34,-58),rr(-50,-98,50,-82,6)])
    l=[T(rot(lens(86,34),a),0,-104) for a in(-78,-40,40,78)]; body=pot.difference(box(-200,-9,200,3)).difference(box(-200,-68,200,-61))
    u=U([body,neck,T(lens(104,46),0,-104)]); return U([u]+[x.difference(T(lens(104,46),0,-104).buffer(7)) for x in l]).difference(box(-200,-106,200,-100))
def chev():
    a=lambda i:PG([(0,-100+i*44),(120,20+i*44),(120,48+i*44),(0,-72+i*44)]); b=box(4,-200,130,112)
    R=U([a(i) for i in range(5)]).intersection(b); L=mir(U([T(a(i),0,22) for i in range(5)])).intersection(box(-130,-200,-4,112)); return U([R,L])
def quarters():
    q=U([circ(0,0,r).difference(circ(0,0,r-17)) for r in(110,82,54)]+[circ(0,0,26)]).intersection(box(0,0,110,110)); g=5
    return U([T(q,g,-110-g),T(rot(q,90),110+g,g),T(rot(q,180),-g,110+g),T(rot(q,270),-110-g,-g)])
def loops5(): return rosette(.58,18,6,88,4)
def council(): return turn6(T(half(0,0,50,1),0,-76),5)
def wovendisc():
    w=30;p=42;o=[]
    for i in range(-3,4):
        for j in range(-3,4):
            x=i*p;y=j*p;L=p-w/2-6; o.append(box(x-L,y-w/2,x+L,y+w/2) if (i+j)%2==0 else box(x-w/2,y-L,x+w/2,y+L))
    return rot(U(o),45).intersection(circ(0,0,116))
def fan6():
    l=PG([(-7,-52),(7,-52),(25,-112)]+arcp(0,-112,25,0,-180)[1:]).buffer(0).difference(circ(0,-112,10)); return U([rot(l,-75+i*30) for i in range(6)]+[half(0,0,40,1)])
def six():
    return turn6(PG([(0,-16),(25,-58),(0,-124),(-25,-58)]).buffer(0),6)
def longf1():
    w=32;r=46; return U([ln([(0,-66),(0,66)],w),arc(r,-66,r,w,180,300),arc(-r,66,r,w,0,120),box(-70,-15,70,15)])
LET,TAM,FAB,FOR,GRP,SIX='The letters FF','Tamil roots','Fable','Fortune','Group','Murugan, quietly'
ALL=[
('interlock','The lock','Two Fs, one turned, that fit into a perfect block. Neither is complete alone.',LET,interlock),
('pillar','The pillar','Two Fs back to back become one column, like a temple mandapam.',LET,pillar),
('petal','Petals','The arms of the F are quarter circles, like petals or filled sails.',LET,petal),
('swift','Swift','An F in three cut pieces, leaning forward.',LET,swift),
('bars','Two ledgers','Two Fs with no stems. Your eye fills in what is missing, as in any good story.',LET,bars),
('gate','The gate','Two small fs bow toward each other and make a doorway.',LET,gate),
('coin','The coin','An F cut into a coin, open at two edges so it can grow.',LET,coin),
('dotf','The dot grid','A kolam starts as a grid of dots. Here the F wakes up inside it.',LET,dotf),
('arrow','The fold','An F folded from one strip, cut on the way up.',LET,arrow),
('longf','The long f','A single flowing f that reads the same upside down.',LET,longf1),
('key','The key','A key whose teeth are the arms of an F.',LET,key),
('pennant','Pennants','An F made of two flags on one mast.',LET,pennant),
('ayt','Aytham','The Tamil letter ஃ, three dots. The top one is open.',TAM,ayt),
('vessel','The Tamil F','ஃ over ப is how Tamil writes the F sound. It looks like a full vessel.',TAM,lambda:vessel()),
('kol4','Four-loop kolam','One line around five dots, drawn at the door to welcome good fortune.',TAM,kol4),
('kol8','Eight-loop kolam','One line, eight loops, no beginning and no end.',TAM,lambda:rosette(.5,15,5,98,7)),
('tower','Gopuram','A temple tower with one doorway rising through it.',TAM,lambda:tower()),
('tile','Athangudi tile','The handmade floor tile of Chettinad trading houses.',TAM,tile),
('olai','Palm-leaf book','Five palm leaves with two cord holes, how Tamil stories were kept.',TAM,olai),
('lamp','Kuthuvilakku','The standing brass lamp, lit before anything new begins.',TAM,lamp),
('mango','Mango','The maanga of Kanchipuram silk and temple jewellery.',TAM,mango),
('tank','Temple tank','Steps leading down to still water, seen from above.',TAM,tank),
('booksun','Sunrise book','A sun coming up out of an open book.',FAB,booksun),
('bookff','The open book','Two Fs meet at the spine and open like a book.',FAB,bookff),
('tales','Tale within a tale','Circles inside circles, all resting on the same point, the way grandmothers tell stories.',FAB,tales),
('moon','Night story','A crescent holding a full moon, the hour when stories are told.',FAB,moon),
('spiral','The unending story','One line that keeps circling outward.',FAB,spiral),
('river','The river','The Kaveri running through a full circle. Stories and wealth both came down it.',FAB,river),
('boat','The first voyage','Two sails over one hull. Tamil traders crossed the Bay of Bengal.',FAB,boat2),
('volumes','Five volumes','Five books on a shelf, one for each company. One leans in.',FAB,volumes),
('sprout','The seed','Two leaves from one seed.',FOR,sprout),
('kumbham','The full pot','The poorna kumbham, a pot with mango leaves, set out to welcome plenty.',FOR,kumbham),
('sunrise','First light','A sun with nine rays standing on a level horizon.',FOR,sunrise),
('steps','The climb','Five rising columns that complete a circle.',FOR,steps),
('chev','Two slopes','Fortune climbs one side, Fable the other. They step past each other at the ridge.',FOR,chev),
('paddy','Paddy','An ear of rice, a Tamil sign of plenty.',FOR,paddy),
('banyan','Banyan','Arches that send down roots, the way a banyan becomes a forest.',FOR,banyan),
('quarters','Ripples','Four quarter-circles set turning, like ripples from four stones.',FOR,quarters),
('five','Five petals','Five companies, one flower.',GRP,five),
('wovendisc','The weave','Threads over and under, like a handloom sari, held in one circle.',GRP,wovendisc),
('rings5','Five circles','Five circles overlapping until they draw a sixth shape in the middle.',GRP,rings5),
('keystone','The keystone','Five stones make an arch. The middle one, the parent, locks the rest in place.',GRP,keystone),
('court','The courtyard','Four wings around a shared centre, like an old Tamil home.',GRP,court),
('loops5','Five loops','One unbroken line that makes five equal loops.',GRP,loops5),
('council','The council','Five seats around one table. The space between them is the parent.',GRP,council),
('lotus6','Six petals','Six lotuses held the six children of the Saravana lake.',SIX,lotus6),
('feather','Feather eye','The eye of a peacock feather, drawn as a drop within a drop.',SIX,lambda:feather()),
('hills','Six hills','Six small hills for the six abodes, stacked like a temple.',SIX,hills),
('fan6','Six plumes','A peacock opening its tail, reduced to six feathers.',SIX,fan6),
('six','Six blades','Six narrow diamonds make one star, and an open path runs between them.',SIX,six)]
