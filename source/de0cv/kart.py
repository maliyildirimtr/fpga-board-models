# Terasic DE0-CV (Cyclone V E 5CEBA4F23C7). Yaklasik 125 x 95,4 mm.
# Yerlesim kullanim kilavuzundaki ust ve alt fotograflardan; delikli parcalar alt fotografla dogrulandi.
import sys,os
DIR=globals().get('DIR') or os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,os.path.dirname(DIR))
W,H=125.0,95.4;AD='DE0CV'
def P(px,py): return ((px-257)/6.496,(py-194)/6.489)
def M(px,py): return ((1018-px)/7.65,(py-110)/7.67)
def ar(a,b,n): return [a+(b-a)*i/(n-1) for i in range(n)]
def col(k,x,ys): return [(k,x,y) for y in ys]
def row(k,xs,y): return [(k,x,y) for x in xs]
LR=[P(627.8-33.4*i,717) for i in range(10)];SW=[P(627-33.2*i,770) for i in range(10)]
KEY=[P(859.5-53.3*i,771) for i in range(4)];HEX=[P(x,645) for x in (613,563.5,505,455.5,397.5,348)]
MH=[M(84,135),M(994,133),M(994,729),M(337,729),M(84,815),M(992,818)]
G0,G1=M(250,501),M(93.5,501)
PAD=[P(x,y) for x in (403,420) for y in (208.5,225,241.5,258.5,275)]+[P(x,y) for x,y in ((283,401),(301,401),(536,447),(553,447),(536,467),(553,467),(378,533),(395,533),(378,553),(395,553),(494,550),(511,550),(494,569),(511,569),(1041,282),(1000,781))]
SM=col('rh',280,ar(429,471,6))+row('rv',(291,299,307),427)+[('cv',316,438),('Xv',332,452),('Xh',338,515),('Cv',302.5,369),('rh',324,328),('rh',341,328),('rh',368,354),('rv',346,371),('Cv',383,363),('cv',412,378),('rv',433,375),('cv',433,392),('Ch',441,314),('rv',458,309),('rv',458,316),('cv',470,309),('Cv',441,333)]
SM+=row('rv',ar(452,503,7),333)+[('ch',489,345),('rv',539,305),('cv',548,305),('ch',587,360)]+col('rh',532,ar(369,402,5))+[('ch',548,372),('ch',548,388),('Cv',548,406),('Ch',530,422),('ch',505,436),('cv',470,449)]+col('rh',435,ar(446,480,5))+[('Xv',489,463),('Xh',498,512)]+col('rh',586,ar(433,486,7))+[('rh',559,522),('rh',559,532),('rh',559,572)]+col('rh',583,(561,570,580))+[('rh',310,591),('ch',785,291)]
SM+=row('rv',(445,454,463),527)+[('Cv',473,548),('rh',448,571),('ch',467,571),('cv',436,569),('cv',455,533),('cv',463,533),('rv',365,596),('rv',375,596)]+row('rv',(733,742),318)+[(k,x,287) for k,x in (('rv',811,),('rv',818),('rv',833),('rv',840),('rv',855),('rv',862),('cv',875),('rv',889),('rv',896))]+[('cv',907,779),('rv',915,779)]
RR=[(385,497),(385,516),(545,484),(545,502),(500,532)]
RN=[(x,595) for x in (345,403,432,461,489.5,517,546.5,574,602.5,630)]+[(x,318) for x in (621,640,660,677,698,715)]
RNV=[(821,370+30.2*i) for i in range(9)]+[(951,373+28.7*i) for i in range(10)]
SOT=[(809,313),(832,313),(857,313),(878,313),(341,309),(395,336)]
SOTV=[(847,356+17.6*i) for i in range(17)]+[(976,361+15.9*i) for i in range(18)]
LEDS=[(344,403),(363,403)]
ATL={'fpga':(0,0,400,400),'sdram':(410,0,1010,240),'usb':(410,250,560,400),'epm':(570,250,770,450),'epcs':(780,250,1010,400),'t33':(780,410,930,510),'osc':(0,410,170,500),'r000':(180,410,300,470)}
def resim():
    import yuz as y
    from yuz import T,R,RC,vias,gold,bus,yol45,tarama
    C=y.C;C.base='#0a263c';C.p1='#0b2b45';C.p2='#082034';C.p3='#0d324f';C.tr='#1a4a70';C.via='#33608f';C.vh='#081a30';C.pad='#0b213c'
    S=22;o=y.head(W,H,S)+y.pour(8,46,W,H);B=lambda n,*l,p=.42,sw=.15:bus(n,yol45(*[P(*q) for q in l]),p,sw)
    o+=B(30,(785,400),(830,400),p=.5)+B(30,(785,480),(830,480),p=.5)+B(24,(785,520),(860,600),(860,640),p=.4)+B(26,(700,535),(700,570),(720,612),p=.45)+B(20,(760,535),(790,590),(790,612),p=.4)+B(24,(630,440),(600,440),(500,350),(485,340),p=.36)+B(28,(630,500),(610,520),(610,590),p=.36)+B(16,(690,378),(680,340),(660,322))+B(16,(740,378),(790,330),(840,300))
    o+=B(30,(640,535),(630,560),(560,588),(345,588),p=.3,sw=.12)+B(12,(660,700),(660,730),(780,752),p=.5)+B(20,(320,735),(640,735),p=.35)+B(24,(930,380),(940,380),p=.8)
    for i in range(10): o+=B(1,(627.8-33.4*i,725),(627.8-33.4*i,742),sw=.2)
    o+=vias(230,16,20,118,88)+y.smd([(a,)+P(b,c) for a,b,c in SM]);x,yy=P(674,348)
    G=T('DE0-CV',x,yy,4.6,w=800,fam="'DejaVu Sans',Arial,sans-serif",sx=.62)+T('Cyclone V E',*P(776,348),1.6,w=700,sx=.8)+T('Cyclone V E FPGA board',*P(712,560),1.7,sx=.78)+T('5CEBA4F23C7',*P(712,578),1.4,sx=.8)
    for s,a,b in (('J14',341,290),('USB BLASTER',497,295),('J13',447,283),('VGA',632,302),('J9',553,293),('Y1',583,306),('50 MHz',572,353),('U3',590,384),('U5',478,424),('U6',611,383),('U7',648,664),('SDRAM',733,612),('J12',790,254),('J11',972,317),('MICRO SDCARD',975,325),('GPIO 0',912,728),('GPIO 1',1043,728),('GND4',282,388),('VCC5',306,388),('3V3',343,422),('ULED',367,422),('D15',343,389),('D16',363,389),('REG2',300,467),('REG1',457,474),('L5',355,440),('L4',513,449),('C38',342,431),('C29',487,442),('C41',300,490),('C44',312,515),('GND2',533,434),('VCC1P1',558,434),('GND6',378,567),('VCC3P3',407,567),('GND5',492,583),('VCC2P5',520,583),('RUN',305,602),('PROG',305,675),('SW10',287,675),('KEY4',949,767),('FPGA_RESET',949,805),('GND3',1000,796),('GND1',1041,269),('D8',362,298),('D9',362,319),('D12',378,337),('Q4',324,309),('Q5',327,354),('D1',520,320),('C16',602,360),('R74',296,591),('C135',785,284),('REG3',455,572)): G+=T(s,*P(a,b),1.15,sx=.85)
    for s,a,b in (('CPLD ISP',388,238),('DC 5V',296,247),('JP4',412,543),('JP5',528,559),('JP3',568,465)): G+=T(s,*P(a,b),1.3,r=-90)
    for i in range(10): G+=T(f'SW{i}',SW[i][0],P(0,808)[1],1.3)+T(f'LEDR{i}',LR[i][0]-1.75,LR[i][1],1.0,r=-90,sx=.8)
    for i in range(4): G+=T(f'KEY{i}',KEY[i][0],P(0,808)[1],1.3)
    for i in range(6): G+=T(f'HEX{i}',HEX[i][0],P(0,698)[1],1.3)
    for i,(a,b) in enumerate(RNV): G+=T(f'RN{1+i*2}' if i<9 else f'RN{10+i*2-18}',*P(a-(13 if i<9 else 0),b+(0 if i<9 else 14.2)),.95,r=-90 if i<9 else 0)
    for i,(a,b) in enumerate(SOTV[17:]): G+=T(f'D{7+i*2-i//4}',*P(999,b),.95)
    for i,s in enumerate('A B C D E F G H J K L M N P R T U V W Y AA AB'.split()): G+=T(s,*P(622,384+6.5*i),.85)
    for i in range(22): G+=T(str(i+1),*P(637+6.5*i,372),.75,r=-90)
    q=lambda a,b,c,d,sw=.15:RC(*P(a,b),c/6.496,d/6.489,sw)
    o+=G+q(706,456,156,156)+q(733,663,148,102)+q(478,386,64,64)+q(571,385,25,44)+q(586,331,50,36)+q(338,490,56,33)+q(358,458,28,28)+q(513,468,28,28)+q(411.5,241,34,87)+q(342,240,58,92)+q(497,240,86,100)+q(665,245,206,102)+q(848,250,98,54)+q(967,250,98,112)+q(498,493,33,22)
    for a,b in ((292,401),(545,447),(545,467),(386.5,533),(386.5,553),(502.5,550),(502.5,569)): o+=q(a,b,35,18,.12)
    for g in (G0,G1): o+=RC(g[0],g[1],9.2,58.6,.15)
    for a,b in RN: o+=q(a,b,16.5,14,.11)
    for a,b in RNV: o+=q(a,b,21,26,.11)
    for a,b in SOT: o+=q(a,b,21,20,.1)
    for a,b in RR: o+=q(a,b,32,15,.12)
    for a,b in LR: o+=RC(a,b,2.1,3.9)
    for a,b in LEDS: o+=q(a,b,13,24,.13)
    for a,b in SW: o+=RC(a,b,4.4,9.2,.13)
    for a,b in KEY: o+=RC(a,b,6.8,6.8,.13)
    o+=RC(*P(279,632),4.4,9.2,.13)+q(949,785,36,22)
    for a,b in MH: o+=gold(a,b,6.4)
    for i,(a,b) in enumerate(PAD): o+=gold(a,b,1.6,i==0)
    for a,b in ((275,251),(281,757),(1052,750),(1030,775)): o+=gold(*P(a,b),1.0)
    open(DIR+'/top.svg','w').write(o+'</svg>')
    S=15;Mb=lambda px,py:((px-62)/7.65,(py-110)/7.67);C.base='#0a2f63';C.p1='#0c356e';C.p2='#092a58';C.p3='#0e3b7a';C.tr='#1c5294';C.via='#3d77bd';C.vh='#07234a'
    b=y.head(W,H,S)+y.pour(9,55,W,H)+vias(320,15,22,118,88);bb=lambda n,*l,p=.4,sw=.15:bus(n,yol45(*[Mb(*q) for q in l]),p,sw)
    b+=bb(30,(400,420),(320,420),p=.6)+bb(26,(480,500),(480,600),(620,700),(900,700),p=.42)+bb(20,(500,340),(620,260),(760,230))
    b+=T('DE0-CV',*Mb(820,560),4.4,w=800,sx=.86,fam="'DejaVu Sans',Arial,sans-serif")
    for s,a,c in (('U13',764,262),('U14',647,585),('U8',437,714),('24MHz',858,325),('94V-0',178,766),('GND1',92,197),('GND3',140,785),('VCC5 GND4',974,344)): b+=T(s,*Mb(a,c),1.2)
    for i in range(16): b+=T(f'D{35+i*3}',*Mb(116,305+22*i),.9,r=-90)+T(f'D{38+i*3}',*Mb(342,318+22*i),.9,r=-90)
    for a,c in MH: b+=gold(W-a,c,6.4)
    for a,c in PAD: b+=gold(W-a,c,1.6)
    open(DIR+'/bot.svg','w').write(b+'</svg>')
    open(DIR+'/atlas.svg','w').write(y.atlas(ATL,{'fpga':[('Cyclone V E',-80,50),('5CEBA4F23C7',-8,44),('49K LE   3,080 Kbit',44,24),('FBGA484',78,26),('TAIWAN',112,20)],'sdram':[('SDRAM 512 Mbit',-44,46),('IS42S16320D-7TL',20,42),('32M x 16',64,26)],'usb':[('FT245RL',-10,26),('USB FIFO',18,18)],'t33':[('330',-20,38),('6V',22,34)],'osc':[('50.000',-16,34),('MHz',20,26)],'r000':[('000',0,36)],'epm':[('MAX II',-32,34),('EPM570',4,26),('T100C5N',34,22)],'epcs':[('EPCS64',-14,38),('SI16N',26,28)]},plain=[('r000','#15171a','#c9ccd0')]))
def model():
    import kart3b as k
    from kart3b import M as Mo,T0
    k.init(DIR,AD,W,H,ATL,extra=k.EXTRA);k.mat('Edge','2c6b56',0,.7)
    k.pcb([(x,y,1.6,24) for x,y in MH]+[(a,b,.45,12) for a,b in PAD])
    m=Mo('Standoffs')
    for i,(x,y) in enumerate(MH): k.ayak_de2(m,x,y,15.0 if i<4 else 0)
    m.done();con=lambda n,f,*a,**kw:(lambda m:(f(m,*a,**kw),m.done()))(Mo(n))
    con('DC_Jack',k.dcjack,P(342,0)[0],-1.2,90);con('USB_Blaster',k.usb_b,P(497,0)[0],0,90,False);con('VGA',k.vga15,P(665,0)[0],-6.4,-90);con('PS2',k.ps2,P(848,0)[0],-1.2,90);con('MicroSD',k.microsd,P(967,0)[0],1.6,90)
    con('GPIO0',k.gpio40,*G0,90);con('GPIO1',k.gpio40,*G1,90)
    m=Mo('FPGA');k.bga(m,*P(706,456),23,'fpga',.93);m.done();ic=k.ic
    ic('SDRAM',*P(733,663),22.2,10.16,1.1,'tb',27,.8,(0,11.76),.34,lab='sdram',labs=(20.5,6.2));ic('USB_IC',*P(478,386),7,7,1.4,'lrtb',8,.8,9,.36,lab='usb',labs=(5.6,5.0),dot=(1,-1));ic('U3',*P(571,385),3.0,3.9,1.1,'tb',4,.65,(0,5.6),.28);ic('D1',*P(520,309),2.0,1.4,.9,'lr',3,.5,(3.0,0),.25)
    for n,a,b in (('REG1',456,461),('REG2',300,451),('REG3',455,551)): k.lga(n,*P(a,b),3.2,3.2,.9,4,4,.65)
    m=Mo('Power');k.bobin(m,*P(358,458),4.0,2.0,None,'Black');k.bobin(m,*P(513,468),4.0,2.0,None,'Black')
    for a,b in ((358,458),(513,468)): x,y=P(a,b);k.cyl(m,x,y,T0+2.1,1.5,1.45,.05,'Chip',20)
    x,y=P(338,490);k.tant(m,x,y,7.3,4.3,2.8);k.label(m,'t33',x+.6,y,T0+2.915,3.4,2.5);k.tant(m,*P(498,493),3.5,2.8,1.9)
    for a,b in ((388,297),(388,319)): k.sod(m,*P(a,b)) if False else k.tant(m,*P(a,b),5.0,2.7,2.2,False,'Chip',False)
    k.redbutton(m,*M(975,267));m.done()
    m=Mo('Passives')
    for t,a,b in SM: k.passive(m,t,*P(a,b),False)
    for a,b in RN: k.rnet(m,*P(a,b),w=2.0,p=.5,h=1.5)
    for a,b in RNV: k.rnet(m,*P(a,b),True)
    for a,b in SOT: k.sot23(m,*P(a,b))
    for a,b in SOTV: k.sot6(m,*P(a,b),90,n=(2,1),w=2.0,l=1.25)
    k.sot23(m,*P(327,372),90);k.sot23(m,*P(368,374))
    for a,b in RR: x,y=P(a,b);k.box(m,x,y,T0+.05,4.2,1.9,.5,'Black');[k.box(m,x+s*1.95,y,T0,.6,1.95,.6,'Tin') for s in (-1,1)];k.label(m,'r000',x,y,T0+.56,2.2,1.1)
    x,y=P(586,331);k.osc(m,x,y,7,5);k.label(m,'osc',x,y,T0+1.515,5.0,2.7);m.done()
    m=Mo('LEDs')
    for x,y in LR: k.led(m,x,y,True)
    for a,b in LEDS: k.led(m,*P(a,b),True)
    m.done();m=Mo('Switches')
    for x,y in SW: k.slide(m,x,y)
    x,y=P(279,632);k.slide(m,x,y);k.box(m,x,y-1.35,T0+2.2,2.0,2.2,4.6,'Black',bev=.2);m.done()
    m=Mo('Keys')
    for x,y in KEY: k.tact6(m,x,y)
    k.tact(m,*P(949,785),0,s=3.6,span=5.6,legs=1.1,cap='Black',r=.9,h=1.5);m.done()
    m=Mo('HEX')
    for x,y in HEX: k.hane_de2(m,x,y,7.6,13.0)
    m.done()
    if globals().get('PLEKSI'):
        m=Mo('Levers')
        for x,y in SW: k.box(m,x,y+1.35,T0+2.2,2.0,2.2,4.6,'Black',bev=.2)
        m.done();m=Mo('KeyCaps')
        for x,y in KEY: k.cyl(m,x,y,T0+3.1,1.75,1.7,1.6,'Black',28)
        m.done();m=Mo('Pleksi');a,b=P(863,0)[0],P(0,737)[1];r=[(-3.5,-3.5),(W+1,-3.5),(W+1,P(0,262)[1]),(a,P(0,262)[1]),(a,b),(-3.5,b),(-3.5,24.5),(2,24.5),(5.5,23.6),(8.2,20.6),(8.2,16),(5.5,13),(2,12.2),(-3.5,12.2)];k.pleksi_poli(m,r,T0+15.05,MH[:4]);m.done()
    # alt yuz
    m=Mo('Alt');r=__import__('random').Random(2);k.caps_under(m,*P(706,456),23,42)
    for x in (135,168): [k.sot23(m,*M(x,300+22*i),90) if False else None for i in range(0)]
    for i in range(18):
        for x in (135,168,288,320): xx,yy=M(x+(6 if i%2 else -6),302+20.4*i);k.box(m,xx,yy,-T0+.0-1.1 if False else -1.05,1.35,2.9,1.05,'Chip',bev=.08);[k.box(m,xx+s*.95,yy+v,-.35,.7,.45,.35,'Tin') for s,v in ((-1,-.95),(-1,.95),(1,0))]
    for t,a,c in [('Cv',417,312),('Cv',435,312),('Ch',212,173),('Ch',212,187),('cv',457,638),('cv',500,638),('cv',461,697),('cv',494,697),('ch',285,785),('ch',348,787),('ch',412,785),('ch',475,785),('Cv',516,670),('Cv',532,670),('cv',373,690),('rv',399,722),('ch',430,765),('rh',376,451),('ch',592,400),('ch',592,414),('ch',592,428),('rh',592,439),('ch',592,478),('cv',831,357),('rh',891,360),('rh',912,360),('rh',864,378),('rv',885,311),('rv',397,532),('rv',413,532),('ch',700,555),('rh',588,499)]+[('rv',462+9*i,314) for i in range(8)]+[('rv',421+9*i,668) for i in range(4)]+[('rv',a,725) for a in (866,877,905,917)]: k.passive(m,t,*M(a,c),True)
    m.done();ic('EPM570',*M(762,335),14,14,1.4,'lrtb',25,.5,16,.24,lab='epm',labs=(10,10),bott=True);ic('EPCS64',*M(647,535),7.5,10.3,2.3,'lr',8,1.27,(10.3,0),.42,lab='epcs',labs=(5.6,3.6),bott=True);k.lga('U8',*M(437,741),3.6,3.6,.9,4,4,.65,bott=True)
    m=Mo('Solder');pts=[M(x,314+19.68*i) for x in (240,260,83,104) for i in range(20)]+[(x+(i-2)*1.27,y+s*5.0) for x,y in HEX for i in range(5) for s in (-1,1)]+[(x,y+(i-1)*2.5) for x,y in SW for i in range(3)]+[(P(279,0)[0],P(0,632)[1]+(i-1)*2.5) for i in range(3)]
    pts+=[M(x,y) for x,y in ((568,173),(548,173),(531,173),(514,173),(495,173),(576,193),(556,193),(537,193),(518,193),(499,193),(566,212),(547,212),(530,212),(513,212),(497,212),(722,199),(742,199),(722,215),(742,215),(299,172),(320,172),(349,172),(299,190),(320,190),(349,190),(962,243),(982,243),(1002,243),(962,291),(982,291),(1002,291))]
    for p in pts: k.solder(m,*p,.75)
    for a in (437,630): k.solder(m,*M(a,193),2.3)
    for a,b in ((682,180),(780,180),(269,146),(378,146),(326,143),(915,160),(915,207),(950,185)): k.solder(m,*M(a,b),1.4)
    m.done();return k.finish()
if __name__=='__main__': resim()
elif globals().get('MODEL'): model()
