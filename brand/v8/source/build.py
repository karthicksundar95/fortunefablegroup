"""uv run --with shapely python build.py [shapes_dir] : writes ../logos, ../kolam.html and optional 3D shape files"""
import os,sys,json; sys.dont_write_bytecode=True; os.chdir(os.path.dirname(os.path.abspath(__file__)))
from aytham import *
import draw
f=draw.f; T='Fortune Fable Group'; INK,GOLD,DEEP='#0b0c0e','#cdbd9b','#73623f'
def fit(g,w=300,h=270):
    a,b,c,d=g.bounds;k=min(w/(c-a),h/(d-b)); return af.scale(af.translate(g,-(a+c)/2,-(b+d)/2),k,k,origin=(0,0))
M=dict(kolam=fit(knot(1.9,24,7.5,50,19,at=94),300,290),small=fit(knot(1.9,30,10,50,20,at=95),300,290),pages=fit(pagesdots(23,10),290,284))
def path(g): return ''.join('M'+'L'.join(f'{f(x)} {f(y)}' for x,y in list(r.coords)[:-1])+'Z' for p in getattr(g,'geoms',[g]) for r in [p.exterior,*p.interiors])
P={k:path(g.simplify(.03)) for k,g in M.items()}
svg=lambda b,s:f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{b}" role="img" aria-label="{T}"><title>{T}</title>{s}</svg>'
one,w1=draw.text('FORTUNE FABLE GROUP')
def sym(k,c,sq=0):
    a,b,cc,d=M[k].bounds; m=max(cc-a,d-b)
    return svg(f'{f(-m/2)} {f(-m/2)} {f(m)} {f(m)}' if sq else f'{f(a)} {f(b)} {f(cc-a)} {f(d-b)}',f'<path fill="{c}" fill-rule="evenodd" d="{P[k]}"/>')
def lock(k,c,a): # symbol left, name centred on it
    x0,y0,x1,y1=M[k].bounds;s=.86;w=(x1-x0)*s;h=(y1-y0)*s
    return svg(f'0 0 {f(w+78+w1)} {f(h)}',f'<path fill="{a}" fill-rule="evenodd" transform="translate({f(w/2)} {f(h/2)}) scale({s})" d="{P[k]}"/><path fill="{c}" transform="translate({f(w+78)} {f(h/2+50)})" d="{one}"/>')
for k in M:
    for n,s in {'symbol-champagne':sym(k,GOLD),'symbol-black':sym(k,'#000'),'logo-on-dark':lock(k,'#fff',GOLD),'logo-on-light':lock(k,INK,DEEP)}.items(): open(f'../logos/{k}-{n}.svg','w').write(s)
if len(sys.argv)>1:
    base=json.load(open(sys.argv[1]+'/shapes.json'))
    r=lambda c:[[round(x,2),round(-y,2)] for x,y in list(c.coords)[:-1]]
    for k,g in M.items():
        g=g.simplify(.003).buffer(-1.6,quad_segs=10).buffer(1.6,quad_segs=10).simplify(.02)
        base['sym']=[dict(o=r(p.exterior),h=[r(i) for i in p.interiors]) for p in getattr(g,'geoms',[g])]
        json.dump(base,open(f'{sys.argv[1]}/shapes-{k}.json','w'))
if os.path.exists('page.html'):
    p=open('page.html').read(); import re
    p=re.sub(r'\{\{(\w+):(\w+)\}\}',lambda m:dict(S=lambda k:sym(k,'currentColor'),Q=lambda k:sym(k,'currentColor',1),L=lambda k:lock(k,'currentColor','var(--a,currentColor)'))[m[1]](m[2]),p)
    raw=knot(1.9,24,7.5,50,19,at=94); a,bb,c,d=raw.bounds; pts=[]
    F=lambda t:(50*(math.sin(t)+1.9*math.sin(2*t)),-50*(math.cos(t)-1.9*math.cos(2*t)))
    line=LineString([F(2*math.pi*i/480) for i in range(481)]); test=line.buffer(12); best=max((rot(line,k*30) for k in range(12)),key=lambda l:l.buffer(12).intersection(raw).area)
    L=list(best.coords); dots=''.join(f'<circle cx="{f(x)}" cy="{f(y)}" r="19"/>' for x,y in [cs(94,-90+120*i) for i in range(3)])
    view=f'{f(a-3)} {f(bb-3)} {f(c-a+6)} {f(d-bb+6)}'
    p=p.replace('{{DOTS}}',f'<svg viewBox="{view}" fill="currentColor" role="img" aria-label="Three dots, one above two">{dots}</svg>')
    p=p.replace('{{DRAW}}',f'<svg id="draw" viewBox="{view}" fill="currentColor" role="img" aria-label="One line loops around the three dots"><g>{dots}</g><path class="ln" pathLength="100" fill="none" stroke="currentColor" stroke-width="24" d="M'+'L'.join(f'{f(x)} {f(y)}' for x,y in L)+f'Z"/><path class="fin" fill-rule="evenodd" d="{path(raw)}"/></svg>')
    assert '{{' not in p; open('../kolam.html','w').write(p); print(len(p))
