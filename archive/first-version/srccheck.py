from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
C='一二三四五六七八九十大中夕亻尤艹氵卜曰早反木尸厂丁乇立冂勹乚半外上下女乏罒内匕己巳癶束登㇏丿爪叉吟今犭隹艮复旬尚它带巾帶电正止去口日冖亠丷丨乛㔾巴尢疒由四弗龶耂毛丬⺈⺊ト'
F={w:TTFont(f'src/LXGWWenKai-{w}.ttf') for w in ('Light','Regular','Medium')}
print({w:(f['head'].unitsPerEm,len(f.getGlyphOrder())) for w,f in F.items()})
def sig(f,c):
    m=f.getBestCmap(); 
    if ord(c) not in m: return None
    gs=f.getGlyphSet(); p=DecomposingRecordingPen(gs); gs[m[ord(c)]].draw(p); return [(o,len(a)) for o,a in p.value]
miss=[c for c in C if sig(F['Regular'],c) is None]; print('missing',miss)
for a,b in (('Light','Regular'),('Regular','Medium'),('Light','Medium')):
    bad=[c for c in C if c not in miss and sig(F[a],c)!=sig(F[b],c)]; print(a,b,'incompatible',len(bad),''.join(bad))
