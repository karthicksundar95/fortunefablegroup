import math,sys
from marks import kolam,KE
C=lambda *a:' '.join(a)
f=lambda v:('%.2f'%v).rstrip('0').rstrip('.')
def banyan(R=100,n=4,slot=13,cy=0,inner=62,base=None):
    """a coin whose lower half divides into roots. slots have arched tops that sit on a smaller circle."""
    xs=[(i-(n-1)/2)*(2*R/(n+1)) for i in range(n)]
    d=f'M{-R} 0A{R} {R} 0 1 1 {R} 0A{R} {R} 0 1 1 {-R} 0Z'
    for x in xs:
        r=slot/2; top=-math.sqrt(max(0,inner**2-x*x))+cy
        d+=f'M{f(x-r)} {R+5}V{f(top+r)}A{r} {r} 0 0 1 {f(x+r)} {f(top+r)}V{R+5}Z'
    return d
def svgp(d,box,w,rule='evenodd',clip=100):
    i=str(abs(hash(d)))[:9]
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{box}" width="{w}"><clipPath id="c{i}"><circle r="{clip}"/></clipPath><path clip-path="url(#c{i})" fill-rule="{rule}" d="{d}"/></svg>'
def arches(n,s,g,share):
    out='';W=0
    for k in range(n):
        r=s+ k*(s+g)+s*.35; cx={'left':r,'mid':0}[share]
        y=100
        out+=f'M{f(cx-r)} {y}V0A{f(r)} {f(r)} 0 0 1 {f(cx+r)} 0V{y}H{f(cx+r-s)}V0A{f(r-s)} {f(r-s)} 0 0 0 {f(cx-r+s)} 0V{y}Z'
    return out
# ---------- drawn lettering: X-height 100, stem 27, slit 6
S,G,X,A,DE=27,6,100,142,-42
def rect(x,y,w,h): return f'M{f(x)} {f(-y)}h{f(w)}v{f(-h)}h{f(-w)}Z'
def P(*c): return ''.join(c)
def arch(x,W,h=X,down=0):   # springs from a slit at x, lands at x+W
    R=min(W,54); 
    return P(f'M{f(x)} {-h}H{f(x+W-R)}A{R} {R} 0 0 1 {f(x+W)} {-h+R}V{-down}H{f(x+W-S)}V{-h+R}A{R-S} {R-S} 0 0 0 {f(x+W-R)} {-h+S}H{f(x)}Z')
def cup(x,W):               # the arch turned over: starts x, ends at slit x+W
    R=54; return f'M{f(x+W)} 0H{f(x+R)}A{R} {R} 0 0 1 {f(x)} {-R}V{-X}H{f(x+S)}V{-R}A{R-S} {R-S} 0 0 0 {f(x+R)} {-S}H{f(x+W)}Z'
def bowl(x,W,flip=0):       # open bowl facing a stem
    r=X/2;q=r-S
    if not flip: c=x+W-r; return f'M{f(x)} {-X}H{f(c)}A{r} {r} 0 0 1 {f(c)} 0H{f(x)}V{-S}H{f(c)}A{q} {q} 0 0 0 {f(c)} {-X+S}H{f(x)}Z'
    c=x+r; return f'M{f(x+W)} {-X}H{f(c)}A{r} {r} 0 0 0 {f(c)} 0H{f(x+W)}V{-S}H{f(c)}A{q} {q} 0 0 1 {f(c)} {-X+S}H{f(x+W)}Z'
def ring(cx,cy,R,s,a0,a1):
    p=lambda r,a:(cx+r*math.cos(math.radians(a)),-(cy+r*math.sin(math.radians(a))))
    (x0,y0),(x1,y1),(x2,y2),(x3,y3)=p(R,a0),p(R,a1),p(R-s,a1),p(R-s,a0); L=1 if abs(a1-a0)>180 else 0
    return f'M{f(x0)} {f(y0)}A{R} {R} 0 {L} 0 {f(x1)} {f(y1)}L{f(x2)} {f(y2)}A{R-s} {R-s} 0 {L} 1 {f(x3)} {f(y3)}Z'
def glyph(c):
    b=S+G
    if c=='T': return P(rect(0,A-S,106,S),rect(53-S/2,0,S,A-S-G)),106,2,2
    if c=='F': return P(rect(0,0,S,A),rect(b,A-S,58,S),rect(b,A-S-54,46,S)),b+58,13,2
    if c=='C': return ring(73,71,73,S+1,48,312),124,7,3
    if c=='h': return P(rect(0,0,S,A),arch(b,58)),b+58,12,11
    if c=='n': return P(rect(0,0,S,X),arch(b,58)),b+58,12,11
    if c=='m': return P(rect(0,0,S,X),arch(b,54),arch(b+54+G,54)),b+108+G,12,11
    if c=='r': return P(rect(0,0,S,X),f'M{b} {-X}h34a34 34 0 0 1 -34 34Z'),b+34,12,1
    if c=='u': return P(cup(0,58),rect(58+G,0,S,X)),58+G+S,11,12
    if c=='o': return ring(52,50,52,S,0,180)+ring(52,50,52,S,180,360),104,6,6
    if c=='e':   # bowl and bar in one outline
        R,q,cx,cy,lo,hi=51,25,51,50,38,59
        a=math.radians(316); px=lambda r:cx+r*math.cos(a); py=lambda r:-(cy+r*math.sin(a)); ex=lambda r,y:cx+math.sqrt(r*r-(y-cy)**2)
        return f'M{f(ex(R,lo))} {-lo}A{R} {R} 0 1 0 {f(px(R))} {f(py(R))}L{f(px(q))} {f(py(q))}A{q} {q} 0 1 1 {f(ex(q,hi))} {-hi}H{S+G-1}V{-lo}Z',102,6,5
    if c=='a': return P(bowl(0,64,1),rect(64+G,0,S,X)),64+G+S,6,12
    if c=='b': return P(rect(0,0,S,A),bowl(b,64)),b+64,12,6
    if c=='p': return P(rect(0,DE,S,X-DE),bowl(b,64)),b+64,12,6
    if c=='l': return rect(0,0,S,A),S,12,12
    if c=='t': return P(rect(16,0,S,132),rect(0,X-S+3,16,S-3),rect(16+S+G,X-S+3,22,S-3)),16+S+G+22,3,3
    if c=='y':
        w=58+G+S; return P(cup(0,58),f'M{w} {-X}V0A42 42 0 0 1 {w-42} 42H14V{42-S+2}H{w-42}A{42-S+2} {42-S+2} 0 0 0 {w-S+0} 0V{-X}Z'),w,11,11
KERN={'Fo':-8,'Fa':-8,'rt':0,'Th':-2,'yy':0,'Co':-2}
def text(s,tr=0):
    import re
    x=0;out=[];prev=''
    for c in s:
        if c==' ': x+=44; prev='';continue
        d,w,l,r=glyph(c); x+=(l if prev or x else 0)+KERN.get(prev+c,0)
        out.append(f'<path transform="translate({f(x)} 0)" d="{d}"/>'); x+=w+r+tr; prev=c
    return ''.join(out),x
