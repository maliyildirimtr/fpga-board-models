# Altera/Terasic DE2 (Cyclone II EP2C35F672C6), 2005 surumu: mavi tuslu, tantal kondansatorlu.
# Yerlesim tanitim fotografindan, parca adlari DE2 semasindan, ayak/anahtar/gosterge bicimleri kilavuzdaki yakin cekimlerden. 203 x 153 mm.
import sys,os
DIR=globals().get('DIR') or os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,os.path.dirname(DIR))
W,H=203.0,153.0;AD='DE2'
def P(px,py): return ((px-65)/7.808,(py-88)/7.61)
SW=[P(1106-55.88*i,1174) for i in range(18)];LR=[P(1103-55.53*i,1092) for i in range(18)];LG=[P(1559-55.3*i,1092) for i in range(8)]+[P(491,985)]
KEY=[P(x,1182) for x in (1525,1421,1313,1205)]
HEX=[(P(194,985),2),(P(378,985),2),(P(654,985),4)]
MH=[P(88,108),P(1622,110),P(93,1008),P(1625,1005),P(100,1222),P(1618,1222)]
TANT=[(178,302),(218,302),(258,302),(298,302),(297,405),(443,240),(558,240),(1130,250)]
TS=[(362,410),(477,248),(597,252),(767,255),(796,255),(825,255),(855,255),(884,255),(1197,282),(1276,282),(990,343),(681,410),(1001,535),(812,612),(812,774),(812,867),(843,867),(1268,1000),(1543,1010),(153,498)]
RN=[(153+29.7*i,912,1) for i in range(22)]+[(x,y,1) for x,y in ((270,497),(272,533),(738,497),(738,527),(738,561),(790,528),(951,450),(984,450),(940,1017),(972,1017),(1318,1017),(1351,1017),(1385,1017),(1402,845),(1358,285))]
RNJ=[(x,y) for x in (1400,1558) for y in (345,385,427,468,510,551,593,635,677)]
DIO=[(x,328+30.3*i) for x in (1367,1525) for i in range(14)]
TP=[(503,240),(1124,298),(918,438),(236,491),(151,533),(838,609),(94,1093),(1558,1125)]
JP5=[(x,608+15.6*i) for x in (94,110) for i in range(5)]
SM=[('Cv',737,255)]+[('Ch',815,302+19.3*i) for i in range(5)]+[('Rh',968,520),('Rh',809,833)]
SARI=[(95,158),(533,395),(629,301),(862,307),(957,403),(1007,311),(1079,238),(1187,402),(1259,330),(421,459),(546,581),(1613,157),(95,1180),(1617,1180)]
ATL={'fpga':(0,0,400,400),'max':(410,0,650,240),'sdram':(410,250,1010,420),'sram':(660,0,1010,120),'flash':(660,125,1010,245),'a':(0,410,130,540),'b':(140,410,270,540),'cc':(280,430,400,550),'d':(410,430,530,550),'e':(540,430,660,550),'f':(670,430,850,500),'x':(860,430,1020,520),'t1':(0,560,150,650),'t2':(160,560,260,650),'l2':(270,560,370,620),'reg':(380,560,520,660),'reg7':(530,560,720,680),'osc':(730,530,900,620),'rj':(730,630,1020,760),'u16':(0,660,200,740),'codec':(210,660,330,760)}
def resim():
    import yuz as y
    from yuz import T,R,RC,bundle,vias,gold,fid
    from yuz import bus,yol45,tarama
    C=y.C;C.base='#092c3e';C.p1='#0b3246';C.p2='#082737';C.p3='#0d384d';C.tr='#154c66';C.via='#2b6a86';C.vh='#071c2c';C.pad='#0a273c'
    S=19;o=y.head(W,H,S)+y.pour(2,46,W,H)
    B=lambda n,*l,p=.42,sw=.17,c=None:bus(n,yol45(*[P(*q) for q in l]),p,sw,c)
    # bakir taramalar (fotografta gorunen 45 derece alanlar)
    for a_,b_,c_,d_ in ((1160,470,56,42),(1000,470,40,60),(1290,440,50,30)): x,yy=P(a_,b_);o+=tarama(x,yy,c_/7.8,d_/7.6)
    # veri yollari: FPGA -> GPIO, bellek, ses/goruntu, Ethernet, SD, gostergeler
    o+=B(34,(1270,640),(1330,640),(1330,320))+B(30,(1270,730),(1500,730),(1500,320),p=.4)+B(10,(1270,775),(1400,850),(1470,850))
    o+=B(30,(1120,585),(1120,540),(900,440),(620,440),(600,415))+B(24,(1068,610),(1030,560),(830,470),(560,470),(545,500),p=.44)
    o+=B(18,(1165,580),(1165,470),(1075,330))+B(16,(1215,580),(1215,410))+B(10,(1245,580),(1290,480),(1290,340),(1230,320))
    o+=B(26,(1060,650),(860,650),(780,590),(700,545),p=.4)+B(22,(1060,700),(1025,760),(1025,800),(1000,820))+B(20,(1060,745),(1040,860),(1010,900),(1000,940))
    o+=B(18,(1120,790),(1120,860),(1115,900))+B(14,(1200,790),(1290,860),(1300,900))+B(8,(1250,790),(1390,800),(1440,820))
    o+=B(36,(1090,790),(1060,960),(1010,1056),(130,1056),p=.36,sw=.14)+B(14,(1150,790),(1100,1000),(1300,1056),(1570,1056),p=.36,sw=.14)
    o+=B(18,(560,520),(610,520))+B(12,(400,520),(425,520))+B(8,(230,520),(290,520))+B(10,(580,410),(520,460),(520,500))
    o+=B(14,(690,290),(745,360),(745,470))+B(12,(870,355),(790,430))+B(10,(1050,320),(1050,400),(960,440))+B(6,(300,180),(300,230),(480,230),p=.6,sw=.3)
    o+=B(12,(338,905),(338,1050),p=.5)+B(12,(513,905),(513,1050),p=.5)+B(16,(800,905),(800,980),(770,1010),(770,1040),p=.5)+B(20,(450,905),(450,888),p=.6)
    for i in range(18): o+=B(1,(1103-55.53*i,1078),(1103-55.53*i,1060),sw=.22)+B(1,(1106-55.88*i+18,1110),(1106-55.88*i+18,1070),sw=.2)
    for i in range(14): o+=B(3,(1385,328+30.3*i),(1440,328+30.3*i),p=.7)+B(3,(1543,328+30.3*i),(1600,328+30.3*i),p=.7)
    r=__import__('random').Random(7)
    for i in range(70):
        a_,b_=r.uniform(90,1500),r.uniform(240,1040);c_,d_=a_+r.uniform(-90,90),b_+r.uniform(-60,60);o+=B(1,(a_,b_),(c_,d_),sw=.18)
        for u,v in ((a_,b_),(c_,d_)): p_=P(u,v);o+=f'<circle cx="{p_[0]:.2f}" cy="{p_[1]:.2f}" r=".32" fill="{C.via}"/><circle cx="{p_[0]:.2f}" cy="{p_[1]:.2f}" r=".15" fill="{C.vh}"/>'
    o+=vias(260,20,30,150,125)+vias(120,75,40,160,80)
    o+=y.smd([(a,)+P(b,c) for a,b,c in SM])
    x,yy=P(850,1022);G=f'<text transform="translate({x:.2f} {yy:.2f}) scale(1.02 1)" font-size="8.0" text-anchor="middle" dominant-baseline="central" font-weight="800" font-family="\'DejaVu Sans\',Arial,sans-serif" fill="none" stroke="{C.ink}" stroke-width=".36" stroke-linejoin="round">DE2</text>'+T('Cyclone II FPGA board',*P(1130,1022),2.1)
    for s,a,b in (('BLASTER',265,212),('DEVICE',384,212),('HOST',508,212),('MIC',617,208),('LINE IN',695,208),('LINE OUT',778,208),('VIDEO IN',875,173),('VGA',1057,219),('ETHERNET',1257,219),('RS-232',1450,206),('LCD MODULE 16X2',322,588),('SDRAM 8MB',923,834),('SRAM 512KB',957,966),('FLASH 1MB',1204,963),('SD CARD',1526,978),('DC 9V IN',106,194),('POWER',338,386),('LOAD',397,386),('GOOD',506,386),('RUN',88,696),('PROG',92,786),('TXD',1341,222),('RXD',1372,222),('VCCIO',968,504),('VCCINT',810,818),('VCC43',509,257),('GND3',1124,317),('GND1',918,457),('VCC5',235,511),('VCC12',153,551),('VCC33',845,627),('GND2',95,1111)): G+=T(s,*P(a,b),1.55)
    G+=T('PS2 K/B',*P(1541,250),1.5,r=-90)+T('IRDA',*P(1592,1064),1.4,r=-90)+T('EXT CLK',*P(1582,1130),1.4,r=-90)+T('JP1',*P(1408,309),1.4)+T('JP2',*P(1562,309),1.4)+T('JP5',*P(96,590),1.3)+T('SW19',*P(128,738),1.2,r=-90)
    for s,a,b in (('U31',540,303),('U33',892,298),('U34',1007,240),('U35',1277,343),('U26',412,587),('U25',300,552),('U29',197,583),('U30',600,503),('U15',1394,270),('U16',1313,912),('U17',823,722),('U18',850,918),('U20',1198,845),('U1',655,282),('U21',352,364),('U28',414,364),('U22',474,364),('U24',112,560),('Y2',461,442),('Y3',950,291),('Y1',930,685),('L2',94,452),('TC3',192,263),('TC4',217,263),('TC5',259,263),('TC6',299,263),('TC7',299,364),('TC20',411,254),('TC12',479,222),('TC14',563,279),('TC16',597,278),('C4',737,227),('TC1',767,227),('TC2',797,227),('TC13',826,227),('TC22',858,227),('TC26',887,227),('C31',784,302),('C32',784,321),('C37',784,341),('C36',784,360),('C33',784,379),('TC11',991,369),('TC15',681,381),('TC21',1161,277),('TC19',1197,254),('TC30',1277,310),('RN24',1360,266),('RN52',951,430),('RN51',983,430),('TC23',362,441),('TC27',157,471),('C75',185,472),('C80',210,472),('TC8',813,583),('TC9',811,743),('TC10',843,892),('TC29',812,892),('R92',970,534),('R91',838,833),('TC28',1005,560),('RN7',940,999),('RN1',972,999),('RN5',1318,999),('RN3',1351,999),('RN25',1386,999),('RN26',1402,824),('J5',1590,1169),('J8',284,199),('J9',404,199),('J10',528,199),('J12',822,121),('U2',146,591),('J13',926,205),('J4',1187,219),('J6',1338,193)): G+=T(s,*P(a,b),1.25)
    for i in range(18): G+=T(f'LEDR{i}',LR[i][0],P(0,1067)[1],1.35,sx=.74)+T(f'SW{i}',SW[i][0],P(0,1237)[1],1.5)
    for i in range(8): G+=T(f'LEDG{i}',LG[i][0],P(0,1067)[1],1.35,sx=.74)
    G+=T('LEDG8',*P(491,961),1.35,sx=.74)
    for i in range(4): G+=T(f'KEY{i}',KEY[i][0],151.6,1.6)
    for (hx,hy),n in HEX: pass
    for i,x in enumerate((747,686,624,564,411,349,227,163)): G+=T(f'HEX{i}',*P(x,1048),1.4)
    for i,q_ in enumerate('31 9 16 6 11 14 12 17 13 8 27 4 18 10 15 2 19 20 22 24 23 21'.split()): G+=T('RN'+q_,*P(153+29.7*i,896),.95,sx=.68)
    for i,(u,v) in enumerate(zip('3 4 8 11 15 18 20 22 25 28 32 34 37 38'.split(),'39 40 44 47 49 52 56 58 61 64 65 70 73 74'.split())): G+=T('D'+u,*P(1343,328+30.3*i),1.1,r=-90)+T('D'+v,*P(1501,328+30.3*i),1.1,r=-90)
    for i in range(9): G+=T(f'RN{28+i}',P(1400,0)[0],P(0,345+41.5*i)[1]-2.7,.95,sx=.7)+T(f'RN{37+i}',P(1558,0)[0],P(0,345+41.5*i)[1]-2.7,.95,sx=.7)
    G+=T('TC18',*P(1571,1009),1.25)+T('U14',*P(1597,1031),1.2)+T('GND4',*P(1532,1126),1.2)+T('RN48',*P(253,497),1.05,r=-90)+T('RN49',*P(253,533),1.05,r=-90)+T('RN53',*P(719,494),1.05,r=-90)+T('RN50',*P(719,528),1.05,r=-90)+T('RN47',*P(719,562),1.05,r=-90)+T('RN46',*P(771,528),1.05,r=-90)
    for i,s in enumerate('A C E G J L N R U W AA AC AE'.split()): G+=T(s,*P(1050,588+15.6*i),1.05)
    for i in range(1,27,2): G+=T(str(i),*P(1067+7.8*i,574),1.0)
    o+=G+RC(*P(1167,685),27.6,27.6)+R(*P(1418,300),8.9,58.6)+R(*P(1573,300),8.9,58.6)+R(*P(1333,316),6.2,55.6)+R(*P(1490,316),6.2,55.6)+R(*P(137,600),82,37.2)
    o+=R(*P(203,190),13,2)+R(*P(328,190),13,2)+R(*P(455,190),13.4,2)+R(*P(577,195),8.6,1)+R(*P(663,195),8.6,1)+R(*P(748,195),8.6,1)+R(*P(1448,760),26.4,28.4)
    for a,b in TANT: o+=RC(*P(a,b),5.1,8.9)
    for a,b in TS: o+=RC(*P(a,b),3.3,4.9)
    for a,b,_ in RN: o+=RC(*P(a,b),3.7,2.7,.12)
    for a,b in RNJ: o+=RC(*P(a,b),2.7,4.3,.12)
    for a,b in SW: o+=RC(a,b,5.9,13.4)
    for a,b in LR+LG: o+=RC(a,b,2.2,4.0)
    for a,b in KEY: o+=RC(a,b,12.8,12.8)
    for a,b in TP: o+=RC(*P(a,b),2.8,2.8)
    o+=RC(*P(102,640),6.4,11.4)
    for a,b in MH: o+=gold(a,b,7.2)
    for a,b in JP5: o+=gold(*P(a,b),1.55)
    for a,b in SARI: x,yy=P(a,b);o+=f'<rect x="{x-.75:.2f}" y="{yy-.75:.2f}" width="1.5" height="1.5" fill="{C.vh}"/><rect x="{x-.42:.2f}" y="{yy-.42:.2f}" width=".84" height=".84" fill="#e8d36a"/>'
    x,yy=P(1612,1131);o+=RC(x,yy,7.4,7.4)
    q1=P(1583,1036);o+=f'<path d="M{q1[0]+4.6:.2f} {q1[1]:.2f} l1.3 1.2 v7.0 l-1.3 1.2" fill="none" stroke="{C.ink}" stroke-width=".22"/>'
    open(DIR+'/top.svg','w').write(o+'</svg>')
    S=11;M=lambda p:(W-p[0],p[1]);b=y.head(W,H,S)+y.pour(9,60,W,H)
    b+=bundle(44,[M(P(1480,330)),M(P(1300,560)),M(P(1160,640))],[(0,1.2),(0,.5),(0,.3)])+bundle(40,[M(P(1160,760)),M(P(900,980)),M(P(300,1060))],[(.35,0),(.3,.3),(1.8,0)])+bundle(30,[M(P(1100,600)),M(P(800,420)),M(P(450,300))],[(.3,.2),(.3,.3),(0,.6)])
    b+=vias(420,20,25,185,130)
    b+=T('DE2',150,72,5,w=800,fam="'DejaVu Sans',Arial,sans-serif")
    for a,c in MH: b+=gold(W-a,c,7.2)
    for a,c in JP5: p=P(a,c);b+=gold(W-p[0],p[1],1.55)
    open(DIR+'/bot.svg','w').write(b+'</svg>')
    at=y.atlas(ATL,{'fpga':[('Cyclone II',-78,52),('EP2C35F672C6',-6,38),('33,216 LE   484 Kbit',44,22),('FBGA672',78,24),('1,2 V / 3,3 V',112,20)],'max':[('MAX 3000A',-46,32),('EPM3128ATC100-10',-2,21),('128 MC',28,20)],
     'sdram':[('SDRAM 64 Mbit',-34,40),('IS42S16400-7T',22,38),('1M x 16 x 4',58,20)],'sram':[('SRAM 4 Mbit',-24,28),('IS61LV25616AL-10T',14,22),('256K x 16',38,16)],'flash':[('FLASH 8 Mbit',-24,28),('S29AL008D70TFI',14,22),('1M x 8',38,16)],
     'a':[('ISP1362BD',-10,21),('USB OTG',18,16)],'b':[('ADV7181B',-10,22),('TV DEC',18,16)],'cc':[('ADV7123',-8,20),('VGA DAC',18,15)],'d':[('DM9000AE',-8,20),('ETHERNET',18,15)],'e':[('FT245BM',-8,21),('USB FIFO',18,15)],'f':[('MAX232',0,28)],'x':[('EPCS16',-8,26),('SI16N',20,18)],
     't1':[('220-10',-18,34),('57',20,30)],'t2':[('10',-18,28),('16V',16,26)],'l2':[('470',0,36)],'reg':[('TMZ1117',-22,24),('LD33',10,24)],'reg7':[('LM2676S',-24,32),('-3.3',18,32)],'osc':[('50.000',-16,30),('MHz',20,24)],'rj':[('RJ-45 10/100',-26,30),('MAGJACK',18,24)],'u16':[('74HC245',0,28)],'codec':[('WM8731',0,24)]},wh=(1024,768),plain=[('osc','#cbbd86','#5a4d22'),('rj','#b9bcbf','#4a4d50')])
    open(DIR+'/atlas.svg','w').write(at.replace('width="1024" height="768">','width="2048" height="1536" viewBox="0 0 1024 768">',1))
def model():
    import kart3b as k
    from kart3b import M,T0
    k.init(DIR,AD,W,H,ATL,atlwh=(1024,768),extra=k.EXTRA);k.mat('Edge','2f4a45',0,.7)
    k.pcb([(x,y,1.6,24) for x,y in MH]+[P(a,b)+(.45,12) for a,b in JP5])
    m=M('Standoffs')
    for i,(x,y) in enumerate(MH): k.ayak_de2(m,x,y,15.0 if i<4 else 0)
    m.done()
    F=P(0,62)[1]  # ust kenar konnektorlerinin agiz cizgisi
    def con(n,f,*a,**kw): m=M(n);f(m,*a,**kw);m.done()
    con('DC_Jack',k.dcjack,P(162,0)[0],P(0,70)[1],90)
    con('USB_Blaster',k.usb_b,P(254,0)[0],P(0,66)[1],90,False);con('USB_Device',k.usb_b,P(379,0)[0],P(0,66)[1],90,False);con('USB_Host',k.usb_a,P(506,0)[0],P(0,78)[1],90,L=14.6)
    for n,x,col in (('Audio_Mic',611,'AudPink'),('Audio_LineIn',697,'AudBlue'),('Audio_LineOut',783,'AudGreen')): con(n,k.audio,P(x,0)[0],P(0,48)[1],90,col)
    con('Video_RCA',k.rca,P(874,0)[0],P(0,35)[1],90);con('VGA',k.vga15,P(1057,0)[0],P(0,28)[1],-90);con('RS232',k.db9,P(1462,0)[0],P(0,32)[1],-90)
    con('Ethernet',k.rj45,P(1262,0)[0],P(0,47)[1],90);m=M('EthLabel');k.label(m,'rj',P(1262,0)[0],P(0,185)[1],T0+13.44,11,4.9);m.done();con('PS2',k.ps2,P(1663,0)[0],P(0,227)[1],180)
    con('SD',k.sdslot,P(1652,0)[0],P(0,868)[1],180,yar=(13.2,23.2,-9.2));con('SMA',k.sma_dik,*P(1612,1131))
    con('GPIO0',k.gpio40,*P(1452,524),90);con('GPIO1',k.gpio40,*P(1612,524),90)
    m=M('LCD');k.lcd_de2(m,*P(450,743));m.done()
    m=M('FPGA');k.bga(m,*P(1167,685),27,'fpga',.93);m.done()
    ic=k.ic
    ic('ISP1362',*P(580,348),10,10,1.4,'lrtb',16,.5,12,.22,lab='a',labs=(7.4,5));ic('ADV7181',*P(912,355),10,10,1.4,'lrtb',16,.5,12,.22,lab='b',labs=(7.4,5));ic('ADV7123',*P(1042,275),7,7,1.4,'lrtb',12,.5,9,.22,lab='cc',labs=(5.4,4));ic('DM9000A',*P(1222,367),7,7,1.4,'lrtb',12,.5,9,.22,lab='d',labs=(5.6,2.6))
    ic('MAX3128',*P(484,520),14,14,1.4,'lrtb',25,.5,16,.24,lab='max',labs=(11,11),dot=(-1,-1));ic('FT245',*P(338,520),7,7,1.4,'lrtb',8,.8,9,.36,lab='e',labs=(5.6,2.6))
    ic('SO8',*P(213,555),4.9,3.9,1.5,'tb',4,1.27,(0,6),.42);ic('EPCS16',*P(653,543),10.3,7.5,2.3,'tb',8,1.27,(0,10.3),.42,lab='x',labs=(6,3.5));ic('MAX232',*P(1443,243),9.9,3.9,1.6,'tb',8,1.27,(0,6),.42,lab='f',labs=(5.6,2.6));ic('U16',*P(1372,914),12.8,7.5,2.3,'tb',10,1.27,(0,10.3),.42,lab='u16',labs=(8,3.2))
    ic('SDRAM',*P(926,770),22.2,10.16,1.1,'tb',27,.8,(0,11.76),.34,lab='sdram',labs=(20.5,5.8));ic('SRAM',*P(940,902),18.4,10.16,1.1,'tb',22,.8,(0,11.76),.34,lab='sram',labs=(16,5.5));ic('FLASH',*P(1203,903),18.4,12,1.1,'lr',24,.5,(20,0),.22,lab='flash',labs=(16,5.5))
    k.lga('WM8731',*P(681,267),5,5,.9,7,7,.5,lab='codec')
    m=M('Power')
    for a in (350,413,474): k.dpak(m,*P(a,328),ang=0);x,y=P(a,328);k.label(m,'reg',x,y+.3,T0+2.315,5.2,3.7)
    k.dpak(m,*P(110,522));k.dpak(m,*P(232,398),10.2,8.8,range(-3,4),1.27,tab=9.6);x,y=P(232,398);k.label(m,'reg7',x,y+.4,T0+2.315,8.4,5.3);k.bobin_de2(m,*P(125,392),lab='l2');k.redbutton(m,*P(104,296));m.done()
    m=M('Tantalum')
    for a,b in TANT: x,y=P(a,b);k.tant(m,x,y,7.3,4.3,2.8,True);k.label(m,'t1',x,y+.7,T0+2.915,3.0,4.6,turn=1)
    for a,b in TS: x,y=P(a,b);k.tant(m,x,y,3.5,2.8,1.9,True);k.label(m,'t2',x,y+.35,T0+2.015,1.9,1.9,turn=1)
    m.done()
    m=M('Passives')
    for a,b,_ in RN: k.rnet(m,*P(a,b))
    for a,b in RNJ: k.rnet(m,*P(a,b),v=True)
    for a,b in DIO: k.sot23(m,*P(a,b),90)
    for t,a,b in SM: k.passive(m,t,*P(a,b),False)
    for a,b in ((91,232),(118,232),(146,232),(172,232),(182,500),(207,500)): k.tant(m,*P(a,b),4.4,2.5,2.0,True,'Chip')
    for a,b in ((948,260),(459,412),(929,653)): k.osc(m,*P(a,b))
    for a,b in TP: k.testpin(m,*P(a,b))
    for a,b in ((948,260),(459,412),(929,653)): x,y=P(a,b);k.label(m,'osc',x,y,T0+1.515,5.0,2.8)
    # ust yuzde kucuk parca yok; ayristirma kondansatorleri altta (sema 5-17. sayfalar), yerleri temsili
    import random;r=random.Random(4)
    for a,b,w_,h_ in ((580,348,8,8),(912,355,8,8),(1042,275,6,6),(1222,367,6,6),(484,520,10,10),(338,520,6,6),(926,770,20,7),(940,902,16,7),(1203,903,14,8),(681,267,4,4),(1443,243,8,3)):
        x,y=P(a,b);n_=max(3,int((w_+h_)/3))
        for i in range(n_):
            for s_ in (-1,1): k.passive(m,('c' if r.random()<.65 else 'r')+'v',x+(i-(n_-1)/2)*w_/max(1,n_-1),y+s_*h_*.42,True)
    for i in range(18): k.passive(m,'rv',*P(1103-55.53*i,1066),True)
    for i in range(11): k.rnet(m,*P(300+50*i,1010),bott=True)
    k.caps_under(m,*P(1167,685),27,56);m.done()
    m=M('LEDs')
    for x,y in LR+LG+[P(332,408),P(391,408),P(505,408),P(1341,243),P(1372,243)]: k.led(m,x,y,True)
    m.done()
    m=M('Switches')
    for x,y in SW: k.surgu_de2(m,x,y)
    k.slide(m,*P(97,738),2.1,4.3,3.6,1.2,2.5);x,y=P(97,738);k.box(m,x,y-1,T0+2.2,1.9,2.3,2.7,'Black',bev=.15);m.done()
    m=M('Keys')
    for x,y in KEY: k.key12(m,x,y)
    m.done()
    m=M('HEX')
    for (x,y),n in HEX:
        for i in range(n): k.hane_de2(m,x+(i-(n-1)/2)*8.0,y)
    m.done()
    m=M('IrDA');k.irda(m,*P(1617,1066));m.done()
    if globals().get('PLEKSI'):   # yalniz .blend: sitede oynayan parcalari uygulama cizer, ust levha kapaliyken gorunmez
        m=M('Levers')
        for x,y in SW:
            k.box(m,x,y+1.55,6.0,3.2,3.9,5.8,'Black',bev=.25)
            for i in range(6): k.box(m,x,y+1.55+(i-2.5)*.6,11.75,3.0,.25,.2,'Black',bev=.05)
        m.done();m=M('KeyCaps')
        for x,y in KEY:
            k.cyl(m,x,y,4.6,3.6,3.5,1.6,'KeyBlue',32);k.box(m,x,y,4.6,9.2,3.4,1.5,'KeyBlue',bev=.3);k.box(m,x,y,4.6,3.4,9.2,1.5,'KeyBlue',bev=.3);k.cyl(m,x,y,6.1,2.2,2.0,.7,'KeyBlue',32)
        m.done();m=M('Pleksi');k.pleksi(m,-6,-8,W+6,P(0,1050)[1],T0+15.05,MH[:4]);m.done()
    m=M('Solder');pts=[]
    for cx in (1452,1612):
        x,y=P(cx,524);pts+=[(x+s,y+(i-9.5)*2.54) for i in range(20) for s in (-1.27,1.27)]
    pts+=[(x+s,y+(i-2)*2.54) for x,y in [P(a,985) for a in (163,227,349,411,564,624,686,747)] for i in range(5) for s in (-2.7,2.7)]
    pts+=[(x+sx*2.0,y+(i-1)*4.0) for x,y in SW for i in range(3) for sx in (-.5,.5)]+[(x+sx*6.9,y+sy*2.5) for x,y in KEY for sx in (-1,1) for sy in (-1,1)]
    pts+=[(P(455,0)[0]-32.8+i*2.54,P(0,617)[1]) for i in range(16)]
    for a in (254,379): x=P(a,0)[0];pts+=[(x+p,q) for p in (-1.25,1.25) for q in (9.7,11.7)]
    pts+=[(P(506,0)[0]+(i-1.5)*2.4,12.3) for i in range(4)]+[(P(1262,0)[0]+(i-3.5)*1.27,11+(i%2)*2.54) for i in range(8)]+[(P(1462,0)[0]+(i-2)*2.77,12.5) for i in range(5)]+[(P(1462,0)[0]+(i-1.5)*2.77,9.9) for i in range(4)]+[(P(1057,0)[0]+(i-2)*2.29+r*.6,8.6+r*2.3) for r in range(3) for i in range(5)]
    for p in pts: k.solder(m,*p,.8)
    for a in (1057,1462):
        for s in (-1,1): k.solder(m,P(a,0)[0]+s*12.5,10,2.2)
    for a in (254,379):
        for s in (-1,1): k.solder(m,P(a,0)[0]+s*6.02,7.0,1.4)
    m.done()
    return k.finish()
if __name__=='__main__': resim()
elif globals().get('MODEL'): model()
