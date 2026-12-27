# Digilent Arty A7-35T (Artix-7 XC7A35T-1CSG324). 109,2 x 87,3 mm, beyaz kart. Yerlesim kilavuzdaki ust fotograftan.
import sys,os
DIR=globals().get('DIR') or os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,os.path.dirname(DIR))
W,H=109.2,87.3;AD='ARTYA7'
def _hom():
    A=[]
    for (x,y),(u,v) in zip(((24.5,182),(299,179),(299.5,397.5),(34,396)),((0,0),(W,0),(W,H),(0,H))): A+=[[x,y,1,0,0,0,-u*x,-u*y,u],[0,0,0,x,y,1,-v*x,-v*y,v]]
    n=8
    for i in range(n):
        p=max(range(i,n),key=lambda r:abs(A[r][i]));A[i],A[p]=A[p],A[i];d=A[i][i];A[i]=[c/d for c in A[i]]
        for r in range(n):
            if r!=i: f=A[r][i];A[r]=[c-f*e for c,e in zip(A[r],A[i])]
    return [r[8] for r in A]
h=_hom()
def P(x,y): w=h[6]*x+h[7]*y+1;return ((h[0]*x+h[1]*y+h[2])/w,(h[3]*x+h[4]*y+h[5])/w)
Y=lambda b:P(160,b)[1]
SW=[(P(125.5+19.75*i,381)[0],80.3) for i in (3,2,1,0)];BTN=[(P(215+22.4*i,380)[0],80.6) for i in (3,2,1,0)]
LD=[(P(54+17*i,372)[0],Y(372.5)) for i in (3,2,1,0)];RGB=[(P(54+17*i,387)[0],Y(387)) for i in (3,2,1,0)]
PM=[(n,P(x,190)[0],-1.6,90) for n,x in (('JA',75),('JB',130.5),('JC',188),('JD',246))]
x0=P(281,240)[0];yo,yi=Y(234.5),Y(234.5)+2.54;yp=yo+48.26;L=lambda x,n,y:[(x-2.54*i,y) for i in range(n)]
ARD={'J4':L(x0,8,yo)+L(x0,8,yi),'J2o':L(x0-7*2.54-4.06,10,yo),'J2i':L(x0-7*2.54-4.06,8,yi),'J5':L(x0,6,yp)+L(x0,6,yp-2.54),'J7o':L(x0-5*2.54-5.08,8,yp),'J7i':L(x0-5*2.54-5.08,4,yp-2.54)}
T6=[(P(159,200)[0],Y(185)+2.54*i) for i in range(6)]
SM=[('ch',85,310),('ch',85,322),('cv',96,287),('cv',96,294),('cv',96,301),('rv',101,300),('rv',104.5,300),('Ch',121,276),('Ch',123,299),('rh',114,304),('cv',42,224),('cv',42,232),('rh',42,240),('rh',42,246),('Ch',44,252),('rh',47,226),('cv',59,223),('Ch',81,227),('cv',75,239),('cv',82,244),('cv',82,252),('Cv',118,252),('cv',117,234),('Xv',128,236),('Ch',130,251),('Ch',153,246),('Cv',154,253),('rh',140,259),('rh',144,259),('rh',148,259),('Ch',154,259)]
SM+=[(k,a,b) for a in (80,) for b,k in ((334,'ch'),(352,'ch'))]+[('Ch',95,331),('Ch',95,339),('Ch',95,349),('Ch',95,356)]+[('rv',a,343) for a in (82,85,88)]+[('rv',a,326) for a in (102,105,110,113,117,120)]+[('rv',a,357) for a in (102,105,108,116,119,122)]+[('Ch',125,332),('ch',124,340),('ch',124,346),('Ch',125,356),('Cv',155,331),('Xh',154,341),('Cv',147,352),('Cv',151,352),('ch',203,342),('Xh',285,308)]
SM+=[('rv',a,b) for a in (167,173,192,199,205,212,219,225,235,242,248,254,260,267,273,280) for b in (225,)]+[('rv',a,248.5) for a in (180,186,193,199,205,212,219,225,235,242,248,254,260,267,273,280)]+[('rv',a,339.5) for a in (217,223,230,236,250,256,262,268,275,281)]+[('rv',a,363.5) for a in (199,205,211,217,223,230,236,250,256,262,268,275,281)]
SM+=[('rh',a+o,220.5) for a in (84,140) for o in (0,8.5)]
RN=[(62,387.5),(79,387.5),(96,387.5),(113,387.5),(123,284),(123,292)]
ATL={'fpga':(0,0,400,400),'ram':(410,0,670,390),'ftdi':(680,0,840,160),'phy':(850,0,1020,160),'pmic':(680,170,840,330),'flash':(850,170,1010,390),'3r3':(0,410,160,560),'2r2':(170,410,330,560),'eth':(340,410,600,540)}
def pads(): return {n:[(x+(i-2.5)*2.54,y+8.5+1.8+2.54*r) for i in range(6) for r in (0,1)] for n,x,y,a in PM}
def resim():
    import yuz as y
    from yuz import T,BT,R,RC,vias,gold,bus,yol45
    C=y.C;C.base='#e9ebed';C.p1='#edeff1';C.p2='#e4e6e9';C.p3='#f0f2f3';C.tr='#dcdfe3';C.via='#ccd0d5';C.vh='#aab0b6';C.pad='#d6d9dd';C.ink='#15181c'
    S=24;o=y.head(W,H,S)+y.pour(5,44,W,H,.7);B=lambda n,*l,p=.55,sw=.15:bus(n,yol45(*[P(*q) for q in l]),p,sw)
    for x in (75,130,188,246): o+=B(10,(x,210),(x,222),(185+(x-160)*.15,275),p=.6)
    o+=B(16,(215,300),(243,300),p=.6)+B(16,(230,248),(210,280),p=.5)+B(12,(260,340),(205,310),p=.5)+B(14,(170,300),(120,290),p=.4)+B(12,(150,372),(190,318),p=.6)+B(8,(248,372),(205,320),p=.6)
    o+=vias(190,8,18,102,76)+y.smd([(k,)+P(a,b) for k,a,b in SM])
    G=T('ARTY A7',*P(147,311),3.4,w=800,sx=.9)+T('Artix-7 FPGA board',*P(236,262),2.0,w=600)+T('XC7A35T-1CSG324',*P(248,325),1.7,w=500)
    b=lambda s,a,c,h=1.25,**k:BT(s,*P(a,c),h,**k);t=lambda s,a,c,h=1.05,**k:T(s,*P(a,c),h,w=500,**k)
    for s,a,c in (('PROG',37,186),('ck_RST',283,181.5),('UART',36,256),('ETHERNET',65,264),('7-15V',62,360),('SPI',285,276),('XADC',228,333),('PWR',39,368)): G+=b(s,a,c)
    for n,x,yy,_ in PM: G+=T(n,x-9.5,3.2,1.6)
    for a in (84,140): G+=t('GND',a,217.5,.9)+t('VCC',a+8.5,217.5,.9)
    for i in range(4): G+=BT(f'SW{i}',SW[i][0],73.0,1.15)+BT(f'BTN{i}',BTN[i][0],86.2,1.15)+BT(f'LD{4+i}',LD[i][0]-.1,LD[i][1]-1.7,1.1)+BT(f'LD{i}',RGB[i][0],RGB[i][1]+2.4,1.1)
    for s,a,c in (('IC1',185,267),('IC7',254,274),('IC9',60,254.5),('IC3',98,254.5),('IC4',108,277),('IC11',112,354),('IC10',142,257),('L5',142,222.5),('L1',139,321.5),('L2',138,361.5),('L3',87,327),('L4',87,359.5),('J9',87,264),('J12',49,320),('J13',62,333),('JP1',284,204.5),('JP2',284,255),('JP13',50,331),('TP1',90,315),('J15',159,181.5),('J10',22,226),('C82',285,315)): G+=t(s,a,c)
    v=lambda s,x,yy:T(s,x,yy,.95,r=-90,w=500)
    for i in range(8): G+=v(f'IO{i}',x0-2.54*i,yo-5.9)+v(f'IO{41-i}',x0-2.54*i,yi+5.9)
    for i,s in enumerate('IO8 IO9 IO10 IO11 IO12 IO13 GND A SDA SCL'.split()): G+=v(s,ARD['J2o'][i][0],yo-5.9)
    for i in range(8): G+=v(f'IO{33-i}',ARD['J2i'][i][0],yi+5.9)
    for i in range(6): G+=v(f'A{5-i}',x0-2.54*i,yp+4.9)+v(f'A{11-i}',x0-2.54*i,yp-7.4)
    for i,s in enumerate('VIN GND GND 5V0 3V3 RST IOREF NC'.split()): G+=v(s,ARD['J7o'][i][0],yp+4.9)
    for i,s in enumerate('V_N V_P GND VREF'.split()): G+=v(s,ARD['J7i'][i][0],yp-7.4)
    o+=G
    for n,p in pads().items():
        cx,cy=sum(a for a,_ in p)/12,sum(c for _,c in p)/12;o+=RC(cx,cy,15.6,5.0,.15)
        for a,c in p: o+=gold(a,c,1.7)
    for i,p in enumerate(T6): o+=gold(*p,1.7,sq=i==0)
    for l in ARD.values():
        for p in l: o+=gold(*p,1.6)
    q=lambda a,c,w_,h_:RC(*P(a,c),w_,h_,.15);o+=q(254,296,8.8,14.8)+q(60,239,10.4,10.4)+q(108,287,7.4,7.4)+q(112,342,8.4,8.4)+q(98,239,7.9,10.9)+q(142,234,7.8,7.4)+q(139,332,7.4,7.4)+q(138,353,4.8,4.6)+q(284,211,5.4,2.9)+q(284,262,5.4,2.9)+q(37,324,5.4,2.9)+q(285,290,5.4,8)
    x,yy=P(193,297);o+=f'<rect x="{x-7.9}" y="{yy-7.9}" width="15.8" height="15.8" fill="none" stroke="{C.ink}" stroke-width=".16" transform="rotate(45 {x} {yy})"/>'
    for x,yy in SW: o+=RC(x,yy,6.3,12.5)
    for x,yy in BTN+[P(37,194),P(283,191)]: o+=RC(x,yy,5.2,5.2)
    o+=f'<circle cx="{P(90,320)[0]:.2f}" cy="{P(90,320)[1]:.2f}" r="1.3" fill="none" stroke="{C.ink}" stroke-width=".15"/>'+gold(*P(90,320),1.5)
    for a,c in ((63,320),(127,227),(130,242),(133,257),(154,326),(149,344),(163,352)): o+=gold(*P(a,c),.9)
    open(DIR+'/top.svg','w').write(o+'</svg>')
    S=16;d=y.head(W,H,S)+y.pour(9,40,W,H,.8);M=lambda a,c:(W-P(a,c)[0],P(a,c)[1])
    d+=bus(20,yol45(M(190,300),M(150,330),M(90,300)),.45,.15)+bus(16,yol45(M(200,290),M(230,250),M(245,215)),.5,.15)+vias(300,8,14,100,78)+T('ARTY A7',W/2,72,4.4,w=800)
    for p in list(pads().values())+list(ARD.values())+[T6,[P(90,320)]]:
        for a,c in p: d+=gold(W-a,c,1.6)
    open(DIR+'/bot.svg','w').write(d+'</svg>')
    open(DIR+'/atlas.svg','w').write(y.atlas(ATL,{'fpga':[('ARTIX-7',-80,58),('XC7A35T',-10,46),('CSG324',46,38),('-1C',98,30)],'ram':[('DDR3L 2Gb',-50,42),('128M x 16',6,34),('667 MT/s',56,28)],'ftdi':[('FT2232HQ',-8,28),('USB-JTAG',26,18)],'phy':[('DP83848J',-8,28),('10/100',26,20)],'pmic':[('DA9062',0,34)],'flash':[('QSPI',-20,36),('128 Mbit',24,30)],'3r3':[('3R3',0,60)],'2r2':[('2R2',0,56)],'eth':[('RJ-45',-24,38),('MAGJACK',22,30)]},plain=[('3r3','#83888f','#33363b'),('2r2','#3a3d42','#8b8f95'),('eth','#b9bcbf','#4a4d50')]))
def model():
    import kart3b as k
    from kart3b import M,T0
    k.init(DIR,AD,W,H,ATL,extra=k.EXTRA);k.mat('Edge','d6dad6',0,.7);PD=pads();AR=[p for l in ARD.values() for p in l]
    k.pcb([p+(.5,10) for v in PD.values() for p in v]+[p+(.5,10) for p in T6]+[p+(.5,8) for p in AR])
    def con(n,f,*a,**kw): m=M(n);f(m,*a,**kw);m.done()
    for n,x,y,a in PM: con('Pmod_'+n,k.pmod,x,y,a,g=1.8)
    con('USB_Prog',k.usb_micro,-1.0,Y(237.5),0);con('Ethernet',k.rj45,-1.4,Y(290),0);m=M('EthLabel');k.label(m,'eth',10,Y(290),T0+13.44,10,5);m.done();con('DC_Jack',k.dcjack,-1.6,Y(345),0)
    for n,l in ARD.items(): con('Ard_'+n,k.socket,l,8.5)
    m=M('FPGA');m.base=k.place(*P(193,297),45);k.csbga(m,0,0,15,15,'fpga',1.5);m.done();m=M('DDR3');k.csbga(m,*P(254,296),8,14,'ram',1.2);m.done()
    k.lga('FTDI',*P(60,239),9,9,.9,16,16,.5,lab='ftdi');k.lga('PHY',*P(108,287),6,6,.85,10,10,.5,lab='phy');k.lga('PMIC',*P(112,342),7,7,.85,12,12,.5,lab='pmic');k.lga('IC10',*P(142,250.5),3.6,3.6,.9,5,5,.5)
    k.ic('Flash',*P(98,239),7.5,10.3,2.3,'lr',8,1.27,(10.3,0),.42,lab='flash',labs=(5.4,7.4))
    m=M('Power');k.bobin(m,*P(142,234),7.0,3.6,'3r3','Res');k.choke(m,*P(139,332)) if False else k.bobin(m,*P(139,332),6.6,4.4,'2r2','Black')
    for a,b,w in ((138,353,4.2),(87,334,4),(87,352,4)): k.bobin(m,*P(a,b),w,2.6,'2r2','Tant')
    m.done();m=M('Switches')
    for x,y in SW: k.slideb(m,x,y,5.8,11.6)
    m.done();m=M('Buttons')
    for x,y in BTN: k.tact(m,x,y,90,s=5.0,span=9.0)
    k.tact(m,*P(37,194),0,s=5.0,span=8.6,cap='CapRed');k.tact(m,*P(283,191),0,s=5.0,span=8.6,cap='CapRed');m.done()
    m=M('Jumpers');k.header(m,*P(284,211),2,shunt=0);k.header(m,*P(284,262),2,shunt=0);k.header(m,*P(37,324),3,90,shunt=0);k.header(m,*P(285,290),3,90,rows=2);m.done()
    m=M('LEDs')
    for x,y in LD+[P(38,361),P(38,212),P(33,257),P(33,262)]: k.led(m,x,y)
    for x,y in RGB: k.rgbled(m,x,y)
    m.done();m=M('Passives')
    for t,a,b in SM: k.passive(m,t,*P(a,b),False)
    for a,b in RN: k.rnet(m,*P(a,b),True,w=2.2,p=.5,h=1.3)
    k.caps_under(m,*P(193,297),15,40);m.done()
    m=M('Bottom');r=__import__('random').Random(5)
    for i in range(34): k.passive(m,r.choice(('ch','rv','cv','rh')),r.uniform(28,80),r.uniform(28,68),True)
    for x,y in ((5,5),(W-5,5),(5,H-5),(W-5,H-5)): k.ayak(m,x,y,5.0,4)
    m.done();m=M('Solder')
    for p in [(x,y+(i-1)*4.0) for x,y in SW for i in range(3)]+[(14+(i%2)*2.54,Y(290)+(i-3.5)*1.27) for i in range(8)]+[(12.4,Y(345)),(6.4,Y(345)),(9.4,Y(345)+4.6)]+AR: k.solder(m,*p,.7)
    m.done();return k.finish()
if __name__=='__main__': resim()
elif globals().get('MODEL'): model()
