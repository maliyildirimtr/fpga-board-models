"""Pmod modulleri: ortak parcalar ve 39 modulun tarifi (mm).

Modul koordinati: x karttan disariya (baslik solda, modul kartinin sol kenari 0), y asagi, z yukari.
python3 moduller.py            -> yuzey cizimleri (SVG)
yap_hepsi.py                   -> glb dosyalari ve uygulamanin tablosu (pmodTable.ts)
Lisans: LICENSE dosyasi.
"""
import math,os,sys
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.dirname(D))
T0=1.6
MODS={}
class Mod:
    """tek modulun tarifi; hdr: (y, sira[, siradaki pin]), 8 pinli I2C basligi (None,2,4); k (kart3b) yalniz model kurulurken doludur"""
    def __init__(s,file,L=25.4,W=20.4,hdr=((None,1),),rot=0,name=None,sub='',pins=(),color='mavi',nameat=None,nameh=2.1,pinx=None):
        s.file=file;s.L=L;s.W=W;s.rot=rot;s.name=name or file;s.sub=sub;s.pins=pins;s.color=color;s.nameat=nameat;s.nameh=nameh;s.pinx=pinx
        s.hdr=[((W/2 if h[0] is None else h[0]),h[1]) for h in hdr];s.n=hdr[0][2] if len(hdr[0])>2 else 6;s.chips=[];s.sil=[];s.txt=[];s.holes=[];s.static=[];s.ctl={};s.mov=[];MODS[file]=s
    def S(s,f): s.static.append(f);return s
    def chip(s,x,y,w,h,lines,turn=0):
        """yonga ustu yazisi: (yazi, pay) satirlari"""
        s.chips.append((x,y,w,h,lines,turn));return len(s.chips)-1
    def box(s,x,y,w,h,sw=.16): s.sil.append(('r',x,y,w,h,sw))
    def t(s,a,x,y,h=1.05,r=0,**k): s.txt.append((a,x,y,h,r,k))
    def hole(s,*p): s.holes+=list(p)
    def move(s,name,pivot,f): s.mov.append((name,pivot,f))
# ── ortak parcalar ──
def rah(k,m,y,rows,n=6):
    """dik acili erkek baslik: pinler sola, karttaki soketin icine gider"""
    k.box(m,1.35,y,T0,2.5,n*2.54,2.54*rows,'Black',bev=.12)
    for r in range(rows):
        z=T0+1.27+2.54*r;xb=4.0+2.54*r
        for i in range(n):
            v=y+(i-(n-1)/2)*2.54;q=.32
            k.bx(m,-6.2,xb+q,v-q,v+q,z-q,z+q,'Gold');k.bx(m,xb-q,xb+q,v-q,v+q,-1.3,z+q,'Gold')
def raf(k,m,L,y,rows,n=6): k.pmod(m,L+.6,y,180,n=n,rows=rows,g=1.8)
def raf_pads(L,y,rows,n=6): return [(L+.6-10.3-2.54*r,y+(i-(n-1)/2)*2.54) for i in range(n) for r in range(rows)]
def rah_pads(y,rows,n=6): return [(4.0+2.54*r,y+(i-(n-1)/2)*2.54) for i in range(n) for r in range(rows)]
def klemens(k,m,x,y,n,ang=0):
    """mavi vidali klemens, 5 mm aralik; agizlar yerel +x yonunde"""
    from mathutils import Matrix
    m.base=k.place(x,y,ang);w=n*5.0+.4;pr=[(-3.7,T0),(3.7,T0),(3.7,T0+6.2),(2.6,T0+9.9),(-2.6,T0+9.9),(-3.7,T0+7.4)]
    a=[(p,-w/2,z) for p,z in pr];b=[(p,w/2,z) for p,z in pr];n_=len(pr)
    m.add(a+b,[[i,i+n_,(i+1)%n_+n_,(i+1)%n_] for i in range(n_)]+[list(range(n_)),list(range(n_,2*n_))[::-1]],'JmpBlue')
    for i in range(n):
        v=(i-(n-1)/2)*5.0;k.cyl(m,0,v,T0+9.9,1.95,1.95,.02,'Hole',24);k.cyl(m,0,v,T0+9.0,1.75,1.75,1.0,'Nickel',24);k.box(m,0,v,T0+10.0,3.2,.55,.03,'Hole')
        k.bx(m,3.68,3.74,v-1.9,v+1.9,T0+.9,T0+5.6,'Hole');k.bx(m,3.0,3.72,v-1.6,v+1.6,T0+1.0,T0+1.6,'Tin');k.cyl(m,0,v,-1.6,.55,.55,T0+1.6,'Tin',10)
        if i: k.bx(m,-3.72,3.72,v-2.5-.05,v-2.5+.05,T0,T0+7,'Hole')
    m.base=None
def silindir(k,m,x,y,z,prof,mt,n=36,cap=None):
    """donel yuzey: (yaricap, yukseklik) listesi"""
    o=m.smooth;m.smooth=True;k.loft(m,[[(x+r*math.cos(2*math.pi*i/n),y+r*math.sin(2*math.pi*i/n),z+h) for i in range(n)] for r,h in prof],mt,cap=cap);m.smooth=o
def ledc(k,m,x,y,v=False,mt='LedLens'):
    from mathutils import Matrix
    w,h=(1.25,2.0) if v else (2.0,1.25);k.box(m,x,y,T0,w,h,.35,'White')
    for s in (-1,1): k.box(m,x+(0 if v else s*.85),y+(s*.85 if v else 0),T0,*((1.25,.42) if v else (.42,1.25)),.4,'Tin')
    k.box(m,x,y,T0+.35,*((1.1,1.15) if v else (1.15,1.1)),.4,mt,bev=.1)
def sma(k,m,x,y): k.sma_acik(m,x,y)
def pasif(s,l):
    """(tur,x,y): kucuk parcalar ve pedleri"""
    s.sil+=[('p',)+q for q in l];s.S(lambda k,m,l=l:[k.passive(m,t,x,y,False) for t,x,y in l])
def lga(s,x,y,w,h,lines,n=8,hh=.9,turn=0):
    i=s.chip(x,y,w*.86,h*.86,lines,turn);s.box(x,y,w+1.1,h+1.1)
    def f(k,m,i=i): k.box(m,x,y,T0+.03,w,h,hh,'Chip',bev=.06);[k.box(m,x+a*(w/2-.12),y+(j-(n-1)/2)*(h-1)/(n-1),T0,.34,(h-1)/(n-1)*.55,.12,'Tin') for a in (-1,1) for j in range(n)];s.lab(k,m,i,T0+hh+.045)
    s.S(f)
def ic(s,x,y,bw,bh,n,pitch,span,lines,sides='lr',hh=1.5,lw=.42):
    i=s.chip(x,y,bw*.8,bh*.8,lines);s.box(x,y,(span if sides=='lr' else bw)+.6,(span if sides=='tb' else bh)+.6)
    def f(k,m,i=i):
        k.box(m,x,y,T0+.12,bw,bh,hh-.12,'Chip',bev=.15)
        for j in range(n):
            t=(j-(n-1)/2)*pitch
            for a in (-1,1):
                if sides=='lr': k.bx(m,x+a*(span/2-.35)-.4,x+a*(span/2-.35)+.4,y+t-lw/2,y+t+lw/2,T0,T0+.22,'Tin');k.bx(m,x+a*(bw/2+.12)-.14,x+a*(bw/2+.12)+.14,y+t-lw/2,y+t+lw/2,T0,T0+hh*.6,'Tin')
                else: k.bx(m,x+t-lw/2,x+t+lw/2,y+a*(span/2-.35)-.4,y+a*(span/2-.35)+.4,T0,T0+.22,'Tin');k.bx(m,x+t-lw/2,x+t+lw/2,y+a*(bh/2+.12)-.14,y+a*(bh/2+.12)+.14,T0,T0+hh*.6,'Tin')
        k.cyl(m,x-bw/2+.7,y-bh/2+.7,T0+hh+.003,.22,.22,.006,'Label',10);s.lab(k,m,i,T0+hh+.01)
    s.S(f)
def _lab(s,k,m,i,z):
    x,y,w,h,_,turn=s.chips[i];k.label(m,f'c{i}',x,y,z,w,h,turn=turn)
Mod.lab=_lab
def jumper(s,x,y,n,ang=0,shunt=0,rows=1,names=(),col='JmpBlue'):
    w,h=(n*2.54,rows*2.54) if ang==0 else (rows*2.54,n*2.54);s.box(x,y,w+.5,h+.5);s.S(lambda k,m:k.header(m,x,y,n,ang,rows,shunt=shunt,col=col))
def pinler(s,y,rows,ad): s.pins=(y,rows,ad)
A=Mod
# ═════════ gostergeler ═════════
s=A('Pmod8LD',hdr=((None,2),),name='Pmod 8LD',sub='8 LED',pins='LD0 LD1 LD2 LD3 GND VCC LD4 LD5 LD6 LD7',nameat=(14.6,10.2,-90))
LX=20.6;s.ctl['leds']=[(LX,1.9+2.37*i) for i in range(8)]
for i,(x,y) in enumerate(s.ctl['leds']): s.t(f'LD{i}',23.9,y,.95);s.box(x,y,3.0,1.9,.12);s.S(lambda k,m,x=x,y=y:[k.box(m,x,y,T0,2.0,1.25,.35,'White')]+[k.box(m,x+a*.85,y,T0,.42,1.25,.4,'Tin') for a in (-1,1)]);s.move(f'LED_{i}',(x,y,T0+.35),lambda k,m,x=x,y=y:k.box(m,x,y,T0+.35,1.15,1.1,.42,'LedLens',bev=.1))
pasif(s,[('rh',17.3,1.9+2.37*i) for i in range(8)])
s=A('PmodSSD',25.4,43.2,hdr=((31.6,1),(10.2,1)),rot=1,name='Pmod SSD',sub='2 x 7-segment',pins=None,nameat=(23.4,37.2,-90),nameh=1.2)
def ssdseg(a):
    # sonuk segmentler: 7 parca + nokta; hane yaziya gore sagda (a=-1) ya da solda (a=1)
    A,B,H=2.9,5.6,.62;g=.16;h=lambda y:[(-A+g,y),(-A+H+g,y-H),(A-H-g,y-H),(A-g,y),(A-H-g,y+H),(-A+H+g,y+H)];v=lambda x,p,q:[(x,p+g),(x+H,p+H+g),(x+H,q-H-g),(x,q-g),(x-H,q-H-g),(x-H,p+H+g)]
    sl=math.tan(math.radians(7));P=[h(-B),v(A,-B,0),v(A,0,B),h(B),v(-A,0,B),v(-A,-B,0),h(0)]
    return [(None,[(14.8+q,21.6-(a*-4.9+p-q*sl)) for p,q in f]) for f in P]
def ssd(k,m):
    k.box(m,14.8,21.6,T0+.5,17.5,20.1,6.0,'HexGovde',open_bottom=False);k.box(m,14.8,21.6,T0+6.5,17.5,20.1,.25,'HexYuz',bev=.06)
    for a in (-1,1):
        for u,v in ssdseg(a): m.add([(p,q,T0+6.755) for p,q in v][::-1],[list(range(6))],'HexSeg')
        for i in range(5): k.cyl(m,14.8+a*6.6,21.6+(i-2)*2.54,-1.3,.3,.3,T0+2,'Tin',8)
s.S(ssd);s.box(14.8,21.6,18.1,20.7);s.ctl['screen']=(14.8,21.6,16.4,19.0,T0+6.76)
s.t('J1',2.2,41.6,1.2,-90);s.t('J2',2.2,1.7,1.2,-90);[s.t(q,6.0,h+(i-2.5)*2.54,.72,-90) for h,l in ((31.6,'AA AB AC AD GND VCC'),(10.2,'AE AF AG C GND VCC')) for i,q in enumerate(l.split())];pasif(s,[('rv',10+1.9*i,36.5) for i in range(4)]+[('rv',10+1.9*i,6.8) for i in range(4)]+[('Cv',19.5,6.8)])
s=A('PmodOLED',45.7,20.4,hdr=((None,2),),name='Pmod OLED',sub='128 x 32',pins='CS SDIN NC SCLK GND VCC D/C RES VBAT VDD',nameat=(34,1.7,0),nameh=1.6)
s.S(lambda k,m:k.oled(m,29.4,10.6,30.0,11.6,180));s.ctl['screen']=(27.4,9.95,25.9,8.0,T0+1.98);s.box(29.4,10.6,31,12.4);pasif(s,[('ch',14+3*i,18.6) for i in range(8)]+[('Cv',11.6,17.3)])
s=A('PmodCLP',58.4,83.8,hdr=((45.7,2),(68.6,1)),rot=1,name='Pmod CLP',sub='16 x 2 LCD',pins=None,nameat=(9.6,18,-90),nameh=2.6)
s.S(lambda k,m:lcdmod(k,m,32.3,42.1));s.ctl['screen']=(32.3,42.1,15.2,64.0,T0+10.0)
s.t('J1  DB0-DB7',9.0,45.7,1.1,-90);s.t('J2  RS R/W E BL',7.0,68.6,1.1,-90);s.hole((4,3.4,1.5),(4,80.4,1.5),(54.6,3.4,1.5),(54.6,80.4,1.5));pasif(s,[('rv',10.8,58+2*i) for i in range(4)]+[('Cv',10.8,33),('cv',10.8,30)])
def lcdmod(k,m,x,y):
    from mathutils import Matrix
    m.base=k.place(x,y,-90);k.lcd1602(m,0,0,80,36);m.base=None
s=A('PmodVGA',43.2,43.2,hdr=((10.2,2),(33.0,2)),name='Pmod VGA',sub='12-bit RGB',pins=None,nameat=(12.6,21.6,-90),nameh=2.6)
s.S(lambda k,m:k.vga15(m,L_V,21.6,0));L_V=50.6;s.box(35.2,21.6,18,31.4);s.t('J1',8.9,20,1.1);s.t('J2',8.9,23.6,1.1);s.t('R B',9.4,10.2,1.1,-90);s.t('G HS VS',9.4,33.0,1.1,-90)
pasif(s,[('rh',16.5+3.1*c,8.5+2.0*i) for c in range(3) for i in range(5)]+[('rh',16.5+3.1*c,25.5+2.0*i) for c in range(3) for i in range(5)])
# ═════════ giris ═════════
s=A('PmodBTN',25.4,20.4,name='Pmod BTN',sub='4 buton',pins='BTN0 BTN1 BTN2 BTN3 GND VCC',nameat=(24.2,10.2,-90),nameh=1.5)
s.ctl['btn']=[(13.4,5.2),(20.0,5.2),(13.4,14.2),(20.0,14.2)]
for i,(x,y) in enumerate(s.ctl['btn']):
    s.box(x,y,6.2,6.2);s.t(f'BTN{i}',x,y+3.95,.95);s.S(lambda k,m,x=x,y=y:k.tact(m,x,y,0,s=5.2,span=6.0,legs=1.6,h=2.4,r=1.6));s.move(f'BTN_{i}',(x,y,T0+2.4),lambda k,m,x=x,y=y:k.cyl(m,x,y,T0+2.4,1.65,1.5,1.7,'AudYellow',28))
s=A('PmodENC',38.1,20.4,name='Pmod ENC',sub='Encoder',pins='A B BTN SWT GND VCC',nameat=(17.6,18.6,0),nameh=1.35)
EX,EY=28.2,10.2
def enc(k,m):
    k.box(m,EX,EY,T0+.2,12.4,13.2,6.2,'Nickel',bev=.3);k.box(m,EX,EY,T0+.1,11.6,13.8,2.2,'AudGreen',bev=.1);k.cyl(m,EX,EY,T0+6.4,4.6,4.6,.5,'Nickel',32);k.cyl(m,EX,EY,T0+6.4,3.5,3.5,6.4,'Steel',32)
    for i in range(8): k.ring(m,EX,EY,T0+7.1+.7*i,3.5,3.75,'Steel',32);k.cyl(m,EX,EY,T0+6.95+.7*i,3.7,3.75,.15,'Steel',32,cap=False)
    for a in (-1,0,1): k.bx(m,EX+7.0,EX+7.8,EY+a*2.5-.4,EY+a*2.5+.4,-1.4,T0+2,'Tin')
    for a in (-1,1): k.bx(m,EX+a*2.5-.5,EX+a*2.5+.5,EY-7.8,EY-7.2,-1.4,T0+2,'Tin')
s.S(enc)
def knob(k,m):
    pr=[(6.6,9.4),(6.9,9.8),(6.6,19.6),(6.0,20.6)];n=48;o=m.smooth;m.smooth=False
    k.loft(m,[[(EX+r*(1+(.035 if i%2 and 0<j<3 else 0))*math.cos(2*math.pi*i/n),EY+r*(1+(.035 if i%2 and 0<j<3 else 0))*math.sin(2*math.pi*i/n),T0+z) for i in range(n)] for j,(r,z) in enumerate(pr)],'Black',cap='Black');m.smooth=o
    k.ring(m,EX,EY,T0+9.4,3.4,6.6,'Black',n,up=False);k.box(m,EX,EY-3.9,T0+20.6,.9,3.6,.06,'White')
s.move('KNOB',(EX,EY,T0+9.4),knob);s.ctl['knob']=(EX,EY,6.9,T0+20.6)
s.S(lambda k,m:k.slideb(m,14.6,8.4,5.0,10.0,5.4,iw=1.4,il=3.0));s.move('LEVER',(14.6,8.4,T0+5.0),lambda k,m:k.box(m,14.6,8.4,T0+3.4,2.5,2.6,4.6,'White',bev=.25));s.ctl['lever']=(14.6,8.4,5.0,10.0,T0+8.0,1.5);s.box(14.6,8.4,5.6,10.8);s.box(EX,EY,13.4,14.8);s.t('SW',14.6,15.0,1.1);s.t('A/B',EX+8.1,3.0,1.0,-90)
s=A('Pmod_KYPD',86.4,68.6,hdr=((34.3,2),),rot=3,name='Pmod KYPD',sub='16 tus',pins='COL4 COL3 COL2 COL1 GND VCC ROW4 ROW3 ROW2 ROW1',nameat=(11.6,14,90),nameh=2.6)
KX0,KP=78.0,15.4;LAY=[0x1,0x2,0x3,0xa,0x4,0x5,0x6,0xb,0x7,0x8,0x9,0xc,0x0,0xf,0xe,0xd]
def pad(k,m):
    k.box(m,54.6,34.3,T0+.4,62,64,5.6,'Rubber',bev=.8,open_bottom=False);k.box(m,54.6,34.3,T0+6.0,59.4,61.4,.25,'Chip',bev=.1)
    for r in range(4):
        for c in range(4): k.box(m,KX0-KP*r-.3+0,11.2+KP*c,T0+6.2,12.4,12.4,.12,'Hole')
s.S(pad);s.ctl['keys']=[]
for i,v in enumerate(LAY):
    x,y=KX0-KP*(i//4)-.3,11.2+KP*(i%4);j=s.chip(x,y,7.4,7.4,[(f'{v:X}',1.5)],turn=3);s.ctl['keys'].append((x,y,v))
    s.move(f'KEY_{v:X}',(x,y,T0+6.3),lambda k,m,x=x,y=y,j=j:(k.box(m,x,y,T0+6.3,11.6,11.6,3.1,'Rubber',bev=.7),s_kypd.lab(k,m,j,T0+9.47)))
s_kypd=s;s.ctl['keysize']=(11.6,T0+9.4);s.hole((4,4,1.5),(4,64.6,1.5),(82.4,4,1.5),(82.4,64.6,1.5));pasif(s,[('rh',13.5,46+2.2*i) for i in range(5)])
s=A('PmodJYSTK2',46.5,24.0,name='Pmod JSTK2',sub='Joystick',pins='CS MOSI MISO SCLK GND VCC',nameat=(15.8,21.9,0),nameh=1.35)
JX,JY=32.4,12.0
def joy(k,m):
    k.box(m,JX,JY,T0+.2,18.2,18.2,8.6,'Black',bev=.5);k.box(m,JX,JY,T0+8.8,16.4,16.4,1.2,'Black',bev=.5);k.cyl(m,JX,JY,T0+10.0,7.2,6.6,.4,'Hole',40)
    for a in (-1,1): k.box(m,JX+a*10.6,JY,T0+1.4,3.0,8.4,6.0,'AudGreen',bev=.3);k.box(m,JX,JY+a*10.0,T0+1.4,8.4,2.0,6.0,'AudGreen',bev=.3)
s.S(joy);s.ctl['stick']=(JX,JY,10.4,T0+24.0,T0+6.0)
def stick(k,m): silindir(k,m,JX,JY,T0,[(6.4,9.2),(7.6,10.4),(7.2,13.2),(5.0,16.0),(4.3,18.0),(5.4,19.3),(9.4,20.2),(10.4,21.2),(10.4,22.4),(9.6,23.4),(8.2,23.9),(6.8,23.4),(5.0,22.9),(2.0,22.7),(.01,22.7)],'Rubber',44);[k.box(m,JX+8.9*math.cos(t),JY+8.9*math.sin(t),T0+23.45,.7,.7,.4,'Chip') for t in [i*math.pi/9 for i in range(18)]]
s.move('STICK',(JX,JY,T0+6.0),stick);s.box(JX,JY,19.4,19.4);ledc_xy=(12.6,4.0);s.ctl['led1']=ledc_xy;s.box(12.6,4.0,3.2,2.2);s.S(lambda k,m:ledc(k,m,12.6,4.0,mt='White'));lga(s,13.4,12,4,4,[('PIC16',.7),('F1618',.7)],6);pasif(s,[('rh',18.6,3+2*i) for i in range(4)]+[('cv',12,17.6),('cv',14,17.6)])
s=A('PmodMTD',87.6,50.8,hdr=((15.2,2),),rot=1,name='Pmod MTDS',sub='2.8 in dokunmatik TFT',pins=None,nameat=(5.6,38,-90),nameh=1.9)
def tft(k,m):
    k.box(m,46.6,25.4,T0+1.2,69.4,49.8,3.0,'Beyaz',open_bottom=False,bev=.2);k.box(m,46.6,25.4,T0+4.2,69.2,49.6,1.0,'OledCam',bev=.1);k.bx(m,46.6-29,46.6+29,25.4-21.8,25.4+21.8,T0+5.2,T0+5.21,'Hole')
    for a in (15,78):
        for b in (6,44.8): k.cyl(m,a,b,T0,1.6,1.6,1.3,'White',12)
s.S(tft);s.ctl['screen']=(46.6,25.4,57.6,43.2,T0+5.23);s.ctl['touch']=True;s.t('MTDS',83.6,25.4,1.6,-90);s.hole((3.4,3.4,1.5),(3.4,47.4,1.5),(84.2,3.4,1.5),(84.2,47.4,1.5))
# ═════════ sensorler ═════════
PS={'CS':1}
s=A('PmodALS',20.3,20.4,name='Pmod ALS',sub='Isik',pins='CS NC SDO SCK GND VCC',nameat=(18.6,10.2,-90),nameh=1.7)
def als(k,m): k.box(m,14.4,10.2,T0+.1,2.0,4.0,1.0,'AudYellow',bev=.1,open_bottom=False);k.box(m,14.4,10.2,T0+1.1,1.2,1.6,.05,'Chip');[k.box(m,14.4+a*.9,10.2+b*1.6,T0,.8,.6,.3,'Tin') for a in (-1,1) for b in (-1,1)]
s.S(als);s.box(14.4,10.2,3.4,5.2);s.ctl['sense']=(14.4,10.2,2.2);ic(s,13.4,4.6,3.0,3.0,3,.95,4.4,[('ADC',.8)],hh=1.1,lw=.35);pasif(s,[('ch',13.6,15.6),('rh',13.6,17.6)])
for f,ch,cw,chh,xt in (('PmodACL',('ADXL345','3 eksen'),5.0,3.0,[(12.6,12.8,4,2)]),('PmodACL2',('ADXL362','3 eksen'),3.3,3.0,[(13.6,14.4,2,1),(13.6,6.0,2,1)])):
    s=A(f,hdr=((None,2),),name='Pmod '+f[4:],sub='Ivmeolcer',pins='CS MOSI MISO SCLK GND VCC INT2 INT1',nameat=(24.0,10.2,-90),nameh=1.6)
    for a,b,n,r in xt: jumper(s,a,b,n,90,None,r)
    lga(s,19.0,10.2,cw,chh,[(ch[0],.9),(ch[1],.7)],7);s.t('X',21.2,4.4,1.3);s.t('Y',16.6,2.2,1.3);s.sil.append(('e',19.0,4.4));pasif(s,[('ch',19,15),('ch',19,17),('rh',15.6,17.6)] if f=='PmodACL2' else [('ch',19,15),('ch',19,17),('Ch',19,6.8)]);s.ctl['tilt']=(19.0,10.2)
s=A('PmodNAV',hdr=((None,2),),name='Pmod NAV',sub='9 eksen + basinc',pins='CS_AG SDI SDO SCK GND VCC INT DRDY CS_M CS_ALT',nameat=(24.0,10.2,-90),nameh=1.6)
lga(s,18.6,7.0,3.5,3.0,[('LSM9DS1',.9)],6);lga(s,18.6,14.2,2.5,2.5,[('LPS25HB',.85)],5);pasif(s,[('ch',14.6,16.5),('ch',14.6,18.4),('rh',14.6,3),('Ch',18.6,17.8)]);s.sil.append(('e',18.6,2.6));s.ctl['tilt']=(18.6,7.0)
s=A('PmodCMPS2',31.8,20.4,name='Pmod CMPS2',sub='Pusula',pins='NC NC SCL SDA GND VCC',nameat=(13.2,18.4,0),nameh=1.35)
s.S(lambda k,m:raf(k,m,31.8,10.2,1));lga(s,14.4,10.2,2.4,2.4,[('MMC34160',.85)],4);s.sil.append(('p0',14.4,10.2));s.ctl['compass']=(14.4,10.2,4.6);pasif(s,[('ch',10.4,3),('ch',10.4,5),('rh',18,3),('rh',18,5)])
s=A('PmodGPS',50.8,20.4,name='Pmod GPS',sub='',pins='3DF RXD TXD 1PPS GND VCC',nameat=(16.2,18.4,0),nameh=1.5)
def gps(k,m): k.box(m,33.4,10.2,T0+.1,16,16,1.6,'Subst',open_bottom=False);k.box(m,33.4,10.2,T0+1.7,15.4,15.4,1.0,'Nickel',bev=.15);k.box(m,33.4,10.2,T0+2.7,15.0,15.0,4.0,'AudYellow' if 0 else 'Cream',bev=1.2);k.box(m,33.4,10.2,T0+6.7,12.2,12.2,.12,'Nickel',bev=.1);k.cyl(m,34.6,10.8,T0+6.82,.9,.7,.35,'Tin',18)
s.S(gps);s.box(33.4,10.2,16.8,16.8);jumper(s,13.2,3.4,2,0,None);s.ctl['switch']=(33.4,10.2,15,15,T0+6.9);s.ctl['ledsw']=(47.0,10.2);s.box(47,10.2,3.2,2.2);s.S(lambda k,m:[k.box(m,47,10.2,T0,2.0,1.25,.35,'White')]+[k.box(m,47+a*.85,10.2,T0,.42,1.25,.4,'Tin') for a in (-1,1)]);s.move('LED_0',(47,10.2,T0+.35),lambda k,m:k.box(m,47,10.2,T0+.35,1.15,1.1,.42,'LedLens',bev=.1));s.t('3D FIX',47,13,1.0);ic(s,16,10.2,3.0,3.0,3,.95,4.4,[('3V3',.8)],hh=1.1,lw=.35);pasif(s,[('ch',20.5,4),('ch',20.5,6),('Ch',20.8,14.6)])
s=A('PmodMaxSonar',25.4,20.4,name='Pmod MAXSONAR',sub='',pins='AN RX TX PW GND VCC',nameat=(6.9,19.3,0),nameh=.9)
def sonar(k,m):
    x,y=16.8,10.2;silindir(k,m,x,y,T0,[(8.0,0),(8.2,.4),(8.2,14.2),(7.6,14.9),(6.6,14.9),(6.3,14.2)],'Rubber',44);k.cyl(m,x,y,T0+14.0,6.3,6.3,.2,'Chip',40)
    for r in (5.2,3.6,2.0): k.ring(m,x,y,T0+14.22,r-.42,r,'Hole',36)
    k.cyl(m,x,y,T0+14.2,.7,.7,.2,'Nickel',16)
s.S(sonar);s.ctl['sense']=(16.8,10.2,8.2)
s=A('PmodTC1',name='Pmod TC1',sub='Termokupl K',pins='CS NC MISO SCK GND VCC',nameat=(12.4,18.6,0),nameh=1.35)
s.S(lambda k,m:klemens(k,m,21.6,10.2,2));ic(s,12.6,10.2,3.9,4.9,4,1.27,6.0,[('MAX31855',.9),('K',.9)]);s.t('+',16.9,7.6,1.8);s.t('-',16.9,12.8,1.8);pasif(s,[('ch',12.6,4),('ch',12.6,5.8)]);s.box(21.6,10.2,7.8,11)
s=A('PmodTMP102',20.3,20.4,name='Pmod TMP102',sub='Sicaklik',pins='NC ALERT SCL SDA GND VCC',nameat=(18.6,10.2,-90),nameh=1.45)
lga(s,13.8,10.2,2.4,2.0,[('TMP102',.9)],3,.7);jumper(s,13.4,16.2,2,0,0);pasif(s,[('rh',13.6,3.6),('rh',13.6,5.4),('ch',13.6,13.2)]);s.ctl['sense']=(13.8,10.2,1.8)
s=A('PmodRTCC',33.0,20.4,hdr=((None,2,4),),name='Pmod RTCC',sub='Saat / takvim',pins='SCL SDA GND VCC',nameat=(12.6,18.6,0),nameh=1.3)
def pil(k,m):
    x,y=24.4,10.2;k.cyl(m,x,y,T0+.5,6.25,6.25,2.4,'Nickel',44);k.cyl(m,x,y,T0+2.9,5.5,5.4,.12,'Steel',44);k.box(m,x,y,T0+3.0,4.0,17.6,.35,'Nickel',bev=.1)
    for a in (-1,1): k.box(m,x,y+a*8.8,T0,4.0,.5,3.2,'Nickel');k.box(m,x,y+a*9.4,T0,3.0,1.6,.3,'Tin')
s.S(pil);s.box(24.4,10.2,14,19.4);ic(s,13.6,10.2,3.9,4.9,4,1.27,6.0,[('MCP79410',.9),('RTC',.8)]);jumper(s,13.4,3.4,2,0,None);pasif(s,[('ch',13.6,15),('ch',13.6,16.6)]);s.t('CR1220',30.9,17,.95,-90)
# ═════════ donusturuculer ═════════
s=A('Pmod_AD1',name='Pmod AD1',sub='2 x 12 bit ADC',pins='CS D0 D1 SCLK GND VCC',nameat=(12.2,18.8,0),nameh=1.35)
s.S(lambda k,m:raf(k,m,25.4,10.2,1));lga(s,11.2,6.4,3.0,3.0,[('AD7476',.9)],3,1.0);lga(s,11.2,13.6,3.0,3.0,[('AD7476',.9)],3,1.0);pasif(s,[('ch',11.2,2.6),('rh',11.2,10.0)])
s=A('PmodAD2',hdr=((None,2,4),),name='Pmod AD2',sub='4 kanal ADC',pins='SCL SDA GND VCC',nameat=(12.4,18.9,0),nameh=1.2)
s.S(lambda k,m:raf(k,m,25.4,10.2,1));ic(s,11.2,10.6,3.0,4.4,6,.5,4.9,[('AD7991',1)],hh=1.0,lw=.24);jumper(s,11.6,3.2,3,0,1)
s=A('PmodAD5',48.3,20.4,hdr=((None,1),),name='Pmod AD5',sub='24 bit ADC',pins='CS MOSI MISO SCK GND VCC',nameat=(20.6,18.7,0),nameh=1.35)
s.S(lambda k,m:(sma(k,m,43.7,4.6),sma(k,m,43.7,15.8)));s.box(43.7,4.6,7,7);s.box(43.7,15.8,7,7);lga(s,20.4,10.2,5,5,[('AD7193',1),('24-BIT',.7)],8);s.S(lambda k,m:k.header(m,34.4,10.2,6,90,2));s.box(34.4,10.2,5.6,15.8);jumper(s,13.4,3.0,3,0,0);pasif(s,[('ch',27,5+2.1*i) for i in range(5)]+[('Cv',20.4,3.4),('Cv',23.4,3.4)])
s=A('PmodDA3',30.5,20.4,name='Pmod DA3',sub='16 bit DAC',pins='CS DIN LDAC SCLK GND VCC',nameat=(13.8,18.7,0),nameh=1.35)
s.S(lambda k,m:sma(k,m,25.7,10.2));s.box(25.7,10.2,7,7);ic(s,13.4,10.2,3.9,4.9,4,1.27,6.0,[('AD5541A',.9),('DAC',.7)]);jumper(s,12.4,3.2,2,0,0);pasif(s,[('ch',19.4,5.4),('ch',19.4,7.4),('Ch',19.2,13.8)]);s.ctl['scope']=(25.7,10.2)
s=A('PmodIA',40.6,20.4,hdr=((None,2,4),),name='Pmod IA',sub='Empedans',pins='SCL SDA GND VCC',nameat=(20.0,18.7,0),nameh=1.35)
s.S(lambda k,m:(sma(k,m,35.6,5.0),sma(k,m,35.6,15.4)));s.box(35.6,5,7,7);s.box(35.6,15.4,7,7);ic(s,18.6,9.6,5.3,6.2,8,.65,7.8,[('AD5933',1),('1 MSPS',.7)],hh=1.6,lw=.3);s.S(lambda k,m:k.osc(m,27.2,9.6,5,3.2,90));s.box(27.2,9.6,4,6);pasif(s,[('ch',14,3),('ch',17,3),('rh',20,3),('rh',23,3),('Ch',27,15)]);s.t('VOUT',29.6,3.6,1.0);s.t('VIN',29.8,17.4,1.0)
# ═════════ ses ═════════
s=A('Pmod_I2S',name='Pmod I2S',sub='DAC',pins='MCLK LRCK SCK SDIN GND VCC',nameat=(12.0,18.7,0),nameh=1.35)
s.S(lambda k,m:k.audio(m,27.6,10.2,180,'Black',7.2,13.6,6.0));s.box(19.8,10.2,11.4,8.2);ic(s,10.6,6.2,3.0,3.0,5,.5,4.9,[('CS4344',.9)],hh=1.0,lw=.24);pasif(s,[('Cv',10.4,12),('cv',12.4,12),('ch',18,3.2),('ch',21,3.2)])
s=A('PmodI2S2',33.0,20.4,hdr=((None,2),),name='Pmod I2S2',sub='ADC + DAC',pins='MCLK LRCK SCLK SDIN GND VCC MCLK LRCK SCLK SDOUT',nameat=(15.6,10.2,-90),nameh=1.5)
s.S(lambda k,m:(k.audio(m,35.2,5.2,180,'AudGreen',7.6,14.0,9.0),k.audio(m,35.2,15.2,180,'AudBlue',7.6,14.0,9.0)));s.box(27,5.2,11.6,8.6);s.box(27,15.2,11.6,8.6);s.t('LINE OUT',19.0,5.2,1.05,-90);s.t('LINE IN',19.0,15.2,1.05,-90);pasif(s,[('ch',12.6,18.6),('ch',12.6,1.9)])
s=A('PmodAMP3',38.1,20.4,hdr=((None,2),),name='Pmod AMP3',sub='Stereo amfi',pins='LRCLK SDATA NC BCLK GND VCC NC NC MCLK SHUT',nameat=(17.0,18.8,0),nameh=1.3)
s.S(lambda k,m:(k.audio(m,40.2,5.0,180,'Black',7.2,13.6,6.0),k.audio(m,40.2,15.4,180,'Black',7.2,13.6,6.0)));s.box(32.4,5,11.4,8);s.box(32.4,15.4,11.4,8);lga(s,20.6,10.2,5,5,[('SSM2518',1),('2 x 2 W',.7)],8);jumper(s,14.0,3.0,2,0,0);jumper(s,20.4,3.0,2,0,0);pasif(s,[('Cv',15,14.4),('cv',17,14.4),('Cv',24.6,14.4)]);s.ctl['x']=1
# ═════════ haberlesme ═════════
s=A('Pmod_USBUART',name='Pmod USBUART',sub='',pins='RTS RXD TXD CTS GND VCC',nameat=(12.6,18.8,0),nameh=1.2)
s.S(lambda k,m:k.usb_micro(m,26.6,10.2,180));s.box(23.2,10.2,5.6,9);lga(s,13.8,8.0,5,5,[('FT232RQ',.95)],8);jumper(s,11.8,15.4,2,0,0)
for i,(a,b,q) in enumerate(((18.8,15.6,'TX'),(18.8,17.6,'RX'))): s.S(lambda k,m,a=a,b=b:[k.box(m,a,b,T0,2.0,1.25,.35,'White')]+[k.box(m,a+c*.85,b,T0,.42,1.25,.4,'Tin') for c in (-1,1)]);s.move(f'LED_{i}',(a,b,T0+.35),lambda k,m,a=a,b=b:k.box(m,a,b,T0+.35,1.15,1.1,.42,'LedLens',bev=.1));s.t(q,21.6,b,.95)
s.ctl['ledpins']=[(18.8,15.6,1),(18.8,17.6,2)];pasif(s,[('ch',13.6,2.4),('ch',17,2.4)])
s=A('Pmod_RS232',31.0,33.2,name='Pmod RS232',sub='',pins='CTS RTS TXD RXD GND VCC',nameat=(10.2,29.8,0),nameh=1.0)
s.S(lambda k,m:k.db9(m,37.8,16.6,0));ic(s,10.6,16.6,3.9,9.9,8,1.27,6.0,[('MAX3232',.9)]);jumper(s,10.6,4.4,2,90,0);s.box(24.2,16.6,13.2,31.2);pasif(s,[('ch',10.4,24),('ch',10.4,26)]);s.hole((4,3.2,1.5),(4,30,1.5))
s=A('Pmod_RS485',38.1,20.4,hdr=((None,1),),name='Pmod RS485',sub='',pins='RE TXD RXD DE GND VCC',nameat=(18.6,18.8,0),nameh=1.35)
s.S(lambda k,m:klemens(k,m,34.2,10.2,3));s.box(34.2,10.2,7.8,16);ic(s,18.0,9.6,7.5,10.3,8,1.27,10.3,[('ADM2582E',1),('RS-485',.7)],hh=2.4);jumper(s,27.4,14.4,2,90,0);pasif(s,[('ch',27.2,4),('ch',27.2,6),('Rh',27.2,8.6)]);[s.t(a,29.4,10.2+b,1.0) for a,b in (('Y',-5),('G',0),('Z',5))]
s=A('Pmod_LVLSHFT',44.5,20.4,hdr=((None,2),),name='Pmod LVLSHFT',sub='',pins='IO1 IO2 IO3 IO4 GND VCC IO5 IO6 IO7 IO8',nameat=(20.4,18.9,0),nameh=1.2)
s.S(lambda k,m:(k.dip(m,18.6,9.4,8,90,False),k.kutubas(m,31.0,9.4,6,2.54,17.4,8.0,8.2,ang=90,nk=2.2)));s.box(18.6,9.4,9.4,12);s.box(31,9.4,8.6,18);s.box(40.6,10.2,5.4,16);s.S(lambda k,m:k.header(m,40.6,10.2,6,90,2,h=5.2));s.ctl['probes']=[(39.33,3.85+2.54*i) for i in range(4)]+[(41.87,3.85+2.54*i) for i in range(4)];s.ctl['probez']=T0+5.2
# ═════════ depolama ═════════
s=A('Pmod_SD',45.7,45.8,hdr=((None,2),),name='Pmod SD',sub='SD kart',pins='CS MOSI MISO SCK GND VCC DAT1 DAT2 CD WP',nameat=(9.4,37.0,-90),nameh=1.5)
s.S(lambda k,m:k.sdslot(m,44.6,22.9,180,28.0,29.0,yar=None) if 0 else sdyuva(k,m));s.box(29.6,22.9,31,30);s.hole((4,4,1.6),(4,41.8,1.6),(41.7,4,1.6),(41.7,41.8,1.6))
def sdyuva(k,m):
    x,y=29.4,22.9;k.box(m,x,y,T0,29.4,28.4,.5,'Black');k.box(m,x,y,T0+2.6,29.6,28.4,.25,'Nickel',bev=.1)
    for a in (-1,1): k.box(m,x,y+a*14.0,T0+.4,29.6,.5,2.3,'Nickel')
    k.box(m,x-14.5,y,T0+.4,.5,28,2.3,'Black')
    for i in range(9): k.bx(m,x-16.4,x-14.6,y-10+i*2.5-.4,y-10+i*2.5+.4,T0,T0+.25,'Tin')
    k.box(m,x+4,y-9,T0+2.855,8,1.2,.01,'Hole');k.box(m,x+4,y+9,T0+2.855,8,1.2,.01,'Hole')
def sdkart(k,m): k.box(m,33.6,22.9,T0+.7,31.8,24.0,1.7,'Navy',bev=.2,open_bottom=False);k.box(m,38.6,22.9,T0+2.41,16,18,.012,'White');k.box(m,47.6,22.9,T0+2.405,1.0,20,.02,'Chip')
s.move('CARD',(33.6,22.9,T0+.7),sdkart);s.ctl['card']=(35,22.9,30,26,T0+2.9)
s=A('PmodSF3',hdr=((None,2),),name='Pmod SF3',sub='32 MB flash',pins='CS DQ0 DQ1 SCK GND VCC NC RST DQ2 DQ3',nameat=(24.1,10.2,-90),nameh=1.5)
ic(s,17.2,10.2,5.3,8.0,8,.95,8.0,[('N25Q256A',1),('32 MB',.8)],hh=2.0);pasif(s,[('ch',17,2.6),('rh',17,17.8)])
# ═════════ guc ve prototip ═════════
s=A('PmodCON3',name='Pmod CON3',sub='4 servo',pins='S1 S2 S3 S4 GND VCC',nameat=(8.0,18.9,0),nameh=1.0)
s.S(lambda k,m:klemens(k,m,12.0,4.6,2,-90));s.box(12,4.6,11,8)
for i in range(4): y=3.6+4.4*i;s.S(lambda k,m,y=y:k.header(m,21.2,y,3,0));s.box(21.2,y,8,2.9);s.t(f'P{i+1}',16.6 if i>1 else 17.2,y+(0 if i>1 else 2.2),.95)
jumper(s,11.4,13.0,2,90,0);s.t('VE',11.4,16.4,.9);s.ctl['servo']=(21.2,3.6)
s=A('Pmod_SSR',43.2,20.4,name='Pmod SSR',sub='Yari iletken role',pins='SIG NC NC NC GND VCC',nameat=(34.6,10.2,-90),nameh=1.35)
def ssr(k,m):
    k.box(m,20.4,10.2,T0+.2,21,19.2,4.6,'Black',bev=.3)
    for i in range(4): k.bx(m,31.0,33.2,3.6+4.4*i-.5,3.6+4.4*i+.5,T0,T0+.5,'Tin')
    k.box(m,20.4,10.2,T0+4.8,20,19.6,1.6,'Heat',open_bottom=False)
    for i in range(7):
        for j in range(7): k.box(m,20.4-9+3*i,10.2-9+3*j,T0+6.4,1.5,1.5,7.6,'Heat',bev=.15)
s.S(ssr);s.S(lambda k,m:klemens(k,m,39.2,10.2,2));s.box(39.2,10.2,7.8,11);s.ctl['switch']=(39.2,10.2,8,11,T0+10);s.ctl['ledsw']=(8.4,17.6);s.S(lambda k,m:[k.box(m,8.4,17.6,T0,2.0,1.25,.35,'White')]);s.move('LED_0',(8.4,17.6,T0+.35),lambda k,m:k.box(m,8.4,17.6,T0+.35,1.15,1.1,.42,'LedLens',bev=.1));s.t('ON',8.4,19.4,.9)
s=A('Pmod_BB',88.9,38.2,hdr=((None,2),),name='Pmod BB',sub='Delikli prototip karti',pins='IO1 IO2 IO3 IO4 GND VCC IO5 IO6 IO7 IO8',nameat=(12.4,34.2,0),nameh=1.6)
s.S(lambda k,m:raf(k,m,88.9,19.1,2));s.grid=[(24.2+2.54*i,6.4+2.54*j) for i in range(19) for j in range(11)];s.S(lambda k,m:(k.header(m,17.8,19.1,6,90,2,h=5.2)));s.box(17.8,19.1,5.6,15.8);s.ctl['probes']=[(16.53,12.75+2.54*i) for i in range(4)]+[(19.07,12.75+2.54*i) for i in range(4)];s.ctl['probez']=T0+5.2;s.hole((4,4,1.6),(4,34.2,1.6),(84.9,4,1.6),(84.9,34.2,1.6))
s=A('Pmod_BB_Strip',45.7,34.6,hdr=((None,1),),name='Pmod BB strip',sub='',pins=None,nameat=None)
def bread(k,m):
    k.box(m,22.85,17.3,T0-1.6,45.7,34.6,9.4,'Beyaz',bev=.4,open_bottom=False);k.box(m,22.85,17.3,T0+7.805,44,1.6,.01,'White')
    for i in range(17):
        for j in range(10): k.box(m,2.6+2.54*i,17.3+(1 if j>4 else -1)*(3.81+2.54*(j%5)),T0+7.805,1.0,1.0,.012,'Hole')
s.S(bread);s.ctl['probes']=[(2.6+2.54*(1+4*i),17.3+a*8.9) for a in (-1,1) for i in range(4)];s.ctl['probez']=T0+7.9;s.nopcb=True
def telp(k,m):
    for i,(x,y) in enumerate(s_bb.ctl['probes']): k.cyl(m,x,y,T0+7.8,.45,.45,2.2,('CapRed','JmpBlue','AudGreen','AudYellow')[i%4],10)
s.S(telp);s_bb=s
s=A('PmodTPH2',33.0,20.4,hdr=((None,2),),name='Pmod TPH2',sub='Test noktasi',pins='1 2 3 4 GND VCC 7 8 9 10',nameat=(13.0,18.8,0),nameh=1.2)
s.S(lambda k,m:raf(k,m,33.0,10.2,2));s.S(lambda k,m:k.header(m,13.8,9.2,6,90,2,h=9));s.box(13.8,9.2,5.6,15.8);s.ctl['probes']=[(12.53,2.85+2.54*i) for i in range(4)]+[(15.07,2.85+2.54*i) for i in range(4)];s.ctl['probez']=T0+9
# ── yuzey cizimi ──
RENK={'mavi':('#123f78','#154684','#0f386c','#174b8d','#1f5da3','#3a78bd','#0a2648','#0f3565')}
def cizim(s):
    import yuz as y
    C=y.C;C.base,C.p1,C.p2,C.p3,C.tr,C.via,C.vh,C.pad=RENK['mavi'];C.ink='#eef3f7'
    r=__import__('random').Random(s.file);SC=min(40,1500/s.L);o=y.head(s.L,s.W,SC)+y.pour(len(s.file)*3+int(s.L),int(s.L*s.W/60)+4,s.L,s.W,.45)
    PD=[p for a,b in s.hdr for p in rah_pads(a,b,s.n)]
    for x,yy in PD:
        a=x+r.uniform(4,min(14,s.L-x-2));b=min(max(yy+r.uniform(-6,6),1),s.W-1);o+=y.bus(1,y.yol45((x,yy),(a,b),(min(a+r.uniform(2,9),s.L-1),b)),1,.2)+f'<circle cx="{min(a+2,s.L-1):.2f}" cy="{b:.2f}" r=".001"/>'
    o+=y.vias(int(s.L*s.W/26),1.5,1.5,s.L-1.5,s.W-1.5,r)
    for p in getattr(s,'grid',[]): o+=y.gold(*p,1.7)
    for q in s.sil:
        if q[0]=='r': o+=y.RC(*q[1:5],q[5])
        elif q[0]=='p': o+=y.smd([q[1:]])
        elif q[0]=='e': a,b=q[1:];o+=f'<path d="M{a-1.6} {b+1} H{a+1.4} l-.5 -.35 m.5 .35 l-.5 .35 M{a-1.6} {b+1} V{b-1.6} l-.35 .5 m.35 -.5 l.35 .5" fill="none" stroke="{C.ink}" stroke-width=".17"/>'
        elif q[0]=='p0':
            a,b=q[1:];o+=f'<circle cx="{a}" cy="{b}" r="4.6" fill="none" stroke="{C.ink}" stroke-width=".18"/>'+''.join(y.T(n,a+3.75*math.sin(t),b-3.75*math.cos(t),1.0) for n,t in (('N',0),('E',math.pi/2),('S',math.pi),('W',-math.pi/2)))
    for h,rows in s.hdr:
        o+=y.RC(1.35,h,2.7,s.n*2.54+.16,.16)
        for i,p in enumerate(rah_pads(h,rows,s.n)): o+=y.gold(*p,1.6,i==0)
    if s.pins:
        ad=s.pins.split();h,rows=s.hdr[0];x=(5.4+2.54*(rows-1)) if s.pinx is None else s.pinx
        for i in range(s.n): o+=y.T(ad[i]+(('·'+ad[6+i]) if s.n==6 and i<4 and len(ad)>6+i and rows==2 else ''),x,h+(i-(s.n-1)/2)*2.54,.82,'start',sx=.78)
    for x,yy,rr in s.holes: o+=y.gold(x,yy,rr*2+1.8)
    for a,x,yy,h,r_,kw in s.txt: o+=y.T(a,x,yy,h,r=r_,**kw)
    if s.nameat:
        x,yy,a=s.nameat;o+=y.T(s.name,x,yy,s.nameh,r=a,w=800,fam="'DejaVu Sans',Arial,sans-serif",sx=.86)
    d=os.path.join(D,'cikti',s.file);os.makedirs(d,exist_ok=True);open(d+'/top.svg','w').write(o+'</svg>')
    open(d+'/bot.svg','w').write(y.head(s.L,s.W,12)+y.pour(7,int(s.L*s.W/60)+4,s.L,s.W,.45)+y.vias(int(s.L*s.W/20),1.5,1.5,s.L-1.5,s.W-1.5,r)+''.join(y.gold(s.L-x,yy,1.6) for x,yy in PD)+'</svg>')
    a,_=atlas(s);F="'DejaVu Sans',Arial,sans-serif";t=f'<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="512"><rect width="1024" height="512" fill="#1d1e21"/>'
    for i,(x,yy,w,h,lines,turn) in enumerate(s.chips):
        x0,y0,x1,y1=a[f'c{i}'];n=len(lines);bw,bh=x1-x0,y1-y0
        for j,(q,pay) in enumerate(lines): fs=min(bw*.92/(len(q)*.66),bh*.78/n)*pay;t+=f'<text x="{(x0+x1)/2}" y="{y0+bh*(j+.5)/n}" font-size="{fs:.1f}" text-anchor="middle" dominant-baseline="central" font-family="{F}" font-weight="700" fill="{"#f1f4f6" if s.file=="Pmod_KYPD" else "#a4a7ab"}">{q}</text>'
    open(d+'/atlas.svg','w').write(t+'</svg>')
def atlas(s):
    a={};x=y=0;rh=0
    for i,(_,_,w,h,_,turn) in enumerate(s.chips):
        k=min(240/w,120/h);bw,bh=(w*k,h*k)
        if x+bw>1020: x=0;y+=rh+6;rh=0
        a[f'c{i}']=(x,y,x+bw,y+bh);x+=bw+6;rh=max(rh,bh)
    return a,(1024,512)
if __name__=='__main__':
    for s in MODS.values(): cizim(s)
    print(len(MODS),'modul cizildi')
