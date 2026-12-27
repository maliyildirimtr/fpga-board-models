# DE10-Lite 3B modeli. Blender icinde: DIR degiskenini bu klasore ayarla ve calistir.
import bpy,bmesh,math,os,sys
from mathutils import Vector,Matrix
from mathutils.geometry import tessellate_polygon
DIR=globals().get('DIR') or os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,DIR)
for m in ('data','tex'): sys.modules.pop(m,None)
from data import *
from tex import ATL
T0=1.6
COL='COL_DE10Lite'
c=bpy.data.collections.get(COL)
if c:
    for o in list(c.objects): bpy.data.objects.remove(o,do_unlink=True)
else:
    c=bpy.data.collections.new(COL);bpy.context.scene.collection.children.link(c)
def lin(h): 
    v=[int(h[i:i+2],16)/255 for i in (0,2,4)];return [x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in v]+[1]
MATS={}
def mat(n,col,met=0,rough=.5,img=None):
    m=bpy.data.materials.get('MAT_DE10_'+n) or bpy.data.materials.new('MAT_DE10_'+n)
    m.use_nodes=True;nt=m.node_tree;nt.nodes.clear()
    b=nt.nodes.new('ShaderNodeBsdfPrincipled');o=nt.nodes.new('ShaderNodeOutputMaterial');nt.links.new(b.outputs[0],o.inputs[0])
    b.inputs['Base Color'].default_value=lin(col);b.inputs['Metallic'].default_value=met;b.inputs['Roughness'].default_value=rough
    if img:
        p=os.path.join(DIR,img);old=bpy.data.images.get(img)
        if old: bpy.data.images.remove(old)
        i=nt.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(p);i.image.name=img;nt.links.new(i.outputs[0],b.inputs['Base Color'])
    m['native']=1;m.diffuse_color=lin(col);MATS[n]=m
for a in [('PcbTop','0c3269',0,.42,'top.jpg'),('PcbBot','0c3269',0,.42,'bot.jpg'),('Label','1d1e21',0,.55,'atlas.jpg'),('Edge','3f5a4a',0,.7),('Black','141416',0,.5),('Hole','050506',0,.95),('Chip','1d1e21',0,.55),
 ('Nickel','c9ccd0',1,.24),('Steel','a3a7ad',1,.38),('Tin','b9bdc2',1,.36),('Gold','d9a63a',1,.27),('Brass','c49a45',1,.33),('White','cfccc2',0,.55),('Cream','b8ae8c',0,.5),
 ('SegFace','6d788b',0,.5),('SegBody','bdb8a8',0,.65),('Cap','b79a6d',0,.55),('Res','18191b',0,.5),('Tant','3a3d42',0,.5),('Ind','5b5f66',0,.6),('Subst','1d4a33',0,.5),('LedBody','ece8d8',0,.4),('LedLens','c9c47a',0,.25)]: mat(*a)
class M:
    def __init__(s,name): s.n=name;s.v=[];s.f=[];s.m=[];s.u=[];s.names=[];s.s=[];s.smooth=False
    def mi(s,n):
        if n not in s.names: s.names.append(n)
        return s.names.index(n)
    def add(s,vs,fs,mt,uv=None,xf=None):
        b=len(s.v);s.v+=[tuple(xf@Vector(p)) if xf else tuple(p) for p in vs];k=s.mi(mt)
        for i,f in enumerate(fs): s.f.append([b+j for j in f]);s.s.append(s.smooth);s.m.append(k);s.u.append(uv[i] if uv else None)
    def done(s,smooth=False):
        me=bpy.data.meshes.new('SM_DE10_'+s.n);me.from_pydata([(x-W/2,H/2-y,z) for x,y,z in s.v],[],[f[::-1] for f in s.f])
        for n in s.names: me.materials.append(MATS[n])
        ul=me.uv_layers.new(name='UVMap',do_init=False)
        for p,k,u,sm in zip(me.polygons,s.m,s.u,s.s):
            p.material_index=k;p.use_smooth=sm
            for l,q in zip(p.loop_indices,u[::-1] if u else [(0,0)]*len(p.loop_indices)): ul.data[l].uv=q
        o=bpy.data.objects.new('SM_DE10_'+s.n,me);c.objects.link(o);return o
# yerel cizim: x sag, y asagi (kart), z yukari. Yuzler disaridan bakinca kart sisteminde CCW'nin tersi; done() cevirir
Q=lambda a,b,c_,d:[a,b,c_,d]
def rot(cx,cy,a): return Matrix.Translation((cx,cy,0))@Matrix.Rotation(math.radians(a),4,'Z')
def box(m,cx,cy,z0,w,h,d,mt,bev=0,xf=None,open_bottom=True,top=None):
    """kutu; bev: ust kenar pahi"""
    a,b=w/2,h/2;r=[(-a,-b),(a,-b),(a,b),(-a,b)];vs=[(cx+x,cy+y,z0) for x,y in r]
    if bev:
        vs+=[(cx+x,cy+y,z0+d-bev) for x,y in r]+[(cx+x*(1-bev/a),cy+y*(1-bev/b),z0+d) for x,y in r]
        fs=[[i,(i+1)%4,(i+1)%4+4,i+4] for i in range(4)]+[[i+4,(i+1)%4+4,(i+1)%4+8,i+8] for i in range(4)];tf=[8,9,10,11]
    else:
        vs+=[(cx+x,cy+y,z0+d) for x,y in r];fs=[[i,(i+1)%4,(i+1)%4+4,i+4] for i in range(4)];tf=[4,5,6,7]
    if not open_bottom: fs.append([3,2,1,0])
    if top and top!=mt: m.add(vs,fs,mt,None,xf);m.add([vs[i] for i in tf],[[0,1,2,3]],top,None,xf)
    else: m.add(vs,fs+[tf],mt,None,xf)
def cyl(m,cx,cy,z0,r0,r1,d,mt,n=20,cap=True,a0=0,xf=None,bot=False):
    vs=[];
    for z,r in ((z0,r0),(z0+d,r1)): vs+=[(cx+r*math.cos(a0+2*math.pi*i/n),cy+r*math.sin(a0+2*math.pi*i/n),z) for i in range(n)]
    fs=[[i,(i+1)%n,(i+1)%n+n,i+n] for i in range(n)]
    o=m.smooth;m.smooth=n>8;m.add(vs,fs,mt,None,xf);m.smooth=o
    if cap: m.add(vs[n:],[list(range(n))],mt,None,xf)
    if bot: m.add(vs[:n],[list(range(n))[::-1]],mt,None,xf)
def ring(m,cx,cy,z,r0,r1,mt,n=20,up=True,xf=None):
    vs=[(cx+r*math.cos(2*math.pi*i/n),cy+r*math.sin(2*math.pi*i/n),z) for r in (r0,r1) for i in range(n)]
    fs=[[i,i+n,(i+1)%n+n,(i+1)%n] for i in range(n)]
    m.add(vs,fs if up else [f[::-1] for f in fs],mt,None,xf)
def tubeinner(m,cx,cy,z0,r,d,mt,n=16,xf=None):
    vs=[(cx+r*math.cos(2*math.pi*i/n),cy+r*math.sin(2*math.pi*i/n),z) for z in (z0,z0+d) for i in range(n)]
    m.add(vs,[[i+n,(i+1)%n+n,(i+1)%n,i] for i in range(n)],mt,None,xf)
def rect(a,b,ch=0): return [(-a,-b),(a,-b),(a,b),(-a,b)]
def loft(m,loops,mt,close=True,xf=None,cap=None):
    n=len(loops[0]);vs=[p for l in loops for p in l];fs=[]
    for k in range(len(loops)-1):
        for i in range(n): fs.append([k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i])
    m.add(vs,fs,mt,None,xf)
    if cap: m.add(loops[-1],[list(range(n))],cap,None,xf)
def label(m,k,cx,cy,z,w,h,xf=None,turn=0):
    x0,y0,x1,y1=[q/(1024 if i%2==0 else 512) for i,q in enumerate(ATL[k])]
    uv=[(x0,1-y0),(x1,1-y0),(x1,1-y1),(x0,1-y1)];uv=uv[turn:]+uv[:turn]
    a,b=w/2,h/2;m.add([(cx-a,cy-b,z),(cx+a,cy-b,z),(cx+a,cy+b,z),(cx-a,cy+b,z)],[[0,1,2,3]],'Label',[uv],xf)
def solder(m,x,y,big=1):
    n=8;L=[]
    for z,r in ((0,.82*big),(-.35,.62*big),(-.95,.36*big),(-1.45,.27*big)): L.append([(x+r*math.cos(2*math.pi*i/n),y+r*math.sin(2*math.pi*i/n),z) for i in range(n)])
    vs=[p for l in L for p in l];fs=[[k*n+(i+1)%n,k*n+i,(k+1)*n+i,(k+1)*n+(i+1)%n] for k in range(3) for i in range(n)]+[list(range(3*n,4*n))[::-1]]
    o=m.smooth;m.smooth=True;m.add(vs,fs,'Tin');m.smooth=o

# ── kart ──
m=M('PCB');n=24
holes=[(x,y,1.6,24) for x,y in MH]+[(x,y,.5,14) for x,y in J1+JP5+TP]
outer=[(0,0),(W,0),(W,H),(0,H)]
for z,mt,flip in ((T0,'PcbTop',0),(0,'PcbBot',1)):
    loops=[[Vector((x,y,0)) for x,y in outer]]+[[Vector((x+r*math.cos(-2*math.pi*i/k),y+r*math.sin(-2*math.pi*i/k),0)) for i in range(k)] for x,y,r,k in holes]
    fl=[p for l in loops for p in l];tr=tessellate_polygon(loops);vs=[(p.x,p.y,z) for p in fl];fs=[];uv=[]
    for t in tr:
        a,b,d=[fl[i] for i in t];cr=(b.x-a.x)*(d.y-a.y)-(b.y-a.y)*(d.x-a.x);t=list(t)
        if (cr<0)!=bool(flip): t=t[::-1]
        fs.append(t);uv.append([((fl[i].x if not flip else W-fl[i].x)/W,1-fl[i].y/H) for i in t])
    m.add(vs,fs,mt,uv)
m.add([(x,y,z) for z in (0,T0) for x,y in outer],[[i,(i+1)%4,(i+1)%4+4,i+4] for i in range(4)],'Edge')
for x,y,r,k in holes: tubeinner(m,x,y,0,r,T0,'Gold',k)
m.done()
# ── vida ve pirinc ayaklar ──
m=M('Standoffs')
for x,y in MH:
    cyl(m,x,y,-9,3.05,3.05,9,'Brass',6,cap=False);ring(m,x,y,-9,1.5,3.05,'Brass',6,up=False);tubeinner(m,x,y,-9,1.5,6,'Hole',12)
    # yildiz vida
    z=T0;k=24;prof=[(2.75,0),(2.75,.55),(2.45,1.25),(1.8,1.75),(1.25,1.92)]
    m.smooth=True;loft(m,[[(x+r*math.cos(2*math.pi*i/k),y+r*math.sin(2*math.pi*i/k),z+h) for i in range(k)] for r,h in prof],'Nickel');m.smooth=False
    a,b=1.12,.27;plus=[(b,-a),(b,-b),(a,-b),(a,b),(b,b),(b,a),(-b,a),(-b,b),(-a,b),(-a,-b),(-b,-b),(-b,-a)]
    zt=z+1.92;o_=[Vector((x+1.25*math.cos(2*math.pi*i/k),y+1.25*math.sin(2*math.pi*i/k),0)) for i in range(k)];i_=[Vector((x+p,y+q,0)) for p,q in plus][::-1]
    fl=o_+i_;fs=[]
    for t in tessellate_polygon([o_,i_]):
        A,B_,D=[fl[i] for i in t];t=list(t)
        if (B_.x-A.x)*(D.y-A.y)-(B_.y-A.y)*(D.x-A.x)<0: t=t[::-1]
        fs.append(t)
    m.add([(p.x,p.y,zt) for p in fl],fs,'Nickel')
    vs=[(x+p,y+q,zt) for p,q in plus]+[(x+p*.55,y+q*.55,zt-1.1) for p,q in plus];m.add(vs,[[i+12,(i+1)%12+12,(i+1)%12,i] for i in range(12)]+[list(range(12,24))],'Steel')
m.done()
# ── GPIO 2x20 kutulu header ──
m=M('GPIO');cx,cy=sum(GPX)/20,4.14;w,h,zt=58.3,8.9,T0+9.0;iw,ih=56.0,6.5
o_=[(cx+x,cy+y) for x,y in rect(w/2,h/2)];i_=[(cx+x,cy+y) for x,y in rect(iw/2,ih/2)]
nk=2.25  # anahtar centigi (kart icine bakan duvar)
m.add([(x,y,z) for z in (T0,zt) for x,y in o_],[[i,(i+1)%4,(i+1)%4+4,i+4] for i in (0,1,3)],'Black')
m.add([(x,y,z) for z in (T0+2.4,zt) for x,y in i_],[[i+4,(i+1)%4+4,(i+1)%4,i] for i in (0,1,3)],'Black')
m.add([(x,y,T0+2.4) for x,y in i_],[[0,1,2,3]],'Black')
yo,yi=o_[2][1],i_[2][1];xl,xr=o_[0][0],o_[1][0];il,ir=i_[0][0],i_[1][0]
for a,b,A,B_ in ((xl,cx-nk,il,cx-nk),(cx+nk,xr,cx+nk,ir)):
    m.add([(b,yo,T0),(a,yo,T0),(a,yo,zt),(b,yo,zt)],[[0,1,2,3]],'Black');m.add([(A,yi,T0+2.4),(B_,yi,T0+2.4),(B_,yi,zt),(A,yi,zt)],[[0,1,2,3]],'Black')
    m.add([(A,yi,zt),(B_,yi,zt),(b,yo,zt),(a,yo,zt)],[[0,1,2,3]],'Black')
nz=T0+3.2
m.add([(cx+nk,yo,T0),(cx-nk,yo,T0),(cx-nk,yo,nz),(cx+nk,yo,nz)],[[0,1,2,3]],'Black');m.add([(cx-nk,yi,nz),(cx+nk,yi,nz),(cx+nk,yo,nz),(cx-nk,yo,nz)],[[0,1,2,3]],'Black');m.add([(cx-nk,yi,T0+2.4),(cx+nk,yi,T0+2.4),(cx+nk,yi,nz),(cx-nk,yi,nz)],[[0,1,2,3]],'Black')
for s in (-1,1):
    x=cx+s*nk;q=[(x,yi,nz),(x,yo,nz),(x,yo,zt),(x,yi,zt)];m.add(q,[[0,1,2,3] if s<0 else [3,2,1,0]],'Black')
m.add([(o_[k][0],o_[k][1],zt) for k in (0,1,2,3)]+[(i_[k][0],i_[k][1],zt) for k in (0,1,2,3)],[[0,1,5,4],[1,2,6,5],[3,0,4,7]],'Black')
def pin(m,x,y,z0,z1,mt='Gold',s=.32): box(m,x,y,z0,2*s,2*s,z1-z0,mt,bev=.2)
for x in GPX:
    for y in GPY: pin(m,x,y,T0+2.4,T0+8.0)
# ucgen: 1 numarali pin isareti
m.add([(xr-3.2,yo+.02,T0+7.6),(xr-4.8,yo+.02,T0+7.6),(xr-4.0,yo+.02,T0+6.2)],[[2,1,0]],'White')
m.done()
# ── disi soketler: her delikte huni, oyuk ve icinde yayli temas ──
def socket(name,pts,h):
    m=M(name);xs=sorted({p[0] for p in pts});ys=sorted({p[1] for p in pts});p=1.27
    x0,x1,y0,y1=xs[0]-p,xs[-1]+p,ys[0]-p,ys[-1]+p;z=T0+h
    m.add([(x,y,q) for q in (T0,z) for x,y in ((x0,y0),(x1,y0),(x1,y1),(x0,y1))],[[i,(i+1)%4,(i+1)%4+4,i+4] for i in range(4)],'Black')
    for x,y in pts:
        a=[(x+u,y+v,z) for u,v in rect(p,p)];b=[(x+u,y+v,z) for u,v in rect(.72,.72)];d=[(x+u,y+v,z-.75) for u,v in rect(.42,.42)];e=[(x+u,y+v,z-4.5) for u,v in rect(.42,.42)]
        m.add(a+b,[[i,(i+1)%4,(i+1)%4+4,i+4] for i in range(4)],'Black');m.add(b+d,[[i,(i+1)%4,(i+1)%4+4,i+4] for i in range(4)],'Black');m.add(d+e,[[i,(i+1)%4,(i+1)%4+4,i+4] for i in range(4)],'Hole');m.add(e,[[0,1,2,3]],'Hole')
        for s in (-1,1): m.add([(x-.3,y+s*.40,z-1.0),(x+.3,y+s*.40,z-1.0),(x+.3,y+s*.17,z-2.0),(x-.3,y+s*.17,z-2.0)],[[0,1,2,3] if s<0 else [3,2,1,0]],'Gold')
    m.done()
for nme,xs,y in ARD: socket(nme,[(x,y) for x in xs],8.5)
socket('ICSP',ICSP,8.5)
# ── yana bakan profilli kabuk (eksen x) ──
def X(px,prof): return [(px,y,z) for y,z in prof]
def side(m,x,prof_o,prof_i,L,depth,dirn,mt,inner,floor):
    """dirn=-1: agiz sola, +1: saga. prof CCW (y,z)"""
    b=x-dirn*L;f=X(x,prof_o);k=X(b,prof_o);fi=X(x,prof_i);di=X(x-dirn*depth,prof_i);n=len(prof_o);ni=len(prof_i)
    def q(A,B_,mt_,rev): m.add(A+B_,[[i,(i+1)%len(A),(i+1)%len(A)+len(A),i+len(A)][::-1 if rev else 1] for i in range(len(A))],mt_)
    q(f,k,mt,dirn>0);q(fi,di,inner,dirn<0);m.add(di,[list(range(ni))[::1 if dirn<0 else -1]],floor)
    fl=[Vector((y,z,0)) for y,z in prof_o]+[Vector((y,z,0)) for y,z in prof_i[::-1]];fs=[]
    for t in tessellate_polygon([fl[:n],fl[n:]]):
        A,B_,D=[fl[i] for i in t];t=list(t);cr=(B_.x-A.x)*(D.y-A.y)-(B_.y-A.y)*(D.x-A.x)
        if (cr<0)!=(dirn<0): t=t[::-1]
        fs.append(t[::-1])
    m.add([(x,p.x,p.y) for p in fl],fs,mt)
    m.add(k,[list(range(n))[::-1 if dirn<0 else 1]],mt)
def rrect(cy,cz,w,h,r,seg=4):
    o=[]
    for (sx,sz,a0) in ((1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)):
        for i in range(seg+1): a=math.radians(a0+90*i/seg);o.append((cy+sx*(w/2-r)+r*math.cos(a),cz+sz*(h/2-r)+r*math.sin(a)))
    return o
# USB-B
m=M('USB_B');cy=24.5;cz=T0+5.6
po=rrect(cy,cz,12.0,10.9,.7);a,b=4.23,3.9;ch=1.6
pi_=[(cy+a,cz-b),(cy+a,cz+b-ch),(cy+a-ch,cz+b),(cy-a+ch,cz+b),(cy-a,cz+b-ch),(cy-a,cz-b)]
side(m,-2.7,po,pi_,16.0,9.0,-1,'Nickel','White','Hole')
box(m,1.9,cy,cz-1.55,8.6,5.6,3.1,'White',open_bottom=False)              # orta dil
for s in (-1,1):
    for z,sg in ((cz+1.55,1),(cz-1.55,-1)):
        box(m,1.4,cy+s*1.25,z if sg>0 else z-.16,7.0,1.0,.16,'Gold',open_bottom=False)
for s in (-1,1):                                                          # govde yayi ve cizgileri
    y=cy+s*6.0
    for x0 in (1.5,8.5): box(m,x0,y,cz-1.6,3.2,.24,3.2,'Steel',open_bottom=False)
box(m,2.0,cy,cz+5.45,3.6,3.0,.14,'Steel',bev=.05);box(m,9.5,cy,cz+5.45,3.6,3.0,.14,'Steel',bev=.05)
for y in (18.48,30.52): box(m,7.2,y,.0,2.2,.5,T0+3,'Tin',open_bottom=False)
m.done()
# VGA
m=M('VGA');cy=VCY;cz=T0+6.35
box(m,87.8,cy,T0,12.0,17.6,11.6,'Black',bev=.35)
box(m,87.6,cy,T0,11.6,30.6,2.6,'Black',bev=.2)
box(m,95.6,cy,T0-.4,3.6,31.0,13.0,'Black',bev=.4,open_bottom=False)
def dsh(w1,w2,h,r):   # D: ustu genis
    pts=[(w1/2,h/2),(-w1/2,h/2),(-w2/2,-h/2),(w2/2,-h/2)];o=[]
    for i,(y,z) in enumerate(pts):
        p0=Vector(pts[i-1]);p=Vector((y,z));p1=Vector(pts[(i+1)%4]);u=(p0-p).normalized();v=(p1-p).normalized();ang=u.angle(v);t=r/math.tan(ang/2);C=p+(u+v).normalized()*(r/math.sin(ang/2))
        s=p+u*t-C;e=p+v*t-C;a0=math.atan2(s.y,s.x);a1=math.atan2(e.y,e.x);d=(a1-a0+math.pi)%(2*math.pi)-math.pi
        for k in range(6): a=a0+d*k/5;o.append((cy+C.x+r*math.cos(a),cz+C.y+r*math.sin(a)))
    return o
po=dsh(17.6,15.6,9.2,2.6);pi_=dsh(16.9,14.9,8.5,2.3)
base=dsh(21.5,19.8,12.0,3.2)
m.add(X(97.45,base)+X(97.95,base),[[i,(i+1)%24,(i+1)%24+24,i+24] for i in range(24)],'Nickel');side(m,102.4,po,pi_,5.0,1.0,1,'Nickel','Nickel','Black')
fl=[Vector((y,z,0)) for y,z in base]+[Vector((y,z,0)) for y,z in po[::-1]];fs=[]
for t in tessellate_polygon([fl[:24],fl[24:]]):
    A,B_,D=[fl[i] for i in t];t=list(t)
    if (B_.x-A.x)*(D.y-A.y)-(B_.y-A.y)*(D.x-A.x)<0: t=t[::-1]
    fs.append(t)
m.add([(97.95,p.x,p.y) for p in fl],fs,'Nickel')
for r_,z_ in enumerate((2.0,0,-2.0)):
    for i in range(5):
        y=cy+(i-2)*2.29+(1.14 if r_==1 else 0)*.5-(.57 if r_!=1 else 0)*.5;k=12;F=101.42
        L=[[(F-dx,y+r*math.cos(2*math.pi*j/k),cz+z_+r*math.sin(2*math.pi*j/k)) for j in range(k)] for r,dx in ((.62,0),(.45,.12),(.45,.10))]
        m.add(L[0]+L[1],[[j,(j+1)%k,(j+1)%k+k,j+k] for j in range(k)],'Gold');m.add(L[1],[list(range(k))],'Hole')
for y in (10.5,35.5):   # altigen kilit somunu, icinde dis deligi
    k=6;f=lambda x,r,k=6:[(x,y+r*math.cos(2*math.pi*(j+.5)/k),cz+r*math.sin(2*math.pi*(j+.5)/k)) for j in range(k)]
    m.add(f(97.45,2.75)+f(101.9,2.75)+f(102.3,2.35),[[j,(j+1)%k,(j+1)%k+k,j+k] for j in range(k)]+[[j+k,(j+1)%k+k,(j+1)%k+2*k,j+2*k] for j in range(k)],'Nickel')
    m.add(f(102.3,2.35,12)+f(102.3,1.35,12),[[j,(j+1)%12,(j+1)%12+12,j+12] for j in range(12)],'Nickel');m.add(f(102.3,1.35,12)+f(98.6,1.35,12),[[j,(j+1)%12,(j+1)%12+12,j+12] for j in range(12)],'Steel');m.add(f(98.6,1.35,12),[list(range(12))],'Hole')
    # arkadaki kart kilidi: sac braket, vida, bogumlu tirnak
    box(m,91.6,y,T0+2.6,4.4,5.2,.5,'Nickel',bev=.1);box(m,93.4,y,T0+2.6,.6,5.2,8.4,'Nickel',bev=.1);cyl(m,90.9,y,T0+3.1,1.7,1.5,1.0,'Steel',18);box(m,90.9,y,T0+4.1,2.4,.42,.02,'Hole')
    for s in (-1,1): box(m,86.8,y+s*.75,0,1.9,.7,T0+4.6,'Nickel',bev=.25)
    cyl(m,86.8,y,T0+.01,2.1,2.0,.12,'Gold',20)
m.done()
# ── yongalar ──
def ic(name,cx,cy,bw,bh,hh,sides,n,pitch,span,lw,z=T0,lab=None,labs=None,turn=0,flip=False,dot=(-1,1),bott=False):
    m=M(name);S=-1 if bott else 1;z=0 if bott else T0
    xf=Matrix.Translation((cx,cy,z))@(Matrix.Diagonal((1,-1,-1,1)) if bott else Matrix.Identity(4))
    # govde: iki yana egimli kalip
    zz=[.1,.1+(hh-.1)*.5,hh];ins=[.12,0,.14]
    loft(m,[[(x*(1-0),y,q) for x,y in rect(bw/2-i,bh/2-i)] for q,i in zip(zz,ins)],'Chip',xf=xf,cap='Chip')
    for sd in sides:
        for i in range(n if isinstance(n,int) else n[sd in 'lr']):
            N=n if isinstance(n,int) else n[sd in 'lr'];t=(i-(N-1)/2)*pitch;half=(bw if sd in 'lr' else bh)/2;out=span[0 if sd in 'lr' else 1]/2 if isinstance(span,tuple) else span/2
            e=out-half;zl=hh*.5;prof=[(half-.05,zl),(half+e*.32,zl),(half+e*.55,.12),(out,.12)]
            vs=[]
            for d,q in prof:
                for w in (-lw/2,lw/2):
                    p={'r':(d,t+w),'l':(-d,t-w),'b':(t-w,d),'t':(t+w,-d)}[sd];vs.append((p[0],p[1],q))
            vs+=[(x,y,0) for x,y,q in vs[-2:]]
            m.add(vs,[[k*2,k*2+2,k*2+3,k*2+1][::-1] for k in range(3)]+[[6,8,9,7][::-1]],'Tin',None,xf)
    if lab: label(m,lab,0,0,hh+.012,*(labs or (bw*.86,bh*.86)),xf=xf,turn=turn)
    cyl(m,dot[0]*(bw/2-.9),dot[1]*(bh/2-.9),hh+.014,.33 if bw>5 else .2,.33 if bw>5 else .2,.004,'Hole',14,xf=xf)
    m.done()
ic('MAXII',25.9,25.1,14,14,1.4,'lrtb',25,.5,16,.24,lab='max2',labs=(11.6,11.6),dot=(-1,-1))
ic('SDRAM',19.45,41.75,22.2,10.16,1.1,'tb',27,.8,(0,11.76),.34,lab='sdram',labs=(18.4,7.8))
ic('CDCE937',70.4,23.6,6.5,4.4,1.05,'tb',10,.65,(0,6.4),.24,lab='u3',labs=(4.4,2.2))
ic('MCP_U8',62.45,55.0,8.65,3.9,1.6,'tb',7,1.27,(0,6.0),.42,lab='u8',labs=(6.6,2.9));ic('MCP_U9',73.8,55.0,8.65,3.9,1.6,'tb',7,1.27,(0,6.0),.42,lab='u9',labs=(6.6,2.9))
ic('FT245',*B(1113,395),7,7,1.4,'lrtb',8,.8,9,.36,bott=True)
def lga(name,cx,cy,w,h,hh,npx,npy,pitch,lab,bott=False):
    m=M(name);xf=Matrix.Translation((cx,cy,0 if bott else T0))@(Matrix.Diagonal((1,-1,-1,1)) if bott else Matrix.Identity(4))
    box(m,0,0,.03,w,h,hh,'Chip',bev=.06,xf=xf)
    for nn,ax in ((npx,0),(npy,1)):
        for i in range(nn):
            t=(i-(nn-1)/2)*pitch
            for s in (-1,1):
                p=(t,s*(h/2+.08)) if ax==0 else (s*(w/2+.08),t);box(m,*p,.0,*((.26,.42) if ax==0 else (.42,.26)),.1,'Tin',xf=xf)
    if lab: label(m,lab,0,0,hh+.045,w*.8,h*.75,xf=xf)
    m.done()
lga('ADXL345',45.9,19.9,5,3,1.0,6,1,.8,'acc');lga('PMIC_U6',85.55,46.05,4,4,.85,6,6,.5,None);lga('PMIC_U7',23.3,58.2,4,4,.85,6,6,.5,None)
lga('REG2',*B(361,205),3,3,.8,4,0,.65,None,True);lga('REG1',*B(865,849),3,3,.8,4,0,.65,None,True)
# FPGA: yesil altlik, lehim topu sirasi, kosesi pahli kalip
m=M('FPGA');cx,cy=51.05,38.3
box(m,cx,cy,T0+.42,23,23,.56,'Subst',open_bottom=False)
a,k=10.9,2.6;oc=lambda s,z:[(cx+s*x,cy+s*y,z) for x,y in ((-a+k,-a),(a-k,-a),(a,-a+k),(a,a-k),(a-k,a),(-a+k,a),(-a,a-k),(-a,-a+k))]
loft(m,[oc(1,T0+.98),oc(.985,T0+1.75),oc(.965,T0+1.9)],'Chip',cap='Chip')
label(m,'fpga',cx,cy,T0+1.915,15.5,15.5)
cyl(m,cx+9.0,cy+9.0,T0+1.905,.42,.42,.006,'Hole',16);m.add([(cx+11.4,cy+11.4,T0+.985),(cx+10.2,cy+11.4,T0+.985),(cx+11.4,cy+10.2,T0+.985)],[[0,1,2]],'Gold')
for i in range(22):
    t=(i-10.5)*1.0
    for p in ((t,-10.5),(t,10.5),(-10.5,t),(10.5,t)): loft(m,[[(cx+p[0]+r*math.cos(j*math.pi/3),cy+p[1]+r*math.sin(j*math.pi/3),T0+z) for j in range(6)] for z,r in ((0,.2),(.21,.3),(.42,.2))],'Tin')
m.done()
# ── pasifler ──
SZ={'r':(1.6,.8,.42),'c':(1.6,.8,.8),'C':(2.2,1.3,1.15),'R':(2.6,1.45,.55),'X':(3.0,2.2,1.9),'T':(3.2,2.4,1.7),'N':(2.0,1.6,.45),'Y':(5.2,3.0,2.3)}
def passive(m,k,x,y,bott):
    t=k[0];w,h,d=SZ[t];an={'h':0,'v':90,'d':45}[k[1]]
    xf=Matrix.Translation((x,y,0 if bott else T0))@Matrix.Rotation(math.radians(an),4,'Z')@(Matrix.Diagonal((1,-1,-1,1)) if bott else Matrix.Identity(4))
    if t in 'TY':
        for s in (-1,1): box(m,s*(w/2-.1),0,0,.7,h*.7,d*.45,'Tin',xf=xf)
        box(m,0,0,.1,w-.4,h,d,'Tant',bev=.18,xf=xf);box(m,-w/2+.75,0,d+.1,.45,h*.8,.01,'White',xf=xf);return
    if t=='N':
        box(m,0,0,.02,w,h-.35,d,'Res',xf=xf)
        for i in range(4):
            for s in (-1,1): box(m,(i-1.5)*.5,s*(h/2-.12),0,.3,.32,d+.03,'Tin',xf=xf)
        return
    e=w*.2
    for s in (-1,1): box(m,s*(w/2-e/2),0,0,e,h,d+.02,'Tin',bev=.05,xf=xf)
    box(m,0,0,.03,w-2*e,h*.97,d-.03,'Res' if t in 'rR' else 'Cap',xf=xf)
for nme,l,b_ in (('Passives_Top',TOP,False),('Passives_Bottom',BOT,True)):
    m=M(nme)
    for k,x,y in l: passive(m,k,x,y,b_)
    if not b_:
        for px,py in ((1222,403),(1222,484),(1222,517)): passive(m,'Nh',*P(px,py),False)
        for nx,ny in (P(1243,665),P(594,840)):   # guc bobinleri
            box(m,nx,ny,T0,3.9,3.9,.5,'Tin');box(m,nx,ny,T0+.15,3.6,3.9,1.7,'Ind',bev=.3);label(m,'r47',nx,ny,T0+1.862,2.7,2.7)
        # SOT-23
        for px,py in ((318,706),(353,790),(433,795)):
            x,y=P(px,py)
            for ox,oy in ((-.95,1.15),(.95,1.15),(0,-1.15)): box(m,x+ox,y+oy,T0,.45,.75,.35,'Tin')
            box(m,x,y,T0+.1,2.9,1.4,1.0,'Chip',bev=.12)
        x,y=P(1176,447);xf=rot(x,y,45)   # 24 MHz kristal
        box(m,0,0,T0,3.2,2.5,.45,'White',xf=xf);box(m,0,0,T0+.45,2.8,2.1,.35,'Nickel',bev=.12,xf=xf)
    else:
        for px,py in ((510,800),(722,765),(1388,640)):
            x,y=B(px,py);xf=Matrix.Translation((x,y,0))@Matrix.Diagonal((1,-1,-1,1))
            for ox,oy in ((-.95,1.15),(.95,1.15),(0,-1.15)): box(m,ox,oy,0,.45,.75,.35,'Tin',xf=xf)
            box(m,0,0,.1,2.9,1.4,1.0,'Chip',bev=.12,xf=xf)
    m.done()
# ── LED yuvalari (mercek uygulamada yanar) ──
m=M('LEDs')
for x,y in [(x,LEDY) for x in SWX]+[P(393,233),P(449,233),P(309,606),P(309,640)]:
    for s in (-1,1): box(m,x+s*1.05,y,T0,.5,1.2,.35,'Gold')
    box(m,x,y,T0,2.0,1.25,.42,'LedBody');box(m,x,y,T0+.42,1.35,1.15,.38,'LedLens',bev=.14)
m.done()
# ── kayar anahtarlar: sac govde, ici oyuk yuva ──
m=M('Switches');hw,hh,hz=2.0,4.35,4.0
for x in SWX:
    y=SWY;z=T0+hz;o_=[(x+u,y+v) for u,v in rect(hw,hh)];o2=[(x+u,y+v) for u,v in rect(hw-.25,hh-.25)];i_=[(x+u,y+v) for u,v in rect(1.12,2.5)]
    L=[[(p,q,T0+.25) for p,q in o_],[(p,q,z-.25) for p,q in o_],[(p,q,z) for p,q in o2]];loft(m,L,'Nickel')
    m.add([(p,q,z) for p,q in o2]+[(p,q,z) for p,q in i_],[[i,(i+1)%4,(i+1)%4+4,i+4] for i in range(4)],'Nickel')
    m.add([(p,q,z) for p,q in i_]+[(p,q,z-.35) for p,q in i_],[[i,(i+1)%4,(i+1)%4+4,i+4] for i in range(4)],'Steel')
    m.add([(p,q,z-.35) for p,q in i_]+[(p,q,z-2.2) for p,q in i_],[[i,(i+1)%4,(i+1)%4+4,i+4] for i in range(4)]+[[4,5,6,7]],'Hole')
    for s in (-1,1): box(m,x,y+s*(hh+.12),T0-.0,1.5,.3,2.6,'Nickel',bev=.1);cyl(m,x,y+s*(hh+.15),T0+.01,1.05,.95,.1,'Gold',14)
    box(m,x,y,T0,3.7,8.4,.3,'Black')
m.done()
# ── butonlar ──
m=M('Keys')
for x,y in KEYS:
    box(m,x,y,T0+.1,6.2,6.2,2.6,'Black');box(m,x,y,T0+2.7,6.2,6.2,.35,'Steel',bev=.12)
    cyl(m,x,y,T0+3.05,2.0,1.85,.18,'Black',28)
    for sx in (-1,1):
        for sy in (-1,1):
            cyl(m,x+sx*2.25,y+sy*2.25,T0+3.05,.42,.34,.16,'Black',12)
            xo=x+sx*3.1;yy=y+sy*2.25;pr=[(0,1.5),(.75,1.5),(1.0,.15),(1.7,.15)];vs=[(xo+sx*d,yy+w,T0+q) for d,q in pr for w in (-.35,.35)]
            m.add(vs,[[k*2,k*2+2,k*2+3,k*2+1][::1 if sx<0 else -1] for k in range(3)],'Tin')
m.done()
# ── 7 parcali gostergeler: egik segmentler ──
m=M('HEX');mw,mh,mz=15.8,13.0,7.0
sh=math.tan(math.radians(7))
def segs(): # yarim genislik a, yarim yukseklik b, kalinlik t
    a,b,t,g=2.35,4.6,.95,.13;h2=t/2
    def hz(y): return [(-a+g,y),(-a+h2+g,y-h2),(a-h2-g,y-h2),(a-g,y),(a-h2-g,y+h2),(-a+h2+g,y+h2)]
    def vt(x,y0,y1): return [(x,y0+g),(x+h2,y0+h2+g),(x+h2,y1-h2-g),(x,y1-g),(x-h2,y1-h2-g),(x-h2,y0+h2+g)]
    return [hz(-b),vt(a,-b,0),vt(a,0,b),hz(b),vt(-a,0,b),vt(-a,-b,0),hz(0)]
for hx in HEXX:
    box(m,hx,HEXY,T0+.3,mw,mh,mz-.5,'SegBody');box(m,hx,HEXY,T0+mz-.2,mw,mh,.2,'SegFace',bev=.06)
    m.add([(hx-.05,HEXY-mh/2,T0+mz+.004),(hx+.05,HEXY-mh/2,T0+mz+.004),(hx+.05,HEXY+mh/2,T0+mz+.004),(hx-.05,HEXY+mh/2,T0+mz+.004)],[[0,1,2,3]],'SegBody')
    for dx in (-3.82,3.82):
        x0=hx+dx-.35
        for s in segs(): m.add([(x0+p-q*sh,HEXY+q,T0+mz+.012) for p,q in s],[list(range(6))],'Cream')
        cyl(m,x0+3.05,HEXY+4.75,T0+mz+.005,.5,.5,.007,'Cream',16)
m.done()
# ── JP6: 5V kilitli 2 pin ──
m=M('JP6');x0,x1,y0,y1=.2,6.0,55.6,61.2;z=T0+6.0;w=.75
o_=[(x0,y0),(x1,y0),(x1,y1),(x0,y1)];i_=[(x0+w,y0+w),(x1-w,y0+w),(x1-w,y1-w),(x0+w,y1-w)]
m.add([(p,q,h) for h in (T0,z) for p,q in o_],[[i,(i+1)%4,(i+1)%4+4,i+4] for i in range(4)],'White');m.add([(p,q,z) for p,q in o_]+[(p,q,z) for p,q in i_],[[i,(i+1)%4,(i+1)%4+4,i+4] for i in range(4)],'White')
m.add([(p,q,z) for p,q in i_]+[(p,q,T0+1.4) for p,q in i_],[[i,(i+1)%4,(i+1)%4+4,i+4] for i in range(4)]+[[4,5,6,7]],'White')
for y in (57.15,59.65): pin(m,2.95,y,T0+1.4,T0+5.4,'Tin')
box(m,x1-.35,58.4,T0+1.4,.9,1.6,3.6,'White',bev=.1);m.done()
# ── alt lehimler ──
m=M('Solder')
pts=[(x,y) for x in GPX for y in GPY]+[(x,y) for _,xs,y in ARD for x in xs]+ICSP+VPIN+[(2.95,57.15),(2.95,59.65)]
pts+=[(hx+o,HEXY+(i-2)*2.54) for hx in HEXX for o in (-6.35,-1.27,1.27,6.35) for i in range(5)]
pts+=[(x,SWY+(i-1)*2.0) for x in SWX for i in range(3)]+[(11.9,23.25),(11.9,25.75),(9.9,23.25),(9.9,25.75)]
for p in pts: solder(m,*p,.85 if len(p)==2 else 1)
for x in SWX:
    for s in (-1,1): solder(m,x,SWY+s*4.0,1.15)
for p in ((7.2,18.48),(7.2,30.52)): solder(m,*p,1.5)
for y in (10.5,35.5): solder(m,86.8,y,2.4)
m.done()
bpy.context.view_layer.update()
obs=list(c.objects);tri=sum(len(p.vertices)-2 for o in obs for p in o.data.polygons)
co=[o.matrix_world@Vector(v) for o in obs for v in o.bound_box];print('obj',len(obs),'ucgen',tri,[round(f(v[i] for v in co),2) for i in range(3) for f in (min,max)])
