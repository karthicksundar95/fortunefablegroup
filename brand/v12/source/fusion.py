"""FF and Tamil in one drawing. y down."""
import fifty
from fifty import *
both=lambda g:U([g,mir(g)])
def efpa(): # stems of two Fs are the walls of pa, with aytham inside
    F1=U([box(52,-30,86,176),PG([(52,-30),(150,-30),(130,4),(52,4)]),PG([(52,42),(128,42),(108,76),(52,76)]),box(-1,142,86,176)])
    return U([both(F1)]+[circ(x,y+110,19.5) for x,y in heap(19.5,7)])
def lampff():
    q=lambda x,y,r,h:af.scale(circ(0,0,r).intersection(box(0,0,r,r)),1,h,origin=(0,0))
    a=U([box(5,-86,27,150),T(q(0,0,104,.42),5,-86),T(q(0,0,76,.42),5,-14)]); base=T(af.scale(half(0,0,70,1),1,.42),0,178).difference(box(-5,0,5,160))
    return U([both(a),base,T(lens(62,32),0,-98)])
def corbel(): # podhigai: bracket capital
    def br(y,L,h): return PG([(5,y),(L,y),(L,y+15)]+bez((L,y+15),(L-22,y+15),(L-20,y+h*.62),(L-44,y+h*.62))[1:]+bez((L-44,y+h*.62),(58,y+h*.62),(60,y+h),(38,y+h))[1:]+[(5,y+h)])
    return U([both(U([box(5,0,38,210),br(0,132,58),br(74,100,52)])),box(-62,220,62,240),box(-62,-32,62,-10) if 0 else box(-78,250,78,270)])
def towerff():
    S=[];n=6;H=44;g=0
    for i in range(n): w=62+i*17; S.append(box(-w,i*H,w,i*H+H))
    s=U(S+[box(-46,-30,46,1),half(0,-30,22,1)])
    f=U([box(5,96,31,270),box(5,96,72,122),box(5,150,54,176)]); return s.difference(both(f))
def ringarm():
    w=20;a=U([box(6,0,26,232),box(24,24,62,44),box(24,108,46,128),ring(88,34,34,14),circ(88,34,9),ring(72,118,34,14),circ(72,118,9)]); return both(a)
def petaltile():
    p=petal(); return U([p,T(rot(p,180),56+132+8+98+56,240)])
def leafbars():
    f=lambda x:[rr(x+a,y,x+b,y+34,4).difference(circ(x+20,y+17,6.5)) for a,b,y in((0,122,0),(0,92,42),(0,40,84),(0,40,126),(0,40,168))]
    return U(f(0)+f(136))
def thoranam():
    a=U([box(-128,0,-98,220),box(-128,0,-4,30),box(-98,76,-62,104)]); return U([both(a)]+[T(rot(lens(h,26),180),x,38) for x,h in((-46,50),(-16,72),(16,72),(46,50))])
def banyanff():
    w=24
    a=U([box(5,-112,29,120).intersection(circ(0,0,112).union(box(0,0,99,200))),arc(0,0,100,w,-90,0),box(88,-1,112,96)]); b=U([arc(0,0,62,w,-90,0),box(50,-1,74,60)])
    return both(U([a.difference(box(-9,-200,5,200)),b.difference(box(-9,-200,5,200))]))
def courtff():
    u=44;g=8;s=5*u;h=g/2
    a=U([box(0,0,u-h,s),box(0,0,4*u-h,u-h),box(0,2*u+h-0,2*u-h-6,3*u-h)]); b=T(rot(a,180),s,s); return U([a,b,rot(box(2.5*u-14,2.5*u-14,2.5*u+14,2.5*u+14),45,(2.5*u,2.5*u))])
def wovenff():
    w=19;p=26.5;o=[]
    for i in range(-10,11):
        for j in range(-10,11):
            x=i*p;y=j*p;L=p-w/2-3.4; o.append(box(x-L,y-w/2,x+L,y+w/2) if (i+j)%2==0 else box(x-w/2,y-L,x+w/2,y+L))
    f=both(U([box(6,-120,64,120),PG([(6,-120),(150,-120),(118,-64),(6,-64)]),PG([(6,-34),(116,-34),(84,22),(6,22)])]))
    g=rot(U(o),45).intersection(f); return U([q for q in g.geoms if q.area>14])
def gateff():
    w=28;R=74
    P=bez((-R,20),(-R,-52),(-44,-72),(10,-136)); a=U([LineString([(-R,130)]+P).buffer(w/2,cap_style=2,join_style=1,quad_segs=Q),box(-R-46,30,-24,30+w)]).difference(box(-5,-300,99,300))
    return U([both(a),T(lens(66,36),0,6)])
def cholacoin():
    f=both(U([box(5,-62,27,70),PG([(5,-62),(66,-62),(54,-40),(5,-40)]),PG([(5,-18),(52,-18),(40,4),(5,4)])]))
    f=T(af.scale(f,.92,.92,origin=(0,0)),0,-3); return U([circ(0,0,92).difference(f)]+[circ(*cs(110,i*15),8) for i in range(24)])
def pulli():
    o=[]
    for r in range(-3,4):
        for c in range(-4,4):
            x=c+.5
            if abs(x)+abs(r)>4.6: continue
            on=abs(x)<1 or (r==-2 and abs(x)<3) or (r==0 and abs(x)<2); o.append(circ(x*36,r*36,16 if on and -3<r else 5.5))
    return U(o)
def plumeff():
    w=17;eye=lambda x,y:ring(x,y,25,11).union(circ(x,y,6.5))
    a=U([box(5,-70,5+w,150),LineString(bez((14,26),(20,-20),(50,-46),(82,-66))).buffer(w/2,cap_style=2),LineString(bez((14,92),(20,44),(56,24),(96,16))).buffer(w/2,cap_style=2),eye(30,-118) ,eye(105,-80),eye(120,10)])
    a=U([a,LineString([(13,-68),(20,-95)]).buffer(w/2,cap_style=1)]).difference(box(-99,-300,4,300)); return both(a)
def ship():
    q=lambda x,y,r:circ(x,y,r).intersection(box(x,y,x+r,y+r))
    s=lambda x:[box(x,-140,x+18,28),q(x+25,-140,88),q(x+25,-45,62)]
    return U(s(-124)+s(6)+[circ(0,-150,235).intersection(box(-220,40,220,200))])
def temple():
    def tri(x0,x1,y,n,h): w=(x1-x0)/n; return [PG([(x0+i*w+2.5,y),(x0+i*w+w-2.5,y),(x0+i*w+w/2,y-h)]) for i in range(n)]
    f=U([box(6,0,44,240),box(6,0,150,48),box(6,86,118,134)]).difference(U(tri(52,142,38,4,27)+tri(52,110,124,3,25)+[PG([(16,y+22),(34,y+22),(25,y)]) for y in(150,180,210)])); return both(f)
def outline():
    P=[(0,i) for i in range(5)]+[(1,0),(2,0),(1,2)]; u=50; w=12;g=U([ln([(0,0),(0,4*u)],52,1),ln([(0,0),(2*u,0)],52,1),ln([(0,2*u),(u,2*u)],52,1)])
    g=g.buffer(6).buffer(-6) ; l=g.difference(g.buffer(-w)); a=T(U([l]+[circ(x*u,y*u,7) for x,y in P]),31,0); return both(a)
def keyff():
    k=U([rosette(.5,11,4,56,7),circ(0,0,10)]); t=both(U([box(4,0,20,200),box(19,92,78,116),box(19,138,58,162)])); return U([T(k,0,-88),t,circ(0,2,15).difference(box(-4,6,4,40))]) 
def vesselff():
    w=30;R=78
    a=U([arc(0,20,R,w,90,180),box(-R-15,-60,-R+15,21),box(-R-52,-60,-R+15,-32) ,box(-R-40,-10,-R+15,16)]); 
    return U([both(a),T(lens(104,44),0,66),*[T(rot(lens(84,34),a),0,66).difference(T(lens(104,44),0,66).buffer(6)) for a in(-46,46)]])
A,B='Letters and script','Temple and home'; C,D='Craft and land','Kolam and peacock'
ALL=[
('efpa','F, said twice','The walls are two Fs. Together with the three dots they also write ஃப, the F sound in Tamil.',A,efpa),
('leafbars','Palm-leaf ledgers','Two Fs stacked from palm leaves, each with its cord hole, the way Tamil books were made.',A,leafbars),
('cholacoin','The Tamil coin','The FF pillar struck into a coin, with a beaded edge like old South Indian coins.',A,cholacoin),
('vesselff','The full vessel','Two Fs curve into one bowl, the shape of ப, with new leaves rising from it.',A,vesselff),
('corbel','Podhigai','The arms of the Fs are podhigai, the carved brackets on top of Tamil temple pillars.',B,corbel),
('lampff','Kuthuvilakku','Two Fs make the standing lamp. Their arms are the bowls that hold the oil.',B,lampff),
('towerff','Gopuram','A temple tower with the two Fs as its way in.',B,towerff),
('gateff','Sanctum','Two Fs lean together as a temple arch, with one flame burning inside.',B,gateff),
('thoranam','Thoranam','Two Fs meet as a doorway. Mango leaves hang from the beam to welcome good fortune.',B,thoranam),
('courtff','Mutram','Two Fs wrap around the open courtyard at the heart of a Tamil house.',B,courtff),
('petaltile','Athangudi tile','Two petal Fs, one turned, fit together like a Chettinad floor tile.',C,petaltile),
('temple','Temple border','Arms edged with the triangles of a Kanchipuram temple-border sari.',C,temple),
('wovenff','Handloom','Two Fs cut from handloom cloth, with every thread passing over and under.',C,wovenff),
('ship','Chola ship','Two F-shaped masts in full sail on one hull. Tamil fleets once crossed the Bay of Bengal.',C,ship),
('banyanff','Aalamaram','Two Fs whose arms bend down and take root, like a banyan.',C,banyanff),
('ringarm','Pulli and line','Each arm loops around a dot, the basic move of every kolam.',D,ringarm),
('pulli','Dot kolam','A diamond of kolam dots with the FF pillar waking up inside it.',D,pulli),
('outline','Line around the dots','A kolam line walks around its dots and leaves two Fs behind.',D,outline),
('keyff','House key','An eight-loop kolam for the handle, two Fs for the teeth.',D,keyff),
('plumeff','Six plumes','Two Fs with three tips each make six peacock feathers. Murugan is there only for those who count.',D,plumeff)]
fifty.ALL=ALL
