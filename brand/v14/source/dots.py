"""Twenty versions of the dot grid. y down."""
import fifty
from fifty import *
FF4={(0,r) for r in range(5)}|{(c,0) for c in range(4)}|{(c,2) for c in range(3)}
GR=[(c,r) for c in range(4) for r in range(5)]
def sikku(N,E,p=60,w=7,dot=11):
    """true kolam line: loops round each dot and crosses itself midway between linked dots. A tree of links gives one unbroken line."""
    h=p/2;ro=h/math.sqrt(2);out=[];nb={n:[] for n in N}
    for a,b in E: nb[a].append(b);nb[b].append(a)
    for (c,r),L in nb.items():
        A=sorted(math.degrees(math.atan2(y-r,x-c))%360 for x,y in L); 
        for i,a in enumerate(A):
            b=A[(i+1)%len(A)]; b=b if b>a else b+360
            P=[cs(h,a)]+arcp(0,0,ro,a+45,b-45,60)+[cs(h,b)]
            out.append(T(LineString(P).buffer(w/2,cap_style=1,join_style=1,quad_segs=12),c*p,r*p))
        out.append(circ(c*p,r*p,dot))
    return U(out).buffer(.2).buffer(-.2)
def links(on): return [((c,r),q) for c,r in on for q in((c+1,r),(c,r+1)) if q in on]
dm=lambda x,y,r:PG([(x-r,y),(x,y-r),(x+r,y),(x,y+r)])
def d0(): return U([circ(c*46,r*46,20 if (c,r) in FF4 else 6) for c,r in GR])
def fine():
    on=lambda c,r:c<2 or r<2 or (4<=r<6 and c<6); return U([circ(c*24,r*24,10.6 if on(c,r) else 2.8) for c in range(8) for r in range(11)])
def grow(): return U([circ(c*48,r*48,(11+1.6*(c+4-r)) if (c,r) in FF4 else 4.5) for c,r in GR])
def glow():
    on={(c+2,r+1) for c,r in FF4}; o=[]
    for c in range(8):
        for r in range(7):
            d=min(math.hypot(c-x,r-y) for x,y in on); q=20 if d==0 else 11.5-3.6*d
            if q>1.6: o.append(circ(c*44,r*44,q))
    return U(o)
def coin_():
    on={(c-1,r-2) for c,r in FF4}; return U([circ(c*42,r*42,18.5 if (c,r) in on else 5.5) for c in range(-4,5) for r in range(-4,5) if math.hypot(c,r)<4.2])
def between(): return U([d0()]+[circ(c*46+23,r*46+23,3.6) for c in range(3) for r in range(4)])
def lean(): return U([circ(c*47-r*14+0,r*45,20 if (c,r) in FF4 else 6) for c,r in GR])
def jaali(): return U([dm(c*50,r*50,24 if (c,r) in FF4 else 7) for c,r in GR])
def pair(): return U([circ((c+k*4.5)*40,r*40,17.5 if (c,r) in {(a,b) for a,b in FF4 if not(b==0 and a==3)} else 5) for k in(0,1) for c in range(3) for r in range(5)]) if 0 else U([circ((c+k*4)*40,r*40,17.5 if (c,r) in {(0,i) for i in range(5)}|{(1,0),(2,0),(1,2)} else 5) for k in(0,1) for c in range(4) if not(k==1 and c==3) for r in range(5)])
MIR={(s*(c+.5),r) for c,r in {(0,i) for i in range(6)}|{(1,0),(2,0),(1,2)} for s in(1,-1)}
def back(): return U([circ(x*42,r*42,18.5 if (x,r) in MIR else 5.5) for x in(-2.5,-1.5,-.5,.5,1.5,2.5) for r in range(6)])
def openclosed(): return U([(circ(x*44,r*44,19) if x<0 else ring(x*44,r*44,19,7.5)) if (x,r) in MIR else circ(x*44,r*44,5.5) for x in(-2.5,-1.5,-.5,.5,1.5,2.5) for r in range(6)])
def tenten():
    a={(0,r) for r in range(4)}|{(c,r) for r in(0,2) for c in range(4)}; return U([circ(c*48,r*48,21) if (c,r) in a else ring(c*48,r*48,21,6.5) for c in range(5) for r in range(4)])
def sik1(): return U([sikku(FF4,links(FF4),60,7.5,10)]+[circ(c*60,r*60,5) for c,r in GR if (c,r) not in FF4])
def sik2():
    E=[(a,b) for a,b in links2(MIR) if not(a[0]*b[0]<0 and a[1]!=5)]; return sikku(MIR,E,60,8,10)
def links2(on): return [((x,r),q) for x,r in on for q in((x+1,r),(x,r+1)) if q in on]
def fence():
    g=U([ln([(0,0),(0,4*50)],44,1),ln([(0,0),(150,0)],44,1),ln([(0,100),(100,100)],44,1)]).buffer(7).buffer(-7).buffer(5); l=g.difference(g.buffer(-7.5))
    return U([l]+[circ(c*50,r*50,11 if (c,r) in FF4 else 5) for c,r in GR])
def flow():
    g=U([circ(c*50,r*50,21) for c,r in FF4]+[ln([(a[0]*50,a[1]*50),(b[0]*50,b[1]*50)],17) for a,b in links(FF4)]).buffer(9,quad_segs=Q).buffer(-9,quad_segs=Q)
    return U([g]+[circ(c*50,r*50,6) for c,r in GR if (c,r) not in FF4])
def tenonly(): return U([circ(c*46,r*46,22) for c,r in FF4])
def inverse():
    on={(c+1,r+1) for c,r in FF4}; return U([circ(c*44,r*44,6 if (c,r) in on else 20.5) for c in range(6) for r in range(7)])
def five_(): return U([circ(0,0,36),circ(80,0,36),circ(0,80,36),circ(72,80,28),circ(0,160,36),circ(80,160,9)])
def leafd():
    q=lambda x,y,r:T(block2(2*r,r*2),x-r,y-r); return U([q(c*46,r*46,20.5 if (c,r) in FF4 else 6) for c,r in GR])
def block2(w,r): return U([circ(w/2,w/2,w/2),box(w/2,0,w,w/2),box(0,w/2,w/2,w)])
A,B,C,D='Closest to the one you liked','Two Fs','With a kolam line','Bolder and simpler'
ALL=[
('original','The dot grid','The one you liked, unchanged, so you can compare. The F wakes up inside a grid of kolam dots.',A,d0),
('grow','Growing','The dots swell from the bottom left to the top right. Fortune, drawn as growth.',A,grow),
('glow','Lamp glow','The dots around the F fade like light around a lamp.',A,glow),
('between','Woven grid','Tiny dots sit between the others, as in a denser kolam grid.',A,between),
('coin','Round grid','The same F set in a full circle, like a coin or a full moon.',A,coin_),
('fine','Fine grid','Many smaller dots with an F two dots thick. More precise, more technical.',A,fine),
('lean','Moving','The whole grid leans forward.',A,lean),
('jaali','Jaali','Diamonds in place of dots, like a carved stone window.',A,jaali),
('pair','FF in one grid','Two Fs side by side in a single grid.',B,pair),
('back','Back to back','Two Fs share one centre and open outward.',B,back),
('openclosed','Open and closed','One F in full dots, one in open rings. One is Fortune, one is Fable.',B,openclosed),
('tenten','Ten and ten','Twenty dots. Ten full ones make an F, and the ten open ones make the same F upside down.',B,tenten),
('sikku','Kolam F','One unbroken line loops around every dot of the F and returns to where it began.',C,sik1),
('sikkuff','Kolam FF','A single unbroken line draws both Fs and joins them at the foot.',C,sik2),
('fence','Line around','One line walks around the whole F and holds its dots together.',C,fence),
('flow','Flowing','The dots run into each other like wet rice flour.',C,flow),
('tenonly','Ten dots','The small dots are gone. Just ten equal dots, very simple.',D,tenonly),
('inverse','The quiet F','The grid is full and the F is where the dots go quiet.',D,inverse),
('five','Five and the next','Five dots for your five companies. The tiny sixth is the next one, and six is Murugan’s number.',D,five_),
('leaf','Leaf dots','Each dot has a leaf tip pointing up and out.',D,leafd)]
fifty.ALL=ALL
