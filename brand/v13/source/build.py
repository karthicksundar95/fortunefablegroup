"""uv run --with shapely python build.py [shapes_dir] : writes ../logos, ../six-lines.html and optional 3D shapes"""
import os,sys,json,re; sys.dont_write_bytecode=True; os.chdir(os.path.dirname(os.path.abspath(__file__)))
from mark import *
import draw
f=lambda v:f'{v:.2f}'.rstrip('0').rstrip('.'); N='Fortune Fable Group'; INK,GOLD,DEEP='#0b0c0e','#cdbd9b','#73623f'
W,GP,R0,H,L1,L2=22,8,22,236,132,116; D=W+GP/2; M2=2*D+GP+W; Rc=R0+W/2; X=[GP/2+W/2+i*(W+GP) for i in range(3)]
BIG=whole(aaru()); SM=tiny(c=26,d=20,s=46,a=36,m=92,X=130)
cen=lambda g:(lambda b:T(g,-(b[0]+b[2])/2,-(b[1]+b[3])/2))(g.bounds)
G={'mark':cen(BIG),'small':cen(SM)}
path=lambda g:''.join('M'+'L'.join(f'{f(x)} {f(y)}' for x,y in list(r.coords)[:-1])+'Z' for p in getattr(g,'geoms',[g]) for r in [p.exterior,*p.interiors])
P={k:path(g.simplify(.03)) for k,g in G.items()}
one,w1=draw.text('FORTUNE FABLE GROUP')
svg=lambda b,s:f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{b}" role="img" aria-label="{N}"><title>{N}</title>{s}</svg>'
def sym(k,c,sq=0):
    a,b,x,y=G[k].bounds;m=max(x-a,y-b); return svg(f'{f(-m/2)} {f(-m/2)} {f(m)} {f(m)}' if sq else f'{f(a)} {f(b)} {f(x-a)} {f(y-b)}',f'<path fill="{c}" fill-rule="evenodd" d="{P[k]}"/>')
def lock(k,c,a):
    x0,y0,x1,y1=G[k].bounds;w=x1-x0;h=y1-y0; return svg(f'0 0 {f(w+80+w1)} {f(h)}',f'<path fill="{a}" transform="translate({f(w/2)} {f(h/2)})" d="{P[k]}"/><path fill="{c}" transform="translate({f(w+80)} {f(h/2+50)})" d="{one}"/>')
def stack(k,c,a):
    x0,y0,x1,y1=G[k].bounds;h=y1-y0;s=.42 if 0 else .5;tw=w1*s; return svg(f'0 0 {f(tw)} {f(h+130)}',f'<path fill="{a}" transform="translate({f(tw/2)} {f(h/2)})" d="{P[k]}"/><path fill="{c}" transform="translate(0 {f(h+128)}) scale({s})" d="{one}"/>')
for k in G:
    for n,s in {'symbol-champagne':sym(k,GOLD),'symbol-black':sym(k,'#000'),'symbol-white':sym(k,'#fff'),'logo-on-dark':lock(k,'#fff',GOLD),'logo-on-light':lock(k,INK,DEEP),'stacked-on-dark':stack(k,'#fff',GOLD),'stacked-on-light':stack(k,INK,DEEP)}.items(): open(f'../logos/{k}-{n}.svg','w').write(s)
# strokes as centre lines, numbered left to right
def st(i,sg):
    x=X[i]
    if i==0: d=f'M{f(sg*x)} {H}V{f(2*D+GP)}'
    else:
        y=(0,0,M2)[i]+W/2; d=f'M{f(sg*x)} {H}V{f(y+Rc)}A{f(Rc)} {f(Rc)} 0 0 {1 if sg>0 else 0} {f(sg*(x+Rc))} {f(y)}H{sg*(0,L1,L2)[i]}'
    return d
S=[st(2,-1),st(1,-1),st(0,-1),st(0,1),st(1,1),st(2,1)]; dot=lambda c='':f'<circle class="dot {c}" cx="0" cy="{f(D)}" r="{f(D+1)}"/>'
VB=f'{-L1-2} -2 {2*L1+4} {H+4}'
def strokes(cl='',i=''): return f'<svg class="s {cl}" {i} viewBox="{VB}" role="img" aria-label="Six lines and a dot">'+''.join(f'<path class="l l{j+1}" pathLength="1" d="{d}"/>' for j,d in enumerate(S))+dot()+'</svg>'
def plan():
    u=1.2;o=[]; ln_=lambda a,b,c,d:f'<line x1="{f(a)}" y1="{f(b)}" x2="{f(c)}" y2="{f(d)}"/>'; tx=lambda x,y,t,a='middle':f'<text x="{f(x)}" y="{f(y)}" text-anchor="{a}">{t}</text>'
    g=[ln_(x,-26,x,H+16) for x in sorted({sg*(X[i]+e*W/2) for i in range(3) for e in(1,-1) for sg in(1,-1)})]+[ln_(-L1-24,y,L1+24,y) for y in(0,W,2*D,2*D+GP,M2,M2+W,H)]
    c=[f'<circle cx="{f(sg*(X[i]+Rc))}" cy="{f((0,0,M2)[i]+W/2+Rc)}" r="{f(R0)}"/>' for i in(1,2) for sg in(1,-1)]+[f'<circle cx="0" cy="{f(D)}" r="{f(D+1)}"/>']
    t=tx(X[1],H+34,'22')+tx(-X[1],H+34,'22')+tx(X[2],H+34,'22')+tx(-X[2],H+34,'22')+tx(0,-34,'dot 54')+tx(L1+30,W+GP+2*D-16,'gap 8','start')+tx(-L1-30,W/2+4,'22','end')+tx(-L1-30,M2+W/2+4,'22','end')
    return f'<svg class="plan" viewBox="{-L1-64} -54 {2*L1+148} {H+100}" role="img" aria-label="Construction drawing: every line is 22 units wide, every gap 8, the dot 54"><path fill="currentColor" d="{path(BIG.simplify(.03))}"/><g class="gr">{"".join(g)}{"".join(c)}</g>{t}</svg>'
if len(sys.argv)>1:
    base=json.load(open(sys.argv[1]+'/shapes.json')); r=lambda c:[[round(x,2),round(-y,2)] for x,y in list(c.coords)[:-1]]
    k=300/264
    for n,g in (('aaru',G['mark']),):
        g=af.scale(g,k,k,origin=(0,0)).simplify(.003).buffer(-1.4,quad_segs=10).buffer(1.4,quad_segs=10).simplify(.02); base['sym']=[dict(o=r(p.exterior),h=[r(i) for i in p.interiors]) for p in g.geoms]; json.dump(base,open(f'{sys.argv[1]}/shapes-{n}.json','w'))
if os.path.exists('page.html'):
    p=open('page.html').read()
    for a,b in {'PLAN':plan(),'LIVE':strokes('live','id="lv"'),'FFS':strokes('ffs'),'LAMP':strokes('lamp'),'SIX':strokes('sx')}.items(): p=p.replace('{{%s}}'%a,b)
    p=re.sub(r'\{\{(\w+):(\w+)\}\}',lambda m:dict(S=lambda k:sym(k,'currentColor'),Q=lambda k:sym(k,'currentColor',1),L=lambda k:lock(k,'currentColor','var(--a,currentColor)'),K=lambda k:stack(k,'currentColor','var(--a,currentColor)'))[m[1]](m[2]),p)
    assert '{{' not in p; open('../six-lines.html','w').write(p); print(len(p))
