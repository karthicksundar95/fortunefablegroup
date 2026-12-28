"""Symbol candidates. Each returns a shapely shape, y down."""
import math
from shapely.geometry import Polygon,Point,LineString,box
from shapely.ops import unary_union as U
from shapely import affinity as af
Q=48
cs=lambda r,a:(r*math.cos(math.radians(a)),r*math.sin(math.radians(a)))
circ=lambda x,y,r:Point(x,y).buffer(r,quad_segs=Q)
def lens(L,w,x=0,y=0):  # upright pointed leaf of length L, width w, base at (x,y)
    r=(L*L/4+w*w/4)/w; return circ(x+r-w/2,y-L/2,r).intersection(circ(x-r+w/2,y-L/2,r))
rot=lambda s,a,o=(0,0):af.rotate(s,a,origin=o)
def leaves(n=5,span=128,R=200,drop=0,wi=9,wo=50,tip=26,r0=34,hole=0,gap=7):
    """palm-leaf strips fanned from one cord"""
    out=[]
    st=span/(n-1)
    for i in range(n):
        a=-span/2+i*st; L=R-drop*abs(i-(n-1)/2)
        half=lambda r:r*math.tan(math.radians(st/2))-gap/2
        p=Polygon([(-half(r0),-r0),(half(r0),-r0),(half(L-tip),-(L-tip)),(0,-L),(-half(L-tip),-(L-tip))])
        out.append(rot(p,a))
    return U(out+[circ(0,0,hole or 13)])
def leaves2(n=5,span=100,R=210,w=40,gap=7,r=20):
    """rounded strips, each lying over the next, with one cord hole"""
    s=[rot(box(-w/2,-R,w/2,34).buffer(-r,quad_segs=Q).buffer(r,quad_segs=Q),-span/2+i*span/(n-1)) for i in range(n)]
    out=[]
    for i,p in enumerate(s):
        for q in s[i+1:]: p=p.difference(q.buffer(gap,quad_segs=Q))
        out.append(p)
    return U(out).difference(circ(0,8,7))
def star(R=150,s=19,gap=7):
    """two squares, woven: the star of Lakshmi"""
    sq=lambda r,a:rot(Polygon([cs(r,45+90*i) for i in range(4)]),a)
    k=s*math.sqrt(2); A,Bb=[sq(R,a).difference(sq(R-k,a)) for a in (0,45)]
    X=sorted(A.intersection(Bb).geoms,key=lambda g:math.atan2(g.centroid.y,g.centroid.x)); A0,B0=A,Bb
    for i,c in enumerate(X):
        z=c.centroid.buffer(s*1.9)
        if i%2: A=A.difference(B0.buffer(gap,join_style=2).intersection(z))
        else: Bb=Bb.difference(A0.buffer(gap,join_style=2).intersection(z))
    return U([A,Bb])
def weave(f,N,s,gap,T=2*math.pi):
    """closed line drawn over and under itself"""
    P=[f(T*i/N) for i in range(N)]; X=[]
    seg=lambda i:(P[i%N],P[(i+1)%N])
    for i in range(N):
        a,b=seg(i)
        for j in range(i+2,N):
            if i==0 and j==N-1: continue
            c,d=seg(j)
            if max(a[0],b[0])<min(c[0],d[0]) or max(c[0],d[0])<min(a[0],b[0]) or max(a[1],b[1])<min(c[1],d[1]) or max(c[1],d[1])<min(a[1],b[1]): continue
            D=(b[0]-a[0])*(d[1]-c[1])-(b[1]-a[1])*(d[0]-c[0])
            if abs(D)<1e-9: continue
            t=((c[0]-a[0])*(d[1]-c[1])-(c[1]-a[1])*(d[0]-c[0]))/D;u=((c[0]-a[0])*(b[1]-a[1])-(c[1]-a[1])*(b[0]-a[0]))/D
            if 0<=t<1 and 0<=u<1: X+= [(i+t,len(X)//2),(j+u,len(X)//2)]
    X.sort(); under=[t for k,(t,_) in enumerate(X) if k%2]; over={c:t for k,(t,c) in enumerate(X) if not k%2}; und=[(t,c) for k,(t,c) in enumerate(X) if k%2]
    body=LineString(P+[P[0],P[1]]).buffer(s/2,quad_segs=8); 
    def piece(t,h):
        L=[];d=0;i=int(t);b=[P[i%N]]
        k=i;d=0
        while d<h: q=P[(k+1)%N];d+=math.dist(P[k%N],q);b.append(q);k+=1
        k=i;d=0
        while d<h: q=P[(k-1)%N];d+=math.dist(P[k%N],q);b.insert(0,q);k-=1
        return LineString(b)
    for t,c in und:
        o=piece(over[c],s*1.6); body=body.difference(o.buffer(s/2+gap,cap_style=2)).union(o.buffer(s/2+.02,cap_style=2))
    return body,len(und)
def kolam(b=.9,s=13,gap=5,R=82,dots=(),turn=0):
    f=lambda t:(R*(math.cos(t)+b*math.cos(3*t)),R*(math.sin(t)-b*math.sin(3*t)))
    k,n=weave(f,1440,s,gap); return rot(U([k]+[circ(x,y,r) for x,y,r in dots]),turn)
def tower(n=5,H=250,W=230,top=74,gap=9,door=1):
    """gopuram: tiers that narrow as they rise, one doorway through all"""
    out=[];h=(H-gap*(n-1))/n
    curve=lambda t:top+(W-top)*(1-t)**1.35
    for i in range(n):
        y0=-i*(h+gap);y1=y0-h;w0,w1=curve((-y0)/H),curve((-y1)/H)
        out.append(Polygon([(-w0/2,y0),(w0/2,y0),(w1/2,y1),(-w1/2,y1)]))
    s=U(out)
    if door: s=s.difference(U([box(-17,-H*.62,17,1),circ(0,-H*.62,17)]))
    return s
def shell(turns=2.35,g=1.95,s=.62,R=150):
    """conch: a band that widens as it turns"""
    k=math.log(g)/(2*math.pi); T=turns*2*math.pi; o=[];i=[];n=400
    for j in range(n+1):
        t=T*j/n; r=R*math.exp(k*(t-T)); a=t
        o.append((r*math.cos(a),r*math.sin(a))); q=r*(1-(1-1/g)*s*1.0*min(1,1)); i.append((q*math.cos(a),q*math.sin(a)))
    return Polygon(o+i[::-1]).buffer(0)
def sails(n=5,R=200,gap=9):
    """five sails, one mast"""
    out=[]
    for i in range(n):
        h=R*(1-i*.17); x=i*34
        p=Polygon([(x,0),(x,-h*1.15)]+[(x+ (h*.62)*math.sin(math.pi/2*t/30), -h*1.15*math.cos(math.pi/2*t/30)) for t in range(31)])
        out.append(p)
    res=[]
    for i,p in enumerate(out):
        if i+1<n: p=p.difference(af.translate(out[i+1],-gap,0).union(out[i+1]).buffer(.01))
        res.append(p)
    return U(res)
def feather(L=250,gap=9):
    """peacock feather eye: drops within drops"""
    def drop(r,h): # round base, pointed top
        c=circ(0,0,r); a=math.acos(r/h); t=(r*math.sin(a),-r*math.cos(a)); return U([c,Polygon([(0,-h),t,(-t[0],t[1])])])
    a,b,c,d=drop(100,210),drop(72,150),drop(60,124),drop(30,58)
    return U([a.difference(af.translate(b,0,14)),af.translate(c,0,14).difference(af.translate(drop(34,70),0,28)),af.translate(circ(0,0,20),0,28)])
def arch(w,h,point=.0):
    """doorway: straight sides, arched head. point>0 lifts the crown to a soft peak. base at y=0"""
    r=w/2*(1+point); y=-(h-math.sqrt(max(0,r*r-(r-w/2)**2)))
    head=circ(-w/2+r,y,r).intersection(circ(w/2-r,y,r)).intersection(box(-w,-h-5,w,y+.01)); return U([box(-w/2,y,w/2,0),head])
def doors(n=3,W=230,H=270,s=21,gap=13,point=.55,core=1):
    """a doorway inside a doorway inside a doorway"""
    out=[];k=s+gap
    for i in range(n):
        a=arch(W-2*k*i,H-k*i*1.12,point); out.append(a.difference(af.translate(arch(W-2*k*i-2*s,H-k*i*1.12-s*1.12,point),0,.01)))
    if core: out.append(arch(W-2*k*n,H-k*n*1.12,point))
    return U(out)
def flame(L=1,gap=11,lean=0):
    """lamp flame: three flames, one inside the next, all standing on the same base"""
    def d(w,h):  # curved sides, round foot
        r=w/2; pts=[]
        P0,P1,P2,P3=(0,-h),(w*.10,-h*.74),(r,-h*.60),(r,-r)
        for i in range(61):
            t=i/60;u=1-t; pts.append((u**3*P0[0]+3*u*u*t*P1[0]+3*u*t*t*P2[0]+t**3*P3[0],u**3*P0[1]+3*u*u*t*P1[1]+3*u*t*t*P2[1]+t**3*P3[1]))
        for i in range(1,60): a=math.pi*i/60;pts.append((r*math.cos(a),-r+r*math.sin(a)))
        return Polygon(pts+[(-x,y) for x,y in pts[60::-1]]).buffer(0)
    up=lambda g,y:af.translate(g,0,-y); a,b,c,e=d(196,284),up(d(152,204),13),up(d(128,166),24),up(d(86,100),36)
    return U([a.difference(b),c.difference(e),up(d(62,68),47)])
def ship(n=3,gap=10,hull=1):
    """sails filled by one wind over one hull"""
    out=[]
    for i in range(n):
        h=[215,160,105,60][i];x=[0,62,112,150][i]
        a=circ(x-h*.62,-h*.42,h*.83).intersection(box(x-200,-h-60,x+400,-0)); m=circ(x-h*1.14,-h*.42,h*.99)
        out.append(a.difference(m))
    s=U(out)
    if hull:
        hl=circ(20,-120,190).intersection(box(-300,18,300,400)); s=U([s,hl])
    return s
def conch(turns=2.6,g=2.05,R=150,f=.60):
    """a spiral that swells from a point and closes to a point"""
    k=math.log(g)/(2*math.pi);T=turns*2*math.pi;n=700;o=[];q=[]
    for j in range(n+1):
        t=T*j/n;r=R*math.exp(k*(t-T)); w=r*(1-1/g)*f*min(1,((T-t)/2.6)**.8 if T-t<2.6 else 1)
        c=r-(r*(1-1/g)*f)/2*0; o.append(cs(c,math.degrees(t)-60)); q.append(cs(c-w,math.degrees(t)-60))
    return Polygon(o+q[::-1]).buffer(0)
def fan(n=5,span=132,R=220,r0=62,gap=8,point=.55,ring_=15):
    """five palm leaves on one cord, tops shaped as doorway arches"""
    st=span/(n-1);out=[]
    for i in range(n):
        h=math.tan(math.radians(st/2)); wd=lambda r:2*(r*h)-gap
        rt=R-wd(R)*.5; w=wd(rt); rr=w/2*(1+point); H=math.sqrt(rr*rr-(rr-w/2)**2)
        cap=circ(-w/2+rr,-rt,rr).intersection(circ(w/2-rr,-rt,rr)).intersection(box(-w,-rt-H-2,w,-rt+.01))
        body=Polygon([(-wd(r0)/2,-r0),(wd(r0)/2,-r0),(w/2,-rt),(-w/2,-rt)]); out.append(rot(U([body,cap]).buffer(-14,quad_segs=Q).buffer(14,quad_segs=Q),-span/2+i*st))
    return U(out+[circ(0,0,r0-gap*2).difference(circ(0,0,r0-gap*2-ring_))] )
