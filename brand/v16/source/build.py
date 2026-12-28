"""uv run --with shapely python build.py : writes ../logos and ../brand-sheet.html"""
import os,sys,re; sys.dont_write_bytecode=True; os.chdir(os.path.dirname(os.path.abspath(__file__)))
from lock import *
import draw
f=lambda v:f'{v:.2f}'.rstrip('0').rstrip('.'); N='Fortune Fable Group'; INK,GOLD,DEEP='#0b0c0e','#cdbd9b','#73623f'; W=250
pt=lambda p:'M'+'L'.join(f'{f(x)} {f(y)}' for x,y in list(p.exterior.coords)[:-1])+'Z'
D={}
for k,v in(('big',BIG),('small',SMALL)):
    a,b=lock(**v); H=b.bounds[3]; assert abs(a.area-b.area)<1e-6 and abs(a.distance(b)-v['gap'])<1e-6; D[k]=(pt(a.simplify(.01)),pt(b.simplify(.01)),H)
H=D['big'][2]
name,w1=draw.text('FORTUNE FABLE GROUP'); l1,wa=draw.text('FORTUNE FABLE'); l2,wb=draw.text('GROUP')
svg=lambda b,s:f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{b}" role="img" aria-label="{N}"><title>{N}</title>{s}</svg>'
P=lambda k,c,t='':f'<path fill="{c}" {t} d="{D[k][0]}{D[k][1]}"/>'
def sym(k='big',c='currentColor',sq=0): h=D[k][2]; return svg(f'0 {f((h-W)/2)} {W} {W}' if sq else f'0 0 {W} {f(h)}',P(k,c))
def hor(c='currentColor',a='var(--a,currentColor)'): return svg(f'0 0 {f(W+72+w1*1.15)} {f(H)}',P('big',a)+f'<path fill="{c}" transform="translate({W+72} {f(H/2+57.5)}) scale(1.15)" d="{name}"/>')
def two(c='currentColor',a='var(--a,currentColor)'): return svg(f'0 0 {f(W+56+wa*.82)} {f(H)}',P('big',a)+f'<path fill="{c}" transform="translate({W+56} 82) scale(.82)" d="{l1}"/><path fill="{c}" transform="translate({W+56} {f(H)}) scale(.82)" d="{l2}"/>')
def cen(c='currentColor',a='var(--a,currentColor)'): s=.52;t=w1*s; return svg(f'0 0 {f(t)} {f(H+122)}',P('big',a,f'transform="translate({f(t/2-125)} 0)"')+f'<path fill="{c}" transform="translate(0 {f(H+121)}) scale({s})" d="{name}"/>')
def icon(k='small',r=22): return svg('0 0 100 100',f'<rect width="100" height="100" rx="{r}" fill="{INK}"/>'+P(k,GOLD,f'transform="translate(21 {f(50-D[k][2]*.116)}) scale(.232)"'))
nm=lambda c='currentColor':svg(f'0 -101 {f(w1)} 103',f'<path fill="{c}" d="{name}"/>')
F={}
for n,c,a in(('on-dark','#fff',GOLD),('on-light',INK,DEEP),('black','#000','#000'),('white','#fff','#fff')): F.update({f'horizontal-{n}':hor(c,a),f'two-line-{n}':two(c,a),f'centred-{n}':cen(c,a)})
F.update({'symbol-champagne':sym(c=GOLD),'symbol-bronze':sym(c=DEEP),'symbol-black':sym(c='#000'),'symbol-white':sym(c='#fff'),'symbol-small-black':sym('small','#000'),'symbol-small-champagne':sym('small',GOLD),'app-icon':icon(),'favicon':icon(r=14),'name-black':nm('#000'),'name-white':nm('#fff')})
for n,s in F.items(): open(f'../logos/{n}.svg','w').write(s)
a,b,_=D['big']
live=f'<svg id="lk" viewBox="0 0 {W} {f(H)}" role="img" aria-label="Two Fs sliding together into one block"><path class="fa" d="{a}"/><path class="fb" d="{b}"/></svg>'
pair=lambda x,y:f'<svg viewBox="0 0 {W} {f(H)}" aria-hidden="true"><path fill="{x}" d="{a}"/><path fill="{y}" d="{b}"/></svg>'
six=f'<svg viewBox="0 0 {W} {f(H)}" aria-hidden="true">'+''.join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>' for x,y,w,h,c in((0,0,48,H,'var(--d)'),(52,0,139,43,'var(--i)'),(52,104,139,43,'var(--i)'),(202,0,48,H,'var(--d)'),(59,52,139,43,'var(--i)'),(59,156,139,43,'var(--i)')))+'</svg>'
T=lambda x,y,t,an='middle':f'<text x="{x}" y="{y}" text-anchor="{an}">{t}</text>'
LN=lambda *q:'<line x1="%s" y1="%s" x2="%s" y2="%s"/>'%q
plan=f'<svg class="plan" viewBox="-46 -34 342 276" role="img" aria-label="Construction: stems 50 wide, arms 43 high, gap 9 everywhere"><path fill="currentColor" d="{a}{b}"/><g class="gr">'+''.join(LN(x,-14,x,H+14) for x in(0,50,59,191,200,250))+''.join(LN(-14,y,264,y) for y in(0,43,52,95,104,147,156,199))+'</g>'+T(25,-20,'50')+T(125,-20,'gap 9 everywhere')+T(225,-20,'50')+''.join(T(-20,y+4,'43','end') for y in(21.5,73.5,125.5,177.5))+T(125,H+32,'250 wide, 199 high')+'</svg>'
c=50
clear=f'<svg class="plan" viewBox="-70 -70 390 339" role="img" aria-label="Clear space: one stem width on every side"><rect x="-50" y="-50" width="350" height="299" fill="none" stroke="#6b6e75" stroke-dasharray="5 5"/><path fill="var(--d)" d="{a}{b}"/><g fill="#73623f33"><rect x="-50" y="0" width="50" height="{f(H)}"/><rect x="250" y="0" width="50" height="{f(H)}"/><rect x="0" y="-50" width="250" height="50"/><rect x="0" y="{f(H)}" width="250" height="50"/></g></svg>'
no=[('Do not pull the Fs apart',f'<svg viewBox="-30 -20 310 239"><path fill="currentColor" transform="translate(-24 -14)" d="{a}"/><path fill="currentColor" transform="translate(24 14)" d="{b}"/></svg>'),('Do not outline it',f'<svg viewBox="-30 -20 310 239"><path fill="none" stroke="currentColor" stroke-width="4" d="{a}{b}"/></svg>'),('Do not stretch it',f'<svg viewBox="-30 -20 310 239"><path fill="currentColor" transform="translate(-22 50) scale(1.18 .5)" d="{a}{b}"/></svg>'),('Do not tilt it',f'<svg viewBox="-30 -20 310 239"><path fill="currentColor" transform="rotate(-14 125 100) translate(19 15) scale(.85)" d="{a}{b}"/></svg>')]
R=dict(H=hor(),TWO=two(),CEN=cen(),SYM=sym(),SMALL=sym('small',sq=1),ICON=icon(),ICONS=icon(r=14),NAME=nm(),LIVE=live,S1=pair('var(--d)','#0b0c0e1c'),S2=pair('#0b0c0e1c','var(--d)'),S3=pair('var(--d)','var(--i)'),SIX=six,PLAN=plan,CLEAR=clear,NO=''.join(f'<div>{s.replace("<svg ","<svg aria-hidden=true ",1)}<p>{t}</p></div>' for t,s in no))
p=open('page.html').read()
for k,v in R.items(): assert '{{'+k+'}}' in p,k; p=p.replace('{{'+k+'}}',v)
assert '{{' not in p; open('../brand-sheet.html','w').write(p); print(len(p),len(F))
