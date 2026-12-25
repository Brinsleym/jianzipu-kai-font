from shapes import *
from collections import defaultdict
if __name__=='__main__':
    for l,pre in (('l.s.0.0','b'),('lh.s.0.0','h')):
        L=union(*shape(l)); F=field(L); out={}
        for st in ST:
            for s in range(8):
                if not st and not s: continue
                for t in ('','.ch','.zhu'):
                    p=union(*shape(f'{pre}.{st}.{s}.o{t}')); P=outline(p,500); d=F[np.clip(((P[:,1]-Y0)/RES).astype(int),0,NY-1),np.clip(((P[:,0]-X0)/RES).astype(int),0,NX-1)]
                    if d.min()<18: out[f'{st}{s}{t}']=round(float(d.min()))
        print(l,out)
