"""Quiet references to Murugan: six, the peacock, a blade of light. y down."""
from vel import *
def rosette(b=.62,s=17,gap=6,R=92,m=5,core=0,N=2400,turn=90):
    """one closed line with six loops"""
    f=lambda t:(R*(math.cos(t)+b*math.cos(m*t)),R*(math.sin(t)-b*math.sin(m*t)))
    k,n=weave(f,N,s,gap); k=k.buffer(1.2,join_style=2).buffer(-1.2,join_style=2)
    return rot(U([k]+([circ(0,0,core)] if core else [])),turn)
def slit(H=290,st=58,s=38,W=140,mid=92,midw=.79,bw=9,bh=170,vs=3.5,top=24,cut=.62):
    """FF under one beam; the gap is a sliver that swells and closes like a blade of light"""
    a=lambda y,L:Polygon([(0,y),(L,y),(L-s*cut,y+s),(0,y+s)])
    f=U([box(0,0,st,H),a(0,W),a(mid,W*midw)])
    p=bez((0,top),(bw*.5,top+bh*.35),(bw,top+bh*.55),(bw,top+bh*.72))+bez((bw,top+bh*.72),(bw,top+bh*.95),(vs,top+bh),(vs,top+bh*1.15))[1:]+[(vs,H+5),(0,H+5)]
    return U([f,mir(f)]).difference(half_(p))
def bars(s=40,g=11,H=210,dx=112,dy=74,L1=0,cut=.58):
    """six bars, two Fs, climbing"""
    out=[]
    for i,(x,y) in enumerate([(0,dy),(dx,0)]):
        c=s*cut; h=H if i==0 else H+dy
        out.append(Polygon([(x,y+c),(x+s,y),(x+s,y+h),(x,y+h)]))
        for j,L in enumerate((96,70)) if i else enumerate((dx-s-2*g,dx-s-2*g)):
            Y=y+j*(s+g+12); X=x+s+g; out.append(Polygon([(X,Y),(X+L,Y),(X+L-(c if i else 0),Y+s),(X,Y+s)]))
    return U(out)
def feathers(s=30,g=13,R=150,H=290,dot=19):
    """nested FF whose stems sweep over into arms, ending at a feather's eye"""
    out=[]
    def sweep(x,y,r,L): # stem up, quarter turn, arm right
        P=[(x+s/2,H),(x+s/2,y+r+s/2)]+[(x+s/2+r-r*math.cos(math.radians(a)),y+s/2+r-r*math.sin(math.radians(a))) for a in range(3,91,3)]+[(x+s/2+L,y+s/2)]
        return LineString(P).buffer(s/2,cap_style=2,join_style=1,quad_segs=Q)
    p=s+g
    a=sweep(0,0,R*.86,216); b=sweep(p,p,R*.86-p,150)
    arm=box(p+s-1,p+2*(s+g)-6,p+s+58,p+3*s+2*g-6)
    return U([a,b,arm,circ(p+s+58+g+dot,p+2*(s+g)-6+s/2,dot)])
def plume(n=6,R=230,r0=70,span=150,w=26,eye=15):
    """six feathers opening from one point"""
    out=[]
    for i in range(n):
        a=-span/2+span*i/(n-1); L=R
        q=Polygon([(-3.5,-r0),(3.5,-r0),(w/2,-L+w),( -w/2,-L+w)]); tip=af.translate(blade_(w*.74,64,3.5),0,-L-30)
        out.append(rot(U([tip,box(-3.5,-L+30,3.5,-r0)]),a))
    return U(out+[circ(0,0,r0-26)])
def sweep(x,y,r,X,s,H,cut=0):
    """a stem that rises, turns through a quarter circle and runs level to X"""
    c=s/2; P=[(x+c,H),(x+c,y+c+r)]+[(x+c+r-r*math.cos(math.radians(a)),y+c+r-r*math.sin(math.radians(a))) for a in [i*1.5 for i in range(1,61)]]+[(X,y+c)]
    g=LineString(P).buffer(c,cap_style=2,join_style=1,quad_segs=Q)
    return g.difference(Polygon([(X+1,y-1),(X+1,y+s+1),(X-s*cut,y+s+1),(X+s*cut*.02,y-1)])) if cut else g
def mayil(s=34,g=13,r=112,X=(214,190),arm=44,H=290,dot=None,cut=0,rnd=0,dg=None):
    """two Fs, three lines and a dot"""
    p=s+g; d=dot or s*.62; y3=2*p
    a=sweep(0,0,r,X[0],s,H,cut); b=sweep(p,p,r-p,X[1],s,H,cut)
    e=p+s+arm; t=box(p+s-1,y3,e,y3+s)
    if cut: t=t.difference(Polygon([(e+1,y3-1),(e+1,y3+s+1),(e-s*cut,y3+s+1),(e,y3-1)]))
    q=U([a,b,t]); 
    if rnd: q=q.buffer(-rnd,quad_segs=Q).buffer(rnd,quad_segs=Q)
    cx=e+(g if dg is None else dg)+d-(s*cut*.35 if cut else 0)
    return U([q,circ(cx,y3+s/2,d)])
