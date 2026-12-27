# Altera/Terasic DE2-115 (Cyclone IV E EP4CE115F29C7). 203.2 x 152.4 mm.
# Yerlesim kullanim kilavuzundaki ust ve alt fotograflardan; aci kaymasi yukseklige gore duzeltildi.
import sys,os
DIR=globals().get('DIR') or os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,os.path.dirname(DIR))
W,H=203.2,152.4;AD='DE2115'
def P(px,py): return ((px-160.4)/3.349,(py-139.6)/3.28)
SW=[P(588.5-22.93*i,609) for i in range(18)];LR=[P(588.5-22.93*i,574.5) for i in range(18)];LG=[P(773.6-23.11*i,574.5) for i in range(8)]+[P(335,532.7)]
KEY=[P(x,612.7) for x in (771.8,726.4,681,634.5)]
HEX=[P(x,533) for x in (438.4,414.5,389.1,363.8,299,274.5,223.3,198.5)]
MH=[P(172.7,152),P(828.7,151),P(172.7,534.5),P(742.7,533.6),P(172,626),P(827.6,626)];MH2=[P(823.3,255),P(822.7,489.5)]
J3=[P(x,368.2+8.4*i) for x in (164.2,172.4) for i in range(5)]
def ar(a,b,n): return [a+(b-a)*i/(n-1) for i in range(n)]
def col(k,x,ys): return [(k,x,y) for y in ys]
def row(k,xs,y): return [(k,x,y) for x in xs]
GD=ar(280,467,19)
SM=row('Xv',(233.3,244.5,255.8),261.8)+row('Xv',(233.3,244.5,255.8),357.3)+col('Ch',555.5,(337.3,348.2,359.5,370.5))+col('rh',555.5,(381,388,395))+[('rh',555.5,403),('Ch',555.5,410),('Ch',587.3,311.8),('rv',598,312),('rv',603,312),('Ch',614.5,311),('Ch',663.6,311),('rv',671.5,311),('rv',677,311),('rv',606,311),('rv',608.5,322)]
SM+=row('rv',ar(592,642,12),214)+row('rv',ar(652,705,12),214)+col('rh',583,ar(232,262,7))+col('ch',629,ar(236,261,5))+col('ch',664,ar(236,261,5))+col('rh',707,ar(236,261,5))+col('rh',692,ar(335.5,428,10))+col('rh',699,ar(341.8,421.8,9))
SM+=col('rh',244.5,(216,221.5,227,232.5))+row('rv',(244,249.5,255),250)+row('cv',(265.5,271),249)+[('Ch',194,275),('ch',207.5,274.5),('ch',198,302),('ch',208.7,302),('Ch',195,313.5),('ch',208.7,314.5),('Ch',195,322),('ch',198,341.5),('ch',208.7,341.5),('Cv',307,307.5),('Ch',307,341.5),('Ch',307,354),('Ch',342,341),('Ch',342,353.5),('Ch',378,341),('Ch',378,353.5),('Ch',414,342.5),('Ch',414,355.5)]
SM+=row('rv',(316.5,324.5,332),332)+row('rv',(351.5,359.5,367),332)+[('rh',387,332),('rh',402,331.5),('rh',424,332),('rh',438,331),('Xh',437,201.5),('ch',420,205),('ch',451,205),('Cv',456,414.5),('Cv',456,469),('Ch',598,446),('ch',586,446),('ch',629.6,520),('rh',629.6,526),('Ch',721,527),('rh',721,533),('rv',773,491),('rh',775,504.5),('Cv',805.5,547.5),('Cv',826,547.5),('ch',813.6,547),('Ch',818.5,596),('rh',813,605),('ch',820,605),('rh',741,270),('rh',757,270),('rv',720,207),('rv',713,212)]+col('rh',784.5,ar(201,215,4))+col('rh',791.5,ar(201,215,4))
SOT=[(760,203.6),(773.6,203.6),(760,218),(773.6,218),(612,446)]
LED2=[(x,212.7,1) for x in (215,223,231.3)]+[(x,273.6,1) for x in (596.4,603.3,610.2,617.5,625.5,633,660.5,667.6,675,682.7,690,697.3)]+[(713.6,221.8,1),(721,221.8,1),(782.4,491,0)]
TPN=[(213.6,267),(222.4,267),(214.5,360),(222.7,360),(370.5,292),(308.5,330),(343,330),(379.5,330.5),(415.5,331),(797,503.6)]
RN=[(x,504) for x in (194,206.4,218.5,231,273,288.5,304,358.7,373.3,388,403,417.8,432.7,447.3)]
ATL={'fpga':(0,0,400,400),'max':(410,0,650,240),'sdram':(410,250,1010,420),'sram':(660,0,1010,120),'flash':(660,125,1010,245),'a':(0,410,130,540),'b':(140,410,270,540),'cc':(280,430,400,550),'d':(410,430,530,550),'e':(540,430,660,550),'f':(670,430,850,500),'x':(860,430,1020,520),'l1':(0,560,150,700),'t2':(160,560,260,650),'reg':(380,560,520,660),'reg7':(530,560,720,680),'osc':(730,530,900,620),'rj':(730,630,1020,760),'codec':(210,660,330,760)}
def resim():
    import yuz as y
    from yuz import T,R,RC,vias,gold,bus,yol45,tarama
    C=y.C;C.base='#06244d';C.p1='#072a58';C.p2='#052044';C.p3='#093061';C.tr='#12467c';C.via='#2a68ab';C.vh='#061a3b';C.pad='#08264f'
    S=19;o=y.head(W,H,S)+y.pour(8,46,W,H);r=__import__('random').Random(8)
    B=lambda n,*l,p=.42,sw=.16:bus(n,yol45(*[P(*q) for q in l]),p,sw)
    for a_,b_,c_,d_ in ((620,470,60,40),(700,480,50,60)): x,yy=P(a_,b_);o+=tarama(x,yy,c_/3.35,d_/3.28)
    o+=B(36,(680,380),(705,380),(705,300),(716,290),p=.36)+B(24,(680,410),(705,440),(745,440),p=.4)+B(30,(580,400),(560,430),(534,430),p=.36)+B(30,(580,420),(560,470),(534,470),p=.36)+B(24,(600,432),(600,470),(590,487),p=.36)+B(26,(660,432),(690,470),(690,487),p=.36)
    o+=B(16,(590,330),(560,300),(550,245))+B(14,(620,330),(610,300),(607,265))+B(14,(660,330),(675,300),(684,265))+B(24,(580,360),(540,360),(450,310),(445,240),(405,234),p=.34)+B(18,(580,345),(500,300),(484,240))+B(12,(365,234),(350,234))+B(8,(295,228),(283,228))
    o+=B(36,(590,432),(570,480),(545,556),(200,556),p=.34,sw=.13)+B(18,(640,432),(640,480),(640,556),(770,556),p=.34)+B(20,(450,440),(458,460),p=.5)+B(10,(530,460),(545,500),(560,560),p=.5)+B(40,(745,372),(805,372),p=.5)
    for i in range(18): o+=B(1,(588.5-22.93*i,584),(588.5-22.93*i,556),sw=.22)
    for i in range(80):
        a_,b_=r.uniform(170,800),r.uniform(195,600);c_,d_=a_+r.uniform(-45,45),b_+r.uniform(-30,30);o+=B(1,(a_,b_),(c_,d_),sw=.18)
        for u in ((a_,b_),(c_,d_)): p_=P(*u);o+=f'<circle cx="{p_[0]:.2f}" cy="{p_[1]:.2f}" r=".32" fill="{C.via}"/><circle cx="{p_[0]:.2f}" cy="{p_[1]:.2f}" r=".15" fill="{C.vh}"/>'
    o+=vias(260,16,22,160,140)+vias(140,122,55,158,92)+y.smd([(a,)+P(b,c) for a,b,c in SM])
    x,yy=P(500,368);G=f'<text transform="translate({x:.2f} {yy:.2f}) scale(.8 1)" font-size="7.6" text-anchor="middle" dominant-baseline="central" font-weight="800" font-family="\'DejaVu Sans\',Arial,sans-serif" fill="none" stroke="{C.ink}" stroke-width=".32">DE2-115</text>'+T('Cyclone IV E FPGA board',*P(672,443),1.8,sx=.76)
    for s,a,b in (('DC 12V',168,180),('BLASTER',222,194),('DEVICE',254,194),('HOST',306,194.5),('MIC',347,193),('LINE IN',381,193),('LINE OUT',418,193),('VIDEO IN',455,186.5),('VGA',531,196),('ETHERNET0',615,206),('ETHERNET1',678,206),('RS-232',765,185.5),('SDRAM 64MBX2',497,442.5),('SRAM 2MB',588,534.5),('FLASH 8MB',679,541),('GPIO',757,476),('HSMC',797,480),('SMA CLKOUT',822,538.5),('SMA CLKIN',822,587),('RUN',184,551),('PROG',184,565),('5V',371,283),('GND1',222,275.5),('VCC3P3',344,322),('50MHZ',637,476),('24MHZ',391,284),('28MHZ',508,209.5),('IRDA',832,612),('JTAG',168,408)): G+=T(s,*P(a,b),1.5)
    G+=T('PS2',*P(799,202),1.5,r=-90)
    for s,a,b in (('U1',281,240),('U2',354,258),('U3',437,239.5),('U4',484,215),('U5',560,216),('U6',412,254),('U7',453,250),('U13',540,404),('U15',540,460),('U12',582,436),('U14',606,472),('U18',653,539),('U19',759,526),('U20',563,533),('U16',745,222),('U8',590,268),('U9',701,268),('J6',593,199),('J5',716,184),('J4',474,192),('J3',179,405),('J15',738,272),('J8',812,266),('J2',446,181),('L1',281,267),('L2',281,321),('JP1',741,268.5),('JP2',757,268.5),('JP3',773,264),('JP7',388,304),('JP6',430,304),('REG1',325,331),('Y1',391,259.5),('Y4',637,452),('C50',356,281),('GND2',805,503.6),('R31',782,484)): G+=T(s,*P(a,b),1.25)
    for i in range(18): G+=T(f'LEDR{i}',LR[i][0],P(0,563.5)[1],1.2,sx=.7)+T(f'SW{i}',SW[i][0],P(0,637)[1],1.3)
    for i in range(8): G+=T(f'LEDG{i}',LG[i][0],P(0,563.5)[1],1.2,sx=.7)
    G+=T('LEDG8',*P(335,522.5),1.2,sx=.7)
    for i in range(4): G+=T(f'KEY{i}',KEY[i][0],P(0,634.8)[1],1.4)
    for i in range(8): G+=T(f'HEX{i}',HEX[i][0],P(0,557.5)[1],1.2)
    for i,(a,b) in enumerate(RN): G+=T(f'RN{4+i}',*P(a,498),1.0,sx=.7)
    for i,b in enumerate(GD): G+=T(f'D{i+20}',*P(713,b),1.0,r=-90,sx=.75)
    x,yy=P(777,276)
    for i,(a,b) in enumerate((('JP1','JTAG CHAIN'),('1-2','HSMC OFF'),('2-3','HSMC ON'),('JP2','ETH0/1'),('1-2','RGMII'),('2-3','MII'))): o+=R(x,yy+i*2.6,2.9,2.6,.1)+R(x+2.9,yy+i*2.6,7.4,2.6,.1);G+=T(a,x+1.45,yy+1.3+i*2.6,.95)+T(b,x+6.6,yy+1.3+i*2.6,.95,sx=.7)
    for i in range(0,28,2): G+=T(str(i+1),*P(585+3.27*i,326),.9)
    for i,s in enumerate('A C E G J L N R U W AA AC AE AG'.split()): G+=T(s,*P(576,337+6.6*i),.9)
    q=lambda a,b,c,d,sw=.18:RC(*P(a,b),c/3.349,d/3.28,sw)
    o+=G+q(629.5,381,101,99)+q(757,372.5,37,196)+q(823,372,31,209)+q(318,433,266,122)+q(531,164,103,58)+q(765,162,103,42)+q(617,166,56,72)+q(677,166,56,72)+q(172,311.5,33,86)+q(281.3,290,40,40)+q(281.3,344.5,40,40)+q(329,290,34,52)+q(355.8,301,16,31)+q(388,318,36,18)+q(430,318,36,18)+q(497,415.5,74,44)+q(497,470,74,44)+q(588,509,71,46)+q(678,512,70,52)
    for a in (325,359.5,395,431.5): o+=q(a,346,22,30)
    for a,b in RN: o+=q(a,b,9.5,7.5,.12)
    for b in GD: o+=q(724,b,8,9,.1)
    for a in (197.3,209.5,222,234): o+=q(a,239,9.5,24)
    for a in (741.8,757.8,773.6): o+=q(a,251.8,10,27)
    for a,b in SOT: o+=q(a,b,11,12,.12)
    for a,b in SW: o+=RC(a,b,6.0,13.4,.15)
    for a,b in LR+LG: o+=RC(a,b,2.2,4.0)
    for a,b,v in LED2: o+=q(a,b,*((7.5,13.5) if v else (13.5,7.5)),.14)
    for a,b in KEY: o+=RC(a,b,12.8,12.8)
    for a,b in TPN: o+=q(a,b,8.5,8.5)
    o+=q(169.6,587,20,30)
    for a,b in MH: o+=gold(a,b,6.8)
    for a,b in MH2: o+=gold(a,b,6.2)
    for i,(a,b) in enumerate(J3): o+=gold(a,b,1.6,i==9)
    for a,b in ((166.8,171),(796,170),(687.6,306),(555,435),(167,608.5),(806,627.5),(834,169.5)): o+=gold(*P(a,b),1.1)
    open(DIR+'/top.svg','w').write(o+'</svg>')
    S=12;M=lambda px,py:((px-192)/3.903,(py-37)/3.74);C.base='#0a3f86';C.p1='#0c4690';C.p2='#093875';C.p3='#0e4d9b';C.tr='#1a62ae';C.via='#3b82c8';C.vh='#07285a'
    b=y.head(W,H,S)+y.pour(9,55,W,H)+vias(420,15,25,188,135);bb=lambda n,*l,p=.4,sw=.15:bus(n,yol45(*[M(*q) for q in l]),p,sw)
    b+=bb(34,(500,260),(640,260),(760,200),p=.4)+bb(30,(500,330),(700,330),(880,330))+bb(40,(440,370),(440,440),(470,520),p=.42)+bb(24,(390,250),(390,130),(360,100))+bb(12,(400,380),(420,430),(880,440),p=.9,sw=.5)
    b+=T('DE2-115',*M(720,210),5,w=800,fam="'DejaVu Sans',Arial,sans-serif",sx=.85)
    for s,a,c in (('U21',429,196),('SD CARD',868,460),('94V-0',528,240),('J9',895,335)): b+=T(s,*M(a,c),1.6)
    for a,c in MH: b+=gold(W-a,c,6.8)
    for a,c in MH2: b+=gold(W-a,c,6.2)
    for a,c in J3: b+=gold(W-a,c,1.6)
    open(DIR+'/bot.svg','w').write(b+'</svg>')
    at=y.atlas(ATL,{'fpga':[('Cyclone IV E',-78,50),('EP4CE115F29C7',-6,38),('114,480 LE   3,888 Kbit',44,22),('FBGA780',78,24),('KOREA',112,20)],'max':[('MAX II',-46,36),('EPM240T100C5N',-2,23),('240 LE',28,20)],
     'sdram':[('SDRAM 512 Mbit',-34,40),('IS42S16320B-7TL',22,36),('32M x 16',58,20)],'sram':[('SRAM 16 Mbit',-24,28),('IS61WV102416BLL',14,22),('1M x 16',38,16)],'flash':[('FLASH 64 Mbit',-24,28),('S29GL064N90TFI',14,22),('8M x 8',38,16)],
     'a':[('ISP1362BD',-10,21),('USB OTG',18,16)],'b':[('ADV7180',-10,22),('TV DEC',18,16)],'cc':[('ADV7123',-8,20),('VGA DAC',18,15)],'d':[('88E1111',-8,22),('GIGABIT',18,16)],'e':[('FT245BL',-8,21),('USB FIFO',18,15)],'f':[('ZT3232',0,26)],'x':[('EPCS64',-8,26),('SI16N',20,18)],
     'l1':[('6R8',0,50)],'t2':[('220',-18,28),('10V',16,26)],'reg':[('LP3963',-22,24),('ES-3.3',10,24)],'reg7':[('LM2676',-24,32),('ADJ',18,32)],'osc':[('50.000',-16,30),('MHz',20,24)],'rj':[('RJ-45 GIGABIT',-26,30),('MAGJACK',18,24)],'codec':[('WM8731',0,24)]},wh=(1024,768),plain=[('osc','#cbbd86','#5a4d22'),('rj','#b9bcbf','#4a4d50')])
    open(DIR+'/atlas.svg','w').write(at.replace('width="1024" height="768">','width="2048" height="1536" viewBox="0 0 1024 768">',1))
def model():
    import kart3b as k
    from kart3b import M,T0
    k.init(DIR,AD,W,H,ATL,atlwh=(1024,768),extra=k.EXTRA);k.mat('Edge','2d5f73',0,.7)
    k.pcb([(x,y,1.6,24) for x,y in MH+MH2]+[(a,b,.45,12) for a,b in J3])
    m=M('Standoffs')
    for i,(x,y) in enumerate(MH): k.ayak_de2(m,x,y,15.0 if i<4 else 0)
    m.done();con=lambda n,f,*a,**kw:(lambda m:(f(m,*a,**kw),m.done()))(M(n));X=lambda a:P(a,0)[0];Y=lambda b:P(0,b)[1]
    con('DC_Jack',k.dcjack,-.5,Y(206.5));con('USB_Blaster',k.usb_b,X(200.6),0,90,False);con('USB_Device',k.usb_b,X(252.9),0,90,False);con('USB_Host',k.usb_a,X(305.7),.2,90,L=14.4)
    for n,x,c in (('Audio_Mic',345.3,'AudPink'),('Audio_LineIn',380.2,'AudBlue'),('Audio_LineOut',415.6,'AudYellow')): con(n,k.audio,X(x),-3.6,90,c)
    con('Video_RCA',k.rca,X(454.5),-3.2,90);con('VGA',k.vga15,X(530.9),-6.4,-90);con('RS232',k.db9,X(765),-6.4,-90)
    for i,x in enumerate((615.4,676.2)): con(f'Ethernet{i}',k.rj45,X(x),-2.7,90);m=M(f'EthLabel{i}');k.label(m,'rj',X(x),13.5,T0+13.44,11.5,5.0);m.done()
    con('PS2',k.ps2,W+.4,Y(206.6),180);con('GPIO',k.gpio40,X(757),Y(372.5),90);con('HSMC',k.hsmc,X(822.8),Y(372));con('JTAG_Header',k.kutubas,X(172),Y(311.5),7,2.54,25.4,ang=-90)
    con('SMA_Out',k.sma_acik,*P(824,521));con('SMA_In',k.sma_acik,*P(824,571));con('SD',k.sdslot,-1.4,96.3,0,yar=(13.2,23.2,-9.2),bott=True)
    m=M('LCD');k.lcd_de2(m,*P(318,433));m.done();m=M('FPGA');k.bga(m,*P(629.5,381),29,'fpga',.93);m.done();ic=k.ic
    ic('ISP1362',*P(386.6,234),10,10,1.4,'lrtb',16,.5,12,.22,lab='a',labs=(7.4,5));ic('ADV7123',*P(547.6,230),7,7,1.4,'lrtb',12,.5,9,.22,lab='cc',labs=(5.4,4));ic('EPM240',*P(322.7,233.6),14,14,1.4,'lrtb',25,.5,16,.24,lab='max',labs=(11,11),dot=(-1,-1));ic('FT245',*P(269,227.3),7,7,1.4,'lrtb',8,.8,9,.36,lab='e',labs=(5.6,2.6))
    ic('EPCS64',*P(437.6,267),7.5,10.3,2.3,'lr',8,1.27,(10.3,0),.42,lab='x',labs=(5.6,3.2));ic('ZT3232',*P(740.4,210),5.6,3.9,1.4,'tb',8,.65,(0,6.4),.28,lab='f',labs=(4.6,1.9));ic('U14',*P(605.5,463.6),4.4,5.2,1.1,'lr',8,.65,(6.4,0),.26);ic('U19',*P(774.5,522.7),6.5,4.4,1.1,'tb',10,.65,(0,6.4),.26)
    for i,(a,b) in enumerate(((217.6,290),(217.6,328.2))): ic(f'SSOP{i}',*P(a,b),4.4,5.0,1.1,'lr',7,.65,(6.4,0),.26)
    for i,b in enumerate((278.2,296.4,317.3,338.2)): ic(f'SO8_{i}',*P(246.4,b),3.9,4.9,1.5,'lr',4,1.27,(6,0),.42)
    ic('SDRAM0',*P(497,415.5),22.2,10.16,1.1,'tb',27,.8,(0,11.76),.34,lab='sdram',labs=(20.5,5.8));ic('SDRAM1',*P(497,470),22.2,10.16,1.1,'tb',27,.8,(0,11.76),.34,lab='sdram',labs=(20.5,5.8));ic('SRAM',*P(588,509),18.4,12,1.1,'lr',24,.5,(20,0),.22,lab='sram',labs=(16,5.5));ic('FLASH',*P(678,512),18.4,14,1.1,'lr',28,.5,(20,0),.22,lab='flash',labs=(16,5.5))
    k.lga('WM8731',*P(437.3,224),5,5,.9,7,7,.5,lab='codec');k.lga('ADV7180',*P(483.6,226.4),6,6,.9,10,10,.5,lab='b');k.lga('ETH0',*P(607.5,248),9,9,1.0,16,16,.5,lab='d');k.lga('ETH1',*P(686,248),9,9,1.0,16,16,.5,lab='d')
    m=M('Power');k.dpak(m,*P(329,282),10.2,8.8,range(-3,4),1.27,tab=9.6);x,y=P(329,282);k.label(m,'reg7',x,y+.4,T0+2.315,8.4,5.3)
    for a in (325,359.5,395,431.5): k.dpak(m,*P(a,349),6.4,4.4,(-1.5,-.5,.5,1.5),1.5,ang=180,tab=3.4);k.label(m,'reg',*P(a,349),T0+2.315,4.4,2.9)
    k.bobin(m,*P(281.3,290),10.4,4.6,'l1','Black');k.bobin(m,*P(281.3,344.5),10.4,4.6,'l1','Black');k.redbutton(m,*P(173.5,242.4))
    for a in (197.3,209.5,222,234): k.tant(m,*P(a,239),5.6,2.5,2.1,True,'Chip')
    k.tant(m,*P(355.8,301),7.3,4.3,2.8,True);x,y=P(355.8,301);k.label(m,'t2',x,y+.6,T0+2.915,3,3.4,turn=1);m.done()
    m=M('Jumpers')
    for a in (741.8,757.8,773.6): k.header(m,*P(a,251.8),3,90,shunt=1,col='Black')
    k.header(m,*P(388,318),4,0,2,shunt=2,col='Black');k.header(m,*P(430,318),4,0,2,shunt=2,col='Black');m.done()
    m=M('Passives')
    for t,a,b in SM: k.passive(m,t,*P(a,b),False)
    for a,b in RN: k.rnet(m,*P(a,b),w=2.4,p=.55,h=1.5)
    for b in GD: k.sot23(m,*P(724,b),90)
    for a,b in SOT: k.sot23(m,*P(a,b))
    k.rnet(m,*P(484.5,256));k.osc(m,*P(508,226.7),7,5,90);k.osc(m,*P(646.4,245.5),7,5,90);k.osc(m,*P(634.5,464.5));x,y=P(634.5,464.5);k.label(m,'osc',x,y,T0+1.515,5.0,2.8);k.osc(m,*P(391,272.7))
    for a,b in TPN: k.testpin(m,*P(a,b))
    m.done();m=M('LEDs')
    for x,y in LR+LG: k.led(m,x,y,True)
    for a,b,v in LED2: k.led(m,*P(a,b),bool(v))
    m.done();m=M('Switches')
    for x,y in SW: k.surgu_de2(m,x,y)
    x,y=P(169.6,587);k.slide(m,x,y,2.1,4.3,3.6,1.2,2.5);k.box(m,x,y-1,T0+2.2,1.9,2.3,2.7,'Black',bev=.15);m.done()
    m=M('Keys')
    for x,y in KEY: k.key12(m,x,y)
    m.done();m=M('HEX')
    for x,y in HEX: k.hane_de2(m,x,y,7.35,13.2)
    m.done();m=M('IR');x,y=P(832.4,600);k.box(m,x,y,T0+.1,3.0,6.0,3.6,'Sac',bev=.3);k.box(m,x+1.3,y,T0+.8,1.2,3.4,2.2,'Mercek',bev=.3);m.done()
    if globals().get('PLEKSI'):
        m=M('Levers')
        for x,y in SW:
            k.box(m,x,y+1.55,6.0,3.2,3.9,5.8,'Black',bev=.25)
            for i in range(6): k.box(m,x,y+1.55+(i-2.5)*.6,11.75,3.0,.25,.2,'Black',bev=.05)
        m.done();m=M('KeyCaps')
        for x,y in KEY:
            k.cyl(m,x,y,4.6,3.6,3.5,1.6,'KeyBlue',32);k.box(m,x,y,4.6,9.2,3.4,1.5,'KeyBlue',bev=.3);k.box(m,x,y,4.6,3.4,9.2,1.5,'KeyBlue',bev=.3)
        m.done();m=M('Pleksi');k.pleksi(m,-6,-6,W+6,P(0,556)[1],T0+15.05,MH[:4]);m.done()
    Bp=lambda a,b:(W-(a-192)/3.903,(b-37)/3.74);m=M('Alt');r=__import__('random').Random(3)
    for a,b,w,h in ((497,415.5,60,30),(497,470,60,30),(588,509,50,34),(678,512,50,34),(437,224,14,14),(547,230,20,20),(386,234,26,26)):
        for i in range(max(5,int(w*h/90))): x,y=P(a+r.uniform(-w/2,w/2),b+r.uniform(-h/2,h/2));k.passive(m,r.choice(('ch','cv','rh','rv')),x,y,True)
    for b in ar(268,384,10): k.passive(m,'Ch',*Bp(366,b),True)
    for x in (312,329):
        for b in ar(232,360,11): k.passive(m,'Rv',*Bp(x,b),True)
    for a in ar(775,870,8): k.passive(m,'rv',*Bp(a,322),True)
    for a in (510,540,604,630,706,736,790,832,884): k.passive(m,'rh',*Bp(a,515),True)
    for a,b in ((610,152),(640,140),(700,150),(735,145),(570,105),(530,110),(780,120),(810,122),(845,115),(875,120),(660,192),(745,235),(800,250),(866,265)): k.passive(m,r.choice(('Cv','cv','rh')),*Bp(a,b),True)
    k.caps_under(m,*P(629.5,381),29,64);m.done();k.ic('U21',*Bp(429,215),3.9,4.9,1.5,'tb',4,1.27,(0,6),.42,bott=True)
    m=M('Solder');pts=[(X(757)+s,Y(372.5)+(i-9.5)*2.54) for i in range(20) for s in (-1.27,1.27)]+[(X(172)+s,Y(311.5)+(i-3)*2.54) for i in range(7) for s in (-1.27,1.27)]
    pts+=[(x+(i-2)*1.27*1.0,y+s*5.1) for x,y in HEX for i in range(5) for s in (-1,1)]+[(x+sx*2.0,y+(i-1)*4.0) for x,y in SW for i in range(3) for sx in (-.5,.5)]+[(x+sx*6.9,y+sy*2.5) for x,y in KEY for sx in (-1,1) for sy in (-1,1)]
    pts+=[(X(318)-32.8+i*2.54,Y(377.5)) for i in range(16)]+[(X(a)+p,q) for a in (200.6,252.9) for p in (-1.25,1.25) for q in (10,12)]+[(X(305.7)+(i-1.5)*2.4,12.8) for i in range(4)]+[(X(a)+(i-3.5)*1.27,9+(i%2)*2.54) for a in (615.4,676.2) for i in range(8)]+[(X(765)+(i-2)*2.77,9) for i in range(5)]+[(X(765)+(i-1.5)*2.77,6.4) for i in range(4)]+[(X(530.9)+(i-2)*2.29+q*.6,8.2+q*2.3) for q in range(3) for i in range(5)]
    for p in pts: k.solder(m,*p,.8)
    for a in (530.9,765):
        for s in (-1,1): k.solder(m,X(a)+s*12.5,9,2.2)
    for a in (200.6,252.9):
        for s in (-1,1): k.solder(m,X(a)+s*6.02,7,1.4)
    m.done();return k.finish()
if __name__=='__main__': resim()
elif globals().get('MODEL'): model()
