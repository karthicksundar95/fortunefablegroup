"""flattens the drawn outlines to polygons for the 3D renders: uv run --with shapely python shapes.py"""
import sys,re,math,json,os
sys.dont_write_bytecode=True; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from draw import *
from shapely.geometry import Polygon
from shapely.ops import unary_union
from shapely import affinity
def flat(d,n=24):
    subs=[];P=[];x=y=0
    for c,a in re.findall(r'([MLHVACZ])([^MLHVACZ]*)',d):
        v=[float(k) for k in re.findall(r'-?[\d.]+',a)]
        if c=='M': P=[(v[0],v[1])];subs.append(P);x,y=v[:2]; v=v[2:]; c='L'
        if c=='L':
            for i in range(0,len(v),2): x,y=v[i],v[i+1];P.append((x,y))
        elif c=='H': x=v[0];P.append((x,y))
        elif c=='V': y=v[0];P.append((x,y))
        elif c=='C':
            for i in range(0,len(v),6):
                a1,b1,a2,b2,X,Y=v[i:i+6]
                for k in range(1,n+1):
                    t=k/n;u=1-t;P.append((u**3*x+3*u*u*t*a1+3*u*t*t*a2+t**3*X,u**3*y+3*u*u*t*b1+3*u*t*t*b2+t**3*Y))
                x,y=X,Y
        elif c=='A':
            for i in range(0,len(v),7):
                r,_,_,L,S_,X,Y=v[i:i+7]; dx,dy=X-x,Y-y;q=math.hypot(dx,dy);r=max(r,q/2);h=math.sqrt(max(0,r*r-q*q/4))*(1 if L!=S_ else -1)
                cx,cy=(x+X)/2-dy/q*h,(y+Y)/2+dx/q*h; a0,a1=math.atan2(y-cy,x-cx),math.atan2(Y-cy,X-cx)
                if S_ and a1<=a0: a1+=2*math.pi
                if not S_ and a1>=a0: a1-=2*math.pi
                m=max(6,int(abs(a1-a0)*18))
                for k in range(1,m+1): t=a0+(a1-a0)*k/m;P.append((cx+r*math.cos(t),cy+r*math.sin(t)))
                x,y=X,Y
    return subs
def region(d):
    out=[]
    for s in flat(d):
        p=Polygon(s).buffer(0)
        if out and out[-1].buffer(.1).contains(p) and p.area<out[-1].area*.95: out[-1]=out[-1].difference(p)
        else: out.append(p)
    return unary_union(out)
def dump(g):
    gs=getattr(g,'geoms',[g]); r=lambda c:[[round(x,2),round(-y,2)] for x,y in list(c.coords)[:-1]]
    return [dict(o=r(p.exterior),h=[r(i) for i in p.interiors]) for p in gs]
def mid(t): d,w=text(t); return dump(affinity.translate(region(d),-w/2,50).simplify(.02))
h=region(BIG); h=h.buffer(-1.6,quad_segs=10).buffer(1.6,quad_segs=10).simplify(.02); h=affinity.translate(h,0,-142)
json.dump(dict(sym=dump(h)+dump(affinity.scale(h,-1,1,origin=(0,0))),name=mid('FORTUNE FABLE GROUP'),l1=mid('FORTUNE FABLE'),l2=mid('GROUP')),open(sys.argv[1],'w'))
