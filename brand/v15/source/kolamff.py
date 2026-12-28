"""Two Fs as kolam and other Tamil craft. y down. N = dots, E = links; a tree of links always gives one unbroken line."""
import fifty
from dots import *
both=lambda g:U([g,mir(g)])
def tree(E):
    N={n for e in E for n in e}; seen=set();st=[next(iter(N))]
    while st:
        n=st.pop(); seen.add(n); st+=[m for e in E for m in e if n in e and m not in seen]
    return seen==N and len(E)==len(N)-1
def run(*P):  # polyline of grid points -> unit links
    out=[]
    for (a,b),(c,d) in zip(P,P[1:]):
        n=int(max(abs(c-a),abs(d-b))); s=((c-a)/n,(d-b)/n); out+=[((a+s[0]*i,b+s[1]*i),(a+s[0]*(i+1),b+s[1]*(i+1))) for i in range(n)]
    return out
def line(E,w=9,dot=11,p=60,petal=0,rot0=0,one=True):
    """the kolam line. petal>0 draws loose ends as pointed petals"""
    if one: assert tree(E)
    h=p/2;ro=h/math.sqrt(2);nb={};out=[]
    for a,b in E: nb.setdefault(a,[]).append(b);nb.setdefault(b,[]).append(a)
    for (c,r),L in nb.items():
        A=sorted(math.degrees(math.atan2(y-r,x-c))%360 for x,y in L)
        for i,a in enumerate(A):
            b=A[(i+1)%len(A)];b=b if b>a else b+360
            if petal and len(A)==1:
                tip=cs(petal,a+180);q=cs(ro,a+75);z=cs(ro,a-75); k=cs(ro*1.0,a+120);k2=cs(ro*1.0,a-120)
                P=[cs(h,a)]+arcp(0,0,ro,a+45,a+100,30)+bez(cs(ro,a+100),tuple(u+v for u,v in zip(cs(ro,a+100),cs(ro*.75,a+190))),tuple(u*.78 for u in tip),tip,30)[1:]
                R=[cs(h,a)]+arcp(0,0,ro,a-45,a-100,30)+bez(cs(ro,a-100),tuple(u+v for u,v in zip(cs(ro,a-100),cs(ro*.75,a-190))),tuple(u*.78 for u in tip),tip,30)[1:]
                P=P+R[::-1][1:]
                out.append(T(LineString(P).buffer(w/2,cap_style=1,join_style=2,mitre_limit=3,quad_segs=12),c*p,r*p))
            else:
                P=[cs(h,a)]+arcp(0,0,ro,a+45,b-45,60)+[cs(h,b)]; out.append(T(LineString(P).buffer(w/2,cap_style=1,join_style=1,quad_segs=12),c*p,r*p))
        out.append(circ(c*p,r*p,dot))
    return U(out).buffer(.2).buffer(-.2)
small=lambda pts,p=60,r=4.5:[circ(x*p,y*p,r) for x,y in pts]
nodes=lambda E:{n for e in E for n in e}
def rest(E,X,Y): n=nodes(E); return [(x,y) for x in X for y in Y if (x,y) not in n]
# ---- two Fs, one line
E_LIG=run((0,4),(0,0),(5,0))+run((0,2),(1,2))+run((3,0),(3,4))+run((3,2),(4,2))
E_BORN=run((0,6),(0,0),(4,0))+run((0,2),(5,2))+run((2,2),(2,6))+run((2,4),(4,4))
E_C1=run((0,4),(0,0),(3,0))+run((0,2),(1,2)); E_C2=[((4-a,4-b),(4-c,4-d)) for (a,b),(c,d) in E_C1]
def bb(h=5,a=2,b=1,m=2,link=None):
    E=[]
    for s in(-.5,.5):
        d=1 if s>0 else -1; E+=run((s,h),(s,0),(s+d*a,0))+run((s,m),(s+d*b,m))
    return E+[((-.5,link),(.5,link))]
E_DOOR=run((0,4),(0,0),(5,0),(5,4))+run((0,2),(1,2))+run((5,2),(4,2))
def lig(): return U([line(E_LIG)]+small(rest(E_LIG,range(6),range(5))))
def born(): return U([line(E_BORN)]+small(rest(E_BORN,range(6),range(7))))
def court(): return U([line(E_C1,w=9.5,dot=12),line(E_C2,w=9.5,dot=12),T(turn6(T(lens(27,15),0,-4),8),120,120)])
def braid(P,p=50,amp=17,w=8.5,dot=10):
    """kolam line along any path: two waves crossing between evenly spaced dots"""
    L=LineString(P);n=round(L.length/p);p=L.length/n;a=[];b=[];o=[]
    for i in range(n*40+1):
        t=min(L.length*i/(n*40),L.length);q=L.interpolate(t);u=L.interpolate(max(0,t-.5));v=L.interpolate(min(L.length,t+.5));d=math.hypot(v.x-u.x,v.y-u.y);nx,ny=-(v.y-u.y)/d,(v.x-u.x)/d
        k=amp*math.sin(math.pi*t/p); a.append((q.x+nx*k,q.y+ny*k)); b.append((q.x-nx*k,q.y-ny*k))
    for i in range(n): q=L.interpolate(p*(i+.5)); o.append(circ(q.x,q.y,dot))
    return U([LineString(a).buffer(w/2,quad_segs=12),LineString(b).buffer(w/2,quad_segs=12)]+o)
def diamond():
    one=[(27,300),(27,110)]+arcp(117,110,90,180,270)+[(170,20)]; two=[(76,300),(76,212)]+arcp(134,212,58,180,270)+[(160,154)]
    return both(U([braid(one),braid(two,p=48)]))
def sixtips():
    p=60;E=bb(4,2,1,2,2);l=lambda x,y,a:T(rot(T(lens(46,27),0,-27),a),x*p,y*p)
    return U([line(E,w=9.5,dot=11)]+[l(s*2.5,0,s*90) for s in(1,-1)]+[l(s*1.5,2,s*90) for s in(1,-1)]+[l(s*.5,4,180) for s in(1,-1)])
def door(): return U([line(E_DOOR)]+small(rest(E_DOOR,range(6),range(5))))
def two(): 
    A=run((0,3),(0,0),(3,0))+run((0,2),(3,2)); B_=[((4-a[0],3-a[1]),(4-b[0],3-b[1])) for a,b in A]
    a=line(A,w=9,dot=0.01); solid=U([circ(x*60,y*60,11.5) for x,y in nodes(A)]); b=line(B_,w=9,dot=0.01); op=U([ring(x*60,y*60,12,4.5) for x,y in nodes(B_)]); return U([a,solid,b,op])
def night(): return rr(-50,-50,290,290,50).difference(court())
def pyramid():
    E=bb(5,2,1,2,5); n=nodes(E); o=[]
    for y in range(-2,6):
        k=[1,2,3,3,4,4,5,5][y+2]
        for i in range(k):
            for s in(1,-1):
                q=(s*(i+.5),y)
                if q not in n: o.append(q)
    return U([line(E,w=10,dot=12)]+small(o,r=7.5))
def mandala():
    E=bb(4,2,1,2,4); n=nodes(E); o=[(s*(i+.5),y) for y in range(-2,7) for i in range(4) for s in(1,-1) if abs(i+.5)+abs(y-2)<4.6 and (s*(i+.5),y) not in n]; return U([line(E,w=10,dot=12)]+small(o,r=7.5))
# ---- other kolams
def fshape(w,p=1,H=230,L=110,l=74,c=17): return both(U([ln([(c,H),(c,0),(L,0)],w),ln([(c,96),(l,96)],w)]))
def padi():
    b=both(U([ln([(22,230),(22,0),(122,0)],20),ln([(22,104),(84,104)],20)])); o=[b]
    for d in(9,25): o.append(b.buffer(d+7.5,join_style=2).difference(b.buffer(d,join_style=2)))
    return U(o)
def kambi():
    b=both(U([ln([(24,230),(24,0),(122,0)],.6),ln([(24,104),(88,104)],.6)])); o=[]
    for d in(4,18,32): o.append(b.buffer(d+7,quad_segs=Q).difference(b.buffer(d,quad_segs=Q)))
    return U(o+[circ(s*24,y,0.1) for s in(1,-1) for y in(0,)])
SET={(s*(c+.5),r) for c,r in {(0,i) for i in range(6)}|{(1,0),(2,0),(1,2)} for s in(1,-1)}
XS=(-2.5,-1.5,-.5,.5,1.5,2.5)
def each(g,p=46,r=3.6): return U([T(g,x*p,y*p) for x,y in SET]+[circ(x*p,y*p,r) for x in XS for y in range(6) if (x,y) not in SET])
def malli(): return each(turn6(T(lens(17.5,14),0,-4.2),5),46)
def maa():
    pts=[(x*50,y*50) for x,y in SET]; g=U([circ(x,y,20) for x,y in pts]+[ln([a,b],14) for a in pts for b in pts if a<b and math.dist(a,b)<51 and a[0]*b[0]>0]).buffer(8,quad_segs=Q).buffer(-8,quad_segs=Q)
    return U([g.difference(U([circ(x,y,6) for x,y in pts]))]+[circ(x*50,y*50,4.5) for x in XS for y in range(6) if (x,y) not in SET])
# ---- lamps, boards, bells
def deepam(): return each(U([half(0,2,19,0),T(lens(21,12.5),0,-1)]),50,3.8)
def pallan(): return rr(-150,-32,150,262,44).difference(U([circ(x*46,y*46,19 if (x,y) in SET else 5.5) for x in XS for y in range(6)]))
def bells(): return each(circ(0,0,20.5).difference(U([box(-2.3,3,2.3,22),circ(0,2,4.6)])),46)
def kottan(): return U([dm(x*46,y*46,24).difference(dm(x*46,y*46,14.5)).union(dm(x*46,y*46,7)) if (x,y) in SET else dm(x*46,y*46,6) for x in XS for y in range(6)])
def toda(): 
    x_=U([ln([(-15,-15),(15,15)],9.5),ln([(-15,15),(15,-15)],9.5)]); return U([each(x_,46,3.4)]+[box(-138,-52,138,-44),box(-138,-38,138,-34)])
def pearls():
    o=[]
    for x,y in SET: d=abs(x)-.5; o.append((x,y))
    r=lambda x,y:21.5-3.1*(abs(x)-.5)-(1.9*y if abs(x)<1 else 0); 
    out=[]
    for s in(1,-1):
        x=0;ys=0
        for i in range(6): rad=21-2*i; out.append(circ(s*24,ys,rad)); ys+=rad+21-2*(i+1)+4
        xs=24
        for i in range(1,4): xs+= (21-3*(i-1))+(21-3*i)+4; out.append(circ(s*xs,0,21-3*i))
        yy=21+19+4+19+17+4; xs=24+17+12+4
        out.append(circ(s*xs,yy,13)); out.append(circ(s*(xs+13+9+4),yy,9))
    return U(out)
A,B,C='Two Fs in kolam line','Other kinds of kolam','Lamps, flowers, games and craft'
ALL=[
('court','Mutram kolam','Two Fs turn around one flower, like the open courtyard of a Tamil house. Each F is one unbroken line.',A,court),
('peacock','Peacock kolam','The line bends as it rises, so the two Fs open like a peacock’s tail.',A,diamond),
('sixtips','Six petals','Two Fs back to back have six ends. Each one opens as a petal. Count them for Murugan.',A,sixtips),
('born','One from the other','The arm of the first F becomes the second F. One company gives rise to the next.',A,born),
('lig','Hand in hand','The first F reaches out and the second begins where it touches.',A,lig),
('door','Doorway','Two Fs face each other and join overhead, like the frame of a front door.',A,door),
('pyramid','Gopuram kolam','The two Fs stand inside a temple tower made of dots.',A,pyramid),
('mandala','Diamond kolam','The two Fs grow from the middle of a classic diamond of dots.',A,mandala),
('two','Two lines, one mat','Fortune loops the full dots and Fable loops the open ones. Together they fill the whole mat.',A,two),
('night','Festival kolam','The courtyard kolam drawn in light on a solid tile. The strongest as an app icon.',A,night),
('padi','Padi kolam','Straight parallel lines, like temple steps, the style kept for sacred places.',B,padi),
('kambi','Kambi kolam','Soft parallel lines that ripple out around the two Fs.',B,kambi),
('maa','Maa kolam','Dots joined in wet rice paste, thick and soft.',B,maa),
('malli','Malli','Two Fs strung from jasmine flowers.',C,malli),
('deepam','Karthigai Deepam','Two Fs lit with rows of little oil lamps, for the festival of light tied to Murugan.',C,deepam),
('pearls','Muthu','Two strings of pearls, long traded from the Tamil coast.',C,pearls),
('pallan','Pallanguzhi','The cups of the old Tamil counting game, where you win by sharing seeds out.',C,pallan),
('bells','Salangai','The ankle bells of a Bharatanatyam dancer, tied in rows.',C,bells),
('kottan','Kottan','The diamond weave of Chettinad palm-leaf baskets.',C,kottan),
('toda','Toda stitch','Cross-stitches and bands, like the shawls of the Nilgiri hills.',C,toda)]
fifty.ALL=ALL
