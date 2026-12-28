"""Two Fs = six strokes, parted by one unbroken line. w = stroke, g = line width. y down."""
from fifty import *
def line(w,g,W,r=None,sq=0):
    H=4*w+3*g; r=r if r is not None else (w+g)/2; y=[w+g/2+i*(w+g) for i in range(3)]; a,b=w+g/2,W-w-g/2
    if sq: return LineString([(b,-9),(b,y[0]),(a,y[0]),(a,y[1]),(b,y[1]),(b,y[2]),(a,y[2]),(a,H+9)]).buffer(g/2,cap_style=2,join_style=2)
    h=(w+g)/2
    P=[(b,-9),(b,y[0]-h)]+arcp(b-h,y[0]-h,h,0,90)+[(a+h,y[0])]+arcp(a+h,y[0]+h,h,270,90)+[(b-h,y[1])]+arcp(b-h,y[1]+h,h,-90,90)+[(a+h,y[2])]+arcp(a+h,y[2]+h,h,270,180)+[(a,H+9)]
    return LineString(P).buffer(g/2,cap_style=2,join_style=1,quad_segs=Q)
def block_(W,H,tl=0,tr=0,br=0,bl=0):
    P=[]
    for x,y,r,s,sx,sy in((0,0,tl,180,1,1),(W,0,tr,270,-1,1),(W,H,br,0,-1,-1),(0,H,bl,90,1,-1)):
        P+=arcp(x+sx*r,y+sy*r,r,s,s+90) if r else [(x,y)]
    return PG(P)
def one_line(w=40,g=9,k=1.25,sq=0,**c):
    H=4*w+3*g;W=H*k; return block_(W,H,**{a:b*w for a,b in c.items()}).difference(line(w,g,W,sq=sq))
def pillar6(w=40,g=9,H=230,L=92,l=66,mode=0):
    def st(x,y,X,Y,**c): return T(block_(X-x,Y-y,**{a:b*w for a,b in c.items()}),x,y)
    x=g/2; a=[st(x,0,x+w,H,br=mode*.98),st(x+w+g,0,x+w+g+L,w,br=.98),st(x+w+g,w+g+w*.55,x+w+g+l,2*w+g+w*.55,br=.98)]
    return both(U(a))
both=lambda g:U([g,mir(g)])
def cup(w=34,g=10,arm=44,H=190,r=1):
    d=w*1.12; iw=2*d+g+2*g*1.6; h=iw/2; R=min(h,h) if r else 0
    a=U([block_(2*(h+w),H,bl=(h+w) if r else 0,br=(h+w) if r else 0)]); a=T(a,-h-w,0); inn=T(block_(2*h,H-w+400,bl=R,br=R),-h,-400); a=a.difference(inn)
    s=U([box(h+w-1,0,h+w+arm,w),box(h+w-1,w*1.6,h+w+arm*.7,w*2.6)])
    return U([a,both(s)]+[circ(x,H-w-d*.5-g*1.6-(0 if not r else d*.16)+y,d/2) for x,y in heap(d/2,g*.7)])
def rise(w=20,g=8,H=240,L=(0,128,112),m=84,r=26,dot=0,cut=0,rnd=0,foot=0,inner=None,cg=None,taper=0,up=0):
    """three lines a side rise from one root; each leaves the trunk in turn. r = inside radius of a bend"""
    cg=g if cg is None else cg; o=[]; p=w+g; x=[cg/2+w/2+i*p for i in range(3)]; cap=1 if rnd else 2
    top=(0,0,m); inn=0 if inner is None else inner
    o.append(LineString([(x[0],H),(x[0],inn+(w/2 if rnd else 0))]).buffer(w/2,cap_style=cap,quad_segs=Q))
    for i in(1,2):
        R=r+w/2; y=top[i]+w/2; P=[(x[i],H-foot*i),(x[i],y+R)]+arcp(x[i]+R,y+R,R,180,270)+[(L[i],y)]
        if up: P=[(x[i],H-foot*i),(x[i],y+R)]+arcp(x[i]+R,y+R,R,180,270-up); a=math.radians(up); q=P[-1]; d=L[i]-q[0]; P+=[(L[i],q[1]-d*math.tan(a))]
        s=LineString(P).buffer(w/2,cap_style=cap,join_style=1,quad_segs=Q)
        if cut: s=s.difference(PG([(L[i]+1,y-w),(L[i]+1,y+w),(L[i]-w*cut,y+w/2+.01),(L[i],y-w/2-.01)]))
        o.append(s)
    if rnd: o=[s.intersection(box(-999,-999,999,H-foot*i)) for i,s in enumerate(o)]
    o=[s.buffer(0) for s in o]
    return o
def sym(o,extra=()): return U([both(U(o))]+list(extra))
def aaru(w=22,g=8,r=22,H=236,L1=132,L2=116,m=None,dot=1,cut=0,ov=1):
    """THE MARK. six strokes of one width, one gap everywhere, one bend radius, one dot as wide as the inner pair"""
    D=w+g/2; m=m if m is not None else 2*D+g+w; o=rise(w=w,g=g,H=H,L=(0,L1,L2),m=m,r=r,inner=2*D+g if dot else 0,cut=cut)
    return o,(circ(0,D,D+ov) if dot else None)
def whole(a): o,d=a; return U([both(U(o))]+([d] if d else []))
def small(w=22,g=8,cg=20,**k):
    """under 32px: the three strokes of each F close into one"""
    o,d=aaru(w,g,**k); s=U(o).buffer(g/2+.1,join_style=2).buffer(-g/2-.1,join_style=2); s=T(s,(cg-g)/2,0); b=s.bounds
    top=box((cg)/2,0,s.bounds[2],1); return U([both(s),circ(0,w*.92,w*.92+1)])
def tiny(s=42,a=34,c=29,X=128,H=226,m=88,r=20,d=23):
    """under 32px: two Fs and the dot only"""
    R=r+a/2; top=PG(arcp(c+s+r,a+r,r,180,270)+[(X,a),(X,0)]+arcp(c+r+a,r+a,r+a,270,180)+[(c,H),(c+s,H)]) 
    return U([both(U([top,box(c+s-1,m,X-16,m+a)])),circ(0,d,d)])
