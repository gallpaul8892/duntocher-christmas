"""spot.py 'Street name' frac [side] [turn] -> x z yaw  : a place on a street looking along it"""
import sys, math; sys.path.insert(0,'/home/claude/game/town/gen')
from base import *
from shapely.ops import linemerge
def spot(n,f,side=0,turn=0,lim=None):
    L=[r for r in ROADS if r['name']==n]; m=linemerge([r['line'] for r in L]) if len(L)>1 else L[0]['line']; m=max(m.geoms,key=lambda g:g.length) if hasattr(m,'geoms') else m
    d=f*m.length; p,q=m.interpolate(d),m.interpolate(min(m.length,d+1)); 
    if d+1>m.length: p,q=m.interpolate(d-1),m.interpolate(d)
    u=((q.x-p.x),(q.y-p.y)); l=math.hypot(*u); u=(u[0]/l,u[1]/l); c=m.interpolate(d); return round(c.x-u[1]*side,2),round(c.y+u[0]*side,2),round(math.atan2(-u[0],-u[1])+turn,3)
if __name__=='__main__':
    for a in sys.argv[1:]:
        q=a.split(','); print(q[0],*spot(q[0],*map(float,q[1:])))
