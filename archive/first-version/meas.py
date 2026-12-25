from draw import *
import numpy as np
for w in ('Light','Regular','Medium'):
    f=Font(f'src/LXGWWenKai-{w}.ttf')
    def ras(ch):
        S=skia.Surface(1000,1100); c=S.getCanvas(); c.clear(skia.ColorWHITE); c.translate(0,900); c.scale(1,-1); c.drawPath(f.path(ch)[0],skia.Paint()); return S.toarray()[:,:,0]<128
    a=ras('十'); b=f.path('十')[0].computeTightBounds(); print(w,'vertical',a[800].sum(), 'horizontal',a[:,250].sum(), a[:,800].sum(), '木v',ras('木')[300].sum())
    if w=='Medium':
        for ch in '一二三四五六七八九十大中夕亻尤艹⺊卜曰木尸厂丁乇立亠丷冂勹乚半外上下女氵罒己巳':
            b=f.path(ch)[0].computeTightBounds(); print(ch,[round(v) for v in (b.fLeft,b.fTop,b.fRight,b.fBottom)],round(b.width()),'x',round(b.height()),end=' | ')
