import sys; sys.path.insert(0,'../osm')
from load import *
import cv2,numpy as np,json
import os; os.chdir('../osm'); d=load(); os.chdir('../town')
X0,X1,Z0,Z1,K=[float(a) for a in sys.argv[1:6]]; W=int((X1-X0)*K); H=int((Z1-Z0)*K); im=np.full((H,W,3),245,np.uint8)
P=lambda g:np.array([[(w(*p)[0]-X0)*K*16,(w(*p)[1]-Z0)*K*16] for p in g]).round().astype(np.int32)
def rings(g): return [g] if isinstance(g[0][0],float) else g
lab=[]
for t,i,tg,g in d:
    if t not in('w','r') or 'building' in tg or 'highway' in tg: continue
    for r in rings(g):
        if len(r)<2: continue
        q=P(r); c=None
        if tg.get('landuse') in('grass','meadow','farmland','recreation_ground') or tg.get('leisure') in('park','pitch','golf_course','playground'): c=(200,235,200)
        if tg.get('natural') in('wood','scrub') or tg.get('landuse')=='forest': c=(150,200,150)
        if tg.get('landuse')=='residential': c=(235,235,240)
        if c: cv2.fillPoly(im,[q],c,cv2.LINE_AA,4)
        if 'waterway' in tg: cv2.polylines(im,[q],False,(230,160,60),max(1,int(2*K)),cv2.LINE_AA,4)
        if 'barrier' in tg: cv2.polylines(im,[q],False,(90,90,90),1,cv2.LINE_AA,4)
for t,i,tg,g in d:
    if 'highway' in tg and t=='w':
        h=tg['highway']; wd={'primary':8,'secondary':7,'tertiary':7,'residential':6,'unclassified':6,'service':3.5,'primary_link':6,'tertiary_link':6}.get(h,1.2); q=P(g); cv2.polylines(im,[q],False,(255,255,255) if wd>3 else (120,160,200),max(1,int(wd*K)),cv2.LINE_AA,4)
        if tg.get('name') and wd>3: m=q[len(q)//2]//16; lab.append((tg['name'],m))
for t,i,tg,g in d:
    if 'building' in tg:
        for r in rings(g): cv2.fillPoly(im,[P(r)],{'semidetached_house':(120,150,220),'house':(120,120,200),'detached':(150,120,200),'yes':(150,150,160)}.get(tg['building'],(60,140,230)),cv2.LINE_AA,4)
seen={}
for n,m in lab:
    if any(abs(m[0]-a)<140 and abs(m[1]-b)<60 for a,b in seen.get(n,[])): continue
    seen.setdefault(n,[]).append(tuple(m)); cv2.putText(im,n,(int(m[0])-20,int(m[1])),0,.38,(0,0,160),1,cv2.LINE_AA)
for x in range(int(X0//100*100),int(X1)+1,100): cv2.putText(im,str(x),(int((x-X0)*K),10),0,.35,(0,0,0),1); cv2.line(im,(int((x-X0)*K),0),(int((x-X0)*K),H),(210,210,210),1)
for z in range(int(Z0//100*100),int(Z1)+1,100): cv2.putText(im,str(z),(0,int((z-Z0)*K)),0,.35,(0,0,0),1); cv2.line(im,(0,int((z-Z0)*K)),(W,int((z-Z0)*K)),(210,210,210),1)
cv2.imwrite('/tmp/ov.png',im); print(im.shape)
