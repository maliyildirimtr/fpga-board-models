# Digilent Zybo Z7-20 (Zynq-7000 XC7Z020-1CLG400C). Yaklasik 122 x 84,2 mm, yesil kart. Yerlesim kilavuzdaki ust fotograftan.
import sys,os
DIR=globals().get('DIR') or os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,os.path.dirname(DIR))
W,H=122.0,84.2;AD='ZYBOZ7'
def P(px,py): return ((px-102)/5.664,(py-66)/5.664)
X=lambda a:P(a,0)[0];Y=lambda b:P(0,b)[1]
def ar(a,b,n): return [a+(b-a)*i/(n-1) for i in range(n)]
def col(k,x,ys): return [(k,x,y) for y in ys]
def row(k,xs,y): return [(k,x,y) for x in xs]
SW=[P(347-40*i,430) for i in range(4)];BTN=[P(692-57*i,432) for i in range(4)]
LD=[P(348-40*i,371) for i in range(4)];RGB=[P(591,373),P(554,373)];BT45=[P(314.5,302),P(257,302)];BT67=[P(635,307),P(578,307)]
PM=[('JB',X(646),H+2.6,-90),('JC',X(513),H+2.6,-90),('JD',X(381),H+2.6,-90),('JE',X(250),H+2.6,-90),('JF',-2.6,Y(338.5),0),('JA',W+2.8,Y(448),180)]
MH=[P(119,84),P(776,84),P(122,521),P(776,521)];J13=[P(782.5,127+14.4*i) for i in range(6)]
PAD=[P(a,b) for a,b in ((547,194),(547,208.5),(566,194),(566,208.5),(357,240),(357,254.5),(153,529),(167.5,529),(736,508))]
SM=col('rh',236,ar(217,241,5))+[('ch',250,217),('ch',250,228),('ch',250,234),('cv',270,200),('cv',277,200),('cv',285,200),('rh',315,207),('rh',315,213),('cv',301,227),('rh',302,236),('cv',298,247),('Cv',311,247),('Cv',321,247),('cv',331,248),('Cv',340,246),('cv',270,253),('cv',288,253),('rh',263,263),('rv',207,260),('rv',227,260),('rv',156,265),('rv',142,268),('rv',142,282)]
SM+=[('rh',368,214),('rh',368,221),('Xv',374,250),('Xv',364,291),('ch',390,233),('ch',390,241),('Ch',501,234),('ch',501,241),('Xv',520,241),('Xv',537,283),('cv',527,310),('ch',371,185),('rh',440,237),('rh',440,244),('rv',465,234),('rv',472,236),('rv',479,242),('rv',451,243),('rv',456,243),('rv',461,243)]+row('rh',(362,370.5,379.5,388),143)
SM+=col('Ch',363,(306,314.5,323))+[('cv',378,310),('cv',378,323),('rh',373,335),('rv',375,344),('rv',359,346),('rv',375,358),('rv',390,361)]+col('ch',404,(358.5,365,372))+col('ch',489,(358.5,365,372))+[('rv',430,365),('rv',442,365),('rh',453,364),('rv',465,365),('rv',471,365)]+col('Cv',415,(384,396,408,420,432,444,457))+col('Cv',478,(384,396,408,420,432,444,457))+[('cv',408,420),('cv',408,444),('cv',485,420),('cv',485,444),('ch',389,416),('ch',389,424),('Ch',440,466),('Ch',453,466)]
SM+=col('rh',549,(418,426,433,440))+col('rh',664,(418,426,433,440))+[('rh',588,353),('rh',588,360),('rv',606,347),('rv',198,363),('cv',204,363),('rv',210,363)]+[('cv',674,133),('cv',691,133),('cv',662,152),('rv',709,141),('cv',709,155),('ch',713,162),('ch',671,180),('cv',691,183)]
RN=[(277.5,304),(294.5,304)];LEDS=[(338,164,1),(338,182,1),(175,263,0),(194,263,0),(211,304,1),(613,78,0),(632,253,0),(578,250,0)]
ATL={'ram':(0,0,240,340),'eth':(0,350,260,480),'phy':(250,0,410,160),'hdmi':(420,0,740,130),'rx':(750,0,910,160),'x':(270,350,400,400)}
def pads():
    r={}
    for n,x,y,a in PM:
        l=[]
        for i in range(6):
            for q in (0,1):
                d=10.3+2.54*q;t=(i-2.5)*2.54;l.append({-90:(x+t,y-d),0:(x+d,y+t),180:(x-d,y+t)}[a])
        r[n]=l
    return r
def resim():
    import yuz as y
    from yuz import T,BT,R,RC,vias,gold,bus,yol45,fid
    C=y.C;C.base='#0c4438';C.p1='#0e4c3e';C.p2='#0a3a30';C.p3='#105546';C.tr='#1b7260';C.via='#2f8f7a';C.vh='#06241d';C.pad='#0b3f34';C.ink='#f0f3f1'
    S=22;o=y.head(W,H,S)+y.pour(21,44,W,H,.9);B=lambda n,*l,p=.5,sw=.17:bus(n,yol45(*[P(*q) for q in l]),p,sw)
    o+=B(14,(450,240),(480,190),(500,132),p=.55)+B(10,(420,250),(395,200),(388,180),p=.55)+B(12,(505,300),(600,230),(660,160),p=.55)+B(18,(505,330),(560,420),(640,480),p=.5)+B(14,(500,345),(520,470),p=.5)+B(14,(400,340),(385,470),p=.5)+B(16,(398,320),(300,390),(250,470),p=.5)+B(10,(398,300),(340,260),(300,240),p=.5)+B(6,(180,340),(260,340),(398,310),p=.6)+B(8,(505,280),(640,350),(730,440),p=.6)+B(5,(150,236),(200,250),(230,290),p=.6)
    o+=vias(300,21,22,115,78)+y.smd([(a,)+P(b,c) for a,b,c in SM]);x,yy=P(529,158)
    G=T('Zybo',x,yy,5.4,w=700,fam="'DejaVu Sans',Arial,sans-serif",sx=.85)+BT('Z7',*P(606,158),3.8)+T('Zynq-7000 SoC board',*P(462,207),1.9,w=600)+T('XC7Z020-1CLG400C',*P(668,390),1.5,w=600)
    b=lambda s,a,c,h=1.5,**k:BT(s,*P(a,c),h,**k);t=lambda s,a,c,h=1.15,**k:T(s,*P(a,c),h,w=500,**k)
    for s,a,c in (('ON',114,109),('OFF',114,197),('PROG',119,274),('UART',119,284),('ETH',312,195),('SD MICRO',524,74),('HPD',613,86.5),('PGOOD',578,260),('DONE',632,261),('HPH OUT',684,246),('MIC IN',689,304),('LINE IN',687,362),('XADC',747,395)): G+=b(s,a,c)
    G+=b('HDMI TX',447,93,1.7,r=-90)+b('HDMI RX',635,94,1.7,r=-90)+b('USB OTG',198,434,1.6,r=-90)
    for i,(s,z) in enumerate(zip(('G15','P15','W13','T16'),('M14','M15','G14','D18'))): G+=BT(f'SW{i}',SW[i][0]-2.2,Y(471),1.2)+T(f'({s})',SW[i][0]+1.8,Y(471),1.2)+BT(f'LD{i}',LD[i][0],Y(379),1.2)+T(f'({z})',LD[i][0],Y(387),1.2)
    for i,s in enumerate(('K18','P16','K19','Y16')): G+=BT(f'BTN{i}',BTN[i][0],Y(461),1.3)+T(f'({s})',BTN[i][0],Y(469),1.3)
    for s,p,z in (('BTN4',BT45[0],'MIO50'),('BTN5',BT45[1],'MIO51')): G+=BT(s,p[0],Y(335.5),1.3)+T(z,p[0],Y(344),1.2)
    for s,z,p in (('BTN6','PROGB',BT67[0]),('BTN7','PS-SRST',BT67[1])): G+=T(s,p[0],Y(273.5),1.2)+BT(z,p[0],Y(335.5),1.3)
    G+=BT('LD5',RGB[0][0],Y(385.5),1.3)+BT('LD6',RGB[1][0],Y(385.5),1.3)
    for s,a,c in (('5V',156,133),('WALL',156,158),('VU5V',157,173),('USB',160,188),('GND',216,173),('TX',175,273),('RX',194,273),('LD11',175,256),('LD10',194,256),('MIO7',212,316),('LD4',212,295),('ACT',350,165),('LINK',351,183),('LD8',341,154),('LD7',341,195),('HOST',188,513),('VBUS',187,528),('JP2',171,501),('JP1',142,540),('J11',112,498),('J12',112,209),('JF',140,388),('JE',203,475),('JD',387,475),('JC',476,475),('JB',607,474),('JA',750,500),('J1',727,499),('GND',736,520),('J3',228,186),('J8',354,71),('IC7',417,150),('IC10',654,172),('IC1',258,254),('IC24',424,468),('J14',447,149),('J15',357,266),('JP4',547,182),('JP3',566,182),('PLL',547,221),('JTAG',566,221),('J13',782,116),('LD9',613,72),('LD12',621,253),('LD13',566,250),('BTN',0,0),('C126',528,253),('C154',524,283),('C139',386,252),('C153',376,291),('J2',588,101),('1',592,196),('3V3',764,127),('GND',764,141.5),('TCK',764,156),('TDO',764,170.4),('TDI',764,185),('TMS',764,199),('GND',176,317),('3V3',176,303),('AD14',718,412),('AD7',720,426.5),('AD15',718,441),('AD6',720,455),('GND',719,470),('3V3',719,484)):
        if a: G+=t(s,a,c)
    for s,a in (('SD',597),('QSPI',612),('JTAG',627)): G+=t(s,a,224,r=-90)
    for a in (194,331,462,594): G+=t('3V3',a,486,r=-90)+t('GND',a+7,486,r=-90)
    G+=t('5V ONLY',148,102,1.6,r=-90)
    for a,k_ in ((160,0),(186,1),(213,2)):
        for j in range(2): o+=f'<rect x="{X(a-5):.2f}" y="{Y(214+15*j):.2f}" width="1.8" height="2.65" fill="{C.ink if j==k_ else "none"}" stroke="{C.ink}" stroke-width=".18"/>'
        o+=R(X(a+5),Y(223),1.8,1.6,.18);G+=t(('WALL','USB','BAT')[k_],a,207,1.3)
    o+=G
    for n,p in pads().items():
        xs=[a for a,_ in p];ys=[c for _,c in p];o+=RC(sum(xs)/12,sum(ys)/12,max(xs)-min(xs)+2.6,max(ys)-min(ys)+2.6,.17)
        for a,c in p: o+=gold(a,c,1.7)
    for i,p in enumerate(J13+PAD): o+=gold(*p,1.7,sq=i in (0,6,8,14))
    q=lambda a,c,w_,h_,sw=.16:RC(*P(a,c),w_/5.664,h_/5.664,sw)
    o+=q(782.5,163,14,88)+q(547,201,14,29)+q(566,201,14,29)+q(357,247,14,29)+q(160,529,29,14)+q(736,508,14,14)+q(448,418,60,86)+q(390,168,58,26)+q(279,228,40,40)+q(687,157,40,40)+q(447,172,48,42)+q(524,115,130,30)+q(451,297,114,112)+q(130,149,22,72)+q(616,203,62,16)+q(176,173,15,45)+q(160,512,29,14)+q(142,443,90,88)
    for a,c in RN: o+=q(a,c,8,25)
    for a,c,v in LEDS: o+=q(a,c,*((8,15) if v else (15,8)),.12)
    for x,yy in SW: o+=RC(x,yy,6.3,12.6)
    for x,yy in BTN+BT45+BT67: o+=RC(x,yy,5.3,5.3)
    for a,c in MH: o+=gold(a,c,6.4)
    open(DIR+'/top.svg','w').write(o+'</svg>')
    S=15;b=y.head(W,H,S)+y.pour(31,40,W,H,.9)+vias(340,8,15,112,74);M=lambda a,c:(W-X(a),Y(c))
    b+=bus(22,yol45(M(450,300),M(560,380),M(640,480)),.45,.15)+bus(20,yol45(M(430,320),M(330,400),M(250,470)),.45,.15)+bus(14,yol45(M(470,250),M(520,160),M(520,140)),.5,.15)+T('Zybo Z7',W/2,60,5,w=700)+T('SD MICRO',W-X(524),20,1.8)
    for p in list(pads().values())+[J13,PAD]:
        for a,c in p: b+=gold(W-a,c,1.6)
    for a,c in MH: b+=gold(W-a,c,6.4)
    open(DIR+'/bot.svg','w').write(b+'</svg>')
    open(DIR+'/atlas.svg','w').write(y.atlas(ATL,{'ram':[('DDR3L 4Gb',-50,38),('256M x 16',6,30),('1066 MT/s',56,26)],'eth':[('RJ-45',-24,38),('MAGJACK',22,30)],'phy':[('RTL8211E',-8,28),('GIGABIT',26,20)],'hdmi':[('TPD12S016',-12,34),('HDMI TX',26,26)],'rx':[('HDMI RX',-8,28),('ESD',26,20)],'x':[('3R3',0,30)]},plain=[('eth','#b9bcbf','#4a4d50')]))
def model():
    import kart3b as k
    from kart3b import M,T0
    k.init(DIR,AD,W,H,ATL,extra=k.EXTRA);k.mat('Edge','2f7f5f',0,.7);PD=pads()
    k.pcb([p+(.5,10) for v in PD.values() for p in v]+[p+(.5,10) for p in J13+PAD]+[p+(1.6,24) for p in MH])
    def con(n,f,*a,**kw): m=M(n);f(m,*a,**kw);m.done()
    for n,x,y,a in PM: con('Pmod_'+n,k.pmod,x,y,a,g=1.8)
    con('DC_Jack',k.dcjack,X(192),-3.0,90);con('Ethernet',k.rj45,X(271),-3.0,90);m=M('EthLabel');k.label(m,'eth',X(271),9,T0+13.44,10.5,5.2);m.done()
    con('HDMI_TX',k.hdmi,X(388),-2.4,90,L=9.8);con('HDMI_RX',k.hdmi,X(694),-2.4,90,L=9.8);con('USB_Prog',k.usb_micro,-1.0,Y(234),0);con('USB_Host',k.usb_a,-1.4,Y(443),0,L=14.4);con('MicroSD',k.microsd,X(524),-.5,90,True)
    for n,b,c in (('HPH',242,'Black'),('MIC',302,'AudPink'),('LINE',360,'AudBlue')): con('Audio_'+n,k.audio,W+3.2,Y(b),180,c)
    # Pcam FFC yuvasi ve fan soketi
    m=M('FFC');x,y=P(524,115);k.bx(m,x-9,x+9,y-2.2,y+1.6,T0,T0+2.6,'Black');k.bx(m,x-11.4,x+11.4,y-1.2,y+1.6,T0,T0+3.6,'Beyaz',bev=.2)
    for s in (-1,1): k.bx(m,x+s*10.1-1.4,x+s*10.1+1.4,y-2.6,y+1.4,T0,T0+3.9,'Beyaz',bev=.2)
    for i in range(15): k.bx(m,x+(i-7)*1.0-.2,x+(i-7)*1.0+.2,y+1.5,y+3.3,T0,T0+.4,'Tin')
    for i in range(18): k.bx(m,x+(i-8.5)*.9-.1,x+(i-8.5)*.9+.1,y-2.25,y-1.1,T0+2.5,T0+2.75,'Chip')
    m.done();m=M('Fan_Socket');x,y=P(447,172);k.bx(m,x-3.9,x+3.9,y-3.2,y+3.2,T0,T0+2.4,'Beyaz',bev=.15);k.bx(m,x-3.9,x+3.9,y+2.4,y+3.2,T0,T0+6.0,'Beyaz',bev=.15);k.bx(m,x-3.9,x+3.9,y-3.2,y-2.5,T0,T0+6.0,'Beyaz',bev=.15)
    for s in (-1,1): k.bx(m,x+s*3.55-.35,x+s*3.55+.35,y-3,y+3,T0,T0+6.0,'Beyaz')
    for i in range(3): k.pin(m,x+(i-1)*2.0,y,T0+2,T0+5.4,'Tin',.25)
    m.done()
    m=M('Zynq');x,y=P(451,297);k.csbga(m,x,y,17,17,None,1.5);k.kanatli(m,x,y,19.4,19.0) if False else None
    k.bx(m,x-9.7,x+9.7,y-9.5,y+9.5,T0+1.5,T0+3.2,'Black',bev=.1)
    for i in range(11): k.bx(m,x-9.7+i*1.84,x-9.7+i*1.84+.95,y-9.5,y+9.5,T0+3.1,T0+10.5,'Black',bev=.12)
    m.done();m=M('DDR3');k.csbga(m,*P(448,418),9.4,14,'ram',1.2,turn=2);m.done()
    k.lga('PHY',*P(279,228),6.2,6.2,.85,12,12,.4,lab='phy');k.lga('IC10',*P(687,157),6.4,6.4,.85,12,12,.45,lab='rx');k.ic('IC7',*P(390,168),9.4,3.6,1.0,'tb',19,.48,(0,4.6),.24,lab='hdmi',labs=(7,2.6))
    m=M('Switches')
    for x,y in SW: k.slideb(m,x,y,5.8,11.8)
    k.slideb(m,X(114),Y(149),5.8,12.0,knob=-1);m.done();m=M('Buttons')
    for x,y in BTN: k.tact(m,x,y,90,s=5.0,span=9.0)
    for x,y in BT45: k.tact(m,x,y,90,s=5.0,span=9.0,cap='Black')
    for x,y in BT67: k.tact(m,x,y,90,s=5.0,span=9.0,cap='CapRed')
    m.done();m=M('Jumpers');k.header(m,*P(176,173),3,90,shunt=0);k.header(m,*P(616,203),4,0,shunt=1);k.header(m,*P(160,512),2,0,shunt=0,col='Black');k.header(m,*P(199,170),2,55,shunt=None,h=5);m.done()
    m=M('LEDs')
    for x,y in LD: k.led(m,x,y)
    for a,b,v in LEDS: k.led(m,*P(a,b),bool(v))
    for x,y in RGB: k.rgbled(m,x,y)
    m.done();m=M('Passives')
    for t,a,b in SM: k.passive(m,t,*P(a,b),False)
    for a,b in RN: k.rnet(m,*P(a,b),True,w=3.8,p=.95,h=1.2)
    k.caps_under(m,*P(451,297),17,48);m.done()
    k.ic('Flash',W/2+24,58,4.9,3.9,1.5,'tb',4,1.27,(0,6),.42,bott=True);k.lga('FT2232',22,40,9,9,.85,16,16,.5,bott=True);k.lga('PMIC',34,24,7,7,.85,12,12,.5,bott=True);k.lga('Codec',98,38,5,5,.8,8,8,.5,bott=True)
    m=M('Bottom');r=__import__('random').Random(4);pts=[]
    while len(pts)<70:
        a,b=r.uniform(18,112),r.uniform(22,68)
        if all(abs(a-c)+abs(b-d)>2.6 for c,d in pts) and all(max(abs(a-c),abs(b-d))>e for c,d,e in ((22,40,6),(34,24,5),(98,38,4),(W/2+24,58,4.5),(X(451),Y(297),9.5))): pts.append((a,b));k.passive(m,r.choice(('ch','cv','rh','rv')),a,b,True)
    for x,y in MH: k.ayak(m,x,y,5.0,4)
    m.done();m=M('Screws')
    for x,y in MH: k.vidabas_z(m,x,y,T0)
    m.done();m=M('Solder')
    for p in [(x,y+(i-1)*4.0) for x,y in SW for i in range(3)]+[(X(114),Y(149)+(i-1)*4) for i in range(3)]+[(X(271)+(i-3.5)*1.27,11.4+(i%2)*2.54) for i in range(8)]+[(X(192),10.4),(X(192),4.8),(X(192)-4.6,7.6)]+[(13,Y(443)+(i-1.5)*2.4) for i in range(4)]: k.solder(m,*p,.75)
    m.done();return k.finish()
if __name__=='__main__': resim()
elif globals().get('MODEL'): model()
