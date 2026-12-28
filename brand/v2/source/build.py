"""python3 build.py : writes ../logos/*.svg and ../brand-book.html. Lettering and symbol are drawn here from arcs and straight lines; no font is used for either."""
import json,os,sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from lettering import text,rect,f
from marks import kolam,KE
S,G,H,W1,R1,D1,W2,R2,H2,D2=34,8,200,130,66,134,88,58,126,68
def arm(x,W,h,down,R,s=S):
    q=R-s; return f'M{f(x)} {-h}H{f(x+W-R)}A{R} {R} 0 0 1 {f(x+W)} {f(-h+R)}V{-down}H{f(x+W-s)}V{f(-h+R)}A{q} {q} 0 0 0 {f(x+W-R)} {f(-h+s)}H{f(x)}Z'
trunk=f'M0 {-H}h{S}V0H0Z'
def branches(x=0,landed=False,g=G): return arm(x+S+g,W1,H,0 if landed else D1,R1)+arm(x+S+g,W2,H2,D2,R2)
def sym(g=G): return trunk+branches(0,False,g), S+g+W1
def grove(n): return trunk+''.join(branches(i*(G+W1),i<n-1) for i in range(n)), S+n*(G+W1)
F,FW=sym(); FS,FSW=sym(15)
L1,w1=text('The Fortune'); L2,w2=text('Fable Company'); L,w0=text('The Fortune Fable Company')
wrap=lambda box,body,t='The Fortune Fable Company':f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{box}" role="img" aria-label="{t}"><title>{t}</title>{body}</svg>'
LEAD=186; ty=lambda a,b:f'<g transform="translate({f(a)} {f(b)})">'
two=lambda x,y:ty(x,y)+L1+'</g>'+ty(x,y+LEAD)+L2+'</g>'
K=(142+LEAD)/H                       # symbol height = cap line to second baseline
def symbol(c,small=False): d,w=(FS,FSW) if small else (F,FW); return wrap(f'0 {-H} {w} {H}',f'<path fill="{c}" d="{d}"/>','The Fortune Fable Company symbol')
def lockup(c,c2=None): x=FW*K+66; return wrap(f'0 -142 {f(x+w2)} {142+LEAD+44}',f'<path fill="{c2 or c}" transform="translate(0 {LEAD}) scale({K})" d="{F}"/><g fill="{c}">{two(x,0)}</g>')
def word(c): return wrap(f'0 -142 {f(w2)} {142+LEAD+44}',f'<g fill="{c}">{two(0,0)}</g>')
def line(c): return wrap(f'0 -146 {f(w0)} 192',f'<g fill="{c}">{L}</g>')
def icon(bg,c,small=False,rx=112):
    d,w=(FS,FSW) if small else (F,FW); k=(350 if small else 290)/H
    return wrap('0 0 512 512',f'<rect width="512" height="512" rx="{rx}" fill="{bg}"/><path fill="{c}" transform="translate({f((512-w*k)/2)} {f((512+H*k)/2)}) scale({k})" d="{d}"/>','App icon')
def pattern(c,rows=4,cols=5):
    d,w=grove(cols); return wrap(f'0 {-H} {f(w-60)} {rows*(H+26)-26}',''.join(f'<path fill="{c}" transform="translate({-(i%2)*69} {i*(H+26)})" d="{d}"/>' for i in range(rows)),'Grove pattern')
CAN,TIP,W,B='#0e3b2c','#ff9c8f','#ffffff','#000000'
for n,s in {'symbol-canopy':symbol(CAN),'symbol-black':symbol(B),'symbol-white':symbol(W),'symbol-small-black':symbol(B,1),'lockup-canopy':lockup(CAN),'lockup-black':lockup(B),'lockup-white':lockup(W),'lockup-white-and-root-tip':lockup(W,TIP),'wordmark-two-line-black':word(B),'wordmark-one-line-black':line(B),'app-icon':icon(CAN,TIP),'favicon':icon(CAN,TIP,1),'pattern-canopy':pattern(CAN)}.items(): open(f'../logos/{n}.svg','w').write(s)
def kol(edges,sw=18):
    dots=[];[dots.append(p) for e in edges for p in e if p not in dots]; KE[tuple(dots)]={frozenset(e) for e in edges}
    i,b,_=kolam(dots,sw=sw,dot=0); return f'<svg viewBox="{b[0]:.1f} {b[1]:.1f} {b[2]:.1f} {b[3]:.1f}" aria-hidden="true">{i}</svg>'
def chain(*p): return list(zip(p,p[1:]))
KF=kol(chain((2,0),(1,0),(0,0),(0,1),(0,2),(0,3))+[((0,2),(1,2))],20)
KS=[kol(chain((0,1),(1,1),(2,1))+chain((1,0),(1,1),(1,2))),kol(chain((0,0),(0,1),(0,2))+chain((0,1),(1,1),(2,1))+chain((2,0),(2,1),(2,2))),kol(chain((0,2),(0,1),(1,1),(1,0))+chain((1,1),(2,1),(2,2))+[((1,1),(1,2))]),kol(chain((0,0),(1,0),(2,0),(2,1),(2,2),(1,2),(0,2))+[((2,1),(1,1))]),kol(chain((1,0),(1,1),(1,2))+chain((0,0),(1,0),(2,0))+chain((0,2),(1,2),(2,2)))]
def nested(n=3,s=28,g=11):
    o=''
    for k in range(n):
        r=s*.5+k*(s+g)+s*.5; i=r-s; o+=f'M{-r} 110V0A{r} {r} 0 0 1 {r} 0V110H{r-s}V0'+(f'A{i} {i} 0 0 0 {-i} 0' if i>.5 else 'H'+str(-i))+'V110Z'
    m=s*1+(n-1)*(s+g); return f'<svg viewBox="{-m} {-m} {2*m} {m+110}" aria-hidden="true"><path fill="currentColor" d="{o}"/></svg>'
old=json.load(open('../../source/data.json'))['type']
def oldword(t): d=old[t]; a,b=d['l1'],d['l2']; return f'<svg viewBox="0 -160 {max(a[1],b[1])} 390" role="img" aria-label="The Fortune Fable Company"><path fill="currentColor" d="{a[0]}"/><path fill="currentColor" transform="translate(0 176)" d="{b[0]}"/></svg>'
letters=''
for c in 'TheFortunablCmpy':
    if c in letters: continue
    letters+=c
uniq=''.join(dict.fromkeys('TheFortunablCmpy'))
def let(c): b,w=text(c); return f'<svg viewBox="-4 -146 {f(w)} 196" aria-hidden="true"><g fill="currentColor">{b}</g></svg>'
R=dict(LOCK=lockup('currentColor'),LOCK2=lockup(W,TIP),LINE=line('currentColor'),SYM=symbol('currentColor'),ICON=icon(CAN,TIP),ICONS=icon(CAN,TIP,1),PAT=pattern('currentColor'),LET=''.join(map(let,uniq)),KF=KF,KS=''.join(KS),NEST=nested(),OA=oldword('anek'),OT=oldword('tiro'),
 GEO=json.dumps(dict(t=trunk,a=branches(0,True),z=branches(0,False),p=G+W1,s=S,h=H)))
p=open('page.html').read()
for k,v in R.items():
    assert '{{'+k+'}}' in p,k; p=p.replace('{{'+k+'}}',v)
assert '{{' not in p; open('../brand-book.html','w').write(p); print(len(p))
