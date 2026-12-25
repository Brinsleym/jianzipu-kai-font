from draw import *
import sys
def grid(font,s,out,cell=120,cols=15,guide=True):
    R=[s[i:i+cols] for i in range(0,len(s),cols)]; S=skia.Surface(cols*cell,len(R)*cell); c=S.getCanvas(); c.clear(skia.ColorWHITE); P=skia.Paint(AntiAlias=True); G=skia.Paint(Color=0xFFCCDDFF,Style=skia.Paint.kStroke_Style); k=cell*0.85/1000
    for j,r in enumerate(R):
        for i,ch in enumerate(r):
            c.save(); c.translate(i*cell+cell*.07,j*cell+cell*.8); c.scale(k,-k); c.drawRect(skia.Rect(0,-120,1000,880),G); c.drawPath(font.path(ch)[0],P); c.restore()
    S.makeImageSnapshot().save(out,skia.kPNG)
if __name__=='__main__':
    f=Font('src/LXGWWenKai-Medium.ttf')
    grid(f,'一二三四五六七八九十大中夕亻尤艹氵卜曰早反木尸厂丁乇立冂勹乚半外上下女乏罒匕己巳癶束电爪叉犭隹艮旬尚它带丬乛丷亠冖冫弗丱㇏旦刀尺毛亢今㔾巴覀罓豆吟下帝商叚𠂉日','src-medium.png')
