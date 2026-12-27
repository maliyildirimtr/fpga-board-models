# Digilent Genesys 2 (Kintex-7 XC7K325T-2FFG900C). Yerlesim, Reference Manual'daki ust ve perspektif fotograflardan okundu.
import sys,os
DIR=globals().get('DIR') or os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,os.path.dirname(DIR))
W,H=169.3,144.3;AD='GENESYS2'
def P(x,y): return ((x-13)/5.51,(y-21)/5.51)
def F(x,y): return ((x-122)/9.56,(y-180)/9.56)          # kilavuzdaki ust fotograf (3x buyutulmus)
def L(*l): return [P(*p) for p in l]
SW=[P(685-45.85*i,773) for i in range(8)];LD=[P(685-45.85*i,720) for i in range(8)]
BTN={'U':(P(788,649),0),'C':(P(788,714),0),'D':(P(788,778),0),'L':(P(731,714),90),'R':(P(845,714),90)}
PROG,RST=P(306,487),P(362,487)
MH=L((34,41),(925,41),(34,795),(925,795));FMC=L((915,249),(915,589))
X_=lambda v:P(v,0)[0];Y_=lambda v:P(0,v)[1]
PM=[('JD',-3.7,Y_(610),0),('JC',-3.7,Y_(734.5),0),('JB',X_(161),H+3.9,-90),('JA',X_(286),H+3.9,-90),('XADC',W+3.9,Y_(714),180)]
J16=[P(335,328-14*i) for i in range(6)];J19=[P(301+14*i,547) for i in range(6)];JS=L((220,480),(220,494),(748,580),(761.5,580))
TP=L((292,612),(166,637),(292,725),(97,783),(413,613),(801,249),(743,291),(682,309))
BOB=[(P(233,614),'2r2'),(P(233,725),'2r2'),(P(133,640),'r47'),(P(342,613),'r47')]
X=[(269,596),(269,626),(269,710),(269,740),(373,641),(432,602),(432,625),(493,544),(451,343),(451,480),(451,496),(688,367),(688,462),(688,479),(688,496),(785,240),(787,300),(460,102),(512,102)]
SM=[('Xv' if a in(785,) else 'Xh',)+P(a,b) for a,b in X]
SM+=[('ch',)+P(x,214+11*i) for x in (431.5,493,530.5,593) for i in range(7)]+[('cv',)+P(x,y) for x in (450,474,549,573) for y in (197,293)]
SM+=[('rv',)+P(210+5.6*i,263) for i in range(10)]+[('rh',)+P(x,289+6*i) for x in (276,286) for i in range(8)]+[('rh',)+P(211,382+6*i) for i in range(5)]+[('rh',)+P(x,443+6*i) for x in (202,211) for i in range(3)]
SM+=[('rh',)+P(x,656+6*i) for x in (258,267) for i in range(8)]+[('rv',)+P(142+7*i,433) for i in range(5)]+[('cv',)+P(84,502+8*i) for i in range(4)]+[('cv',)+P(66,y) for y in (505,527)]+[('ch',)+P(x,y) for x in (100,125) for y in (483,549)]
SM+=[('ch',)+P(*p) for p in ((199,130),(199,140),(236,126),(236,138),(208,299),(206,285),(117,299),(237,337),(262,335),(451,378),(451,390),(451,402),(180,128),(185,140),(613,130),(617,140),(610,170),(92,660),(92,672),(112,690),(130,688),(352,695),(384,712),(566,546),(574,552),(566,566),(745,152),(752,146),(776,150),(812,146),(822,148),(735,160))]
SM+=[('rv',)+P(842+7*i,y) for i in range(3) for y in (170,184,200)]+[('rh',)+P(180,126+6*i) for i in range(4)]+[('cv',)+P(x,109) for x in (665,674,683)]+[('Ch',)+P(*p) for p in ((700,276),(715,300),(760,282),(56,205),(68,212),(84,167))]
LEDS=[P(98,220),P(125,220),P(259,220),P(296,220),P(259,108),P(260,547)]
ATL={'ram':(0,0,300,400),'pic':(310,0,510,200),'ftdi':(520,0,720,200),'um':(730,0,1020,180),'r47':(310,210,510,310),'2r2':(520,210,720,310),'rq':(730,210,930,310),'aud':(310,320,470,480),'phy':(480,320,640,480),'reg':(650,320,810,480)}
def pads():
    from math import cos,sin,radians
    o={}
    for n,x,y,a in PM:
        c,s=round(cos(radians(a))),round(sin(radians(a)));o[n]=[(x+c*u-s*v,y+s*u+c*v) for i in range(6) for r in (0,1) for u,v in [(11.5+2.54*r,(i-2.5)*2.54)]]
    return o
def resim():
    import yuz as y
    from yuz import T,BT,R,RC,bundle,vias,gold,fid,pmodcizgi
    C=y.C;C.base='#15171b';C.p1='#191c20';C.p2='#121417';C.p3='#1c1f24';C.tr='#22262c';C.via='#3b4048';C.vh='#08090b';C.pad='#0d0e11';C.ink='#e9ebec'
    S=17;o=y.head(W,H,S)+y.pour(5,70,W,H);PD=pads()
    f=lambda a,b:(a/5.51,b/5.51)
    o+=bundle(26,L((470,300),(490,340),(520,380)),[f(4,0),f(4,0),f(3,0)],.13)+bundle(26,L((572,300),(560,340),(560,380)),[f(4,0),f(3.4,0),f(2,0)],.13)+bundle(30,L((680,390),(760,400),(870,300)),[f(0,2),f(0,3),f(0,8)],.14)
    o+=bundle(14,L((290,310),(400,360),(470,390)),[f(0,3),f(0,3),f(0,3)],.14)+bundle(20,L((364,740),(450,650),(530,500)),[f(17,0),f(6,0),f(3,0)],.13)+bundle(18,L((230,420),(380,440),(470,440)),[f(0,3),f(0,2),f(0,2)],.13)
    o+=vias(420,14,14,150,130);o+=y.smd(SM)
    b=lambda s,a,c,h=1.35,**k:BT(s,*P(a,c),h,**k);t=lambda s,a,c,h=1.05,**k:T(s,*P(a,c),h,w=500,**k)
    G=BT('GENESYS 2',*P(340,418),3.0,sx=1.05,pad=.9)
    for s,a,c in (('VGA',480,81),('HP OUT',742,96),('LINE OUT',792,96),('MIC IN',840,96),('LINE IN',886,96),('SD MICRO',915,184),('USB UART',36,190),('USB HID',38,234),('USB OTG',38,247),('ETHERNET',44,458),('USB JTAG',38,547),('PMOD',31,672),('XADC',896,765)): G+=b(s,a,c)
    for s,a,c in (('POWER',110,45),('ON',123,34),('OFF',123,89),('HDMI RX',269,48),('HDMI TX',385,48),('DP RX',576,42),('DP TX',643,42)): G+=b(s,a,c,r=-90)
    for s,a,c,h in (('CONFIG',276,190,1.7),('FAN',633,234,1.7),('POWER',228,509,1.6),('MONITOR',228,521,1.6),('Kintex-7 FPGA board',340,382,1.9),('12V',40,70,1.4),('TACHO',633,276,1.1),('-',640,247,1.8),('+',640,261,1.8)): G+=t(s,a,c,h)
    for s,a,c in (('J5',262,86),('J4',378,86),('IC3',236,148),('LD8',268,116),('RX',98,232),('TX',125,232),('LD2',98,208),('LD3',125,208),('BUSY',259,232),('DONE',296,232),('LD1',259,208),('LD4',296,208),('J16',335,247),('MCLR',353,328),('3V3',350,314),('GND',350,300),('PGD',350,286),('PGC',350,272),('IC15',204,312),('IC14',146,340),('C124',243,346),('CVBUS',137,261),('HID',140,278),('LINK ACT',114,466),('IC13',150,414),('SCL',236,480),('SDA',236,494),('PROG',306,518),('RESET',362,518),('(R19)',362,527),('BTN2',306,456),('BTN1',362,456),('PGOOD',240,547),('LD15',271,547),('J19',386,547),('IC27',560,297),('IC26',462,297),('IC12',735,130),('IC33',697,205),('C332',716,270),('IC34',760,270),('DISP1',505,582),('JP6 VADJ',836,240),('L6',233,590),('L5',342,589),('L4',133,616),('L8',233,750),('IC45',192,630),('IC42',192,728),('IC46',312,650),('R384',378,560),('JXADC',870,768),('GND',110,783),('JP3',874,135),('IC38',595,132),('IC32',481,113),('IC5',613,110),('IC37',679,110),('USB',214,203),('SD',228,203)): G+=t(s,a,c)
    for s,a,c in (('QSPI',318,212),('JTAG',333,212),('USB/SD',348,216),('TMS',301,563),('TDI',315,563),('TDO',329,563),('TCK',343,563),('GND',357,563),('3V3',371,563)): G+=t(s,a,c,r=-90)
    for i,(a,c) in enumerate((('---','1V2'),('1-2','1V8'),('3-4','2V5'),('5-6','3V3'))): G+=t(a,827,250+9*i,1.0)+t(c,846,250+9*i,1.0)
    o2=R(*P(817,235),7.2,8.0,.13)+f'<path d="M{P(836,0)[0]:.2f} {P(0,244)[1]:.2f} v6.3" stroke="{C.ink}" stroke-width=".13"/>'
    SP='G19 G25 H24 K19 N19 P19 P26 P27'.split();LP='T28 V19 U30 U29 V20 V26 W24 W23'.split()
    for i in range(8): x=SW[i][0];G+=T(f'SW{i} ({SP[i]})',x,P(0,735)[1],1.0,w=500,sx=.74)+T(f'LD{i}',x-1.6,LD[i][1],1.0,r=-90,w=500)+T(f'({LP[i]})',x+1.7,LD[i][1],.9,r=-90,w=500,sx=.74)
    for s,a,c in (('BTNU (B19)',788,670),('BTNC (E18)',788,735),('BTND (M19)',788,799),('BTNL (M20)',731,745),('BTNR (C19)',845,745)): G+=t(s,a,c,1.1)
    for i,s in enumerate(('AD0','AD1','AD8','AD9','GND','VADJ')): G+=t(s,872,679+14*i,1.0)
    for a,c in ((87,575),(87,699)): G+=t('3V3',a,c)+t('GND',a+1,c+14)
    for a in (126,251): G+=t('3V3',a,745,r=-90)+t('GND',a+14,745,r=-90)
    for s,a,c in (('JD',62,655),('JC',62,780),('JB',212,775),('JA',337,775)): G+=t(s,a,c)
    o+=G+o2
    for n,p in PD.items():
        if n in ('JB','JA'):
            cx,cy=sum(q[0] for q in p)/12,sum(q[1] for q in p)/12;q=[(cx+(b_-cy),cy+(a-cx)) for a,b_ in p];o+=f'<g transform="translate({cx+cy:.3f} {cy-cx:.3f}) rotate(90)">'.replace('translate','translate')+pmodcizgi(q)+'</g>' if 0 else RC(cx,cy,15.4,5.4)
        else: o+=pmodcizgi(p)
        for a,c in p: o+=gold(a,c,1.7)
    for l,sqi in ((J16,0),(J19,0)):
        for i,p in enumerate(l): o+=gold(*p,1.75,sq=i==sqi)
    o+=RC(*P(335,293),2.7,15.6)+RC(*P(336,547),15.6,2.7)+RC(*P(220,487),2.7,5.3)+RC(*P(754.7,580),5.3,2.7)
    for p in JS+TP: o+=gold(*p,1.7)
    for x,yy in SW: o+=RC(x,yy,6.2,12.6)
    for (x,yy),a in list(BTN.values())+[(PROG,0),(RST,0)]: o+=RC(x,yy,6,6)
    for a,c,w_,h_ in ((79,58,9.4,13.6),(150,58,6.4,12.6),(221,52,15.4,13),(335,52,15.4,13),(481,50,31,12),(613,42,8.8,10),(681,42,8.8,10),(816,48,34,14.8),(59,296,16.6,14.2),(72,405,21.6,16.4),(65,130,8.8,8.8),(125,130,8.8,8.8),(442,136,8,8),(520,136,8,8),(462,245,11.4,14.6),(561,245,11.4,14.6),(240,302,9.8,9.8),(112,516,9.8,9.8),(173,356,8.4,5.6),(173,407,6.6,6.6),(214,127,6.4,6.4),(732,224,15.4,9.8),(666,262,8,8),(570,420,38,33),(571,621,30.6,12),(233,614,8,8),(233,725,8,8),(133,640,8,8),(342,613,8,8),(234,670,6.4,6.4),(342,662,7.4,5.4)): o+=RC(*P(a,c),w_,h_)
    o+=R(*P(815,234),23.8,67)
    for p in MH: o+=f'<circle cx="{p[0]:.2f}" cy="{p[1]:.2f}" r="3.6" fill="#c9a44a"/>'
    for p in FMC: o+=f'<circle cx="{p[0]:.2f}" cy="{p[1]:.2f}" r="3.1" fill="#cfa13c"/>'
    for a,c in ((70,20),(8,137),(160,6)): o+=fid(a,c)
    open(DIR+'/top.svg','w').write(o+'</svg>')
    S=12;M=lambda a,c:(W-P(a,c)[0],P(a,c)[1]);q=y.head(W,H,S)+y.pour(9,80,W,H)
    q+=bundle(40,[M(880,280),M(700,380),M(600,400)],[(0,1.1),(0,.4),(0,.2)],.14)+bundle(26,[M(60,560),M(300,470),M(500,440)],[(0,1.4),(0,.6),(0,.2)],.14)
    q+=vias(620,12,12,158,132)+T('GENESYS 2',W/2,126,4,w=800,fam="'DejaVu Sans',Arial,sans-serif",sx=1)+T('USB UART',W-14,30.7,1.4)+T('USB OTG',W-14,50,1.4)+T('SD MICRO',14,29.6,1.4)
    for p in PD.values():
        for a,c in p: q+=gold(W-a,c,1.7)
    for p in J16+J19+JS+TP: q+=gold(W-p[0],p[1],1.7)
    for p in MH: q+=f'<circle cx="{W-p[0]:.2f}" cy="{p[1]:.2f}" r="3.6" fill="#c9a44a"/>'
    open(DIR+'/bot.svg','w').write(q+'</svg>')
    gri=[(k,'#b9bcc0','#3a3d42') for k in ('r47','2r2')]+[('rq','#3a3d42','#8b8f95')]
    a=y.atlas(ATL,{'ram':[('DDR3',-60,56),('4Gb x16',10,40),('1800 MT/s',60,32)],'pic':[('PIC24FJ128',-10,30),('USB HID',26,24)],'ftdi':[('FT2232HQ',-10,32),('USB JTAG',26,24)],'um':[('LTM4620',-20,44),('POWER uMODULE',28,24)],'r47':[('R47',0,72)],'2r2':[('2R2',0,72)],'rq':[('1R0',0,72)],'aud':[('ADAU1761',0,26)],'phy':[('RTL8211E',0,26)],'reg':[('PWR',0,40)]},plain=gri)
    open(DIR+'/atlas.svg','w').write(a)
def model():
    import kart3b as k
    from kart3b import M,T0
    k.init(DIR,AD,W,H,ATL,extra=k.EXTRA);PD=pads()
    k.pcb([(x,y,1.6,24) for x,y in MH]+[(x,y,1.5,20) for x,y in FMC]+[p+(.5,10) for v in PD.values() for p in v]+[p+(.5,10) for p in J16+J19+JS]+[p+(.45,10) for p in TP])
    m=M('Standoffs')
    for x,y in MH: k.standoff(m,x,y,9,'Beyaz')
    m.done()
    def con(n,f,*a,**kw): m=M(n);f(m,*a,**kw);m.done()
    for n,x,y,a in PM: con('Pmod_'+n,k.pmod,x,y,a)
    con('DC_Jack',k.dcjack,X_(79),-.4,90);con('HDMI_RX',k.hdmi,X_(221),-.7,90,L=12.6);con('HDMI_TX',k.hdmi,X_(335),-.7,90,L=12.6);con('VGA',k.vga15,X_(481),-6.2,-90,col='VgaMavi')
    con('DP_RX',k.minidp,X_(613),-5.4,90);con('DP_TX',k.minidp,X_(681),-5.4,90)
    for n,x,c in (('HP',742,'Black'),('LineOut',789.5,'AudGreen'),('Mic',837.5,'AudPink'),('LineIn',885.5,'AudBlue')): con('Audio_'+n,k.audio,X_(x),-4.4,90,c)
    con('USB_Dual',k.usb_a2,-.6,Y_(296),0);con('Ethernet',k.rj45,-.4,Y_(405),0);con('USB_JTAG',k.usb_micro,-.9,Y_(516),0);con('USB_UART',k.usb_micro,-.9,Y_(189),0,True);con('USB_OTG',k.usb_micro,-.9,Y_(296),0,True);con('MicroSD',k.microsd,W+.6,Y_(184),180,True)
    m=M('Fan');k.fanli(m,*P(570,420));m.done();m=M('FMC');k.fmc(m,*P(906,418));m.done();m=M('OLED');k.oled(m,*P(571,621));m.done();m=M('FanPlug');k.fanfis(m,*P(666,262),90);m.done()
    m=M('DDR3');k.csbga(m,*P(462,245),10,13.8,'ram',1.2);k.csbga(m,*P(561,245),10,13.8,'ram',1.2);m.done()
    m=M('uModule');x,y=P(732,224);k.box(m,x,y,T0+.6,15,9.2,3.9,'Chip',bev=.12,open_bottom=False);k.label(m,'um',x,y,T0+4.52,12.5,7.4);m.done()
    k.lga('PIC24',*P(240,302),9,9,.85,16,16,.5,lab='pic');k.lga('FT2232',*P(112,516),9,9,.85,16,16,.5,lab='ftdi');k.lga('PHY',*P(173,407),6,6,.85,12,12,.4,lab='phy');k.lga('Codec',*F(1471,395),5,5,.8,8,8,.5,lab='aud');k.lga('HDMI_Buf',*P(214,127),6,6,.85,10,10,.5);k.lga('FT232R',*P(64,190),5,5,.85,8,8,.5);k.lga('LTC',*P(234,670),6,6,.8,10,10,.45,lab='reg');k.lga('Reg1',*P(105,668),5,5,.8,8,8,.45);k.lga('Reg2',*P(365,697),4.4,4.4,.8,7,7,.45);k.lga('Reg3',*P(481,136),3.4,6.4,.8,4,9,.5)
    k.ic('FET',*P(342,662),6.2,5,1.1,'lr',4,1.27,(7.6,0),.5);k.ic('SO8a',*P(192,648),4.9,3.9,1.5,'tb',4,1.27,(0,6),.42);k.ic('SO8b',*P(192,706),4.9,3.9,1.5,'tb',4,1.27,(0,6),.42);k.ic('IC17',*P(183,515),4.4,5,1.0,'lr',8,.65,(6.4,0),.26);k.ic('DPa',*P(613,93),6.2,3.2,1.0,'tb',10,.6,(0,4.8),.24);k.ic('DPb',*P(679,93),6.2,3.2,1.0,'tb',10,.6,(0,4.8),.24)
    m=M('Power')
    for (x,y),l in BOB: k.bobin(m,x,y,7.2,4,l,turn=2)
    for a in (442,520): k.bobin(m,*P(a,136),7.4,4.6,'rq','Tant',turn=1)
    k.elko(m,*P(65,130),8,10,0);k.elko(m,*P(125,130),8,10,0);k.tant(m,*F(1391,610),7.3,4.3,2.9,False,'TantSari');k.tant(m,*F(988,1107),3.5,2.8,1.9,True,'TantSari');k.osc(m,*P(173,356),8,5);x,y=P(378,575);k.box(m,x,y,T0,6.4,3.2,.7,'Tin');k.box(m,x,y,T0+.02,3.2,3.25,.85,'Res');m.done()
    m=M('Switches')
    for x,y in SW: k.slideb(m,x,y)
    k.slideb(m,*P(150,58),5.6,11.6,knob=-1);m.done()
    m=M('Buttons')
    for (x,y),a in BTN.values(): k.tact(m,x,y,a,s=5.9,span=10,legs=1.9)
    k.tact(m,*PROG,90,s=5.9,span=10,legs=1.9,cap='CapRed',r=1.7,plate='Steel');k.tact(m,*RST,90,s=5.9,span=10,legs=1.9,r=1.7);m.done()
    m=M('Jumpers');k.header(m,*P(220,190),3,shunt=1);k.header(m,*P(336,190),4,shunt=0);k.header(m,*P(161,261),2,shunt=0);k.header(m,*P(161,278),2,shunt=0);k.header(m,*P(852,135),2);k.header(m,*P(818,218),2,rows=2);k.header(m,*P(818,197),2,shunt=0);k.header(m,*P(897,650),3,rows=2);m.done()
    m=M('LEDs')
    for x,y in LD+LEDS: k.led(m,x,y,True)
    k.led(m,*P(104,454));k.led(m,*P(124,454));m.done()
    m=M('Passives')
    for t,x,y in SM: k.passive(m,t,x,y,False)
    k.sot23(m,*P(735,175));k.caps_under(m,*P(570,420),30,80);m.done()
    k.ic('Flash',W-P(420,300)[0]*0-100,40,7.9,5.3,1.8,'tb',4,1.27,(0,8),.42,bott=True)
    m=M('Bottom')
    for i in range(40): k.passive(m,('c' if i%3 else 'r')+'v',40+(i%20)*4.2,30+(i//20)*88,True)
    for i in range(10): k.passive(m,'Xh',28+(i%5)*9,104+(i//5)*22,True)
    m.done()
    m=M('Solder');pts=[(x,y+(i-1)*4.0) for x,y in SW+[P(150,58)] for i in range(3)]
    vx=X_(481);pts+=[(vx+(i-2)*2.29+r*.6,6.4+r*2.0) for r in range(3) for i in range(5)]+[(15+r*2.6,Y_(296)+(i-1.5)*2.4) for i in range(4) for r in (0,1)]+[(15+(i%2)*2.54,Y_(405)+(i-3.5)*1.27) for i in range(8)]
    pts+=[(X_(79)+a,b) for a,b in ((0,13.6),(0,7.4),(4.6,10.4))]+[(X_(x)+a,b) for x in (742,789.5,837.5,885.5) for a,b in ((-3,5),(3,5),(0,11))]
    for p in pts: k.solder(m,*p,.75)
    for s in (-1,1): k.solder(m,vx+s*12.5,9.4,2.0);k.solder(m,9,Y_(405)+s*7.8,1.6)
    m.done()
    return k.finish()
if __name__=='__main__': resim()
elif globals().get('MODEL'): model()
