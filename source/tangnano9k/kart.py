# Sipeed Tang Nano 9K (Gowin GW1NR-LV9QN88PC6/I5). Yerlesim, iki yuzun tanitim fotografindan okundu; olcu 2,54 mm bacak araligindan.
import sys,os
DIR=globals().get('DIR') or os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,os.path.dirname(DIR))
W,H=69.8,25.8;AD='TANGNANO9K'
A=lambda x,y:((x-120)/44.92,(y-62)/44.92)
B=lambda x,y:((x+1400)/44.92,(y-62)/44.92)
HOL=[(A(225,0)[0]+2.54*i,A(0,y)[1]) for y in (130,1155) for i in range(24)]
MH=[B(1625,167),B(1628,1105)];BTN=[A(270,277),A(268,1010)];LED=[A(965,y) for y in (491,562,628,697,767,832)]
SM=[(('a' if y in(250,353,622,922,973,1020) else 'q')+'h',A(503,y)) for y in (210,250,298,353,402,457,522,574,622,680,728,778,830,878,922,973,1020)]
g=lambda f,k,l:[(k,f(*p)) for p in l]
SM+=g(A,'ch',((615,212),(615,380),(615,440),(613,590),(525,1073)))+g(A,'cv',[(x,275) for x in (1093,1163,1230,1300,1461,1617,1688)]+[(x,1037) for x in (1146,1216,1444,1515)])
SM+=g(A,'qh',((748,235),(1170,363),(1262,363),(1040,428),(750,575),(840,530),(840,575),(840,625),(875,893)))+g(A,'ah',((748,278),(950,428),(750,530),(748,622),(875,948),(875,995),(875,1040),(875,1085)))
SM+=g(A,'qv',[(x,253) for x in (813,858,951,1402)]+[(x,685) for x in (577,683,750,813)]+[(762,1060)])+g(A,'av',[(x,253) for x in (906,996,1355,1516,1560)]+[(628,685),(866,685),(616,1060),(667,1060),(712,1060),(807,1060)])
SM+=g(B,'cv',((98,275),(168,275)))+g(B,'ch',((258,490),(258,560),(538,638),(840,418),(975,418)))+g(B,'av',((38,253),(225,250),(215,402),(162,540),(363,480),(412,480),(412,585),(412,650)))+g(B,'qv',((268,250),(225,320),(268,320),(162,402),(268,402),(162,685),(412,730),(640,270),(705,270),(640,390),(705,385),(630,630)))
SM+=g(B,'ah',[(1108,463+44.6*i) for i in range(8)]+[(588,737),(1225,888),(1225,937)])+g(B,'qh',((500,737),(1225,420),(1225,735),(1225,785),(1225,835)))
SM=[(k,)+p for k,p in SM]
ATL={'fpga':(0,0,400,400),'fl':(410,0,710,250),'bl':(720,0,920,200),'osc':(410,260,610,400)}
def resim():
    import yuz as y
    from yuz import T,R,RC,bundle,vias,gold
    C=y.C;C.base='#17191f';C.p1='#1a1d24';C.p2='#14161b';C.p3='#1d2028';C.tr='#242832';C.via='#383e4b';C.vh='#0a0b0e';C.pad='#0f1014';C.ink='#eceef0'
    S=36;o=y.head(W,H,S)+y.pour(5,26,W,H,.5)
    o+=bundle(9,[B(900,430),B(935,540),B(935,690),B(1040,800)],[(.13,.13),(.13,0),(.13,0),(.13,0)],.09)+bundle(8,[B(1090,470),B(1000,560),B(720,560)],[(0,.99),(0,.4),(0,.33)],.09)+bundle(16,[A(1560,450),A(1640,520),B(260,700)],[(0,.4),(0,.3),(.4,0)],.08)
    o+=bundle(30,[A(1130,900),A(1130,1000),A(1130,1150)],[(.33,0),(.4,0),(.9,0)],.07)+bundle(14,[A(800,860),A(1000,860),A(1100,700)],[(0,.2),(0,.2),(0,.3)],.08)+vias(120,6,5,60,21);o+=y.smd(SM).replace('stroke="#eceef0"','stroke="none"')
    F="'DejaVu Sans',Arial,sans-serif"
    G=T('TANG NANO',*A(1335,940),1.05,w=800,fam=F)+T('9K',*A(1330,1037),1.75,w=800,fam=F)+T('S1',*A(433,283),.95,r=-90)+T('S2',*A(436,1013),.95,r=-90)+T('8',*B(692,560),.7,r=-90)+T('40',*B(125,828),.8)+T('1',*B(1110,826),.7)+T('FPGA',*A(1612,620),1.4,r=-90,w=800,fam=F)
    o+=G
    for i,p in enumerate(HOL): o+=gold(*p,1.72,sq=i in (0,24))
    for p in MH: o+=f'<circle cx="{p[0]:.2f}" cy="{p[1]:.2f}" r="1.92" fill="#d8a93c"/>'
    for p in ((560,788),(1073,470),(877,322)): a=A(*p);o+=f'<circle cx="{a[0]:.2f}" cy="{a[1]:.2f}" r=".2" fill="{C.ink}"/>'
    for p in ((850,213),(355,582),(605,428)): a=B(*p);o+=f'<circle cx="{a[0]:.2f}" cy="{a[1]:.2f}" r=".24" fill="{C.ink}"/>'
    open(DIR+'/top.svg','w').write(o+'</svg>')
    # alt yuz: foto (105..882, 405..695), 11,2 px/mm
    b=lambda a,c:((a-105)/11.13,(c-405)/11.24);S=30;d=y.head(W,H,S)+y.pour(9,24,W,H,.5)+bundle(12,[b(220,440),b(260,480),b(620,490)],[(1.3,0),(.8,.3),(0,.35)],.09)+bundle(12,[b(300,660),b(330,620),b(600,600)],[(1.3,0),(.8,-.3),(0,-.3)],.09)+vias(150,6,5,62,21)
    d+=T('TANG NANO',*b(332,550),3.6,w=800,fam=F,sx=.95)+T('9K',*b(567,550),3.4,w=800,fam=F,sx=.95)
    x0,y0=b(514,511);x1,y1=b(622,587)
    for sx,sy,a,c in ((1,1,x0,y0),(-1,1,x1,y0),(1,-1,x0,y1),(-1,-1,x1,y1)): d+=f'<path d="M{a+sx*2.2:.2f} {c:.2f} H{a:.2f} V{c+sy*2.0:.2f}" fill="none" stroke="{C.ink}" stroke-width=".42"/>'
    U='3V3 GND 32 31 49 48 5V 70 71 72 73 74 75 76 77 79 80 81 82 83 84 85 86 63'.split();D='69 68 57 56 55 54 53 51 42 41 35 40 34 33 30 29 28 27 26 25 39 36 37 38'.split()
    for i in range(24): x=W-HOL[23-i][0];d+=T(U[i],x,HOL[0][1]+2.4,.95,r=90)+T(D[i],x,HOL[24][1]-2.4,.95,r=90)
    d+=R(W-HOL[23][0]-1.2,.35,60.9,2.3,.12)+R(W-HOL[23][0]-1.2,H-2.65,60.9,2.3,.12)+T('3672',*b(714,500),.9,r=90)
    for i,p in enumerate(HOL): d+=gold(W-p[0],p[1],1.72,sq=i in (0,24))
    for p in MH: d+=f'<circle cx="{W-p[0]:.2f}" cy="{p[1]:.2f}" r="1.92" fill="#d8a93c"/>'
    for a in ((373,632),(402,632),(488,632)): q=b(*a);d+=f'<circle cx="{q[0]:.2f}" cy="{q[1]:.2f}" r=".5" fill="#b9bdc2"/>'
    for a in ((118,468),(186,468),(118,632),(186,632)): q=b(*a);d+=f'<rect x="{q[0]-1.3:.2f}" y="{q[1]-.55:.2f}" width="2.6" height="1.1" rx=".55" fill="#d8a93c"/>'
    open(DIR+'/bot.svg','w').write(d+'</svg>')
    open(DIR+'/atlas.svg','w').write(y.atlas(ATL,{'fpga':[('GW1NR-LV9',-70,50),('QN88PC6/I5',-8,44),('8640 LUT4',56,32)],'fl':[('SPI FLASH',-24,40),('32 Mbit',26,34)],'bl':[('BL702',0,40)],'osc':[('27 MHz',0,34)]},plain=[('osc','#cdb277','#3c3420')]))
def model():
    import kart3b as k
    from kart3b import M,T0
    k.init(DIR,AD,W,H,ATL,extra=k.EXTRA);k.mat('Edge','1b1d20',0,.7)
    k.pcb([(x,y,1.35,24) for x,y in MH]+[p+(.5,12) for p in HOL],r=2.4)
    def con(n,f,*a,**kw): m=M(n);f(m,*a,**kw);m.done()
    con('USB_C',k.usb_c,-1.5,A(0,645)[1],0);yh=B(0,620)[1]
    m=M('HDMI');k.hdmi(m,W+4.2,yh,180,L=9.9,ayak_=(6.6,));x0,x1=B(1365,0)[0],B(1490,0)[0];k.bx(m,x0,x1,yh-7.2,yh+7.2,T0,T0+4.6,'Black',bev=.2)
    for i in range(19): v=yh+(i-9)*.5;k.bx(m,B(1290,0)[0],x0+.1,v-.13,v+.13,T0,T0+.25,'Tin')
    m.done();con('MicroSD',k.microsd,-.6,13.3,0,True)
    con('FPC40',k.fpc,*B(625,957),40,.5,0,5.0,2.0);con('FPC8',k.fpc,*B(820,638),8,.5,-90,3.1,1.3,'Chip','Black',1.0)
    k.lga('GW1NR9',*A(1328,658),10,10,.85,22,22,.4,lab='fpga');k.lga('BL702',*A(688,878),4.2,4.2,.8,8,8,.45,lab='bl');k.lga('IC2',*A(803,410),3,3,.8,5,5,.5);k.lga('ESD1',*B(1222,505),1.0,2.4,.55,0,5,.5);k.lga('ESD2',*B(1222,650),1.0,2.4,.55,0,5,.5)
    m=M('Flash');x,y=B(455,312);k.box(m,x,y,T0+.03,6,5,.75,'Chip',bev=.05);k.label(m,'fl',x,y,T0+.795,5,4.2,turn=2)
    for i in range(4):
        for s in (-1,1): k.box(m,x+s*3.0,y+(i-1.5)*1.27,T0,.6,.42,.25,'Tin')
    m.done()
    m=M('Parts');k.sot23(m,*B(522,512),180);k.sot23(m,*B(797,310));x,y=B(985,295);k.box(m,x,y,T0,3.7,3.3,.35,'Tin');k.box(m,x,y,T0+.1,3.0,2.9,1.6,'Tant',bev=.35)
    k.sod(m,*B(1122,310),3.2,1.55,1.0,True);k.sod(m,*B(640,505),1.7,1.05,.8,True)
    for p in ((627,288),(627,512),(980,340)): k.sod(m,*A(*p),2.4,1.6,1.0)
    x,y=A(978,935);k.osc(m,x,y,2.2,1.8,90);x,y=B(288,672);k.osc(m,x,y,3.3,2.7);k.label(m,'osc',x,y,T0+1.51,2.2,1.5);m.done()
    m=M('Buttons')
    for p in BTN: k.tactmini(m,*p)
    m.done();m=M('LEDs')
    for p in LED+[A(975,1045)]: k.led(m,*p,k=.74)
    m.done();m=M('Passives')
    for t,x,y in SM: k.passive(m,t,x,y,False)
    b=lambda a,c:(W-(a-105)/11.13,(c-405)/11.24)
    for a in ((668,497),(692,497),(662,520),(686,520),(662,545),(662,572),(685,590),(662,595),(662,615),(690,612)): k.passive(m,'qh',*b(*a),True)
    k.passive(m,'ch',*b(686,550),True)
    for i in range(8):
        for q in (0,1): k.passive(m,'qh',*b(149+q*9,511+i*11),True)
    m.done()
    return k.finish()
if __name__=='__main__': resim()
elif globals().get('MODEL'): model()
