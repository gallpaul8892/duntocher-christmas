import sys,gzip,json,numpy as np
sys.path.insert(0,'gen'); from base import *
t,x0,x1,z0,z1=sys.argv[1],*map(float,sys.argv[2:6]); nm=sys.argv[6] if len(sys.argv)>6 else 'hedge'
raw=gzip.decompress(open(OUT+f't_{t}_n.bin','rb').read()); n=np.frombuffer(raw[:4],'<u4')[0]; H=json.loads(raw[4:4+n]); a,c=H['inst'][nm]; R=np.frombuffer(raw[4+n+a:4+n+a+c*64],dtype=[('f','<f4',8),('a','u1',4),('b','u1',4),('s','<i2',12)])
w=(R['f'][:,0]>x0)&(R['f'][:,0]<x1)&(R['f'][:,2]>z0)&(R['f'][:,2]<z1)
for r in R[w]: print(r['f'].round(2), (r['s'].reshape(3,4)[0]/32767*3).round(3))
