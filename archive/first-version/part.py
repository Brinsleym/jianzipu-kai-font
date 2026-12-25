# draw some shapes afresh: part.py out.png name name ...
import sys
from shapes import *
if __name__=='__main__':
    N=sys.argv[2:]; W0=max(1,min(len(N),12)); I=[work(n) for n in N]; print({i[0]:i[3] for i in I if i[3] is not None},'tidy',[i[2] for i in I if i[2]>40])
    show([[join([[tuple(q) for q in c] for c in i[1]]) for i in I[k:k+W0]] for k in range(0,len(I),W0)],sys.argv[1],cell=(160,215),size=.155,base=960)
