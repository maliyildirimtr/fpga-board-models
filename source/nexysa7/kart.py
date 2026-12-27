# Digilent Nexys A7 (Artix-7 XC7A100T-1CSG324C). Yerlesim, Reference Manual'daki ust fotograftan okundu; olcu 4,8 x 4,3 in.
import sys,os
DIR=globals().get('DIR') or os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,os.path.dirname(DIR))
W,H=121.92,109.22;AD='NEXYSA7'
def P(x,y): return ((x-41)/9.072,(y-89)/9.072)
def L(*l): return [P(*p) for p in l]
SW=[P(1048-60*i,1019) for i in range(16)];LD=[P(1046-60*i,917) for i in range(16)]
BTN={'U':(P(905,620),0),'C':(P(905,702),0),'D':(P(905,782),0),'L':(P(822,702),90),'R':(P(986,702),90)}
RST,PROG=P(822,464),P(984,464)
MH=L((74,124),(1112,124),(74,1046),(1112,1046))
Y_=lambda v:P(0,v)[1]
PM=[('JD',-3.5,Y_(588),0),('JC',-3.5,Y_(799),0),('JXADC',W+3.5,Y_(376),180),('JA',W+3.5,Y_(586),180),('JB',W+3.5,Y_(797),180)]
J9=[P(306,240+23.05*i) for i in range(6)];J3=[P(760+23.05*i,238) for i in range(6)];J10=[P(865+23.05*i,855) for i in range(6)]
J2=L((362,530),(362,553),(362,668),(362,691),(362,739),(362,762));TPS=J9+J3+J10+J2+L((175,693),(1110,211))
SM=[('Cv',72,205),('rh',72,182),('rh',393,366),('rh',120,434),('rh',155,434),('ch',192,324),('ch',160,398),('Cv',580,468),('Cv',601,468),('cv',400,272),('ch',1122,893)]
SM+=[('rh',220,y) for y in (339,350,361,402,412,422,432,442)]+[('rh',x,y) for x in (580,602) for y in (489,500,511)]+[('cv',627+11.2*i,y) for i in range(8) for y in (468,485)]
SM+=[('Ch',x,y) for x in (456,734) for y in (562,578,595,611)]+[('rh',x,y) for x in (481,497,514,673,690,707) for y in (562,574,586,598,610)]
SM+=[('Ch',491,y) for y in (696,714,733,752,781)]+[('rh',515,y) for y in (711,722,733,744,755,766)]+[('Ch',674,y) for y in (704,727,765)]
SM=[(k,)+P(x,y) for k,x,y in SM]
XLED=[(P(240,245),0),(P(500,291),0),(P(683,291),0),(P(393,352),0),(P(120,422),0),(P(155,422),0),(P(747,485),0)]
DISP=L((375,861),(682.5,861))
ATL={'fpga':(0,0,400,400),'ram':(410,0,810,270),'t':(410,280,560,430)}
def pads():
    o={}
    for n,x,y,a in PM: s=1 if a==0 else -1;o[n]=[(x+s*(11.5+2.54*r),y+s*(i-2.5)*2.54) for i in range(6) for r in (0,1)]
    return o
def resim():
    import yuz as y
    from yuz import T,BT,R,RC,bundle,vias,gold,fid,pmodcizgi
    C=y.C;C.base='#07483a';C.p1='#085041';C.p2='#064234';C.p3='#0a5745';C.tr='#0f7059';C.via='#2c9a7d';C.vh='#032a21';C.pad='#05382c'
    S=20;o=y.head(W,H,S)+y.pour(5,60,W,H,.8);PD=pads()
    f=lambda a,b:(a/9.072,b/9.072)
    # DDR2 cevresindeki acik yesil bolge ve USB/Ethernet besleme alani
    x,yy=P(481,687);o+=f'<path d="M{x} {yy} h19.6 v3.2 h1.6 v5.6 h-1.6 v3.3 h-20 Z" fill="#12805f"/>'
    o+=f'<path d="M{P(105,120)[0]} {P(0,130)[1]} l-5 5 M{P(470,0)[0]} {P(0,174)[1]} h3.2 l3.6 4.6" fill="none" stroke="#0f7c5f" stroke-width="2"/>'
    o+=bundle(9,L((1010,322),(945,322),(860,410),(700,410),(640,470)),[f(0,12.2),f(0,12.2),f(0,12),f(0,7),f(7,0)],.26)
    o+=bundle(12,L((1025,560),(760,535),(668,560)),[f(0,9),f(0,5),f(0,5)],.17)+bundle(12,L((1025,770),(850,650),(668,640)),[f(0,9),f(-6,4),f(0,-3)],.15)
    o+=bundle(10,L((765,260),(765,330),(720,400),(612,520)),[f(11.5,0),f(11.5,0),f(7,2),f(4,0)],.16)
    o+=bundle(16,L((160,900),(240,770),(400,770),(540,655)),[f(9,0),f(5,4),f(6,0),f(5,0)],.18)+bundle(12,L((160,545),(300,440),(440,440),(525,540)),[f(0,9),f(0,4),f(0,4),f(0,4)],.15)
    o+=bundle(14,L((830,900),(760,770),(690,690),(650,655)),[f(12,0),f(6,0),f(3,-2),f(-2,0)],.15)+bundle(10,L((420,360),(420,430),(530,520)),[f(6,0),f(6,0),f(5,0)],.15)
    o+=bundle(12,L((500,300),(530,420),(560,520)),[f(8,0),f(4,0),f(3,0)],.13)+bundle(10,L((610,655),(610,690)),[f(5,0),f(5,0)],.14)
    o+=vias(330,12,20,112,92)+vias(60,33,42,46,76)
    o+=y.smd(SM)
    b=lambda s,a,c,h=1.02,**k:BT(s,*P(a,c),h,**k);t=lambda s,a,c,h=.98,**k:T(s,*P(a,c),h,w=500,**k)
    G=T('NEXYS A7',*P(600,396),3.5,w=800,fam="'DejaVu Sans',Arial,sans-serif",sx=.95)
    for s,a,c in (('POWER',243,225),('ON',289,118),('OFF',292,200),('USB HOST',417,241),('ETHERNET',589,299),('VGA',930,240),('MONO',1044,220),('AUDIO OUT',1044,240),('PROG',69,380),('UART',69,399),('SD',58,437),('MICRO',73,456),('MIC',176,716),('TEMP',1106,946),('SENSOR',1106,966)): G+=b(s,a,c)
    for s,a,c in (('MCLR',340,242),('3V3',335,264),('GND',335,287),('PGD',335,310),('PGC',335,333),('GND',336,535),('VCC3V3',321,553),('GND',336,667),('VCC1V0',321,691),('GND',336,739),('VCC1V8',321,762),('3V3',161,533),('GND',161,551),('3V3',161,738),('GND',161,761),('GND',1029,410),('3V3',1029,433),('GND',1029,621),('3V3',1029,645),('GND',1029,832),('3V3',1029,853),('MODE',959,344),('CPU RESET',821,495),('PROG',985,495),('DONE',747,470),('BUSY',393,337),('LINK/ACT',485,305),('100/10',690,304)): G+=t(s,a,c,1.15)
    for s,a,c in (('USB',82,231),('WALL',137,231),('5V ONLY',220,260),('J6',55,288),('J11',362,512),('J14',362,650),('J15',362,721),('J3',729,240),('J7',1106,188),('J9',306,374),('JD',118,667),('JC',118,874),('JXADC',1068,455),('JA',1068,666),('JB',1066,874),('LD22',272,244),('LD24',500,280),('LD23',683,280),('LD18',393,379),('R153',393,391),('LD20',128,446),('R198',128,457),('LD19',165,446),('R197',165,457),('LD21',747,498),('TX',118,410),('RX',156,410),('(C12)',880,478),('IC8',592,663),('IC16',592,784),('IC14',1092,880),('LD17',697,722),('LD16',740,722),('R191',244,338),('R193',244,349),('R192',244,360),('R196',210,386),('IC5',186,375),('C55',218,325),('R251',250,408),('R252',250,418),('R267',250,428),('R266',250,438),('R268',250,448),('JP1',882,323),('SD',247,469),('USB',255,499),('C202',430,695),('C203',430,782),('C201',700,767),('C72',700,778),('C195',700,789),('C199',700,800),('CSG324',594,676)): G+=t(s,a,c)
    for i,(s,a) in enumerate((('C159','C160'),('C173','C132'),('C133','C161'),('C174','C175'))): G+=t(s,428,562+16.3*i)+t(a,763,562+16.3*i)
    for i,s in enumerate(('R(N16)','G(R11)','B(G14)')): G+=t(s,697,660+11*i,.9)
    for i,s in enumerate(('R(N15)','G(M16)','B(R12)')): G+=t(s,746,660+11*i,.9)
    for s,a,c in (('BATTERY-+',113,335),('QSPI',858,388),('JTAG',881,388),('USB/SD',905,398),('TMS',865,884),('TDI',888,882),('TDO',910,884),('TCK',933,884),('GND',957,884),('3V3',980,884),('DISP2',217,884),('DISP1',838,884),('J10',1001,854),('D12',178,518),('JP2',237,521),('GND',876,266),('R (A4 C5 B4 A3)',760,318),('G (A6 B6 A5 C6)',783,318),('B (D8 D7 C7 B7)',806,318),('HS (B11)',829,284),('VS (B12)',852,284)): G+=t(s,a,c,1.0,r=-90)
    for i,s in enumerate('C143 C141 C142 R200 R203 R201 R202 R204 R205 R207 R206'.split()): G+=t(s,455+10.6*i,466,.85,r=-90)
    for i,s in enumerate('C60 C61 C62 C63'.split()): G+=t(s,638+22.4*i,501,.85)
    for i in range(6):
        for a in (481,): G+=t('C%d'%(170-i*6),a+8*i,540,.78,r=-90)+t('C%d'%(131+i*9),a+8*i,634,.78,r=-90)+t('C%d'%(152+i*7),668+8*i,540,.78,r=-90)+t('C%d'%(149+i*5),668+8*i,634,.78,r=-90)
    LP='H17 K15 J13 N14 R18 V17 U17 U16 V16 T15 U14 T16 V15 V14 V12 V11'.split();SP='J15 L16 M13 R15 R17 T18 U18 R13 T8 U8 R16 T13 H6 U12 U11 V10'.split()
    for i in range(16): x=SW[i][0];G+=T(str(i),x-2.4,LD[i][1],1.0,w=500)+T(f'({LP[i]})',x,P(0,930)[1],.98,w=500)+T(f'({SP[i]})',x,P(0,946)[1],.98,w=500)
    G+=t('LD(15..0)',80,930,1.05)+t('SW(15..0)',80,946,1.05)
    for s,p,a,c in (('BTNL','(P17)',823,750),('BTNR','(M17)',986,750)): G+=t(s,a,c,1.05)+t(p,a,c+13,1.05)
    G+=t('BTNU(M18)',905,650,1.05)+t('BTNC(N17)',905,731,1.05)+t('BTND(P18)',905,813,1.05)
    for i,s in enumerate(('(AD3P)','(AD3N)','(AD10P)','(AD10N)','(AD2P)','(AD2N)','(AD11P)','(AD11N)')): G+=t(s,1012-(i%2)*0,318+11.4*i,.88)
    for a,c in ((1055,300),(1055,512),(1055,723),(152,644),(152,854)): G+=t('1',a,c)
    o+=G
    for p in PD.values():
        o+=pmodcizgi(p)
        for a,c in p: o+=gold(a,c,1.7)
    for l,a,c,w_,h_ in ((J9,306,297,2.7,15.6),(J3,818,238,15.6,2.7),(J10,923,855,15.6,2.7),(0,362,541,2.7,5.3),(0,362,679,2.7,5.3),(0,362,750,2.7,5.3)): o+=RC(*P(a,c),w_,h_)
    for i,p in enumerate(TPS): o+=gold(*p,1.75,sq=p in (J9[0],J3[5],J10[0],J2[0],J2[2],J2[4],TPS[-1]))
    for x,yy in SW: o+=RC(x,yy,6.3,12.8)
    for d in DISP: o+=RC(*d,33.1,11.0)
    for (x,yy),a in list(BTN.values())+[(RST,0),(PROG,0)]: o+=RC(x,yy,5.6,5.6)
    for a,c,w_,h_ in ((240,152,6.5,12.9),(152,148,10.4,15.4),(382,146,15.0,15.0),(592,180,17.2,23.4),(1048,130,9.4,15),(594,587,15.4,15.4),(595,738,12.8,8.6),(102,248,9.0,3.0),(212,481,3.0,8.0),(885,344,10.6,3.0),(1092,904,4.4,4.4),(665,476,10.2,3.8)): o+=RC(*P(a,c),w_,h_)
    for p in MH: o+=f'<circle cx="{p[0]:.2f}" cy="{p[1]:.2f}" r="2.3" fill="{C.vh}"/>'
    for a,c in ((8,8),(119,5),(3,60)): o+=fid(a,c)
    open(DIR+'/top.svg','w').write(o+'</svg>')
    S=14;M=lambda a,c:(W-P(a,c)[0],P(a,c)[1]);b_=y.head(W,H,S)+y.pour(9,60,W,H)
    b_+=bundle(26,[M(160,560),M(400,600),M(560,590)],[(0,.9),(0,.4),(0,.2)],.15)+bundle(26,[M(1040,560),M(800,590),M(640,590)],[(0,1.1),(0,.4),(0,.2)],.15)+bundle(30,[M(1040,980),M(700,760),M(620,640)],[(3,0),(.8,0),(.25,0)],.15)
    b_+=vias(420,14,14,108,96)+T('NEXYS A7',90,96,3.2,w=800,fam="'DejaVu Sans',Arial,sans-serif",sx=1)+T('SD MICRO',W-12,46.5,1.3)
    for p in PD.values():
        for a,c in p: b_+=gold(W-a,c,1.7)
    for p in TPS: b_+=gold(W-p[0],p[1],1.7)
    open(DIR+'/bot.svg','w').write(b_+'</svg>')
    open(DIR+'/atlas.svg','w').write(y.atlas(ATL,{'fpga':[('ARTIX-7',-90,58),('XC7A100T',-20,40),('CSG324',34,36),('-1C',84,30)],'ram':[('DDR2 1Gb',-30,54),('64M x 16',30,38)],'t':[('ADT7420',0,30)]}))
def model():
    import kart3b as k
    from kart3b import M,T0
    k.init(DIR,AD,W,H,ATL,extra=k.EXTRA);PD=pads()
    k.pcb([(x,y,1.75,24) for x,y in MH]+[p+(.5,10) for v in PD.values() for p in v]+[p+(.5,10) for p in TPS])
    def con(n,f,*a,**kw): m=M(n);f(m,*a,**kw);m.done()
    for n,x,y,a in PM: con('Pmod_'+n,k.pmod,x,y,a)
    con('DC_Jack',k.dcjack,P(152,0)[0],-1.4,90);con('USB_Host',k.usb_a,P(382,0)[0],-1.4,90,L=14.6);con('Ethernet',k.rj45,P(592,0)[0],-1.4,90)
    con('VGA',k.vga15,P(838,0)[0],-8.0,-90);con('Audio',k.audio,P(1048,0)[0],-3.0,90,'Black');con('USB_Prog',k.usb_micro,-1.3,Y_(333),0);con('MicroSD',k.microsd,-.6,Y_(446),0,True)
    m=M('FPGA');k.csbga(m,*P(594,587),15,15,'fpga',1.4);m.done();m=M('DDR2');k.csbga(m,*P(595,738),12.5,8,'ram',1.2);m.done()
    k.lga('ADT7420',*P(1092,904),4,4,.8,4,4,.65,lab='t');k.lga('Accel',*P(157,373),3,3,.95,4,4,.5);k.ic('IC5',*P(192,350),3,3,1.0,'tb',4,.65,(0,4.9),.3)
    m=M('Display')
    for x,y in DISP: k.seg7n(m,x,y,4,8.33,32.9,10.8,6.4,.775,colon=[(x+.1,y-1.45),(x-.25,y+1.6)])
    m.done()
    m=M('Switches')
    for x,y in SW: k.slideb(m,x,y)
    k.slideb(m,*P(240,152),knob=-1);m.done()
    m=M('Buttons')
    for (x,y),a in BTN.values(): k.tact(m,x,y,a,s=5.7,span=9.4)
    k.tact(m,*PROG,0,s=5.7,span=9.4,cap='CapRed',r=1.5);k.tact(m,*RST,0,s=5.7,span=9.4,cap='CapRed',r=1.5);m.done()
    m=M('Jumpers');k.header(m,*P(102,248),3,shunt=0);k.header(m,*P(109,273),1);k.header(m,*P(212,481),3,90,shunt=0);k.header(m,*P(885,344),4,shunt=0);m.done()
    m=M('LEDs')
    for x,y in LD: k.led(m,x,y)
    for (x,y),v in XLED: k.led(m,x,y,bool(v))
    k.rgbled(m,*P(697,701));k.rgbled(m,*P(740,701));m.done()
    m=M('Passives')
    for t,x,y in SM: k.passive(m,t,x,y,False)
    k.passive(m,'Xv',*P(471,212),False);k.sot23(m,*P(178,495));k.sot23(m,*P(195,433));k.caps_under(m,*P(594,587),16,40);m.done()
    # alt yuz: Ethernet, USB, guc, bellek ve sesin yerleri temsili
    k.lga('LAN8720',P(600,0)[0],34,4,4,.85,6,6,.5,bott=True);k.lga('FT2232',22,34,9,9,.85,16,16,.5,bott=True);k.lga('PIC24',42,22,9,9,.85,16,16,.5,bott=True);k.ic('Flash',84,30,4.9,3.9,1.5,'tb',4,1.27,(0,6),.42,bott=True);k.lga('PMIC',20,62,5,5,.8,8,8,.5,bott=True)
    m=M('Bottom')
    for a,b in ((14,58),(14,66),(27,58),(27,66)): k.passive(m,'Xh',a,b,True)
    for i in range(30): k.passive(m,('c' if i%3 else 'r')+'v',34+(i%15)*4.2,44+(i//15)*34,True)
    for i in range(16): k.passive(m,'rh',LD[i][0],88,True)
    for x,y in MH: k.ayak(m,x+(6 if x<60 else -6),y+(4 if y<50 else -3),4.4,4.2)
    m.done()
    m=M('Solder');pts=[(x,y+(i-1)*4.0) for x,y in SW+[P(240,152)] for i in range(3)]
    pts+=[(x+(i-2.5)*5.0,y+s*3.9) for x,y in DISP for i in range(6) for s in (-1,1)]
    vx=P(838,0)[0];ux=P(382,0)[0];ex=P(592,0)[0]
    pts+=[(vx+(i-2)*2.29+r*.6,5+r*2.0) for r in range(3) for i in range(5)]+[(ux+(i-1.5)*2.4,14.4) for i in range(4)]+[(ex+(i-3.5)*1.27,14+(i%2)*2.54) for i in range(8)]+[(P(152,0)[0]+a,b) for a,b in ((0,13.5),(0,6.4),(4.6,9.4))]+[(P(1048,0)[0]+a,b) for a,b in ((-3,6),(3,6),(0,13))]
    for p in pts: k.solder(m,*p,.75)
    for s in (-1,1): k.solder(m,vx+s*12.5,8,2.0);k.solder(m,ux+s*6.6,8.6,1.5);k.solder(m,ex+s*7.8,8.5,1.6)
    m.done()
    return k.finish()
if __name__=='__main__': resim()
elif globals().get('MODEL'): model()
