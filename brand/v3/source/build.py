"""python3 build.py : writes ../logos/*.svg and ../comma.html"""
import json,math,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
f=lambda v:('%.2f'%v).rstrip('0').rstrip('.')
def comma(th=70,ri=170,join=140,R=200,r=100):   # a coin, one long arc and one short one
    c=lambda a:(math.cos(math.radians(a)),math.sin(math.radians(a)))
    tx,ty=-(R-r)+R*c(th)[0],R*c(th)[1]; jx,jy=r*c(join)[0],r*c(join)[1]
    return f'M{r} 0A{R} {R} 0 0 1 {f(tx)} {f(ty)}A{ri} {ri} 0 0 0 {f(jx)} {f(jy)}A{r} {r} 0 1 1 {r} 0Z'
K=comma(); BOX='-100 -100 200 288'; M,B,W,X='#ffb61e','#2e0a3a','#ffffff','#000000'
def nest(c,k=.42): # the small comma is a hole, wound the other way
    r=100*k;R=200*k;ri=170*k;t=math.radians(70);j=math.radians(140);tx,ty=(-100+200*math.cos(t))*k,200*math.sin(t)*k;jx,jy=r*math.cos(j),r*math.sin(j)
    return f'<path fill="{c}" fill-rule="evenodd" d="{K}M{f(r)} 0A{f(R)} {f(R)} 0 0 1 {f(tx)} {f(ty)}A{f(ri)} {f(ri)} 0 0 0 {f(jx)} {f(jy)}A{f(r)} {f(r)} 0 1 1 {f(r)} 0Z"/>'
wrap=lambda b,s,t='The Fortune Fable Company':f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{b}" role="img" aria-label="{t}"><title>{t}</title>{s}</svg>'
L=json.load(open('letters.json')); cap=L['cap']; lead=182; k=.3
def tail(x,y,c): return f'<path fill="{c}" transform="translate({f(x+10+100*k)} {f(y-100*k+14)}) scale({k})" d="{K}"/>'
def logo(c,a): w=max(L['l1'][1],L['l2'][1]+76); return wrap(f'0 {-cap-4:.1f} {f(w)} {f(cap+lead+66)}',f'<path fill="{c}" d="{L["l1"][0]}"/><path fill="{c}" transform="translate(0 {lead})" d="{L["l2"][0]}"/>'+tail(L['l2'][1],lead,a))
def one(c,a): return wrap(f'0 {-cap-4:.1f} {f(L["l0"][1]+76)} {f(cap+66)}',f'<path fill="{c}" d="{L["l0"][0]}"/>'+tail(L['l0'][1],0,a))
sym=lambda c:wrap(BOX,nest(c),'Comma symbol'); solid=lambda c:wrap(BOX,f'<path fill="{c}" d="{K}"/>','Comma')
icon=lambda bg,c,s=0:wrap('0 0 512 512',f'<rect width="512" height="512" rx="112" fill="{bg}"/><g transform="translate(256 {204 if s else 206}) scale({1.36 if s else 1.16})">'+(f'<path fill="{c}" d="{K}"/>' if s else nest(c))+'</g>','App icon')
def silk(c,rows=4,cols=11):
    s=''
    for r in range(rows):
        for q in range(cols): s+=f'<g transform="translate({q*230+(r%2)*115} {r*250}) rotate({180 if r%2 else 0})">{nest(c)}</g>'
    return f'<svg viewBox="-40 -30 {(cols-1)*230} {(rows-1)*250+30}" preserveAspectRatio="xMidYMid slice" aria-hidden="true">{s}</svg>'
for n,s in {'logo-brinjal-mango':logo(B,M),'logo-black':logo(X,X),'logo-white':logo(W,W),'logo-white-mango':logo(W,M),'logo-one-line-black':one(X,X),'symbol-brinjal':sym(B),'symbol-black':sym(X),'comma-solid-black':solid(X),'app-icon':icon(M,B),'favicon':icon(M,B,1),'pattern-silk':silk(B).replace('<svg ','<svg xmlns="http://www.w3.org/2000/svg" ')}.items(): open(f'../logos/{n}.svg','w').write(s)
p=open('page.html').read()
for a,v in dict(LOGO=logo('currentColor','var(--a,currentColor)'),ONE=one('currentColor','var(--a,currentColor)'),SYM=sym('currentColor'),ICON=icon(M,B),ICONS=icon(M,B,1),SILK=silk('currentColor'),K=K,NEST=nest('currentColor')).items():
    assert '{{'+a+'}}' in p,a; p=p.replace('{{'+a+'}}',v)
assert '{{' not in p; open('../comma.html','w').write(p); print(len(p))
