# The font file from the drawings: glyphs, and the rules that turn a spelling into them
import pickle,sys,time
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont,newTable
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.transformPen import TransformPen
W,PW,HW=840,1000,430; LSB=45; ADV,PADV,HALF_R=W+2*LSB,PW+2*LSB,PW-HW      # advances; start of the right half
NAME='Jianzipu Kai'; VERSION='1.000'
def slim(c,tol=.8):
    'leave out points that do not change the outline'
    c=[tuple(q) for q in c]; out=[]
    n=len(c)
    for i,q in enumerate(c):
        a,b=c[i-1],c[(i+1)%n]
        if q[2] and a[2] and b[2]:
            L=((b[0]-a[0])**2+(b[1]-a[1])**2)**.5
            if L and abs((b[0]-a[0])*(a[1]-q[1])-(a[0]-q[0])*(b[1]-a[1]))/L<tol: continue
        if q[2] and not a[2] and not b[2] and abs(q[0]-(a[0]+b[0])/2)<=1 and abs(q[1]-(a[1]+b[1])/2)<=1: continue     # implied by its neighbours
        if out and out[-1][:2]==q[:2]: continue
        out.append(q)
    return out
def glyph(cs,dx=0):
    pen=TTGlyphPen(None)
    for c in cs:
        c=slim(c)
        if len(c)<3: continue
        k=next((i for i,q in enumerate(c) if q[2]),None); assert k is not None
        c=c[k:]+c[:k]; pen.moveTo((c[0][0]+dx,c[0][1])); off=[]
        for x,y,on in c[1:]+[c[0]]:
            if on:
                (pen.qCurveTo(*off,(x+dx,y)) if off else pen.lineTo((x+dx,y))); off=[]
            else: off.append((x+dx,y))
        pen.closePath()
    return pen.glyph()
def part(base,dx):
    pen=TTGlyphPen({base:None}); pen.addComponent(base,(1,0,0,1,dx,0)); return pen.glyph()
STS=['','g','t','m','i','b','u','d','z','mt','mg','gi']; TONES=('ch','zhu')
SINGLE=['yin','nao','zhu','dou','jin','tui','fu','tan','tuo','fan','fanz','dai','qia','tc3s']
def g(n): return n.replace('..','._.').replace('..','._.') .rstrip('.') if False else 'x'+n.replace('.','_')
def build(R,out):
    D={r[0]:r[1] for r in R}; G={}; A={}
    def add(name,gl,adv): G[name]=gl; A[name]=adv
    add('.notdef',TTGlyphPen(None).glyph(),500); add('none',TTGlyphPen(None).glyph(),0)
    # plain letters, for a spelling that is not complete
    src=TTFont('src/LXGWWenKai-Regular.ttf'); cm=src.getBestCmap(); gs=src.getGlyphSet(); cmap={}
    for u in list(range(32,127)):
        n=f'uni{u:04X}'; pen=TTGlyphPen(None); gs[cm[u]].draw(pen); add(n,pen.glyph(),src['hmtx'][cm[u]][0]); cmap[u]=n
    # these two start every character: as tall as the tallest one, because MuseScore measures the spelling
    for u,(x0,x1) in ((92,(60,340)),(124,(170,170))):
        pen=TTGlyphPen(None); t=24; pen.moveTo((x0-t,900)); pen.lineTo((x0+t,900)); pen.lineTo((x1+t,-300)); pen.lineTo((x1-t,-300)); pen.closePath(); add(f'uni{u:04X}',pen.glyph(),400 if u==92 else 340)
    S={k:[] for k in('b','l','sl')}
    for n,cs in D.items():
        k=n.split('.'); N=g(n)
        if k[0] in('b','li'): add(N,glyph(cs,LSB),ADV)
        elif k[0]=='l' or n in('fa.top','fa.up','t.ch','t.zhu'): add(N,glyph(cs,LSB-ADV),0)
        elif k[0] in('h','lh','fa'): add(N,glyph(cs,LSB),0); add('r'+N,part(N,HALF_R-PADV),0)
        elif k[0]=='sl': add(N,glyph(cs,0),290+120)
        elif k[0]=='sr': add(N,glyph(cs,LSB),370+2*LSB)
        elif k[0]=='sg': b=max(x for c in cs for x,y,o in c); add(N,glyph(cs,LSB),b+2*LSB)
        else: add(N,glyph(cs,LSB),PADV)
    # ---- rules
    U=lambda s:' '.join(f'uni{ord(c):04X}' for c in s)
    lig={}
    for st in STS:
        for s in range(8):
            if st or s: lig['\\'+(str(s) if s else '')+st]=f'b.{st}.{s}.p'
    for a in range(8):
        for z in range(8): lig['\\li'+(f'-z{a}' if a else '')+(f'-{z}' if z else '')]=f'li.{a}.{z}.p'
    for v in range(8): lig['\\sr1'+(f'-z{v}' if v else '')]=f'sr.{v}'
    for v in SINGLE: lig['\\'+v]='sg.'+v
    lig['\\tao']='sg.qia'
    for n in D:
        k=n.split('.')
        if k[0]=='l':
            f,h,t=k[1:]; h='' if h=='0' else h; t='' if t=='0' else t
            if f in('s','jiu'): lig['/'+f]=n; continue
            s=('/'+f if f else '')
            lig[s+('/wai' if h=='w' else '^'+h if h else '')+('/'+t if t else '')]=n
            if h and h!='w' and not t and int(h)<10: lig[s+'/'+h]=n          # one number may be written either way
        if k[0]=='sl':
            d,h,t=k[1:]; h='' if h=='0' else h; t='' if t=='0' else t
            lig[('-'+d if d else '')+('-w' if h=='w' else '-z'+h if h else '')+('-'+t if t else '')]=n
            if not d and h and h!='w' and not t and int(h)<10: lig['-'+h]=n
    lig['||']='cuo'; lig['|f']='fcuo'; lig['\\|f']='fcuo'; lig['/fa']='fa.top'; lig['/ch']='t.ch'; lig['/zhu']='t.zhu'
    fea=['languagesystem DFLT dflt;','languagesystem latn dflt;','languagesystem hani dflt;','lookup make useExtension {']
    for s,n in sorted(lig.items(),key=lambda e:(e[0][0],-len(e[0]),e[0])): fea.append(f'  sub {U(s)} by {g(n)};')
    fea.append('} make;')
    B=[n for n in D if n.split('.')[0]=='b' and n.endswith('.p')]; LI=[n for n in D if n.startswith('li.') and n.endswith('.p')]
    L=[n for n in D if n.startswith('l.') and n!='l.s.0.0']; SL=[n for n in D if n.startswith('sl.')]
    cl=lambda name,L: fea.append(f'@{name}=[{" ".join(L)}];')
    cl('B',[g(n) for n in B]); cl('BLI',[g(n) for n in B+LI]); cl('L',[g(n) for n in L]); cl('OPEN',['xl_s_0_0']); cl('SL',[g(n) for n in SL]); cl('P',['xcuo','xfcuo'])
    def single(name,pairs):
        fea.append(f'lookup {name} useExtension {{'); fea.extend(f'  sub {a} by {b};' for a,b in pairs); fea.append(f'}} {name};')
    root=lambda n:n[:-2]
    T={'':'','ch':"xt_ch",'zhu':"xt_zhu"}; V={}
    for stage in 'pol':
        for t in ('','ch','zhu'):
            tail=stage+('.'+t if t else '')
            if tail!='p': single(f'b_{stage}{t}',[(g(n),g(root(n)+'.'+tail)) for n in B]+([(g(n),g(root(n)+'.'+stage)) for n in LI] if stage!='p' else []))
            for side,pre in (('l',''),('r','r')): single(f'{side}_{stage}{t}',[(g(n),pre+g('h'+root(n)[1:]+'.'+tail)) for n in B])
    for side,pre in (('l',''),('r','r')): single(f'{side}_lfa',[(g(n),pre+g('h'+root(n)[1:]+'.l.fa')) for n in B])
    # which drawing a string and its stroke take depends on what follows, and on a pinch beside them
    fea.append('lookup choose useExtension {')
    hand={'l':'@L ','o':'@OPEN ','p':''}
    for side in 'lrb':
        for stage in 'lop':
            for t in ('zhu','ch','fa',''):
                tone={'zhu':'xt_zhu ','ch':'xt_ch ','fa':'xfa_top ','':''}[t]
                if t=='fa': look={'l':f'{side}_lfa' if side!='b' else 'b_l','o':f'{side}_o','p':f'{side}_o'}[stage]
                else: look=f'{side}_{stage}{t}'
                if side=='b':
                    if look!='b_p': fea.append(f"  sub @BLI' lookup {look} {hand[stage]}{tone};" if t in('','fa') else f"  sub @B' lookup {look} {hand[stage]}{tone};")
                elif side=='l':
                    fea.append(f"  sub @B' lookup {look} {hand[stage]}{tone}@P;"); fea.append(f"  sub @B' lookup {look} {hand[stage]}{tone}@SL @P;")
                else: fea.append(f"  sub @P @B' lookup {look} {hand[stage]}{tone};")
    fea.append('} choose;')
    # the left hand and the tones follow the string they belong to
    HB=[n for n in D if n.startswith('h.')]; ALLL=[n for n in D if n.startswith('l.')]
    cl('HL',[g(n) for n in HB]); cl('HR',['r'+g(n) for n in HB]); cl('HANDL',[g('lh'+n[1:]) for n in ALLL]); cl('HANDR',['r'+g('lh'+n[1:]) for n in ALLL]); cl('ALLL',[g(n) for n in ALLL])
    cl('HFAL',[g(n) for n in HB if '.o' in n]); cl('HFAR',['r'+g(n) for n in HB if '.o' in n])
    cl('DONE',[g(n) for n in D if n.split('.')[0] in('b',) and n.split('.')[-1] in TONES])
    single('hand_l',[(g(n),g('lh'+n[1:])) for n in ALLL]); single('hand_r',[(g(n),'r'+g('lh'+n[1:])) for n in ALLL])
    single('gone',[(a,'none') for a in('xt_ch','xt_zhu','xfa_top')]); single('fa_l',[('xfa_top','xfa_half')]); single('fa_r',[('xfa_top','rxfa_half')]); single('fa_up',[('xfa_top','xfa_up')])
    fea+=["lookup follow useExtension {","  sub @HL @ALLL' lookup hand_l;","  sub @HR @ALLL' lookup hand_r;",
      "  sub [@HANDL @HANDR] [xt_ch xt_zhu xfa_top]' lookup gone;","  sub @HL [xt_ch xt_zhu]' lookup gone;","  sub @HR [xt_ch xt_zhu]' lookup gone;",
      "  sub @DONE [xt_ch xt_zhu]' lookup gone;","  sub @DONE @ALLL [xt_ch xt_zhu]' lookup gone;","  sub @HFAL xfa_top' lookup fa_l;","  sub @HFAR xfa_top' lookup fa_r;","  sub @ALLL xfa_top' lookup fa_up;","} follow;"]
    # a slide on the left string goes to the left of the pinch
    single('sl_l',[(g(n),'n'+g(n)) for n in SL]); fea+=["lookup slides useExtension {","  sub @SL' lookup sl_l @P;","} slides;"]
    for n in SL: add('n'+g(n),part(g(n),-330),0)
    fea+=['feature liga {','  lookup make;','  lookup choose;','  lookup follow;','  lookup slides;','} liga;']
    order=list(G); fb=FontBuilder(1000,isTTF=True); fb.setupGlyphOrder(order); fb.setupCharacterMap(cmap); fb.setupGlyf(G)
    gl=fb.font['glyf']; fb.setupHorizontalMetrics({n:(A[n],getattr(gl[n],'xMin',0) or 0) for n in order})
    fb.setupHorizontalHeader(ascent=930,descent=-330); fb.setupOS2(sTypoAscender=930,sTypoDescender=-330,sTypoLineGap=0,usWinAscent=1100,usWinDescent=420,achVendID='NONE',fsType=0,usWeightClass=500,version=4,fsSelection=0x40|0x80,sxHeight=500,sCapHeight=700)
    fb.setupNameTable({'copyright':'Copyright 2026 The Jianzipu Kai Project Authors (https://github.com/Brinsleym/jianzipu-musescore4-plugin); Copyright 2021-2025 LXGW; Copyright 2020 The Klee Project Authors',
      'familyName':NAME,'styleName':'Regular','uniqueFontIdentifier':f'{VERSION};JianzipuKai-Regular','fullName':NAME,'version':f'Version {VERSION}','psName':'JianzipuKai-Regular',
      'description':'Guqin tablature (jianzipu). A spelling such as \\7t/da^7/6 becomes one character. Drawn from strokes of a Kai typeface under the SIL Open Font License.',
      'licenseDescription':'This Font Software is licensed under the SIL Open Font License, Version 1.1.','licenseInfoURL':'https://openfontlicense.org'},mac=False)
    fb.setupPost(keepGlyphNames=False); ga=newTable('gasp'); ga.version=1; ga.gaspRange={0xFFFF:0x000A}; fb.font['gasp']=ga
    addOpenTypeFeaturesFromString(fb.font,'\n'.join(fea)); fb.font['head'].flags|=8
    fb.font.recalcTimestamp=False; fb.font['head'].created=fb.font['head'].modified=3870000000; fb.save(out)
    open('rules.fea','w').write('\n'.join(fea)); return lig,order
if __name__=='__main__':
    T=time.time(); R=pickle.load(open('shapes.pickle','rb')); lig,o=build(R,'JianzipuKai.ttf'); import os; print(len(lig),'spellings',len(o),'glyphs',os.path.getsize('JianzipuKai.ttf')//1024,'KB',round(time.time()-T),'s')
