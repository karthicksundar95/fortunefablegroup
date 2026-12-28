"""Hand-set geometry for the Fortune Fable Group symbol and capitals. y runs down, baseline = 0, cap height = 100."""
import math
f=lambda v:('%.2f'%v).rstrip('0').rstrip('.')
def half(g=4,s=40,b=38,W=174,R=86,drop=153,ew=45,ty=138,tl=64,rise=52,tt=33,H=284,end=20,cut=17):
    """One F: g half the slit, s stem, b brow, ew ear width, tl/rise tusk length and lift, end trunk tip width."""
    e=g+s; ix=W-ew
    return (f'M{g} 0H{W-R}C{f(W-R*.44)} 0 {W} {f(R*.44)} {W} {R}V{f(drop-ew*.62)}L{ix} {drop}V{b+36}C{ix} {b+13} {ix-13} {b} {ix-36} {b}H{e}'
            f'V{ty-tt}C{f(e+tl*.5)} {ty-tt} {f(e+tl*.86)} {f(ty-tt-rise*.12)} {e+tl} {ty-rise}C{e+tl} {f(ty-rise*.3)} {f(e+tl*.62)} {ty} {e} {ty}L{g+end} {H-cut}L{g} {H}Z')
BIG,SMALL=half(),half(g=7,s=42,b=42,ew=48,tl=60,tt=38,end=22)
S,CUT=12.5,.62
def poly(*p): return 'M'+'L'.join(f'{f(x)} {f(y)}' for x,y in p)+'Z'
def box(x,y,w,h): return poly((x,y),(x+w,y),(x+w,y+h),(x,y+h))
def arm(x,y,w,up=0,s=S): # an arm whose end is cut at the angle of the ear
    d=s*CUT; return poly((x,y),(x+w-(0 if up else 0),y),(x+w-d,y+s),(x,y+s)) if not up else poly((x,y),(x+w-d,y),(x+w,y+s),(x,y+s))
def pt(c,r,a): return c[0]+r*math.cos(math.radians(a)),c[1]-r*math.sin(math.radians(a))
def bowl(x,y,w,h,s=S):  # closed bowl: outer clockwise, inner counter-clockwise
    r=h/2;q=r-s;c=x+w-r
    return f'M{f(x)} {f(y)}H{f(c)}A{f(r)} {f(r)} 0 0 1 {f(c)} {f(y+h)}H{f(x)}ZM{f(x)} {f(y+s)}V{f(y+h-s)}H{f(c)}A{f(q)} {f(q)} 0 0 0 {f(c)} {f(y+s)}Z'
def G(c):
    R=52;m=(R,-50);q=R-S
    if c=='F': return box(0,-100,S,100)+arm(0,-100,56)+arm(0,-57,47),56,9,-3
    if c=='E': return box(0,-100,S,100)+arm(0,-100,56)+arm(0,-57,47)+arm(0,-S,58,1),58,9,3
    if c=='L': return box(0,-100,S,100)+arm(0,-S,55,1),55,9,0
    if c=='T': d=S*CUT; return poly((0,-100),(74,-100),(74-d,-100+S),(d,-100+S))+box(37-S/2,-100,S,100),74,-1,-1
    if c=='O': return f'M0 -50A{R} {R} 0 0 1 {2*R} -50A{R} {R} 0 0 1 0 -50ZM{S} -50A{q} {q} 0 0 0 {2*R-S} -50A{q} {q} 0 0 0 {S} -50Z',2*R,5,5
    if c=='U': r=36;q=r-S; return f'M0 -100V{-r}A{r} {r} 0 0 0 {2*r} {-r}V-100H{2*r-S}V{-r}A{q} {q} 0 0 1 {S} {-r}V-100Z'.replace(f'0 0 0 {2*r}',f'0 0 0 {2*r}'),72,8,8
    if c=='N': w=78;k=S*1.32; return box(0,-100,S,100)+box(w-S,-100,S,100)+poly((0,-100),(k,-100),(w,0),(w-k,0)),w,9,9
    if c=='A':
        w=92;k=S*1.1; y=-32; h=lambda y:(w/2-k/2)*(-y)/100
        return poly((0,0),(w/2-k/2,-100),(w/2+k/2,-100),(w,0),(w-k,0),(w/2,-100+k*1.18),(k,0))+poly((h(y-1)+k*.6,y),(w-h(y-1)-k*.6,y),(w-h(y+S-1)-k*.6,y+S-1),(h(y+S-1)+k*.6,y+S-1)),w,-1,-1
    if c=='P': return box(0,-100,S,100)+bowl(0,-100,59,58),59,9,2
    if c=='R': k=S*1.2; return box(0,-100,S,100)+bowl(0,-100,59,56)+poly((24,-50),(24+k,-50),(64,0),(64-k,0)),64,9,2
    if c=='B': return box(0,-100,S,100)+bowl(0,-100,55,53.5)+bowl(0,-59,61,59),61,9,5
    if c=='G':
        x0,y0=pt(m,R,42);x1,y1=pt(m,q,42);yb=-47; ex=lambda r:R+math.sqrt(r*r-(yb+50)**2)
        return f'M{f(x0)} {f(y0)}A{R} {R} 0 1 0 {f(ex(R))} {yb}H{f(R+6)}V{f(yb+S)}H{f(R+math.sqrt(q*q-(yb+S+50)**2))}A{f(q)} {f(q)} 0 1 1 {f(x1)} {f(y1)}Z',2*R,5,5
KERN={'FA':-15,'LE':1,'RT':-3,'FO':-6,'TU':0,'AB':-1,'RO':-3,'OU':0}
def text(t,track=25,word=62):
    """returns (path data, width). Offsets are baked in so the file holds one plain outline."""
    import re
    out='';x=0;prev=''
    for c in t:
        if c==' ': x+=word;prev='';continue
        d,w,l,r=G(c)
        x+= l+KERN.get(prev+c,0) if prev else 0
        out+=shift(d,x); x+=w+r+track; prev=c; last=r
    return out,x-track-last
def shift(d,dx):
    import re
    o='';
    for c,a in re.findall(r'([MLHVACZ])([^MLHVACZ]*)',d):
        n=[float(v) for v in re.findall(r'-?[\d.]+',a)]
        if c in 'MLC': n=[v+dx if i%2==0 else v for i,v in enumerate(n)]
        if c=='H': n=[v+dx for v in n]
        if c=='A': n=[v+dx if i%7==5 else v for i,v in enumerate(n)]
        o+=c+' '.join(f(v) for v in n)
    return o
def sym(d): return f'<path d="{d}"/><path transform="scale(-1 1)" d="{d}"/>'
