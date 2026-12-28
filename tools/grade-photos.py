# Makes the one-gold-object versions of the chapter photographs and the two ending pictures.
# uv run --with pillow --with numpy python tools/grade-photos.py
import pathlib
ROOT=pathlib.Path(__file__).resolve().parent.parent
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
C=str(ROOT/'assets/chapters')+'/'; B=str(ROOT/'brand/photo-source')+'/'
def L(f):
    m=Image.open(f); al=np.asarray(m.convert('RGBA'))[...,3]/255.; return np.asarray(m.convert('RGB'))/255.,al
lum=lambda a:a@np.array([.3,.59,.11])
lev=lambda g,a,b,k=1.:np.clip((g-a)/(b-a),0,1)**k
def ramp(g,st):
    x=[s[0] for s in st]; return np.stack([np.interp(g,x,[int(s[1][i:i+2],16)/255 for s in st]) for i in(1,3,5)],-1)
INK=[(0,'#08130d'),(.25,'#21352a'),(.5,'#6f786a'),(1,'#f3eee2')]
RED=[(0,'#140c02'),(.35,'#6f4710'),(.66,'#cf9a3c'),(.88,'#f2d08a'),(1,'#fff3d6')]
def poly(sh,ps,sc=1,b=3,ex=()):
    m=Image.new('L',(sh[1],sh[0]));d=ImageDraw.Draw(m)
    for p in ps:d.polygon([(x*sc,y*sc) for x,y in p],fill=255)
    for p in ex:d.polygon([(x*sc,y*sc) for x,y in p],fill=0)
    return np.asarray(m.filter(ImageFilter.GaussianBlur(b)))/255.
blur=lambda a,b:np.asarray(Image.fromarray((np.clip(a,0,1)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(b)))/255.
def disc(sh,x,y,r):
    Y,X=np.mgrid[:sh[0],:sh[1]]; return np.clip(r-np.hypot(X-x,Y-y)+.5,0,1)
rng=np.random.default_rng(3)
def tex(sh):
    t=0
    for k,w in((9,.5),(28,.3),(90,.2)):
        t=t+w*np.asarray(Image.fromarray((rng.random((k,k))*255).astype('uint8')).resize((sh[1],sh[0]),Image.BICUBIC))/255.
    return t
MET=[(0,'#120a02'),(.22,'#57350c'),(.42,'#a8742a'),(.56,'#dcae58'),(.68,'#fff0bd'),(.76,'#c98f3a'),(.88,'#f7dc98'),(1,'#fffdf0')]
def spun(sh,x,y,rad,a0):
    # a polished disc turned on a lathe: light fans out from the centre
    Y,X=np.mgrid[:sh[0],:sh[1]].astype(float);X-=x;Y-=y;q=np.hypot(X,Y)/rad;th=np.arctan2(Y,X)-a0
    lob=.62*np.abs(np.cos(th))**7+.40*np.abs(np.cos(th-1.15))**16+.26*np.abs(np.cos(th+.80))**22
    ring=np.interp(q*900,np.arange(1400),rng.normal(0,1,1400));ring2=np.interp(q*120,np.arange(400),rng.normal(0,1,400))
    v=.36+.50*lob*(.55+.45*np.clip(q*1.6,0,1))+.018*ring+.016*ring2-.10*np.clip((-Y/rad)*-.6,0,1)
    v=np.where(q>.975,.86-.32*np.abs(np.sin(th*1.0+.6)),v);v=np.where((q>.962)&(q<=.975),.20,v)
    return ramp(np.clip(v,0,1),[(0,'#2a1804'),(.22,'#7a4e16'),(.42,'#b98236'),(.6,'#e2b45e'),(.78,'#f8dd9c'),(1,'#fffbea')])
def out(im,path,sizes,q=76):
    for w,p in zip(sizes,path): im.resize((w,round(im.height*w/im.width)),Image.LANCZOS).save(ROOT/p,quality=q,method=6)
def save(n,c,al=None):
    c=np.clip(c+rng.normal(0,.007,c.shape[:2])[...,None],0,1);a=(c*255).astype('uint8')
    if al is not None:a=np.dstack([a,(al*255).astype('uint8')])
    im=Image.fromarray(a)
    if n=='open': out(im,['assets/day-wide.webp'],[2000])
    elif n=='tall': out(im,['assets/day-portrait.webp'],[1080])
    else: out(im,[f'assets/chapters/{n}-gold-2000.webp',f'assets/chapters/{n}-gold-1000.webp'],[im.width,min(1000,im.width)])
mix=lambda a,b,m:a*(1-m[...,None])+b*m[...,None]
SUN=[(0,'#94651f'),(.5,'#cd9a40'),(1,'#edca82')]
# opening
a,_=L(B+'day-wide.webp');g=lum(a);s=2000/900;sh=g.shape
P1=[[(428,128),(688,101),(694,170),(704,168),(705,97),(785,91),(803,386),(424,386)]]
big=poly(sh,P1,s,5);inn=poly(sh,P1,s,2)
stone=np.clip(np.maximum((big>.08)*lev(-g,-.62,-.48),(inn>.97)*lev(-g,-.86,-.78)),0,1);stone=blur(stone,1)
sky=ramp(lev(g,.02,.86,.8),INK); d=disc(sh,455*s,178*s,158*s)*(1-stone); t=tex(sh)
c=mix(sky,ramp(np.clip(.46+t*.34,0,1),SUN)*(.80+.25*lev(g,.4,.9))[...,None],d)
Y,X=np.mgrid[:sh[0],:sh[1]];rf=np.exp(-((X-400*s)/(70*s))**2)*np.clip((Y-385*s)/(20*s),0,1)*np.exp(-np.clip(Y-385*s,0,None)/(80*s))*(X<424*s)
c=mix(c,ramp(lev(g,.1,.9),RED),rf*.75);Y,X=np.mgrid[:sh[0],:sh[1]];q=np.hypot(X-455*s,Y-178*s)/(158*s);gl=np.exp(-np.clip(q-1,0,None)*2.6)*.62*(q>=1)*(1-stone);c=1-(1-c)*(1-gl[...,None]*np.array([.55,.33,.08])*1.);c=mix(c,spun(sh,455*s,178*s,158*s,-0.9),d);save('open',c)
# horizon
a,_=L(C+'horizon-2000.webp');g=lum(a);sh=g.shape;t=tex(sh);h=207*s
Y,X=np.mgrid[:sh[0],:sh[1]]
c=ramp(lev(g,.05,.93,.9),INK);d=disc(sh,735*s,150*s,128*s)*np.clip((h-Y)/2,0,1)
c=mix(c,ramp(np.clip(.46+t*.34,0,1),SUN),d)
rf=np.exp(-((X-735*s)/((62+.12*(Y/s-207))*s))**2)*np.clip((Y-h)/3,0,1)*np.exp(-np.clip(Y-h,0,None)/(105*s));c=mix(c,ramp(lev(g,.05,.8),RED),np.clip(rf*1.15,0,1)*lev(g,.12,.3));Y,X=np.mgrid[:sh[0],:sh[1]];q=np.hypot(X-735*s,Y-150*s)/(128*s);gl=np.exp(-np.clip(q-1,0,None)*2.6)*.62*(q>=1)*np.clip((h-Y)/2,0,1);c=1-(1-c)*(1-gl[...,None]*np.array([.55,.33,.08])*1.);c=mix(c,spun(sh,735*s,150*s,128*s,-2.2),d);save('horizon',c)
# class
a,_=L(C+'class-2000.webp');g=lum(a);sh=g.shape;R=a[...,0];q=np.maximum(a[...,1],a[...,2])
Y,X=np.mgrid[:sh[0],:sh[1]];m=lev(R/(q+.03),1.7,2.3)*lev(R,.12,.25)*(X>775)*(X<905)*(Y>1015)*(Y<1215);m=blur(m,2)
save('class',mix(ramp(lev(g,.01,.9,.85),INK),ramp(lev(R*.8+blur(R,6)*.2,.10,.80,.9),MET),m))
# afield
a,al=L(B+'afield-2000.webp');g=lum(a);sh=g.shape;R=a[...,0];Y,X=np.mgrid[:sh[0],:sh[1]];k=943/440
hd=blur((((X-230*k)/(96*k))**2+((Y-58*k)/(80*k))**2<1).astype(float),7);m=lev(R/(a[...,1]+.04),1.6,2.4)*(1-hd)*lev(R,.05,.16)
al=np.clip((blur(al,3)-.62)/.3,0,1)
Image.fromarray((np.dstack([a,al])*255).astype('uint8')).save(ROOT/'assets/chapters/afield-2000.webp',quality=80,method=6);Image.open(ROOT/'assets/chapters/afield-2000.webp').resize((500,795),Image.LANCZOS).save(ROOT/'assets/chapters/afield-1000.webp',quality=80,method=6)
save('afield',mix(ramp(lev(R*.6+g*.4,.0,.55,.75),INK),ramp(lev(R*.55+g*.6,.02,.98,.85),[(0,'#04140c'),(.35,'#123d28'),(.68,'#2c7a53'),(.9,'#8cc4a0'),(1,'#e4f3e6')]),m),al)
# clay
a,_=L(C+'clay-2000.webp');g=lum(a);sh=g.shape;k=1600/440
pot=[(236,306),(268,318),(310,316),(342,302),(358,284),(354,300),(376,330),(389,365),(389,398),(376,440),(352,474),(330,490),(348,498),(340,520),(300,536),(240,540),(212,528),(238,505),(236,462),(222,428),(208,400),(200,382),(182,374),(172,350),(172,322),(184,306)]
rim=[(144,250),(152,270),(172,296),(176,310),(164,296),(148,276)]
m=poly(sh,[pot,rim],k,7);Y,X=np.mgrid[:sh[0],:sh[1]]/k;u=(X-278)/112;vv=(Y-405)/130;gs=lev(blur(g,7),.03,.50,.8)
v=.16+.42*gs+.62*np.exp(-((u+.18-.10*vv*vv)/.10)**2)*np.exp(-((vv+.05)/.5)**2)+.34*np.exp(-((u-.70+.25*vv*vv)/.06)**2)*np.exp(-(vv/.6)**2)+.22*np.exp(-((u-.22)/.16)**2)+.012*np.sin(Y*.8+np.sin(Y*.23)*2)
v=v+.5*(lev(g,.2,.42)*np.exp(-((Y-318-.0016*(X-270)**2*-1)/9)**2))
P1=mix(ramp(lev(g,.02,.72,.85),INK),ramp(np.clip(v*(1-.35*np.clip(np.abs(u)-.55,0,1)),0,1),[(0,'#160c02'),(.25,'#6a4110'),(.48,'#bd8432'),(.66,'#eec473'),(.84,'#fff0c0'),(1,'#fffef4')]),m)
bl_=blur(np.clip(v-.8,0,1)*3*m,26);save('clay',1-(1-P1)*(1-bl_[...,None]*np.array([.6,.42,.18])))
# enkanter / end
a,_=L(C+'enkanter-2000.webp');save('enkanter',ramp(lev(a.max(-1)*.6+lum(a)*.5,.03,.85,.85),[(0,'#08130d'),(.3,'#5d3c10'),(.62,'#cf9a3c'),(.88,'#f5d897'),(1,'#fff6e0')]))

# the ending on a phone
m=Image.open(ROOT/'brand/film-source/td.jpg').convert('RGB').resize((1080,1920),Image.LANCZOS);a=np.asarray(m)/255.;g=lum(a);sh=g.shape;s=1080/280
P1=[[(38.5,148),(193,148),(193.5,166),(203,164),(203,148),(242,148),(243,308),(37,308)]]
big=poly(sh,P1,s,4);inn=poly(sh,P1,s,2);stone=blur(np.clip(np.maximum((big>.08)*lev(-g,-.62,-.48),(inn>.97)*lev(-g,-.86,-.78)),0,1),1)
x,y,r_=118,130,58;Y,X=np.mgrid[:sh[0],:sh[1]];d=disc(sh,x*s,y*s,r_*s)*(1-stone);q=np.hypot(X-x*s,Y-y*s)/(r_*s)
c=ramp(lev(g,.02,.9,.85),INK);gl=np.exp(-np.clip(q-1,0,None)*2.6)*.5*(q>=1)*(1-stone);c=1-(1-c)*(1-gl[...,None]*np.array([.55,.33,.08]))
save('tall',mix(c,spun(sh,x*s,y*s,r_*s,-.9),d))
