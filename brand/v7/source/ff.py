"""FF monogram candidates, shapely shapes, y down."""
from marks import *
def bez(p0,p1,p2,p3,n=60): return [tuple((1-t)**3*a+3*(1-t)**2*t*b+3*(1-t)*t*t*c+t**3*d for a,b,c,d in zip(p0,p1,p2,p3)) for t in [i/n for i in range(n+1)]]
def F(x,y,w,h,s,mid=.42,mw=.78,cut=0):
    a=lambda X,Y,L:Polygon([(X,Y),(X+L,Y),(X+L-s*cut,Y+s),(X,Y+s)])
    return U([box(x,y,x+s,y+h),a(x,y,w),a(x,y+h*mid,w*mw)])
mir=lambda g:af.scale(g,-1,1,origin=(0,0))
def nested(s=34,g=16,cut=.6):
    """an F inside an F: the small one lives in the angle of the large one"""
    big=U([box(0,0,s,290),Polygon([(0,0),(230,0),(230-s*cut,s),(0,s)])])
    x=s+g; y=s+g
    sm=U([box(x,y,x+s,290),Polygon([(x,y),(196,y),(196-s*cut,y+s),(x,y+s)]),Polygon([(x,y+s+g+22),(160,y+s+g+22),(160-s*cut,y+2*s+g+22),(x,y+2*s+g+22)])])
    return U([big,sm])
def nested2(s=30,g=15,cut=.6):
    """same, each letter complete: second F starts under the first F's middle arm"""
    f1=F(0,0,220,300,s,.0,1,cut); a=lambda X,Y,L:Polygon([(X,Y),(X+L,Y),(X+L-s*cut,Y+s),(X,Y+s)])
    p=s+g
    return U([box(0,0,s,300),a(0,0,230),a(0,p,190),box(p,2*p,p+s,300),a(p,2*p,150),a(p,3*p,110)])
def gate(W=236,H=280,s=30,g=8,k=.62,pt=.5):
    """two Fs face each other; their arms rise and meet as two doorways"""
    out=arch(W,H,pt).difference(af.translate(arch(W-2*s,H-s*1.15,pt),0,.01))
    hi=H*.60; inn=arch(W,hi,pt).difference(af.translate(arch(W-2*s+.0,hi-s*1.1,pt),0,.01)).difference(box(-W,-1e-3-hi*.0-0,W,1))
    inn=inn.intersection(box(-W/2,-hi-2,W/2,0)); 
    return U([out,inn]).difference(box(-g/2,-H-9,g/2,9))
def gate2(W=236,H=280,s=28,g=9,pt=.5):
    """as gate, but the inner arch hangs free of the feet so each half is a clear F"""
    out=arch(W,H,pt).difference(af.translate(arch(W-2*s,H-s*1.15,pt),0,.01))
    r=(W/2-s/2); c=[]
    arm=LineString(bez((-W/2+s/2,-96),(-W/2+s/2,-140),(-44,-158),(0,-186))).buffer(s/2,cap_style=2)
    return U([out,arm,mir(arm)]).difference(box(-g/2,-H-9,g/2,9))
def woven(s=26,gap=8,dx=78,dy=62,w=168,h=250,mid=.44,mw=1):
    a=F(0,0,w,h,s,mid,mw);b=F(dx,dy,w,h,s,mid,mw); X=a.intersection(b); X=sorted(getattr(X,'geoms',[X]),key=lambda g:(g.centroid.y,g.centroid.x)); A,Bb=a,b
    for i,c in enumerate(X):
        z=c.buffer(gap*1.5,join_style=2)
        if i%2: A=A.difference(b.buffer(gap,join_style=2).intersection(z).difference(b)).difference(b.intersection(z))
        else: Bb=Bb.difference(a.buffer(gap,join_style=2).intersection(z))
    return U([A,Bb])
def ligature(s=30,sl=.0,gap=70):
    """ff: two tall letters, one shared bar, heads curling over like a wave"""
    def one(x,top,r,foot): 
        P=[(x,foot),(x,top+r)]+[(x+r-r*math.cos(math.radians(a)),top+r-r*math.sin(math.radians(a))) for a in range(0,150,3)]
        return LineString(P).buffer(s/2,cap_style=2,join_style=1,quad_segs=Q)
    g=U([one(0,0,46,280),one(gap,-56,62,280),box(-52,106,gap+88,106+s*.86)])
    return af.skew(g,-sl)
def cube(R=150,s=.24,g=5):
    """an F on each face of a cornerstone"""
    c30=math.cos(math.radians(30))
    face=lambda u,v,sg:(sg*u*R*c30, v*R+u*R*-.5)  # u 0..1 outward from the near edge, v 0..1 down
    def FF(sg):
        P=lambda pts:Polygon([face(u,v,sg) for u,v in pts]); t=s
        return U([P([(0,0),(t,0),(t,1.0),(0,1.0)]),P([(0,0),(1,0),(1,t),(0,t)]),P([(0,.40),(.78,.40),(.78,.40+t),(0,.40+t)])])
    top=Polygon([face(0,0,1),face(1,0,1),(0,-R),face(1,0,-1)])
    r=FF(1);l=FF(-1)
    top=af.translate(top,0,-14)
    return U([af.translate(r,g,0),af.translate(l,-g,0),top])
def rising(s=36,g=14):
    """arms as sails: each F a stem with two blades lifting to the right"""
    def blade(x,y,L,l): return Polygon(bez((x,y),(x+L*.4,y),(x+L*.8,y-l*.35),(x+L,y-l))+bez((x+L,y-l),(x+L*.95,y+s*.3),(x+L*.55,y+s*1.05),(x,y+s*1.05))).buffer(0)
    def f1(x,y,h,k): return U([box(x,y,x+s,y+h),blade(x+s-.1,y,150*k,46*k),blade(x+s-.1,y+88*k,112*k,40*k)])
    a=f1(0,0,290,1);b=f1(-s-g-0,96,194,0) if 0 else None
    return a
def twin(s=32,g=12):
    """stairs: two Fs share a skyline, the second taller. solid, like towers"""
    a=lambda X,Y,L:Polygon([(X,Y),(X+L,Y),(X+L-s*.62,Y+s),(X,Y+s)])
    return U([box(0,90,s,300),a(0,90,96),a(0,90+s+26,78), box(118,0,118+s,300),a(118,0,150),a(118,s+58,118)])
def blade(x,y,L,lift,s,over=.0):
    """an arm that leaves the stem level and lifts to a point"""
    top=bez((x,y),(x+L*.45,y),(x+L*.82,y-lift*.30),(x+L,y-lift)); low=bez((x+L,y-lift),(x+L*.93,y+s*.35),(x+L*.58,y+s),(x,y+s))
    return Polygon(top+low[1:]).buffer(0)
def flying(s=34,g=15,H=300):
    """nested pair with arms that lift like flames or sails"""
    p=s+g; big=U([box(0,0,s,H),blade(s-.1,0,206,58,s)])
    sm=U([box(p,p,p+s,H),blade(p+s-.1,p,140,42,s),blade(p+s-.1,2*p+16,100,34,s)])
    return U([big,sm])
def script(s=27,gap=80,sl=13):
    def one(x,top,r,foot,end,tail):
        P=[(x-tail*.95,foot+tail*.55)]*0+[(x,foot),(x,top+r)]+[(x+r-r*math.cos(math.radians(a)),top+r-r*math.sin(math.radians(a))) for a in range(3,end,3)]
        return LineString(P).buffer(s/2,cap_style=2,join_style=1,quad_segs=Q)
    a=one(0,8,31,290,118,0); b=one(gap,-62,58,290,140,0)
    a=a.difference(box(gap-s/2-9,-100,gap+300,104))
    bar=Polygon([(-50,108),(gap+92,108),(gap+92-s*.5,108+s*.9),(-50-0,108+s*.9)])
    return af.skew(U([a,b,bar]),-sl)
def block(R=150,s=.235,g=6,tg=15):
    c30=math.cos(math.radians(30)); face=lambda u,v,sg:(sg*u*R*c30,v*R-u*R*.5); t=s
    def FF(sg):
        P=lambda pts:Polygon([face(u,v,sg) for u,v in pts])
        return af.translate(U([P([(0,0),(t,0),(t,1.02),(0,1.02)]),P([(0,0),(1,0),(1,t),(0,t)]),P([(0,.42),(.76,.42),(.76,.42+t),(0,.42+t)])]),sg*g,0)
    return U([FF(1),FF(-1),af.translate(Polygon([(0,0),face(1,0,1),(0,-R),face(1,0,-1)]),0,-tg)])
