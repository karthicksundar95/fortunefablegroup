import math
S=100; R=S*math.sqrt(2)/4   # circle tangent to the 45-degree strands
D=[(1,0),(0,1),(-1,0),(0,-1)]  # clockwise on screen: right,down,left,up
def kolam(dots,sw=13,dot=10,col='currentColor',dc=None,closed=True):
    """one line round a tree of dots: straight 45deg strands + arcs of a single circle"""
    dots=[tuple(d) for d in dots]; E=set()
    seen={dots[0]}; 
    E=KE.get(tuple(dots))
    nb=lambda p,k:(p[0]+D[k][0],p[1]+D[k][1])
    has=lambda p,k:frozenset((p,nb(p,k))) in E
    # state: at midpoint of edge (p,k), going round p anticlockwise/clockwise; side alternates at each crossing
    p=dots[0]; k=next(i for i in range(4) if has(p,i)); s=1; st=(p,k,s); segs=[]; n=0
    X=lambda p,k:(p[0]*S+D[k][0]*S/2,p[1]*S+D[k][1]*S/2)
    x,y=X(p,k); d=f'M{x:.2f} {y:.2f}'
    while True:
        # go round p from edge k to next existing edge in direction s
        j=1
        while not has(p,(k+s*j)%4): j+=1
        cx,cy=p[0]*S,p[1]*S; a0=math.radians(k*90+s*45); a1=a0+s*math.radians(90*(j-1))
        if j>1:
            d+=f'L{cx+R*math.cos(a0):.2f} {cy+R*math.sin(a0):.2f}'
            d+=f'A{R:.2f} {R:.2f} 0 {1 if j>3 else 0} {1 if s>0 else 0} {cx+R*math.cos(a1):.2f} {cy+R*math.sin(a1):.2f}'
        k=(k+s*j)%4; x,y=X(p,k); d+=f'L{x:.2f} {y:.2f}'; n+=1
        p=nb(p,k); k=(k+2)%4; s=-s
        if (p,k,s)==st: break
        assert n<200
    d+='Z'
    dc=dc or col
    xs=[a for a,b in dots]; ys=[b for a,b in dots]; m=R+sw/2
    box=(min(xs)*S-m,min(ys)*S-m,(max(xs)-min(xs))*S+2*m,(max(ys)-min(ys))*S+2*m)
    inner=f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linejoin="round"/>'
    if dot: inner+=''.join(f'<circle cx="{a*S}" cy="{b*S}" r="{dot}" fill="{dc}"/>' for a,b in dots)
    return inner,box,n
F5=((0,0),(1,0),(0,1),(1,1),(0,2)); F7=((0,0),(1,0),(0,1),(0,2),(1,2),(0,3),(2,0))
e=lambda *z:{frozenset(q) for q in z}
KE={F5:e(((0,0),(1,0)),((0,0),(0,1)),((0,1),(1,1)),((0,1),(0,2))),
    F7:e(((0,0),(1,0)),((1,0),(2,0)),((0,0),(0,1)),((0,1),(0,2)),((0,2),(1,2)),((0,2),(0,3)))}
def ola(col='currentColor',hole='#fff'):
    # three palm leaves, one cord hole
    i=f'''<g fill="{col}"><path d="M0 0H188Q214 0 240 26Q214 52 188 52H0Z"/><path d="M0 66H128Q154 66 180 92Q154 118 128 118H0Z"/><path d="M0 132H52V264Q52 286 26 300Q0 286 0 264Z"/></g><circle cx="26" cy="26" r="9" fill="{hole}"/><circle cx="26" cy="92" r="9" fill="{hole}"/><circle cx="26" cy="158" r="9" fill="{hole}"/>'''
    return i,(0,0,240,300)
def annam(col='currentColor',coin=None):
    # swan of quarter and half circles; the coin is what it has chosen
    i=f'''<g fill="{col}"><path d="M60 150H240A90 90 0 0 1 60 150Z"/><path d="M60 140A80 80 0 0 1 0 60A80 80 0 0 1 60 140Z"/><path d="M72 140A90 90 0 0 1 62 30A90 90 0 0 1 150 140Z"/><path d="M200 140V70A45 45 0 0 1 290 70H262A17 17 0 0 0 240 70V140Z"/></g><circle cx="276" cy="104" r="15" fill="{coin or col}"/>'''
    return i,(0,20,295,222)
def svg(inner,box,h,pad=0,style=''):
    x,y,w,H=box; return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x-pad:.1f} {y-pad:.1f} {w+2*pad:.1f} {H+2*pad:.1f}" height="{h}" style="{style}">{inner}</svg>'
