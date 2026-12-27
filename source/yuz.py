# Kart yuzeyi cizimi (SVG): lehim maskesi, yollar, delikler, serigrafi. Butun cizim bize ait, firma logosu yok.
import random
class C: fr=0;base='#0c3269';p1='#0e3873';p2='#0b2f63';p3='#103c7a';tr='#174584';via='#2a5fa3';vh='#0a2348';pad='#0a274f';ink='#eef2f5'
def esc(s): return s.replace('&','&amp;')
def T(s,x,y,h=1.25,a='middle',r=0,w=700,fam="'DejaVu Sans Mono','Liberation Mono',monospace",sx=.82,ls=0):
    return f'<text transform="translate({x:.2f} {y:.2f}) rotate({r}) scale({sx} 1)" font-size="{h*1.32:.2f}" text-anchor="{a}" dominant-baseline="central" font-weight="{w}" font-family="{fam}" letter-spacing="{ls}" fill="{C.ink}">{esc(s)}</text>'
def BT(s,x,y,h=1.1,a='middle',r=0,w=800,sx=.86,fam="'DejaVu Sans',Arial,sans-serif",pad=.45):
    """beyaz zeminli etiket"""
    L=len(s)*h*1.32*.70*sx+2*pad;x0=x-L/2 if a=='middle' else (x if a=='start' else x-L);c=x0+L/2;q=f'rotate({r} {x:.2f} {y:.2f})'
    return f'<g transform="{q}"><rect x="{x0:.2f}" y="{y-h*.8:.2f}" width="{L:.2f}" height="{h*1.6:.2f}" rx="{h*.12:.2f}" fill="{C.ink}"/><text transform="translate({c:.2f} {y:.2f}) scale({sx} 1)" font-size="{h*1.32:.2f}" text-anchor="middle" dominant-baseline="central" font-weight="{w}" font-family="{fam}" fill="{C.base}">{esc(s)}</text></g>'
def pmodcizgi(pads,k=1.35):
    """Pmod bacaklari cevresinde koseli cerceve"""
    xs=[p[0] for p in pads];ys=sorted({round(p[1],2) for p in pads});a,b=min(xs)-k,max(xs)+k;o=f'M{a+.6:.2f} {ys[0]-k:.2f} H{b-.6:.2f} L{b:.2f} {ys[0]-k+.6:.2f}'
    for u,v in zip(ys,ys[1:]): o+=f' V{u+.75:.2f} L{b-.5:.2f} {(u+v)/2:.2f} L{b:.2f} {v-.75:.2f}'
    o+=f' V{ys[-1]+k-.6:.2f} L{b-.6:.2f} {ys[-1]+k:.2f} H{a+.6:.2f} L{a:.2f} {ys[-1]+k-.6:.2f}'
    for u,v in list(zip(ys,ys[1:]))[::-1]: o+=f' V{v-.75:.2f} L{a+.5:.2f} {(u+v)/2:.2f} L{a:.2f} {u+.75:.2f}'
    return f'<path d="{o} V{ys[0]-k+.6:.2f} Z" fill="none" stroke="{C.ink}" stroke-width=".18"/>'
def R(x,y,w,h,sw=.18): return f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="none" stroke="{C.ink}" stroke-width="{sw}"/>'
def RC(cx,cy,w,h,sw=.18): return R(cx-w/2,cy-h/2,w,h,sw)
def bundle(n,pts,ds,sw=.17,c=None):
    return ''.join('<path d="M'+' L'.join(f'{p[0]+d[0]*i:.2f} {p[1]+d[1]*i:.2f}' for p,d in zip(pts,ds))+f'" fill="none" stroke="{c or C.tr}" stroke-width="{sw}" stroke-linejoin="round"/>' for i in range(n))
def vias(n,x0,y0,x1,y1,rnd=random.Random(3)):
    o=''
    for _ in range(n):
        x,y=rnd.uniform(x0,x1),rnd.uniform(y0,y1);o+=f'<circle cx="{x:.2f}" cy="{y:.2f}" r=".3" fill="{C.via}"/><circle cx="{x:.2f}" cy="{y:.2f}" r=".14" fill="{C.vh}"/>'
    return o
def pour(seed,n,W,H,s=1):
    r=random.Random(seed);o=''
    for _ in range(n):
        x,y=r.uniform(2,W-6),r.uniform(2,H-6);w,h=r.uniform(6,20)*s,r.uniform(4,12)*s;c=r.uniform(.8,2.4)
        o+=f'<path d="M{x+c} {y} H{x+w} V{y+h-c} L{x+w-c} {y+h} H{x} V{y+c} Z" fill="{r.choice([C.p1,C.p2,C.p3])}" opacity=".75"/>'
    return o
def gold(x,y,d=1.7,sq=False): return f'<rect x="{x-d/2:.2f}" y="{y-d/2:.2f}" width="{d}" height="{d}" fill="#d8a93c"/>' if sq else f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{d/2}" fill="#d8a93c"/>'
def fid(x,y): return f'<circle cx="{x}" cy="{y}" r="1" fill="{C.vh}"/><circle cx="{x}" cy="{y}" r=".52" fill="#cf9a45"/>'
SZ={'r':(1.6,.8),'c':(1.6,.8),'C':(2.3,1.35),'R':(2.6,1.5),'X':(3.0,2.2),'T':(3.2,2.4),'N':(2.0,1.6),'Y':(5.2,3.0),'a':(1.05,.55),'q':(1.05,.55)}
def smd(l):
    o=''
    for k,x,y in l:
        a,b=SZ[k[0]];a+=.75 if k[0] not in 'aq' else .3+.2*C.fr;b+=.45 if k[0] not in 'aq' else .15+.2*C.fr
        if k[1]=='v': a,b=b,a
        rot=f' transform="rotate(45 {x:.2f} {y:.2f})"' if k[1]=='d' else ''
        o+=f'<rect x="{x-a/2:.2f}" y="{y-b/2:.2f}" width="{a:.2f}" height="{b:.2f}" fill="{C.pad}" stroke="{C.ink if k[0] not in 'aq' or C.fr else 'none'}" stroke-width=".12"{rot}/>'
    return o
def head(W,H,S): return f'<svg xmlns="http://www.w3.org/2000/svg" width="{round(W*S)}" height="{round(H*S)}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="{C.base}"/>'
def atlas(ATL,rows,wh=(1024,512),plain=()):
    """rows: ad -> [(yazi, dy, boy)]"""
    F="'DejaVu Sans','Arial',sans-serif";o=f'<svg xmlns="http://www.w3.org/2000/svg" width="{wh[0]}" height="{wh[1]}"><rect width="{wh[0]}" height="{wh[1]}" fill="#1d1e21"/>'
    for k,(x0,y0,x1,y1) in ATL.items():
        fg='#9a9da1'
        for n,bg,f in plain:
            if n==k: o+=f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="{bg}"/>';fg=f
        for t,dy,h in rows.get(k,[]): o+=f'<text x="{(x0+x1)/2}" y="{(y0+y1)/2+dy}" font-size="{h}" text-anchor="middle" dominant-baseline="central" font-family="{F}" font-weight="600" fill="{fg}">{esc(t)}</text>'
    return o+'</svg>'

def bus(n,pts,p=.42,sw=.16,c=None,yuv=1):
    """n paralel yol: verilen cizgiyi (koseleri 45 derece) sabit aralikla kaydirir, yollar kesismez"""
    import math
    d=[];o=''
    for a,b in zip(pts,pts[1:]):
        L=math.hypot(b[0]-a[0],b[1]-a[1]) or 1;d.append(((b[0]-a[0])/L,(b[1]-a[1])/L))
    for i in range(n):
        k=(i-(n-1)/2)*p;q=[]
        for j,(x,y_) in enumerate(pts):
            if j==0 or j==len(pts)-1: u=d[0] if j==0 else d[-1];q.append((x-u[1]*k,y_+u[0]*k))
            else:
                u,v=d[j-1],d[j];nx,ny=-u[1]-v[1],u[0]+v[0];s=nx*-v[1]+ny*v[0];q.append((x+nx*k/s,y_+ny*k/s) if abs(s)>1e-6 else (x-v[1]*k,y_+v[0]*k))
        o+='<path d="M'+' L'.join(f'{a:.2f} {b:.2f}' for a,b in q)+f'" fill="none" stroke="{c or C.tr}" stroke-width="{sw}" stroke-linejoin="round"/>'
    return o
def yol45(*p):
    """noktalar arasini yalniz yatay, dikey ve 45 derece parcalarla baglar"""
    o=[p[0]]
    for x,y_ in p[1:]:
        a,b=o[-1];dx,dy=x-a,y_-b;k=min(abs(dx),abs(dy));sx,sy=(dx>0)-(dx<0),(dy>0)-(dy<0)
        if k>.05 and abs(abs(dx)-abs(dy))>.05: o.append((x-sx*k,b) if abs(dx)>abs(dy) else (a,y_-sy*k))
        o.append((x,y_))
    return o
def tarama(x,y,w,h,p=.7,sw=.22,c=None):
    """45 derece taramali bakir alan"""
    i=f't{int(x*10)}_{int(y*10)}';c=c or C.tr
    return f'<defs><pattern id="{i}" width="{p}" height="{p}" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><path d="M0 0H{p}M0 0V{p}" stroke="{c}" stroke-width="{sw}"/></pattern></defs><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#{i})"/>'
