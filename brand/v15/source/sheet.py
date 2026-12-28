import sys,json; sys.dont_write_bytecode=True
from kolamff import *
assert len(ALL)==20
def fit(g,s=200):
    a,b,c,d=g.bounds;k=min(s/(c-a),s/(d-b),s*.9/math.sqrt((c-a)*(d-b))); return af.scale(af.translate(g,-(a+c)/2,-(b+d)/2),k,k,origin=(0,0))
f=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.')
def path(g): return ''.join('M'+'L'.join(f'{f(x)} {f(y)}' for x,y in list(r.coords)[:-1])+'Z' for p in getattr(g,'geoms',[g]) if p.geom_type=='Polygon' and p.area>1 for r in [p.exterior,*p.interiors])
M=[(k,n,m,g,path(fit(s()).simplify(.04))) for k,n,m,g,s in ALL]
if __name__=='__main__':
    open(sys.argv[1],'w').write('<body style="margin:0;background:#0b0c0e;color:#cdbd9b;display:grid;grid-template-columns:repeat(10,1fr);font:12px Arial">'+''.join(f'<div style="padding:14px 20px"><svg viewBox="-104 -104 208 208"><path fill="#cdbd9b" fill-rule="evenodd" d="{p}"/></svg>{i+1} {k}</div>' for i,(k,n,m,g,p) in enumerate(M)))
