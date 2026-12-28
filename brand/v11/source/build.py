"""uv run --with shapely python build.py : writes ../logos and ../fifty.html"""
import os,json; os.chdir(os.path.dirname(os.path.abspath(__file__)))
from sheet import *
import draw
N='Fortune Fable Group'; INK,GOLD,DEEP='#0b0c0e','#cdbd9b','#73623f'
one,w1=draw.text('FORTUNE FABLE GROUP')
def svg(b,s): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{b}" role="img" aria-label="{N}"><title>{N}</title>{s}</svg>'
for i,(k,n,m,g,p) in enumerate(M):
    P=lambda c,t='':f'<path fill="{c}" fill-rule="evenodd" {t} d="{p}"/>'
    H=w1*.62
    for nm,a,c in(('on-dark',GOLD,'#fff'),('on-light',DEEP,INK)):
        open(f'../logos/{i+1:02d}-{k}-{nm}.svg','w').write(svg(f'0 0 {f(H+300)} 220',P(a,'transform="translate(110 110)"')+f'<path fill="{c}" transform="translate(280 141) scale(.62)" d="{one}"/>'))
    open(f'../logos/{i+1:02d}-{k}-symbol-black.svg','w').write(svg('-110 -110 220 220',P('#000')))
defs='<svg width="0" height="0" style="position:absolute" aria-hidden="true"><symbol id="nm" viewBox="0 -102 %s 104"><path fill="currentColor" d="%s"/></symbol>%s</svg>'%(f(w1),one,''.join(f'<symbol id="m{i+1}" viewBox="-104 -104 208 208"><path fill="currentColor" fill-rule="evenodd" d="{p}"/></symbol>' for i,(k,n,m,g,p) in enumerate(M)))
use=lambda i,c='':f'<svg class="{c}" viewBox="-104 -104 208 208" aria-hidden="true"><use href="#m{i}" x="-104" y="-104" width="208" height="208"/></svg>'
name=f'<svg class="nm" viewBox="0 -102 {f(w1)} 104" role="img" aria-label="{N}"><use href="#nm" x="0" y="-102" width="{f(w1)}" height="104"/></svg>'
idx={k:i+1 for i,(k,*_) in enumerate(M)}
WHY=[('pillar','Best overall. Two Fs, a temple column, and wings that open upward. Simple enough to carve in stone.'),
('keystone','Best meaning. Separate stones lean on each other, and the parent is the one in the middle that locks them.'),
('interlock','Closest to a global giant. Plain, heavy and calm, like a bank or an investment house.'),
('banyan','Best roots story. Each new arch sends down its own root, as each company will.'),
('hills','Best quiet Murugan. Six hills for the six abodes. Others will see a simple pattern.')]
top=f'<div class="lead">{use(idx[WHY[0][0]])}{name}</div><ol class="top">'+''.join(f'<li><a href="#n{idx[k]}">{use(idx[k])}<span><b>{idx[k]}. {M[idx[k]-1][1]}</b>{t}</span></a></li>' for k,t in WHY)+'</ol>'
secs='';G=[]
for x in M:
    if x[3] not in G: G.append(x[3])
IN={LET:'Built from your initials.',TAM:'From Tamil letters, temples and homes.',FAB:'About stories.',FOR:'About growth and plenty.',GRP:'About many companies standing as one.',SIX:'Nothing here is labelled in the logo. The clue is the number six, or a peacock.'}
for j,g in enumerate(G):
    cells=''.join(f'<li id="n{i+1}"><button type="button" aria-pressed="false" data-n="{i+1}" aria-label="Shortlist {i+1}, {n}"><span class="no">{i+1}</span><span class="st">Shortlist</span>{use(i+1,"mk")}{name}</button><h3>{n}</h3><p>{m}</p></li>' for i,(k,n,m,gg,p) in enumerate(M) if gg==g)
    secs+=f'<section class="{"dk" if j%2==0 else "lt"}"><div class="in"><h2>{g}</h2><p class="sub">{IN[g]}</p><ul class="grid">{cells}</ul></div></section>'
t=open('page.html').read().replace('{{DEFS}}',defs).replace('{{TOP}}',top).replace('{{SECS}}',secs).replace('{{NAMES}}',json.dumps([x[1] for x in M]))
assert '{{' not in t; open('../fifty.html','w').write(t); print(len(t))
