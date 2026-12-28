"""python3 build.py : writes ../logos/*.svg and ../brand-sheet.html"""
import os; os.chdir(os.path.dirname(os.path.abspath(__file__)))
from draw import *
INK,GOLD,DEEP,GREY,W,X='#0b0c0e','#cdbd9b','#73623f','#6b6e75','#ffffff','#000000'
T='Fortune Fable Group'
svg=lambda b,s,t=T:f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{b}" role="img" aria-label="{t}"><title>{t}</title>{s}</svg>'
g=lambda c,s,t='':f'<g fill="{c}"'+(f' transform="{t}"' if t else '')+f'>{s}</g>'
p=lambda d:f'<path d="{d}"/>'
one,w1=text('FORTUNE FABLE GROUP'); a2,wa=text('FORTUNE FABLE'); b2,wb=text('GROUP')
def symbol(c,d=BIG): return svg('-174 0 348 284',g(c,sym(d)),T+' symbol')
def name(c): return svg(f'0 -102 {f(w1)} 104',g(c,p(one)))
def horizontal(c,a):  # symbol height 2.1 caps, name on one line
    k=.74; return svg(f'0 0 {f(348*k+84+w1)} {f(284*k)}',g(a,sym(BIG),f'translate({f(174*k)} 0) scale({k})')+g(c,p(one),f'translate({f(348*k+84)} {f(100*k+26)})'))
def two(c,a):
    k=1; return svg(f'0 0 {f(348+92+wa)} 284',g(a,sym(BIG),'translate(174 0)')+g(c,p(a2),'translate(440 112)')+g(c,p(b2),'translate(440 268)'))
def centred(c,a):
    k=1.9; return svg(f'0 0 {f(w1)} {f(284*k+250)}',g(a,sym(BIG),f'translate({f(w1/2)} 0) scale({k})')+g(c,p(one),f'translate(0 {f(284*k+248)})'))
def icon(bg,c,d=BIG,k=1.06): return svg('0 0 512 512',f'<rect width="512" height="512" rx="112" fill="{bg}"/>'+g(c,sym(d),f'translate(256 {f(256-137*k)}) scale({k})'),T+' app icon')
files={'horizontal-on-dark':horizontal(W,GOLD),'horizontal-on-light':horizontal(INK,DEEP),'horizontal-black':horizontal(X,X),'horizontal-white':horizontal(W,W),
'two-line-on-dark':two(W,GOLD),'two-line-on-light':two(INK,DEEP),'two-line-black':two(X,X),'centred-on-dark':centred(W,GOLD),'centred-on-light':centred(INK,DEEP),'centred-black':centred(X,X),
'name-black':name(X),'name-white':name(W),'symbol-champagne':symbol(GOLD),'symbol-black':symbol(X),'symbol-white':symbol(W),'symbol-small-black':symbol(X,SMALL),'app-icon':icon(INK,GOLD),'favicon':icon(INK,GOLD,SMALL,1.24)}
for n,s in files.items(): open(f'../logos/{n}.svg','w').write(s)
CC,A='currentColor','var(--a,currentColor)'
def steps():
    F=lambda o:f'<path d="{BIG}" opacity="{o}"/>'; M=lambda o:f'<path transform="scale(-1 1)" d="{BIG}" opacity="{o}"/>'
    v=lambda s:f'<svg viewBox="-174 0 348 284" fill="currentColor" aria-hidden="true">{s}</svg>'
    return v(F(1)+M(.09)),v(F(.09)+M(1)),v(F(1)+M(1))
s1,s2,s3=steps()
FA,wf=text('FAE')
page=open('page.html').read()
for k,v in dict(H=horizontal(CC,A),TWO=two(CC,A),CEN=centred(CC,A),NAME=name(CC),SYM=symbol(CC),S1=s1,S2=s2,S3=s3,ICON=icon(INK,GOLD),ICONS=icon(INK,GOLD,SMALL,1.24),SMALL=symbol(CC,SMALL),
  DETAIL=svg(f'-2 -102 {f(wf+4)} 104',g(CC,p(FA)),'Letters F, A and E')).items():
    assert '{{'+k+'}}' in page,k; page=page.replace('{{'+k+'}}',v)
assert '{{' not in page; open('../brand-sheet.html','w').write(page); print(len(page))
def lum(h): c=[int(h[i:i+2],16)/255 for i in (1,3,5)]; c=[x/12.92 if x<=.03928 else ((x+.055)/1.055)**2.4 for x in c]; return .2126*c[0]+.7152*c[1]+.0722*c[2]
cr=lambda a,b:round((max(lum(a),lum(b))+.05)/(min(lum(a),lum(b))+.05),1)
print('contrast gold/ink',cr(GOLD,INK),'deep/white',cr(DEEP,W),'deep/porcelain',cr(DEEP,'#eceeef'),'grey/white',cr(GREY,W),'soft/ink',cr('#a9acb2',INK))
