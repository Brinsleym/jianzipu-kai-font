# contours of some source letters: where each stroke is
from draw import *
f=Font('src/LXGWWenKai-Medium.ttf'); 
from fontTools.pens.recordingPen import DecomposingRecordingPen
for ch in '勹司习立旁商帝冖冂丁乇尸厂乚女尤爫爪早反它匕声带巾止正乏乀三六刁𠃌𠃊⻊龵丂亅':
    m=f.tt.getBestCmap()
    if ord(ch) not in m: print(ch,'MISSING'); continue
    g=m[ord(ch)]; p=DecomposingRecordingPen(f.gs); f.gs[g].draw(p); cs=[];cur=[]
    for o,a in p.value:
        cur+= [q for q in a if q]
        if o=='closePath': cs.append(cur);cur=[]
    print(ch,[(min(x for x,y in c),min(y for x,y in c),max(x for x,y in c),max(y for x,y in c),len(c)) for c in cs])
