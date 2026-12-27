import random,base64,io
from data import *
random.seed(3)
S=26
def esc(s): return s.replace('&','&amp;')
def T(s,x,y,h=1.25,a='middle',r=0,w=700,o=1,ls=0,fam="'DejaVu Sans Mono','Liberation Mono',monospace",sx=.82):
    return f'<text transform="translate({x:.2f} {y:.2f}) rotate({r}) scale({sx} 1)" font-size="{h*1.32:.2f}" text-anchor="{a}" dominant-baseline="central" font-weight="{w}" font-family="{fam}" letter-spacing="{ls}" opacity="{o}">{esc(s)}</text>'
def R(x,y,w,h,sw=.16,rx=0): return f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="none" stroke="#e9eef2" stroke-width="{sw}" rx="{rx}"/>'
def path(p,sw=.16,c='#1b4a8c'): return f'<path d="M'+' L'.join(f'{x:.2f} {y:.2f}' for x,y in p)+f'" fill="none" stroke="{c}" stroke-width="{sw}" stroke-linejoin="round"/>'
def bundle(n,pts,ds,c='#174584',sw=.15):
    return ''.join(path([(p[0]+d[0]*i,p[1]+d[1]*i) for p,d in zip(pts,ds)],sw,c) for i in range(n))
def vias(n,x0,y0,x1,y1): return ''.join(f'<circle cx="{(x:=random.uniform(x0,x1)):.2f}" cy="{(y:=random.uniform(y0,y1)):.2f}" r=".26" fill="#2a5fa3"/><circle cx="{x:.2f}" cy="{y:.2f}" r=".12" fill="#0a2348"/>' for _ in range(n))
def pour(seed,n):
    r=random.Random(seed);o=''
    for _ in range(n):
        x,y=r.uniform(3,94),r.uniform(3,77);w,h=r.uniform(5,17),r.uniform(3,10);c=r.uniform(.8,2)
        o+=f'<path d="M{x+c} {y} H{x+w} V{y+h-c} L{x+w-c} {y+h} H{x} V{y+c} Z" fill="{r.choice(["#0e3873","#0b2f63","#103c7a"])}" opacity=".75"/>'
    return o
def pad(x,y,d=1.7,hole=1.0,sq=False):
    g='#d8a93c';s=f'<rect x="{x-d/2}" y="{y-d/2}" width="{d}" height="{d}" fill="{g}"/>' if sq else f'<circle cx="{x}" cy="{y}" r="{d/2}" fill="{g}"/>'
    return s
def smd(l):
    o=''
    SZ={'r':(1.6,.8),'c':(1.6,.8),'C':(2.3,1.35),'R':(2.6,1.5),'X':(3.0,2.2),'T':(3.0,2.3),'N':(2.0,1.6),'Y':(5.0,3.0)}
    for k,x,y in l:
        a,b=SZ[k[0]];a+=.75;b+=.45
        if k[1]=='v': a,b=b,a
        rot=f' transform="rotate(45 {x:.2f} {y:.2f})"' if k[1]=='d' else ''
        o+=f'<rect x="{x-a/2:.2f}" y="{y-b/2:.2f}" width="{a:.2f}" height="{b:.2f}" fill="#0a274f" stroke="#dfe6ec" stroke-width=".11"{rot}/>'
    return o
def head(): return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*S}" height="{H*S}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#0c3269"/>'
def top():
    o=head()+pour(1,46)
    o+=bundle(24,[(39,30),(35.5,33.5),(31.5,33.5),(27,35)],[(0,.62),(.3,.3),(0,.3),(-.8,0)])
    o+=bundle(22,[(41,27),(41,23.5),(36,18.5),(26,9.5)],[(.55,0),(.3,.1),(.3,0),(2.2,0)])
    o+=bundle(18,[(63,28),(66,28),(78,17),(82,17)],[(0,.5),(.3,.3),(.32,.32),(0,.55)])
    o+=bundle(26,[(42,50),(42,58),(33,65),(10,65.5)],[(.6,0),(.3,.2),(.3,.1),(1.4,0)])
    o+=bundle(20,[(56,50),(56,60),(62,65.4),(62,66)],[(.3,0),(.3,-.15),(1.7,0),(1.7,0)])
    o+=bundle(10,[(13.5,22),(16,22),(18.5,24.5)],[(0,.5),(0,.35),(0,.35)])
    o+=bundle(12,[(63,40),(78,40),(84,46),(84,60)],[(0,.4),(-.2,.35),(-.35,.2),(-.35,0)])
    o+=bundle(8,[(20,60),(20,64),(4,64)],[(.45,0),(.3,.2),(0,.2)])
    o+=vias(170,14,14,84,64)+vias(60,2,30,40,64)+vias(50,64,14,84,60)
    o+=smd(TOP)
    G='<g fill="#eef2f5">'
    G+=T('DE10-Lite',36.1,45.2,4.6,r=-90,w=800,fam="'DejaVu Sans','Arial',sans-serif",sx=.86,ls=-.1)
    G+=T('LOAD',11.5,3.4)+T('D1',10.8,7.4,1)+T('CONF_D',16.6,3.4,a='middle')+T('D2',15.4,7.4,1)+T('J1',7.1,7.2)+T('CPLD',15.1,10.4,r=-90)
    G+=T('GPIO',79.7,3.8,r=-90)+T('JP1',76.5,9.6)+T('40',78.1,1.2,.8)+T('39',78.1,7.6,.8)
    for i,s in enumerate(['15','14','','GND','13','12','11','10','9','8']): G+=T(s,24.72+2.54*i,10.55,1.05,r=-90)
    for i in range(8): G+=T(str(7-i),52+2.54*i,10.75,1.05,r=-90)
    G+=T('JP2',34.8,16.05)+T('JP3',60.6,16.05)+T('USB BLASTER',14.6,24.5,1.15,r=-90)+T('U2',18.3,16.4)
    G+=T('5V',5.6,35.2)+T('D3',2.1,37.2,1,r=-90)+T('D4',2.1,40.1,1,r=-90)+T('POWER GOOD',4.6,42.5,1.1,a='middle')
    G+=T('U4 SDRAM',31.6,41.7,1.15,r=-90)+T('U1',38.4,19.9)+T('U5',40.2,25.7)+T('U3',74.7,26.7)+T('Y1',75.2,20.5)+T('24MHz',75.6,19.0,1)
    G+=T('ICSP',71.2,31.2)+T('JP4',67.8,33.5,1,r=-90)+T('J2',80.9,36.6,r=-90)+T('VGA',80.4,14.5,r=-90)+T('L5',81.2,39.8)+T('U6',85.6,43.3)+T('JP5',95.9,46.3,1)
    G+=T('KEY0',85.7,55.6)+T('KEY1',85.7,57.3)+T('U8',56.7,55,1.1,r=-90)+T('U9',79,55,1.1,r=-90)+T('L6',30.9,57.2,1)+T('U7',26.4,60,1.1)
    G+=T('JP6',7.6,58.6,1.05,r=-90)+T('– DC 5V',4.4,62.9,1.15)+T('TP1',74.6,59.5,1)+T('TP2',77.5,59.5,1)
    G+=T('JP7',34.2,59.9,1.1)+T('JP8',57,59.9,1.1)+T('VCC5',18.6,51.7,.95)+T('VCC3P3',31.9,53,.95,r=-90)+T('VCC1P2',79.9,40.3,.95,r=-90)
    for i,s in enumerate(['','IOREF','RST','3V3','5V','GND','GND','VIN']): G+=T(s,34+2.54*i,64.35,.72)
    for i in range(10): G+=T(f'LEDR{i}',SWX[i],64.95 if i!=1 else 64.95,1.02,sx=.72)+T(f'SW{i}',SWX[i],68.55,1.02)
    for i in range(6): G+=T(f'HEX{i}',HEXX[2-i//2]+(3.82 if i%2==0 else -3.82),65.3,1.05)
    for i,s in enumerate('ABCDEFGHJKLMNPRTUVWY'): G+=T(s,63.7,49.2-1.07*i,.7)
    G+=T('MAX 10 FPGA board',49.5,53.4,1.25)
    G+='</g>'
    o+=G+R(39.3,26.5,23.6,23.6)+R(1,7.9,12.5,5.0)+R(23.2,12,25.8,3.1)+R(50.5,12,20.7,3.1)+R(32.5,60.6,20.7,3.1)+R(55.5,60.6,15.6,3.1)+R(68.4,32.5,5.5,8.2)+R(73.5,60.7,5.2,2.6)+R(94.7,40.4,2.6,5.2)+R(81.8,6.9,15.6,31.1)
    o+=R(10,4.5,3.3,2.2)+R(14.6,4.5,3.3,2.2)+R(3.1,36.1,3.3,2.2)+R(3.1,39,3.3,2.2)+R(19,-.35,58.6,9.1)
    for x in SWX: o+=R(x-1.75,LEDY-1.0,3.5,2.0,.13)
    for x,y in MH: o+=f'<circle cx="{x}" cy="{y}" r="3.2" fill="#d8a93c"/>'
    for x,y in J1+JP5+TP: o+=pad(x,y,1.75,sq=(x,y) in (J1[8],JP5[1]))
    for px,py in ((348,198),(1324,195),(708,478),(1055,689),(1371,917)):
        x,y=P(px,py);o+=f'<circle cx="{x}" cy="{y}" r=".95" fill="#08264d"/><circle cx="{x}" cy="{y}" r=".5" fill="#cf9a45"/>'
    for px,py in ((456,765),(627,766),(1208,652)):
        x,y=P(px,py);o+=f'<circle cx="{x}" cy="{y}" r=".62" fill="none" stroke="#dfe6ec" stroke-width=".18"/><circle cx="{x}" cy="{y}" r=".45" fill="#d8a93c"/>'
    return o+'</svg>'
def bottom():
    # alttan bakildigi gibi cizilir (x aynali), UV'de ters cevrilir
    M=lambda x:W-x
    o=head()+pour(5,40)
    o+=bundle(30,[(38,30),(34,22),(50,8),(72,7)],[(.6,.0),(.4,.3),(.35,.3),(0,.35)])
    o+=bundle(20,[(56,40),(66,50),(80,60),(80,66)],[(0,.5),(.2,.4),(-.8,.1),(-1.6,0)])
    o+=bundle(18,[(40,44),(34,56),(20,64),(8,68)],[(.5,0),(.3,.25),(.5,.25),(2.2,0)])
    o+=bundle(12,[(76,20),(84,28),(95,32),(95,50)],[(0,.5),(.2,.4),(-.3,.3),(-.3,0)])
    o+=vias(230,16,14,86,66)
    o+=smd([(k,M(x),y) for k,x,y in BOT])
    G='<g fill="#eef2f5">'+T('030 94V-0',38.6,10.6,1.7)+T('U10',65.3,24.5,1.1,r=-90)+T('REG2',16.8,8.8,1)+T('REG1',57,54.6,1)+T('X1',80.6,10.2,1)+T('RN9',85.8,17.6,1)
    G+=T('REFGND',21.3,49.9,1.1)+T('VCC2P5_CORE',30.5,43.9,1.1)+T('TP2',20,64.2,1.1)+T('TP1',23,64.2,1.1)+T('VCC1P8',26.3,16.2,1.05)+T('C145',66,51,1,r=-90)
    for i,x in enumerate((372,448,587,660,731,773,830,879,931,984,1037,1080,1122,1190,1232,1377,1421,1465)): G+=T(f'RN{[15,16,17,18,19,20,21,22,23,24,25,26,27,8,7,6,5,4][i]}',(x-86)/14.39,[65.4,65.4,65.4,65.4,65.6,65.6]and((65.5 if i<6 else 63.6 if i<13 else 62.9 if i<15 else 61.9)),.85)
    G+='</g>'
    o+=G+R(20.4,61,5.2,2.6)
    for x,y in MH: o+=f'<circle cx="{M(x)}" cy="{y}" r="3.2" fill="#d8a93c"/>'
    for x,y in J1+JP5+TP: o+=pad(M(x),y,1.75)
    for x,y in [(x,y) for x in GPX for y in GPY]+[(x,y) for _,xs,y in ARD for x in xs]+ICSP+VPIN: o+=pad(M(x),y,1.75)
    for px,py in ((225,92),(1357,67),(447,653),(988,470),(1458,769),(203,956)):
        x,y=(px-86)/14.39,(py-48)/13.96;o+=f'<circle cx="{x}" cy="{y}" r=".95" fill="#08264d"/><circle cx="{x}" cy="{y}" r=".5" fill="#cf9a45"/>'
    return o+'</svg>'
# yonga ustu yazilari: 1024x512 atlas; (u0,v0,u1,v1)
ATL={'fpga':(0,0,480,480),'max2':(490,0,770,280),'sdram':(490,290,1010,510),'u3':(780,130,900,176),'u8':(910,0,1020,60),'u9':(910,70,1020,130),'r47':(780,180,860,260),'acc':(870,180,960,240),'qfn':(970,180,1020,230),'u10':(780,0,900,120)}
def atlas():
    o='<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="512"><rect width="1024" height="512" fill="#1d1e21"/><g fill="#9a9da1">'
    F="'DejaVu Sans','Arial',sans-serif"
    def L(k,rows,rot=0):
        x0,y0,x1,y1=ATL[k];cx,cy=(x0+x1)/2,(y0+y1)/2;s=''
        for t,dy,h in rows: s+=f'<text x="0" y="{dy}" font-size="{h}" text-anchor="middle" dominant-baseline="central" font-family="{F}" font-weight="600">{t}</text>'
        return f'<g transform="translate({cx} {cy}) rotate({rot})">{s}</g>'
    o+=L('fpga',[('MAX 10',-70,62),('10M50DAF484C7G',10,33),('F484 · 50K LE',56,26),('KOREA',96,22)])
    o+=L('max2',[('MAX II',-36,40),('EPM240T100C5N',12,24),('KOREA',46,18)])
    o+=L('sdram',[('SDRAM 512Mb',-34,40),('IS42S16320F-7TL',18,30)])
    o+=L('u3',[('CDCE937',0,20)])+L('u8',[('MCP6244',0,17)])+L('u9',[('MCP6244',0,17)])+L('acc',[('345B',0,20)])
    x0,y0,x1,y1=ATL['r47'];o+=f'<rect x="{x0}" y="{y0}" width="80" height="80" fill="#5b5f66"/>'+L('r47',[('R47',0,30)]).replace('<g ','<g fill="#1a1b1e" ',1)
    return o+'</g></svg>'
if __name__=='__main__':
    open('top.svg','w').write(top());open('bot.svg','w').write(bottom());open('atlas.svg','w').write(atlas())
