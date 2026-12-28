"""uv run --with shapely python build.py [shapes_dir] : writes ../logos, ../lines.html and optional 3D shape files"""
import os,sys,json; sys.dont_write_bytecode=True; os.chdir(os.path.dirname(os.path.abspath(__file__)))
from arumugam import *
import draw
f=draw.f; T='Fortune Fable Group'; INK,GOLD,DEEP='#0b0c0e','#cdbd9b','#73623f'
def fit(g,w=300,h=270):
    a,b,c,d=g.bounds;k=min(w/(c-a),h/(d-b)); return af.scale(af.translate(g,-(a+c)/2,-(b+d)/2),k,k,origin=(0,0))
BIG=dict(s=34,g=13,r=112,X=(236,200),cut=.6,arm=53,dg=15,dot=20.5)
M=dict(lines=fit(mayil(**BIG),300,290),small=fit(mayil(s=36,g=18,r=112,X=(240,206),cut=.5,arm=48,dg=17,dot=23),300,290),six=fit(rosette(.52,20,7,92),290,290),kolam=fit(knot(1.9,24,7.5,50,19,at=94),300,290))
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
    g=mayil(**BIG); q=47; hi=U([g.intersection(box(125,-1,400,35)),g.intersection(box(104,q-1,400,q+35)),g.intersection(box(83,2*q-4,400,2*q+39))]); A,Bb,C,D=g.bounds
    p=p.replace('{{REVEAL}}',f'<svg id="rv" viewBox="{f(A-4)} {f(Bb-4)} {f(C-A+8)} {f(D-Bb+8)}" role="img" aria-label="The symbol, with its three level lines and dot highlighted"><path class="body" fill="currentColor" fill-rule="evenodd" d="{path(g)}"/><path class="v" fill="#fff" d="{path(hi)}"/></svg>')
    assert '{{' not in p; open('../lines.html','w').write(p); print(len(p))
