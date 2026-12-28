import json,sys
from io import BytesIO
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont as inst
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
import uharfbuzz as hb
sys.path.insert(0,'.')
from marks import kolam,F7
def load(f,ax):
    t=TTFont(f'fonts/{f}.ttf')
    if ax: t=inst(t,ax)
    b=BytesIO(); t.save(b); return TTFont(BytesIO(b.getvalue())),hb.Font(hb.Face(b.getvalue()))
def run(F,s,tr=0):
    t,h=F; u=t['head'].unitsPerEm; k=200/u; gs=t.getGlyphSet(); b=hb.Buffer(); b.add_str(s); b.guess_segment_properties(); hb.shape(h,b)
    p=SVGPathPen(gs,ntos=lambda v:('%.1f'%v).rstrip('0').rstrip('.')); x=0
    for i,q in zip(b.glyph_infos,b.glyph_positions):
        assert i.codepoint!=0,s
        gs[t.getGlyphName(i.codepoint)].draw(TransformPen(p,(k,0,0,-k,(x+q.x_offset)*k,-q.y_offset*k))); x+=q.x_advance+tr*u
    return [p.getCommands(),round((x-tr*u)*k,1)]
cfg=dict(anek=('AnekTamil',dict(wght=650,wdth=100),-.014),jost=('Jost',dict(wght=600),-.012),tiro=('TiroTamil',None,-.014),bodoni=('BodoniModa',dict(wght=560,opsz=20),-.012),arima=('Arima',dict(wght=600),-.004))
out={}
ta=None
for k,(f,ax,tr) in cfg.items():
    F=load(f,ax); d=dict(l1=run(F,'The Fortune',tr),l2=run(F,'Fable Company',tr),full=run(F,'The Fortune Fable Company',tr),endo=run(F,'Part of The Fortune Fable Company',tr/2))
    try: d['ta']=run(F,'தி ஃபார்ச்சூன் ஃபேபிள் கம்பெனி')
    except AssertionError: d['ta']=out['anek']['ta']
    o=F[0]['OS/2']; u=F[0]['head'].unitsPerEm; d['cap']=round(o.sCapHeight*200/u,1); d['x']=round(o.sxHeight*200/u,1); out[k]=d
import re
inner,_,_=kolam(F7); path=re.search(r' d="([^"]+)"',inner)[1]
json.dump(dict(kolam=path,type=out),open('data.json','w'),ensure_ascii=False)
print({k:(v['cap'],v['x']) for k,v in out.items()})
