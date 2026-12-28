"""The Tamil F: three dots (aytham) resting in the letter pa, a vessel. y down."""
from ff import *
from shapely.geometry import MultiPolygon
def heap(r,g): # aytham: one above two, all touching at the same gap
    d=2*r+g; return [(-d/2,0),(d/2,0),(0,-d*math.sqrt(3)/2)]
def vessel(r=44,g=13,s=34,gap=15,up=.55,round_=1.0,cut=.62,flare=0):
    """dots piled in the vessel; up = how far the walls rise past the lower dots' centres, in r"""
    d=2*r+g; iw=d+2*r+2*gap; W=iw/2+s; top=-up*r; bot=r+gap; ri=iw/2*round_ if round_<1 else min(iw/2,r+gap+6)
    inner=box(-iw/2,top-400,iw/2,bot); 
    if ri: inner=box(-iw/2,top-400,iw/2,bot-ri).union(box(-iw/2,-500,iw/2,bot).buffer(-ri,quad_segs=Q).buffer(ri,quad_segs=Q))
    ro=ri+s; outer=box(-W,-900,W,bot+s).buffer(-ro,quad_segs=Q).buffer(ro,quad_segs=Q).intersection(box(-W-9,top,W+9,bot+s+9))
    u=outer.difference(inner)
    c=s*cut
    for sg in (1,-1): u=u.difference(Polygon([(sg*(W+1),top-1),(sg*(iw/2-1),top-1),(sg*(iw/2),top+c),(sg*(W+1),top-1)]))
    return U([u]+[circ(x,y,r) for x,y in heap(r,g)])
def bowl(r=40,g=12,s=30,gap=14,open_=16):
    """vessel as one arc: hugs the heap from below"""
    d=2*r+g; R=d/2+r+gap; h=heap(r,g); cy=0
    c=circ(0,-d*.29,d*.58+r+gap); o=circ(0,-d*.29,d*.58+r+gap+s); rad=d*.58+r+gap+s
    ring=o.difference(c); a=open_; w=900
    wedge=Polygon([(0,-d*.29)]+[(w*math.cos(math.radians(t)),-d*.29-w*math.sin(math.radians(t))) for t in range(a,181-a,2)])
    return U([ring.difference(wedge)]+[circ(x,y,r) for x,y in h])
def seedf(s=52,r=33,g=16,H=290):
    """F from a stem and three dots"""
    return None
def ffv(r=38,g=12,s=27,gap=13,lines=2,lg=11,up=(.2,1.6)):
    """two nested vessels, one for each F"""
    d=2*r+g; iw=d+2*r+2*gap; out=[circ(x,y,r) for x,y in heap(r,g)]
    for i in range(lines):
        k=i*(s+lg); w=iw/2+k; b=r+gap+k; ri=r+gap+k; t=-up[i]*r
        I=box(-w,-900,w,b).buffer(-ri,quad_segs=Q).buffer(ri,quad_segs=Q); O=box(-w-s,-900,w+s,b+s).buffer(-ri-s+.01,quad_segs=Q).buffer(ri+s-.01,quad_segs=Q)
        out.append(O.difference(I).intersection(box(-999,t,999,999)))
    return U(out)
def bloom(r=36,g=12,s=30,gap=13):
    """walls curve outward and come to points, like an open lotus bud or raised hands"""
    d=2*r+g; hw=d/2+r+gap; b=r+gap
    inn=bez((0,b),(hw*.95,b),(hw*1.02,-r*.2),(hw*1.28,-r*2.6)); outc=bez((hw*1.28,-r*2.6),(hw*1.52,-r*.2),(hw*1.35,b+s),(0,b+s))
    P=Polygon(inn+outc[1:]).buffer(0); return U([P,mir(P)]+[circ(x,y,r) for x,y in heap(r,g)])
def pagesdots(r=19,g=9):
    f=flying(38,13,280); return U([f]+[circ(x+176,y+246,r) for x,y in heap(r,g)])
def knot(b=1.4,s=20,gap=7,R=62,r=17,at=None,squash=0,N=1440):
    """one unbroken line round the three dots; one lobe up, two down"""
    f=lambda t:(R*(math.sin(t)+b*math.sin(2*t)),R*(math.cos(t)-b*math.cos(2*t))*-1)
    k,n=weave(f,N,s,gap)
    k=k.buffer(1.2,join_style=2).buffer(-1.2,join_style=2)  # heal the seams where the line passes over itself
    # lobes sit where |f| is largest
    P=[f(2*math.pi*i/360) for i in range(360)]; m=max(math.hypot(*p) for p in P); a=[math.degrees(math.atan2(p[1],p[0])) for p in P if math.hypot(*p)>m*.9999]
    d=at if at else m*.62; th=a[0]
    g=U([k]+[circ(*cs(d,th+120*i),r) for i in range(3)])
    want=-90; return rot(g,min((want-th-120*i for i in range(3)),key=abs))
