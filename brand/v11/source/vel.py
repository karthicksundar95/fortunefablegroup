"""Marks that hide a vel. y down."""
from aytham import *
def half_(pts): return U([Polygon(pts).buffer(0),mir(Polygon(pts).buffer(0))])
def blade_(w,h,neck=5,x=0,y=0):
    """vel head: tip at (0,0), widest low, drawn in to the neck at (0,h)"""
    p=bez((0,0),(w*.42,h*.20),(w*1.02,h*.40),(w,h*.62))+bez((w,h*.62),(w*.97,h*.80),(neck+w*.18,h*.86),(neck,h))[1:]
    return af.translate(half_(p+[(0,h)]),x,y)
def vel(w=34,h=120,shaft=6,H=300,collar=0):
    s=[blade_(w,h,shaft),box(-shaft,h-2,shaft,H)]
    if collar: s.append(box(-collar,h+4,collar,h+4+shaft*1.6))
    return U(s)
def ffstraight(H=290,st=66,s=40,W=142,mid=92,cut=.62,vw=40,vh=138,vs=6,top=16):
    a=lambda y,L:Polygon([(0,y),(L,y),(L-s*cut,y+s),(0,y+s)])
    f=U([box(0,0,st,H),a(0,W),a(mid,W*.82)]); return U([f,mir(f)]).difference(af.translate(vel(vw,vh,vs,H+20),0,top))
def wings(H=290,st=58,s=36,vw=38,vh=140,vs=5.5,top=-36,L=(150,122,92),lift=(62,52,42),gap=13):
    """two Fs as wings, nested arms, vel between them"""
    fs=[box(0,0,st,H)]
    for i in range(len(L)): fs.append(blade(st-.5,i*(s+gap),L[i],lift[i],s))
    f=U(fs); g=U([f,mir(f)]); return g.difference(af.translate(vel(vw,vh,vs,H+90),0,top))
def six(w=43,h=112,r=24,neck=4,core=0,gapd=0,n=6):
    """six spear heads around a centre: a flower, a star"""
    b=blade_(w,h,neck,0,-h-r); g=U([rot(b,k*360/n) for k in range(n)]); 
    return U([g,circ(0,0,core)]) if core else g
def sixneg(R=150,w=40,h=112,r=16,neck=3):
    return circ(0,0,R).difference(six(w,h,r,neck))
def feather2(gap=11):
    def d(w,h):
        r=w/2; p=bez((0,-h),(w*.12,-h*.72),(r,-h*.60),(r,-r))+[(r*math.cos(math.pi*i/60),-r+r*math.sin(math.pi*i/60)) for i in range(1,31)]; return half_(p+[(0,-h)])
    up=lambda g,y:af.translate(g,0,-y); a,b,c=d(210,300),up(d(166,216),14),up(d(142,180),26)
    return U([a.difference(b),c.difference(af.translate(vel(27,92,4.5,200),0,-160))])
def door(W=224,H=290,s=30,g=13,pt=.5):
    a=arch(W,H,pt).difference(af.translate(arch(W-2*s,H-s*1.15,pt),0,.01)); k=s+g
    c=arch(W-2*k,H-k*1.12,pt).difference(af.translate(vel(33,120,5.5,400),0,-(H-k*1.12)+34)); return U([a,c])
def coin(R=146,vw=46,vh=170,vs=7,s=40,gap=16):
    """a coin split by the vel; two notches on each side turn the halves into Fs"""
    c=circ(0,0,R).difference(af.translate(vel(vw,vh,vs,400),0,-R+14)); st=66
    n=U([box(st,-R+s+30,R+9,-R+s+30+gap*1.6),box(st,-R+2*s+30+gap*1.6,R+9,R)]); return c.difference(n).difference(mir(n))
def head(w,h,neck):
    """a truer vel: long concave tip, full shoulders, quick return to the neck"""
    p=bez((0,0),(w*.16,h*.24),(w*1.0,h*.40),(w,h*.66))+bez((w,h*.66),(w,h*.84),(neck+w*.10,h*.86),(neck,h))[1:]
    return half_(p+[(0,h)])
def ffvel(H=300,st=62,s=38,W=132,mid=88,midw=.80,cut=.62,vw=39,vh=150,vs=5.5,top=20,lift=0,foot=0):
    """two Fs under one beam, a vel standing in the space between. lift raises the arm ends"""
    def a(y,L): 
        d=s*cut
        if not lift: return Polygon([(0,y),(L,y),(L-d,y+s),(0,y+s)])
        return Polygon(bez((st-9,y),(L*.72,y),(L*.9,y-lift*.35),(L,y-lift))+bez((L-d*.55,y+s-lift*.72),(L*.80,y+s-lift*.12),(L*.70,y+s),(st-9,y+s))).buffer(0)
    f=U([box(0,0,st,H),a(0,W),a(mid,W*midw)]+([Polygon([(0,H-foot),(st,H-foot),(st+foot*.6,H),(0,H)])] if foot else []))
    return U([f,mir(f)]).difference(af.translate(U([head(vw,vh,vs),box(-vs,vh-1,vs,H+40)]),0,top))
