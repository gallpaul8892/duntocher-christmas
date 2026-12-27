import sys; sys.path.insert(0,'/home/claude/game/town/gen'); sys.argv=sys.argv[:1]
from homes import *; import cv2
from plots import ROADP, PAVEP, PATHP
inn=[b for b in bld.BLD if FULL.contains(Point(*b['cen'])) and b['kind'].startswith('sp_')]
ims=[]
for b in inn:
    k=520; R=max(b['L'],b['W'])*.85+6; im=np.full((k,k,3),235,np.uint8); T=lambda p:(int((p[0]-b['cen'][0])/R*k/2+k/2),int((p[1]-b['cen'][1])/R*k/2+k/2))
    vb=sbox(b['cen'][0]-R,b['cen'][1]-R,b['cen'][0]+R,b['cen'][1]+R)
    def fill(g,c):
        g=g.intersection(vb)
        for q in (g.geoms if hasattr(g,'geoms') else [g]):
            if q.geom_type=='Polygon' and not q.is_empty: cv2.fillPoly(im,[np.array([T(p) for p in q.exterior.coords],np.int32)],c)
    fill(PAVEP,(200,200,200)); fill(PATHP,(190,210,220)); fill(ROADP,(150,150,150))
    for o in bld.BLD:
        if o['poly'].intersects(vb): fill(o['poly'],(170,190,250) if o is not b else (120,220,140))
    U,Rs=pieces(b)
    for i,(a0,a1,t0,t1) in enumerate(Rs):
        P_=[T(b['cen']+U*a*S+b['d']*t*S) for a,t in ((a0,t0),(a1,t0),(a1,t1),(a0,t1))]; cv2.polylines(im,[np.array(P_)],1,(200,0,0),2); m=T(b['cen']+U*(a0+a1)/2*S+b['d']*(t0+t1)/2*S); cv2.putText(im,f'{i}',m,0,.7,(0,0,200),2)
    o=T(b['cen']); cv2.arrowedLine(im,o,T(b['cen']+b['d']*b['L']*.6),(0,0,255),2); cv2.arrowedLine(im,o,T(b['cen']+U*b['L']*.6),(0,120,0),2)
    cv2.putText(im,b['kind'][3:]+f" {b['cen'].round()} n up",(5,18),0,.55,(0,0,0),2)
    print(b['kind'][3:],b['cen'].round(1),'d',b['d'].round(2),'seg',len(b['seg']),'R',[tuple(round(float(v),1) for v in r) for r in Rs]); ims.append(im)
while len(ims)%6: ims.append(np.zeros_like(ims[0]))
cv2.imwrite('/tmp/sp.jpg',cv2.resize(np.vstack([np.hstack(ims[i:i+6]) for i in range(0,len(ims),6)]),None,fx=.62,fy=.62,interpolation=3))
