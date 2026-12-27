"""EU-DEM 25 m heights on a 30-unit grid (x -720.., z -880..), in metres."""
import numpy as np, os
def grid():
    A='abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'; out=[]; bad=[]
    for j,l in enumerate(open(os.path.dirname(os.path.abspath(__file__))+'/dem_raw.txt')):
        a,s,k=l.split(); r=[int(a)]
        for c in s: r.append(r[-1]+A.index(c)-26)
        if len(r)!=78 or sum(v*(i%7+1) for i,v in enumerate(r) if i)%997!=int(k): bad.append(j)
        out.append(r)
    if bad: print('bad rows',bad)
    return np.array(out,float)*.5
if __name__=='__main__':
    g=grid(); print(g.shape,g.min(),g.max()); at=lambda x,z:g[round((z+880)/30),round((x+720)/30)]
    for n,x,z in (('tavern',-80,20),('dunt',62,-25),('library',60,-82),('St Marys',13,-106),('Hardgate',595,-60),('Peugeot',619,16),('Golden Hill',318,8),('dublet',650,-308),('St Josephs',1338,-463),('Edinb',893,-571),('Carleith',-508,-28),('Duntiglennan',-118,-513),('Trinity',220,-18)): print(n,at(x,z))
