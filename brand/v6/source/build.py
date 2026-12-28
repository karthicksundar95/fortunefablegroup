"""uv run --with shapely python build.py [shapes_dir] : writes ../logos, ../symbols.html and optional 3D shape files"""
import os,sys,json; sys.dont_write_bytecode=True; os.chdir(os.path.dirname(os.path.abspath(__file__)))
from marks import *
import draw
f=draw.f; T='Fortune Fable Group'; INK,GOLD,DEEP='#0b0c0e','#cdbd9b','#73623f'
def fit(g,w=300,h=270):
    a,b,c,d=g.bounds;k=min(w/(c-a),h/(d-b)); return af.scale(af.translate(g,-(a+c)/2,-(b+d)/2),k,k,origin=(0,0))
M=dict(doors=fit(doors(2,230,270,30,18,.55)),star=fit(star(150,19,7),284,284),flame=fit(flame()),conch=fit(conch(),290,260),leaves=fit(fan(5,132,220,62,8,.55),330,270))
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
        g=g.simplify(.003).buffer(-2,quad_segs=10).buffer(2,quad_segs=10).simplify(.04 if k=='conch' else .003)
        base['sym']=[dict(o=r(p.exterior),h=[r(i) for i in p.interiors]) for p in getattr(g,'geoms',[g])]
        json.dump(base,open(f'{sys.argv[1]}/shapes-{k}.json','w'))
if os.path.exists('page.html'):
    p=open('page.html').read(); import re
    p=re.sub(r'\{\{(\w+):(\w+)\}\}',lambda m:dict(S=lambda k:sym(k,'currentColor'),Q=lambda k:sym(k,'currentColor',1),L=lambda k:lock(k,'currentColor','var(--a,currentColor)'))[m[1]](m[2]),p)
    assert '{{' not in p; open('../symbols.html','w').write(p); print(len(p))
