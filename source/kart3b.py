# Mali Academy 3B kart kutuphanesi: konnektor, yonga, anahtar, gosterge ve pasif parcalar.
# Olculer mm; x karttan sola gore saga, y ust kenardan asagi, z kart altindan yukari. Lisans: LICENSE dosyasi.
import bpy,bmesh,math,os,sys
from mathutils import Vector,Matrix
from mathutils.geometry import tessellate_polygon
T0=1.6
PFX='KART'
class G: W=H=100;ATL={};ATLW=1024;ATLH=512;DIR='';col=None
MATS={}
def lin(h): 
    v=[int(h[i:i+2],16)/255 for i in (0,2,4)];return [x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in v]+[1]
def mat(n,col,met=0,rough=.5,img=None):
    m=bpy.data.materials.get('MAT_'+PFX+'_'+n) or bpy.data.materials.new('MAT_'+PFX+'_'+n)
    m.use_nodes=True;nt=m.node_tree;nt.nodes.clear()
    b=nt.nodes.new('ShaderNodeBsdfPrincipled');o=nt.nodes.new('ShaderNodeOutputMaterial');nt.links.new(b.outputs[0],o.inputs[0])
    b.inputs['Base Color'].default_value=lin(col);b.inputs['Metallic'].default_value=met;b.inputs['Roughness'].default_value=rough
    if img:
        p=os.path.join(G.DIR,img);nm=PFX+'_'+img;old=bpy.data.images.get(nm)
        if old: bpy.data.images.remove(old)
        i=nt.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(p);i.image.name=nm;nt.links.new(i.outputs[0],b.inputs['Base Color'])
    m['native']=1;m.diffuse_color=lin(col);MATS[n]=m

def init(dir_,pfx,w,h,atl,atlwh=(1024,512),extra=()):
    global PFX,c
    PFX=pfx;G.DIR=dir_;G.W,G.H=w,h;G.ATL=atl;G.ATLW,G.ATLH=atlwh;MATS.clear();n='COL_'+pfx
    c=bpy.data.collections.get(n)
    if c:
        for o in list(c.objects): bpy.data.objects.remove(o,do_unlink=True)
    else:
        c=bpy.data.collections.new(n);bpy.context.scene.collection.children.link(c)
    for a in [('PcbTop','0c3269',0,.42,'top.jpg'),('PcbBot','0c3269',0,.42,'bot.jpg'),('Label','1d1e21',0,.55,'atlas.jpg'),('Edge','3f5a4a',0,.7),('Black','141416',0,.5),('Hole','050506',0,.95),('Chip','1d1e21',0,.55),
     ('Nickel','c9ccd0',1,.24),('Steel','a3a7ad',1,.38),('Tin','b9bdc2',1,.36),('Gold','d9a63a',1,.27),('Brass','c49a45',1,.33),('White','cfccc2',0,.55),('Cream','b8ae8c',0,.5),
     ('SegFace','6d788b',0,.5),('SegBody','bdb8a8',0,.65),('Cap','b79a6d',0,.55),('Res','18191b',0,.5),('Tant','3a3d42',0,.5),('Ind','5b5f66',0,.6),('Subst','1d4a33',0,.5),('LedBody','ece8d8',0,.4),('LedLens','c9c47a',0,.25)]: mat(*a)
    for a in extra: mat(*a)
class M:
    def __init__(s,name): s.n=name;s.v=[];s.f=[];s.m=[];s.u=[];s.names=[];s.s=[];s.smooth=False;s.base=None
    def mi(s,n):
        if n not in s.names: s.names.append(n)
        return s.names.index(n)
    def add(s,vs,fs,mt,uv=None,xf=None):
        b=len(s.v);X_=(s.base@xf) if (s.base and xf) else (s.base or xf);s.v+=[tuple(X_@Vector(p)) if X_ else tuple(p) for p in vs];k=s.mi(mt)
        for i,f in enumerate(fs): s.f.append([b+j for j in f]);s.s.append(s.smooth);s.m.append(k);s.u.append(uv[i] if uv else None)
    def done(s,smooth=False):
        me=bpy.data.meshes.new('SM_'+PFX+'_'+s.n);me.from_pydata([(x-G.W/2,G.H/2-y,z) for x,y,z in s.v],[],[f[::-1] for f in s.f])
        for n in s.names: me.materials.append(MATS[n])
        ul=me.uv_layers.new(name='UVMap',do_init=False)
        for p,k,u,sm in zip(me.polygons,s.m,s.u,s.s):
            p.material_index=k;p.use_smooth=sm
            for l,q in zip(p.loop_indices,u[::-1] if u else [(0,0)]*len(p.loop_indices)): ul.data[l].uv=q
        o=bpy.data.objects.new('SM_'+PFX+'_'+s.n,me);c.objects.link(o);return o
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
    x0,y0,x1,y1=[q/(G.ATLW if i%2==0 else G.ATLH) for i,q in enumerate(G.ATL[k])]
    uv=[(x0,1-y0),(x1,1-y0),(x1,1-y1),(x0,1-y1)];uv=uv[turn:]+uv[:turn]
    a,b=w/2,h/2;m.add([(cx-a,cy-b,z),(cx+a,cy-b,z),(cx+a,cy+b,z),(cx-a,cy+b,z)],[[0,1,2,3]],'Label',[uv],xf)
def solder(m,x,y,big=1):
    n=8;L=[]
    for z,r in ((0,.82*big),(-.35,.62*big),(-.95,.36*big),(-1.45,.27*big)): L.append([(x+r*math.cos(2*math.pi*i/n),y+r*math.sin(2*math.pi*i/n),z) for i in range(n)])
    vs=[p for l in L for p in l];fs=[[k*n+(i+1)%n,k*n+i,(k+1)*n+i,(k+1)*n+(i+1)%n] for k in range(3) for i in range(n)]+[list(range(3*n,4*n))[::-1]]
    o=m.smooth;m.smooth=True;m.add(vs,fs,'Tin');m.smooth=o

def pin(m,x,y,z0,z1,mt='Gold',s=.32): box(m,x,y,z0,2*s,2*s,z1-z0,mt,bev=.2)

def place(x,y,ang=0,ox=0,oy=0): return Matrix.Translation((x,y,0))@Matrix.Rotation(math.radians(ang),4,'Z')@Matrix.Translation((-ox,-oy,0))
def pcb(holes,r=0):
    m=M('PCB');W,H=G.W,G.H
    outer=[(0,0),(W,0),(W,H),(0,H)] if not r else [(cx+r*math.cos(math.radians(a0+15*i)),cy+r*math.sin(math.radians(a0+15*i))) for cx,cy,a0 in ((r,r,180),(W-r,r,270),(W-r,H-r,0),(r,H-r,90)) for i in range(7)]
    for z,mt,flip in ((T0,'PcbTop',0),(0,'PcbBot',1)):
        loops=[[Vector((x,y,0)) for x,y in outer]]+[[Vector((x+r*math.cos(-2*math.pi*i/k),y+r*math.sin(-2*math.pi*i/k),0)) for i in range(k)] for x,y,r,k in holes]
        fl=[p for l in loops for p in l];tr=tessellate_polygon(loops);vs=[(p.x,p.y,z) for p in fl];fs=[];uv=[]
        for t in tr:
            a,b,d=[fl[i] for i in t];cr=(b.x-a.x)*(d.y-a.y)-(b.y-a.y)*(d.x-a.x);t=list(t)
            if (cr<0)!=bool(flip): t=t[::-1]
            fs.append(t);uv.append([((fl[i].x if not flip else W-fl[i].x)/W,1-fl[i].y/H) for i in t])
        m.add(vs,fs,mt,uv)
    n=len(outer);m.add([(x,y,z) for z in (0,T0) for x,y in outer],[[i,(i+1)%n,(i+1)%n+n,i+n] for i in range(n)],'Edge')
    for x,y,r,k in holes: tubeinner(m,x,y,0,r,T0,'Gold',k)
    m.done()
def standoff(m,x,y,h=9,mt='Brass'):
    cyl(m,x,y,-h,3.05,3.05,h,mt,6,cap=False);ring(m,x,y,-h,1.5,3.05,mt,6,up=False);tubeinner(m,x,y,-h,1.5,min(6,h),'Hole',12)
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
def gpio40(m,x,y,ang=0):
    """2x20 kutulu header; centik yerel +y duvarinda"""
    m.base=place(x,y,ang)
    cx=cy=0;w,h,zt=58.3,8.9,T0+9.0;iw,ih=56.0,6.5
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
    for x in [(i-9.5)*2.54 for i in range(20)]:
        for y in (-1.27,1.27): pin(m,x,y,T0+2.4,T0+8.0)
    # ucgen: 1 numarali pin isareti
    m.add([(xr-3.2,yo+.02,T0+7.6),(xr-4.8,yo+.02,T0+7.6),(xr-4.0,yo+.02,T0+6.2)],[[2,1,0]],'White')
    m.base=None
def socket(m,pts,h):
    xs=sorted({p[0] for p in pts});ys=sorted({p[1] for p in pts});p=1.27
    x0,x1,y0,y1=xs[0]-p,xs[-1]+p,ys[0]-p,ys[-1]+p;z=T0+h
    m.add([(x,y,q) for q in (T0,z) for x,y in ((x0,y0),(x1,y0),(x1,y1),(x0,y1))],[[i,(i+1)%4,(i+1)%4+4,i+4] for i in range(4)],'Black')
    for x,y in pts:
        a=[(x+u,y+v,z) for u,v in rect(p,p)];b=[(x+u,y+v,z) for u,v in rect(.72,.72)];d=[(x+u,y+v,z-.75) for u,v in rect(.42,.42)];e=[(x+u,y+v,z-4.5) for u,v in rect(.42,.42)]
        m.add(a+b,[[i,(i+1)%4,(i+1)%4+4,i+4] for i in range(4)],'Black');m.add(b+d,[[i,(i+1)%4,(i+1)%4+4,i+4] for i in range(4)],'Black');m.add(d+e,[[i,(i+1)%4,(i+1)%4+4,i+4] for i in range(4)],'Hole');m.add(e,[[0,1,2,3]],'Hole')
        for s in (-1,1): m.add([(x-.3,y+s*.40,z-1.0),(x+.3,y+s*.40,z-1.0),(x+.3,y+s*.17,z-2.0),(x-.3,y+s*.17,z-2.0)],[[0,1,2,3] if s<0 else [3,2,1,0]],'Gold')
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

def usb_b(m,x,y,ang=0,ust=True):
    """agiz x,y noktasinda, yerel -x yonune bakar"""
    m.base=place(x,y,ang,-2.7,24.5)
    cy=24.5;cz=T0+5.6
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
    if ust: box(m,2.0,cy,cz+5.45,3.6,3.0,.14,'Steel',bev=.05);box(m,9.5,cy,cz+5.45,3.6,3.0,.14,'Steel',bev=.05)
    for y in (18.48,30.52): box(m,7.2,y,.0,2.2,.5,T0+3,'Tin',open_bottom=False)
    m.base=None
def dsh(w1,w2,h,r,cy,cz):   # D: ustu genis
    pts=[(w1/2,h/2),(-w1/2,h/2),(-w2/2,-h/2),(w2/2,-h/2)];o=[]
    for i,(y,z) in enumerate(pts):
        p0=Vector(pts[i-1]);p=Vector((y,z));p1=Vector(pts[(i+1)%4]);u=(p0-p).normalized();v=(p1-p).normalized();ang=u.angle(v);t=r/math.tan(ang/2);C=p+(u+v).normalized()*(r/math.sin(ang/2))
        s=p+u*t-C;e=p+v*t-C;a0=math.atan2(s.y,s.x);a1=math.atan2(e.y,e.x);d=(a1-a0+math.pi)%(2*math.pi)-math.pi
        for k in range(6): a=a0+d*k/5;o.append((cy+C.x+r*math.cos(a),cz+C.y+r*math.sin(a)))
    return o

def vga15(m,x,y,ang=0,pins=(5,5,5),col='Black'):
    """kabuk ucu x,y noktasinda, yerel +x yonune bakar"""
    m.base=place(x,y,ang,102.4,23)
    cy=23.0;cz=T0+6.35
    box(m,87.8,cy,T0,12.0,17.6,11.6,col,bev=.35)
    box(m,87.6,cy,T0,11.6,30.6,2.6,col,bev=.2)
    box(m,95.6,cy,T0-.4,3.6,31.0,13.0,col,bev=.4,open_bottom=False)
    po=dsh(17.6,15.6,9.2,2.6,cy,cz);pi_=dsh(16.9,14.9,8.5,2.3,cy,cz)
    base=dsh(21.5,19.8,12.0,3.2,cy,cz)
    m.add(X(97.45,base)+X(97.95,base),[[i,(i+1)%24,(i+1)%24+24,i+24] for i in range(24)],'Nickel');side(m,102.4,po,pi_,5.0,1.0,1,'Nickel','Nickel','Black')
    fl=[Vector((y,z,0)) for y,z in base]+[Vector((y,z,0)) for y,z in po[::-1]];fs=[]
    for t in tessellate_polygon([fl[:24],fl[24:]]):
        A,B_,D=[fl[i] for i in t];t=list(t)
        if (B_.x-A.x)*(D.y-A.y)-(B_.y-A.y)*(D.x-A.x)<0: t=t[::-1]
        fs.append(t)
    m.add([(97.95,p.x,p.y) for p in fl],fs,'Nickel')
    for r_,z_ in enumerate((2.0,0,-2.0) if len(pins)==3 else (1.45,-1.45)):
        for i in range(pins[r_]):
            y=cy+(i-(pins[r_]-1)/2)*(2.29 if len(pins)==3 else 2.77)+((.57 if r_==1 else -.57) if len(pins)==3 else 0);k=12;F=101.42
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
    m.base=None
def ic(name,cx,cy,bw,bh,hh,sides,n,pitch,span,lw,z=T0,lab=None,labs=None,turn=0,flip=False,dot=(-1,1),bott=False,ang=0):
    m=M(name);S=-1 if bott else 1;z=0 if bott else T0
    xf=Matrix.Translation((cx,cy,z))@Matrix.Rotation(math.radians(ang),4,'Z')@(Matrix.Diagonal((1,-1,-1,1)) if bott else Matrix.Identity(4))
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
def lga(name,cx,cy,w,h,hh,npx,npy,pitch,lab=None,bott=False):
    m=M(name);xf=Matrix.Translation((cx,cy,0 if bott else T0))@(Matrix.Diagonal((1,-1,-1,1)) if bott else Matrix.Identity(4))
    box(m,0,0,.03,w,h,hh,'Chip',bev=.06,xf=xf)
    for nn,ax in ((npx,0),(npy,1)):
        for i in range(nn):
            t=(i-(nn-1)/2)*pitch
            for s in (-1,1):
                p=(t,s*(h/2+.08)) if ax==0 else (s*(w/2+.08),t);box(m,*p,.0,*((.26,.42) if ax==0 else (.42,.26)),.1,'Tin',xf=xf)
    if lab: label(m,lab,0,0,hh+.045,w*.8,h*.75,xf=xf)
    m.done()
SZ={'r':(1.6,.8,.42),'c':(1.6,.8,.8),'C':(2.2,1.3,1.15),'R':(2.6,1.45,.55),'X':(3.0,2.2,1.9),'T':(3.2,2.4,1.7),'N':(2.0,1.6,.45),'Y':(5.2,3.0,2.3),'a':(1.05,.55,.55),'q':(1.05,.55,.36)}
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
    for s in (-1,1): box(m,s*(w/2-e/2),0,0,e,h,d+.02,'Tin',bev=.05 if w>1.2 else 0,xf=xf)
    box(m,0,0,.03,w-2*e,h*.97,d-.03,'Res' if t in 'rRq' else 'Cap',xf=xf)

def slide(m,x,y,hw=2.0,hh=4.35,hz=4.0,iw=1.12,ih=2.5):
    z=T0+hz;o_=[(x+u,y+v) for u,v in rect(hw,hh)];o2=[(x+u,y+v) for u,v in rect(hw-.25,hh-.25)];i_=[(x+u,y+v) for u,v in rect(1.12,2.5)]
    L=[[(p,q,T0+.25) for p,q in o_],[(p,q,z-.25) for p,q in o_],[(p,q,z) for p,q in o2]];loft(m,L,'Nickel')
    m.add([(p,q,z) for p,q in o2]+[(p,q,z) for p,q in i_],[[i,(i+1)%4,(i+1)%4+4,i+4] for i in range(4)],'Nickel')
    m.add([(p,q,z) for p,q in i_]+[(p,q,z-.35) for p,q in i_],[[i,(i+1)%4,(i+1)%4+4,i+4] for i in range(4)],'Steel')
    m.add([(p,q,z-.35) for p,q in i_]+[(p,q,z-2.2) for p,q in i_],[[i,(i+1)%4,(i+1)%4+4,i+4] for i in range(4)]+[[4,5,6,7]],'Hole')
    for s in (-1,1): box(m,x,y+s*(hh+.12),T0-.0,1.5,.3,2.6,'Nickel',bev=.1);cyl(m,x,y+s*(hh+.15),T0+.01,1.05,.95,.1,'Gold',14)
    box(m,x,y,T0,3.7,8.4,.3,'Black')
def segs(): # yarim genislik a, yarim yukseklik b, kalinlik t
    a,b,t,g=2.35,4.6,.95,.13;h2=t/2
    def hz(y): return [(-a+g,y),(-a+h2+g,y-h2),(a-h2-g,y-h2),(a-g,y),(a-h2-g,y+h2),(-a+h2+g,y+h2)]
    def vt(x,y0,y1): return [(x,y0+g),(x+h2,y0+h2+g),(x+h2,y1-h2-g),(x,y1-g),(x-h2,y1-h2-g),(x-h2,y0+h2+g)]
    return [hz(-b),vt(a,-b,0),vt(a,0,b),hz(b),vt(-a,0,b),vt(-a,-b,0),hz(0)]

def tact6(m,x,y):
    box(m,x,y,T0+.1,6.2,6.2,2.6,'Black');box(m,x,y,T0+2.7,6.2,6.2,.35,'Steel',bev=.12)
    cyl(m,x,y,T0+3.05,2.0,1.85,.18,'Black',28)
    for sx in (-1,1):
        for sy in (-1,1):
            cyl(m,x+sx*2.25,y+sy*2.25,T0+3.05,.42,.34,.16,'Black',12)
            xo=x+sx*3.1;yy=y+sy*2.25;pr=[(0,1.5),(.75,1.5),(1.0,.15),(1.7,.15)];vs=[(xo+sx*d,yy+w,T0+q) for d,q in pr for w in (-.35,.35)]
            m.add(vs,[[k*2,k*2+2,k*2+3,k*2+1][::1 if sx<0 else -1] for k in range(3)],'Tin')

# ═════════ yana bakan konnektorler: agiz (x,y) noktasinda, yerel -x yonune bakar; ang=90 ust kenar, 180 sag kenar ═════════
def tubex(m,x0,x1,r0,r1,cy,cz,mt,n=24,inward=False,smooth=True):
    """x ekseni boyunca boru yuzeyi"""
    vs=[(x,cy+r*math.cos(2*math.pi*i/n),cz+r*math.sin(2*math.pi*i/n)) for x,r in ((x0,r0),(x1,r1)) for i in range(n)]
    fs=[[i,(i+1)%n,(i+1)%n+n,i+n] for i in range(n)]
    o=m.smooth;m.smooth=smooth;m.add(vs,fs if inward else [f[::-1] for f in fs],mt);m.smooth=o
def discx(m,x,r0,r1,cy,cz,mt,n=24):
    """-x yonune bakan halka ya da daire (r0=0)"""
    p=lambda r:[(x,cy+r*math.cos(2*math.pi*i/n),cz+r*math.sin(2*math.pi*i/n)) for i in range(n)]
    if r0<=0: m.add(p(r1),[list(range(n))],mt)
    else: m.add(p(r0)+p(r1),[[i,(i+1)%n,(i+1)%n+n,i+n] for i in range(n)],mt)
def bx(m,x0,x1,y0,y1,z0,z1,mt,bev=0): box(m,(x0+x1)/2,(y0+y1)/2,z0,abs(x1-x0),abs(y1-y0),z1-z0,mt,bev,open_bottom=False)
def spring(m,x,y,z,l=6.0,w=2.2):
    """kabuk ustundeki yayli dil: V kesik ve cukur"""
    m.add([(x,y-w*.75,z),(x,y+w*.75,z),(x+l,y+w*.4,z),(x+l,y-w*.4,z)],[[0,1,2,3]],'Hole');m.add([(x+.3,y-w*.42,z+.02),(x+.3,y+w*.42,z+.02),(x+l*.92,y+w*.3,z-.42+.45),(x+l*.92,y-w*.3,z+.03)],[[0,1,2,3]],'Steel')
def usb_a(m,x,y,ang=0,L=14.2):
    m.base=place(x,y,ang);w,h=13.2,7.0;cz=T0+h/2+.1
    side(m,0,rrect(0,cz,w,h,.5),[(-6.0,cz-2.5),(6.0,cz-2.5),(6.0,cz+2.5),(-6.0,cz+2.5)][::1],L,11,-1,'Nickel','Steel','Hole')
    bx(m,.9,10.5,-5.6,5.6,cz+.25,cz+2.1,'White')
    for i in range(4): bx(m,1.4,8.5,-3.5+i*2.33-.5,-3.5+i*2.33+.5,cz+.1,cz+.26,'Gold')
    for s in (-1,1): spring(m,1.6,s*2.9,cz+h/2+.02);bx(m,5,7,s*6.6-.2,s*6.6+.2,0,T0+2,'Tin')
    m.base=None
def audio(m,x,y,ang=0,col='AudPink',w=8.8,L=17.6,h=11.2):
    m.base=place(x,y,ang);cz=T0+h/2;q=min(2.95,h/2-.15)
    bx(m,3.4,L,-w/2,w/2,T0,T0+h,col,bev=.4)
    tubex(m,0,3.5,q,q,0,cz,col);discx(m,0,1.95,q,0,cz,col);tubex(m,0,.5,1.95,1.8,0,cz,'Gold',inward=True);tubex(m,.5,9,1.8,1.8,0,cz,'Hole',inward=True);discx(m,9,0,1.8,0,cz,'Hole')
    m.base=None
def rca(m,x,y,ang=0):
    m.base=place(x,y,ang);cz=T0+6.0
    tubex(m,0,8.2,4.1,4.1,0,cz,'Nickel');discx(m,0,3.55,4.1,0,cz,'Nickel');tubex(m,0,6,3.55,3.55,0,cz,'Steel',inward=True);discx(m,6,0,3.55,0,cz,'AudYellow')
    tubex(m,1.2,6,1.75,1.75,0,cz,'AudYellow');discx(m,1.2,1.35,1.75,0,cz,'AudYellow');tubex(m,1.2,5,1.35,1.35,0,cz,'Gold',inward=True);discx(m,5,0,1.35,0,cz,'Hole')
    tubex(m,8.2,9.0,5.6,5.6,0,cz,'Nickel');discx(m,8.2,4.1,5.6,0,cz,'Nickel');bx(m,9.0,9.7,-6.2,6.2,T0,cz+5.4,'Nickel',bev=.15)
    tubex(m,9.7,17.5,1.1,.7,0,cz-1.2,'Steel');bx(m,16.5,17.6,-.6,.6,0,cz-.6,'Tin')
    for s in (-1,1): bx(m,8.4,14.0,s*5.6-.35,s*5.6+.35,0,T0+4.6,'Nickel',bev=.1)
    m.base=None
def rj45(m,x,y,ang=0,L=21.2):
    m.base=place(x,y,ang);w,h=16.0,13.4;cz=T0+h/2
    po=rrect(0,cz,w,h,.35);a,b=5.9,3.7;c0=cz-.6
    pi_=[(a,c0-b),(a,c0+b),(-a,c0+b),(-a,c0-b),(-3.1,c0-b),(-3.1,c0-b-1.5),(-1.7,c0-b-1.5),(-1.7,c0-b-2.2),(1.7,c0-b-2.2),(1.7,c0-b-1.5),(3.1,c0-b-1.5),(3.1,c0-b)]
    side(m,0,po,pi_,L,12.5,-1,'Nickel','Hole','Hole')
    for i in range(8):
        yy=(i-3.5)*1.02;m.add([(2.2,yy-.18,c0+b-.4),(2.2,yy+.18,c0+b-.4),(9.5,yy+.18,c0-.9),(9.5,yy-.18,c0-.9)],[[0,1,2,3],[3,2,1,0]],'Gold')
    for s,col in ((-1,'LedGrn'),(1,'LedYel')): bx(m,-.05,.4,s*5.9-1.3,s*5.9+1.3,cz+4.2,cz+5.7,col)
    for s in (-1,1):
        spring(m,1.4,s*3.9,cz+h/2+.02,7.5,2.6);bx(m,3.0,8.0,s*8.0-.14,s*8.0+.14,cz-2,cz+1,'Steel');bx(m,9,10.6,s*7.8-.2,s*7.8+.2,0,T0+1,'Tin')
    m.base=None
def ps2(m,x,y,ang=0):
    m.base=place(x,y,ang);w=14.0;h=13.0;cz=T0+h/2
    bx(m,0,12.8,-w/2,w/2,T0,T0+h,'White',bev=.4);bx(m,-.25,8,-w/2-.12,w/2+.12,T0+.4,T0+h+.12,'Nickel',bev=.3)
    x0=-.3;tubex(m,x0-.02,x0+.02,5.0,5.0,0,cz,'Nickel');discx(m,x0-.03,4.45,5.1,0,cz,'Nickel',32);tubex(m,x0-.03,4,4.45,4.45,0,cz,'Steel',32,inward=True);discx(m,x0-.02,0,4.45,0,cz,'Hole',32);discx(m,x0-.05,0,3.95,0,cz,'Black',32)
    for yy,zz in ((-1.7,2.6),(1.7,2.6),(-3.0,.2),(3.0,.2),(-1.25,-2.6),(1.25,-2.6)): discx(m,x0-.07,.5,.72,yy,cz+zz,'Gold',12);discx(m,x0-.068,0,.5,yy,cz+zz,'Hole',12)
    m.add([(x0-.07,-.9,cz-.6),(x0-.07,.9,cz-.6),(x0-.07,.9,cz+.9),(x0-.07,-.9,cz+.9)],[[0,1,2,3]],'Hole');m.base=None
def dcjack(m,x,y,ang=0):
    m.base=place(x,y,ang);cz=T0+6.2
    bx(m,3.6,14.2,-4.5,4.5,T0,T0+7.0,'Black',bev=.2);tubex(m,3.6,14.2,4.5,4.5,0,cz,'Black');discx(m,14.2,0,4.5,0,cz,'Black')
    side(m,0,rrect(0,cz-.6,9.0,11.0,.8),[(3.15*math.cos(2*math.pi*i/20),cz+3.15*math.sin(2*math.pi*i/20)) for i in range(20)],3.6,3.4,-1,'Black','Black','Black')
    tubex(m,3.3,10,3.15,3.15,0,cz,'Hole',inward=True);tubex(m,1.2,9,1.0,1.0,0,cz,'Nickel');discx(m,1.2,0,1.0,0,cz,'Nickel')
    for p,q in ((13.6,0),(7.7,0),(10.7,4.6)): bx(m,p-.4,p+.4,q-1.2,q+1.2,0,T0+3,'Tin')
    m.base=None
def sma(m,x,y,ang=0,cap=True):
    m.base=place(x,y,ang);cz=T0+3.4
    bx(m,8.2,10.0,-3.2,3.2,T0-1.2,T0+6.2,'Gold',bev=.1);bx(m,10,14,-3.1,-1.9,T0-.05,T0+1,'Gold');bx(m,10,14,1.9,3.1,T0-.05,T0+1,'Gold');bx(m,10,13,-.45,.45,T0,T0+.8,'Gold')
    for i in range(9): tubex(m,1+i*.8,1.4+i*.8,2.75,3.1,0,cz,'Gold');tubex(m,1.4+i*.8,1.8+i*.8,3.1,2.75,0,cz,'Gold')
    if cap:
        tubex(m,-1,7.4,4.3,4.45,0,cz,'CapRed',28);discx(m,-1,0,3.6,0,cz,'CapRed',28);tubex(m,-1.01,-.99,3.6,4.3,0,cz,'CapRed',28)
        n=28;m.add([(7.4,4.45*math.cos(2*math.pi*i/n),cz+4.45*math.sin(2*math.pi*i/n)) for i in range(n)],[list(range(n))[::-1]],'CapRed')
    else: discx(m,1,1.2,2.75,0,cz,'Gold');discx(m,1.05,0,1.2,0,cz,'White')
    m.base=None
def sdslot(m,x,y,ang=0,w=25.4,L=27.0,yar=(3,13,7.1),bott=False):
    m.base=altyuz(x,y,ang) if bott else place(x,y,ang);z=T0;h=3.0
    bx(m,.6,L,-w/2+.6,w/2-.6,z,z+.7,'Black')
    side(m,0,rrect(0,z+h/2+.05,w,h,.3),[(-11.8,z+.75),(11.8,z+.75),(11.8,z+2.75),(-11.8,z+2.75)],L-2.4,22,-1,'Nickel','Hole','Hole')
    for i in range(9): bx(m,1.2,7.5,-9.5+i*2.45-.45,-9.5+i*2.45+.45,z+.76,z+.95,'Gold')
    zt=z+h+.06
    p0,p1,q=yar;m.add([(p0,q-.9,zt),(p0,q+.9,zt),(p1,q+.9,zt),(p1,q-.9,zt)],[[0,1,2,3]],'Hole');bx(m,p0+.4,p1-.4,q-.5,q+.5,zt-.02,zt+.08,'Steel')
    if yar!=(3,13,7.1): bx(m,p1-2.6,p1-.3,q-.85,q+.85,zt-.02,zt+.12,'Gold')
    for i in range(9): bx(m,L-2.4,L+.6,-9.5+i*2.45-.35,-9.5+i*2.45+.35,z,z+.3,'Tin')
    for s in (-1,1):
        for p in (2.5,L-5): bx(m,p,p+2,s*(w/2+.5)-.6,s*(w/2+.5)+.6,z,z+.35,'Tin')
    m.base=None
def db9(m,x,y,ang=0):
    """vga govdesi, 9 delik"""
    vga15(m,x,y,ang,pins=(5,4))
# ═════════ diger parcalar ═════════
def tant(m,x,y,w,h,d,v=False,mt='Tant',band=True):
    xf=rot(x,y,90 if v else 0)
    for s in (-1,1): box(m,s*(w/2-.1),0,T0,.9,h*.62,d*.5,'Tin',xf=xf)
    box(m,0,0,T0+.1,w-.3,h,d,mt,bev=.2,xf=xf)
    if band: box(m,-w/2+.85,0,T0+d+.1,.6,h*.84,.012,'White',xf=xf)
def osc(m,x,y,w=7.0,h=5.0,ang=0):
    xf=rot(x,y,ang)
    for sx in (-1,1):
        for sy in (-1,1): box(m,sx*(w/2-.9),sy*(h/2-.1),T0,1.4,.9,.35,'Gold',xf=xf)
    box(m,0,0,T0+.05,w,h,.9,'White',xf=xf);box(m,0,0,T0+.95,w-.5,h-.5,.55,'OscLid',bev=.2,xf=xf)
def dpak(m,x,y,w=6.6,h=6.1,leads=(-1,1),pitch=2.28,ang=0,tab=5.4):
    """ust: tab, alt: bacaklar"""
    xf=rot(x,y,ang);box(m,0,-h/2-.7,T0,tab,2.2,.5,'Tin',xf=xf);box(m,0,0,T0+.1,w,h,2.2,'Chip',bev=.25,xf=xf)
    for i in leads:
        vs=[]
        for d,z in ((h/2-.1,1.0),(h/2+1.0,1.0),(h/2+1.5,.15),(h/2+2.7,.15)): vs+=[(i*pitch-.38,d,T0+z),(i*pitch+.38,d,T0+z)]
        m.add(vs,[[k*2+1,k*2,k*2+2,k*2+3][::-1] for k in range(3)],'Tin',None,xf)
def choke(m,x,y,w=12.5,d=6.5):
    a=w/2;k=w*.2;oc=lambda s,z:[(x+s*p,y+s*q,z) for p,q in ((-a+k,-a),(a-k,-a),(a,-a+k),(a,a-k),(a-k,a),(-a+k,a),(-a,a-k),(-a,-a+k))]
    loft(m,[oc(1,T0),oc(1,T0+d-.8),oc(.93,T0+d)],'Chip',cap='Chip');cyl(m,x,y,T0+d-.02,w*.36,w*.36,.03,'Tant',32);cyl(m,x,y,T0+d+.005,w*.28,w*.28,.03,'Chip',32)
def redbutton(m,x,y):
    box(m,x,y,T0,8.6,8.6,6.5,'White',bev=.4);cyl(m,x,y,T0+6.5,2.6,2.6,1.6,'White',20);cyl(m,x,y,T0+8.1,4.3,4.3,2.6,'CapRed',32,cap=False);cyl(m,x,y,T0+10.7,4.3,3.5,.8,'CapRed',32)
def key12(m,x,y):
    """12 mm tus govdesi; kapak uygulamada hareket eder"""
    box(m,x,y,T0+.1,12,12,3.2,'Black',bev=.1);box(m,x,y,T0+3.3,11.6,11.6,.3,'Black',bev=.12);cyl(m,x,y,T0+3.6,3.6,3.5,.35,'Hole',28)
    for sx in (-1,1):
        for sy in (-1,1):
            cyl(m,x+sx*4.5,y+sy*4.5,T0+3.6,.7,.55,.2,'Chip',12);bx(m,x+sx*6.0-.2,x+sx*6.0+1.2*(sx>0)-1.2*(sx<0),y+sy*2.5-.5,y+sy*2.5+.5,0,T0+.6,'Tin');cyl(m,x+sx*6.9,y+sy*2.5,T0+.01,1.0,.9,.1,'Gold',14)
def hexmod(m,x,y,digits,cw=7.95,mh=13.0,mz=7.0):
    """yan yana gosterge blogu; x,y blok ortasi"""
    sh=math.tan(math.radians(7));w=cw*digits-.1
    box(m,x,y,T0+.3,w,mh,mz-.5,'SegBody');box(m,x,y,T0+mz-.2,w,mh,.2,'SegFace',bev=.06)
    for i in range(digits):
        x0=x+(i-(digits-1)/2)*cw-.35
        if i: m.add([(x0+.35-cw/2-.05,y-mh/2,T0+mz+.004),(x0+.35-cw/2+.05,y-mh/2,T0+mz+.004),(x0+.35-cw/2+.05,y+mh/2,T0+mz+.004),(x0+.35-cw/2-.05,y+mh/2,T0+mz+.004)],[[0,1,2,3]],'SegBody')
        for s in segs(): m.add([(x0+p-q*sh,y+q,T0+mz+.012) for p,q in s],[list(range(6))],'Cream')
        cyl(m,x0+3.05,y+4.75,T0+mz+.005,.5,.5,.007,'Cream',16)
def led(m,x,y,v=False,lens='LedLens',k=1):
    xf=rot(x,y,90 if v else 0)@Matrix.Diagonal((k,k,1,1))
    for s in (-1,1): box(m,s*1.05,0,T0,.5,1.2,.35,'Gold',xf=xf)
    box(m,0,0,T0,2.0,1.25,.42,'LedBody',xf=xf);box(m,0,0,T0+.42,1.35,1.15,.38,lens,bev=.14,xf=xf)
def rnet(m,x,y,v=False,bott=False,n=4,p=.8,w=3.2,h=1.6):
    xf=Matrix.Translation((x,y,0 if bott else T0))@Matrix.Rotation(math.radians(90 if v else 0),4,'Z')@(Matrix.Diagonal((1,-1,-1,1)) if bott else Matrix.Identity(4))
    box(m,0,0,.02,w,h-.35,.55,'Res',xf=xf)
    for i in range(n):
        for s in (-1,1): box(m,(i-(n-1)/2)*p,s*(h/2-.14),0,p*.6,.36,.58,'Tin',xf=xf)
def sot23(m,x,y,ang=0):
    xf=rot(x,y,ang)
    for ox,oy in ((-.95,1.15),(.95,1.15),(0,-1.15)): box(m,ox,oy,T0,.45,.75,.35,'Tin',xf=xf)
    box(m,0,0,T0+.1,2.9,1.4,1.0,'Chip',bev=.12,xf=xf)
def testpin(m,x,y): ring(m,x,y,T0+.02,.5,.95,'Gold',16);cyl(m,x,y,T0,.42,.36,2.2,'Gold',10)
def bga(m,cx,cy,w,lab,moldk=.95,ball=1.0,h=2.3,labw=.66):
    box(m,cx,cy,T0+.42,w,w,.56,'Subst',open_bottom=False);a=w/2*moldk;k=w*.055
    oc=lambda s,z:[(cx+s*x,cy+s*y,z) for x,y in ((-a+k,-a),(a-k,-a),(a,-a+k),(a,a-k),(a-k,a),(-a+k,a),(-a,a-k),(-a,-a+k))]
    loft(m,[oc(1,T0+.98),oc(.988,T0+h-.15),oc(.97,T0+h)],'Chip',cap='Chip');label(m,lab,cx,cy,T0+h+.015,w*labw,w*labw)
    cyl(m,cx-a+2.0,cy-a+2.0,T0+h+.005,.45,.45,.006,'Hole',16);q=w/2-.1;m.add([(cx-q,cy-q,T0+.985),(cx-q+2.2,cy-q,T0+.985),(cx-q,cy-q+2.2,T0+.985)],[[0,1,2]],'Gold')
    n=int((w-1)/ball);e=(n-1)/2*ball
    for i in range(n):
        t=i*ball-e
        for p in ((t,-e),(t,e),(-e,t),(e,t)): loft(m,[[(cx+p[0]+r*math.cos(j*math.pi/3),cy+p[1]+r*math.sin(j*math.pi/3),T0+z) for j in range(6)] for z,r in ((0,.2),(.21,.3),(.42,.2))],'Tin')
def lcd1602(m,x,y,w=81.6,h=36.6,z=T0+3.2):
    """16x2 LCD modulu: kendi karti, metal cerceve, cam, 16 lehimli bas; x,y modul ortasi"""
    box(m,x,y,z,w,h,1.5,'LcdPcb',open_bottom=False)
    for sx in (-1,1):
        for sy in (-1,1):
            px,py=x+sx*(w/2-2.6),y+sy*(h/2-2.6);cyl(m,px,py,z+1.5,2.0,2.0,.03,'Gold',20);cyl(m,px,py,z+1.53,1.7,1.6,.7,'Brass',6);cyl(m,px,py,z+2.23,.8,.8,.02,'Hole',12);cyl(m,px,py,T0,2.4,2.4,z-T0,'Brass',6,cap=False)
    bz=z+1.5;bw,bh=71.8,26.4;o=[(x+a,y+b) for a,b in rect(bw/2,bh/2)];o2=[(x+a,y+b) for a,b in rect(bw/2-1.6,bh/2-1.6)];i_=[(x+a,y+b) for a,b in rect(33.2,8.6)];g=[(x+a,y+b) for a,b in rect(32.5,7.2)]
    loft(m,[[(p,q,bz) for p,q in o],[(p,q,bz+5.2) for p,q in o],[(p,q,bz+6.6) for p,q in o2],[(p,q,bz+6.6) for p,q in i_],[(p,q,bz+5.7) for p,q in g]],'LcdBezel')
    m.add([(p,q,bz+5.7) for p,q in g],[[0,1,2,3]],'LcdGlass')
    for sx in (-20,-7,7,20):
        for sy in (-1,1): bx(m,x+sx-1,x+sx+1,y+sy*bh/2-.4,y+sy*bh/2+.4,bz,bz+.5,'Steel')
    for i in range(16):
        px=x-w/2+8+i*2.54;cyl(m,px,y-h/2+2.0,z+1.5,1.0,.35,1.5,'Tin',10);cyl(m,px,y-h/2+2.0,T0,.4,.4,z-T0,'Gold',8,cap=False)
    box(m,x-w/2+8+7.5*2.54,y-h/2+2.0,T0,41,2.5,z-T0,'Black')
    return bz+5.7
def caps_under(m,cx,cy,w,n,seed=1):
    """FPGA altindaki ayirma kondansatorleri (alt yuz)"""
    import random
    r=random.Random(seed);e=w*.32
    for i in range(n):
        a=i%8;b=i//8;passive(m,'cv' if (a+b)%3 else 'ch',cx-e+a*2*e/7+r.uniform(-.3,.3),cy-e+b*2*e/max(1,(n-1)//8)+r.uniform(-.3,.3),True)
# ═════════ Digilent tarzi kartlarin parcalari ═════════
def pmod(m,x,y,ang=0,n=6,L=8.5,rows=2,g=3.0):
    """2xN yatik disi soket; agiz (x,y), yerel -x yonune bakar. Bacaklar L+g ve L+g+2.54 uzakliginda karta iner"""
    m.base=place(x,y,ang);w=n*2.54+.5;h=5.1 if rows==2 else 2.55;ys=[(i-(n-1)/2)*2.54 for i in range(n)]
    c=[(0,-w/2),(L,-w/2),(L,w/2),(0,w/2)]
    m.add([(p,q,z) for z in (T0+.05,T0+h) for p,q in c],[[0,1,5,4],[1,2,6,5],[2,3,7,6],[4,5,6,7],[3,2,1,0]],'Black')
    zs=[T0+h/2+(r-(rows-1)/2)*2.54 for r in range(rows)]
    # on yuz: her delik icin pahli kare agiz
    yo=[-w/2]+[v+s*1.27 for v in ys for s in (-1,1)]+[w/2]
    m.add([(0,-w/2,T0+.05),(0,ys[0]-1.27,T0+.05),(0,ys[0]-1.27,T0+h),(0,-w/2,T0+h),(0,ys[-1]+1.27,T0+.05),(0,w/2,T0+.05),(0,w/2,T0+h),(0,ys[-1]+1.27,T0+h)],[[3,2,1,0],[7,6,5,4]],'Black')
    for v in ys:
        for z in zs:
            k=lambda a,b,d:[(d,v-a,z-b),(d,v+a,z-b),(d,v+a,z+b),(d,v-a,z+b)]
            L_=[k(1.27,h/rows/2,0),k(.8,.8,0),k(.42,.42,.55),k(.42,.42,5)]
            for i,mt in ((0,'Black'),(1,'Black'),(2,'Hole')): m.add(L_[i]+L_[i+1],[[j,(j+1)%4,(j+1)%4+4,j+4][::-1] for j in range(4)],mt)
            m.add(L_[3],[[3,2,1,0]],'Hole')
        for r,z in enumerate(zs):
            e=L+g+r*2.54;s=.28
            bx(m,L-.1,e+s,v-s,v+s,z-s,z+s,'Gold');bx(m,e-s,e+s,v-s,v+s,-1.6,z-s,'Gold')
    m.base=None
def pmod_pads(x,y,ang,n=6,L=8.5,rows=2,g=3.0):
    M_=place(x,y,ang);return [tuple((M_@Vector((L+g+r*2.54,(i-(n-1)/2)*2.54,0)))[:2]) for i in range(n) for r in range(rows)]
def altyuz(x,y,ang): return place(x,y,ang)@Matrix.Diagonal((1,-1,-1,1))@Matrix.Translation((0,0,-T0))
def usb_micro(m,x,y,ang=0,bott=False):
    m.base=altyuz(x,y,ang) if bott else place(x,y,ang);cz=T0+1.35
    po=[(3.75,cz+1.25),(-3.75,cz+1.25),(-3.75,cz-.2),(-2.9,cz-1.25),(2.9,cz-1.25),(3.75,cz-.2)];pi_=[(3.45,cz+.98),(-3.45,cz+.98),(-3.45,cz-.1),(-2.75,cz-.95),(2.75,cz-.95),(3.45,cz-.1)]
    side(m,.35,po,pi_,5.1,4.2,-1,'Nickel','Steel','Hole')
    m.add([(0,y_*1.07,z+(.18 if z>cz else -.12)) for y_,z in po]+[(.36,y_,z) for y_,z in po],[[i,(i+1)%6,(i+1)%6+6,i+6][::-1] for i in range(6)]+[[i,(i+1)%6,(i+1)%6+6,i+6] for i in range(6)],'Nickel')
    bx(m,.8,4.4,-1.9,1.9,cz+.15,cz+.6,'Black')
    for i in range(5): bx(m,1.0,4,(i-2)*.65-.18,(i-2)*.65+.18,cz+.05,cz+.16,'Gold');bx(m,5.2,6.4,(i-2)*.65-.2,(i-2)*.65+.2,T0,T0+.25,'Tin')
    for s in (-1,1): bx(m,1.6,2.0,s*1.95-.3,s*1.95+.3,cz+1.25,cz+1.27,'Hole');bx(m,2.0,3.6,s*3.9-.35,s*3.9+.35,T0-.02,T0+.7,'Tin');bx(m,4.7,6.0,s*3.2-.6,s*3.2+.6,T0-.02,T0+.35,'Tin')
    m.base=None
def slideb(m,x,y,w=5.7,l=12.0,h=6.4,ang=0,knob=None,mt='Black',iw=1.75,il=3.6):
    """siyah govdeli surgulu anahtar; iki ucunda pertinaks taban gorunur. knob: sabit kol konumu (-1/1)"""
    m.base=place(x,y,ang);a,b=w/2,l/2;z=T0+h
    pt='Pert' if mt=='Black' else 'Chip';box(m,0,0,T0,w-.5,l+(.3 if mt=='Black' else 0),1.0,pt)
    r=lambda p,q,zz:[(u,v,zz) for u,v in rect(p,q)]
    loft(m,[r(a,b,T0+.7),r(a,b,z-.3),r(a-.3,b-.3,z),r(iw,il,z),r(iw-.1,il-.1,z-2.6)],mt);m.add(r(iw-.1,il-.1,z-2.6),[[0,1,2,3]],'Hole')
    if mt=='Black':
        for s in (-1,1): bx(m,-a+.55,a-.55,s*b-.04,s*b+.1,T0+.7,T0+h*.66,'Pert')
    else:
        for s in (-1,1): bx(m,-1.1,1.1,s*(b+.12)-.12,s*(b+.12)+.12,-1.0,T0+3,'Nickel')
    if knob is not None:
        k=knob*(il-2.05);box(m,0,k,z-2.4,iw*2-.3,3.2,5.0,'Black',bev=.3)
        for i in range(5): bx(m,-iw+.3,iw-.3,k-1.2+i*.6-.12,k-1.2+i*.6+.12,z+2.6,z+2.72,'Chip')
    m.base=None
def tact(m,x,y,ang=0,s=5.2,span=9.2,legs=1.5,cap=None,r=1.3,h=1.9,plate='Steel'):
    """SMD tus, bacaklar yerel x yonunde; cap: kapak malzemesi (None: uygulamada hareketli)"""
    m.base=place(x,y,ang);box(m,0,0,T0+.1,s,s,h-.3,'Black',bev=.1);box(m,0,0,T0+h-.2,s-.15,s-.15,.25,plate,bev=.08);cyl(m,0,0,T0+h+.05,r+.35,r+.3,.05,'Hole',24)
    for sx in (-1,1):
        for sy in (-1,1):
            cyl(m,sx*s*.38,sy*s*.38,T0+h+.05,.4,.33,.14,'Black',12)
            p=[(s/2-.05,h*.5),(s/2+.5,h*.5),(s/2+.75,.15),(span/2,.15)];vs=[(sx*d,sy*legs+q,T0+z) for d,z in p for q in (-.5,.5)]
            m.add(vs,[[k*2,k*2+2,k*2+3,k*2+1][::1 if sx<0 else -1] for k in range(3)],'Tin');bx(m,sx*(span/2-.55)-.75,sx*(span/2-.55)+.75,sy*legs-.75,sy*legs+.75,T0-.01,T0+.08,'Tin')
    if cap: cyl(m,0,0,T0+h+.05,r,r*.93,1.4,cap,28)
    m.base=None
def header(m,x,y,n,ang=0,rows=1,shunt=None,h=8.6,col='JmpBlue',p=2.54):
    """dik erkek baslik, yerel x boyunca n pin; shunt: takili jumperin ilk pini"""
    m.base=place(x,y,ang)
    for r in range(rows):
        for i in range(n):
            u,v=(i-(n-1)/2)*p,(r-(rows-1)/2)*p;k=.98*p/2.54
            loft(m,[[(u+a*q,v+b*q,z) for a,b in ((-1.27+.4,-1.22),(1.27-.4,-1.22),(1.27,-.8),(1.27,.8),(1.27-.4,1.22),(-1.27+.4,1.22),(-1.27,.8),(-1.27,-.8))] for z,q in ((T0,k),(T0+2.5*p/2.54,k))],'Black',cap='Black');pin(m,u,v,-1.5,T0+h,s=.32*p/2.54)
    if shunt is not None:
        for r in range(rows if rows==1 else 1):
            u=(shunt+.5-(n-1)/2)*p;a,b,z0,z1=2.45,1.2,T0+2.6,T0+h+.1
            o=[(u+c,d) for c,d in rect(a,b)];i_=[(u+c,d) for c,d in rect(a-.45,b-.4)]
            loft(m,[[(c,d,z) for c,d in o] for z in (z0,z1)]+[[(c,d,z1) for c,d in i_],[(c,d,z1-1.2) for c,d in i_]],col);m.add([(c,d,z1-1.2) for c,d in i_],[[0,1,2,3]],'Hole')
    m.base=None
def seg7n(m,x,y,digits,cw,w,l,h=6.2,sc=.775,face='DispFace',body='SegBody',colon=None,dy=0,gaps=None):
    """yan yana cok haneli modul; sc: DE10-Lite hanesine gore boy (1 = 9,2 mm)"""
    sh=math.tan(math.radians(7));box(m,x,y,T0+.3,w,l,h-.5,body);box(m,x,y,T0+h-.2,w-.05,l-.05,.2,face,bev=.06);z=T0+h
    for i in range(digits):
        x0=x+(i-(digits-1)/2)*cw-.35*sc
        for s in segs(): m.add([(x0+(p-q*sh)*sc,y+dy+q*sc,z+.012) for p,q in s],[list(range(6))],'SegOff')
        cyl(m,x0+3.05*sc,y+dy+4.75*sc,z+.005,.5*sc,.5*sc,.007,'SegOff',16)
    for a,b in colon or (): cyl(m,a,b,z+.005,.5,.5,.007,'SegOff',16)
def csbga(m,cx,cy,w,h,lab,hh=1.2,labw=.86,pitch=.8,turn=0,kose=True):
    """kalibi kenara kadar gelen kucuk BGA"""
    box(m,cx,cy,T0+.25,w,h,.35,'Subst',open_bottom=False);box(m,cx,cy,T0+.6,w-.04,h-.04,hh-.6,'Chip',bev=.05)
    if lab: label(m,lab,cx,cy,T0+hh+.012,*((min(w*labw,h*labw*.72),h*labw) if turn%2 else (w*labw,h*labw)),turn=turn)
    if kose: cyl(m,cx-w/2+.9,cy-h/2+.9,T0+hh+.006,.25,.25,.006,'Label',12)
    for nn,L,o in ((int((w-.8)/pitch),w,0),(int((h-.8)/pitch),h,1)):
        for i in range(nn):
            t=(i-(nn-1)/2)*pitch
            for s in (-1,1):
                p=(cx+t,cy+s*((h if o==0 else w)/2-.55)) if o==0 else (cx+s*(w/2-.55),cy+t);cyl(m,p[0],p[1],T0,.2,.2,.26,'Tin',6,cap=False)
def ayak(m,x,y,h=4.0,r=4.0):
    k=20;loft(m,[[(x+q*math.cos(-2*math.pi*i/k),y+q*math.sin(-2*math.pi*i/k),z) for i in range(k)] for z,q in ((0,r),(-h+.8,r*.9),(-h,r*.7))],'Rubber',cap='Rubber')
def hdmi(m,x,y,ang=0,w=14.5,h=5.9,L=11.0,ayak_=(1.8,7.4)):
    m.base=place(x,y,ang);cz=T0+h/2+.1;a=w/2;b=h/2;po=[(a,cz+b),(-a,cz+b),(-a,cz-b+1.7),(-a+1.9,cz-b),(a-1.9,cz-b),(a,cz-b+1.7)];q=.4;pi_=[(a-q,cz+b-q),(-a+q,cz+b-q),(-a+q,cz-b+1.8),(-a+2.05,cz-b+q),(a-2.05,cz-b+q),(a-q,cz-b+1.8)]
    side(m,0,po,pi_,L,8,-1,'Nickel','Steel','Hole');bx(m,1.0,8,-5.2,5.2,cz-.2,cz+.9,'Black')
    for i in range(10): bx(m,1.4,7,(i-4.5)*1.0-.2,(i-4.5)*1.0+.2,cz+.88,cz+.96,'Gold')
    for s in (-1,1):
        spring(m,2.0,s*3.2,cz+b+.02,4.6,2.0)
        for p in ayak_: bx(m,p,p+2,s*(a+.15)-.2,s*(a+.15)+.2,-.8,T0+3,'Tin')
    m.base=None
def dpslide(m,x,y,w,l,h,ang=0): slideb(m,x,y,w,l,h,ang)
def microsd(m,x,y,ang=0,bott=False):
    """microSD yuvasi; agiz (x,y), yerel -x yonune bakar"""
    b=place(x,y,ang);m.base=b@Matrix.Diagonal((1,-1,-1,1))@Matrix.Translation((0,0,-T0)) if bott else b
    z=T0;bx(m,.4,14.6,-6.8,6.8,z,z+.35,'Black')
    side(m,0,rrect(0,z+1.0,14.0,1.75,.2),[(-5.7,z+.4),(5.7,z+.4),(5.7,z+1.55),(-5.7,z+1.55)],14.4,12,-1,'Nickel','Hole','Hole')
    zt=z+1.89;m.add([(5,2.6,zt),(5,4.6,zt),(12.5,4.6,zt),(12.5,2.6,zt)],[[0,1,2,3]],'Hole');bx(m,5.4,12.2,3.0,4.2,zt-.02,zt+.06,'Steel')
    for i in range(8): bx(m,14.2,15.4,(i-3.5)*1.1-.3,(i-3.5)*1.1+.3,z,z+.22,'Tin')
    for s in (-1,1):
        for p in (1.4,11.6): bx(m,p,p+1.6,s*7.3-.45,s*7.3+.45,z,z+.3,'Tin')
    m.base=None
def rgbled(m,x,y,v=False):
    xf=rot(x,y,90 if v else 0)
    for sx in (-1,1):
        for sy in (-1,1): box(m,sx*.85,sy*.55,T0,.55,.55,.3,'Gold',xf=xf)
    box(m,0,0,T0,1.9,1.8,.5,'LedBody',xf=xf);cyl(m,0,0,T0+.5,.72,.72,.02,'LedLens',18,xf=xf)
def usb_a2(m,x,y,ang=0,L=17.0):
    """cift katli USB-A"""
    m.base=place(x,y,ang);w,h=13.4,15.6;cz=T0+h/2
    fl=[Vector((p,q,0)) for p,q in rrect(0,cz,w,h,.4)];n=len(fl);ic_=[[Vector((p,q,0)) for p,q in ((-6.0,z-2.55),(6.0,z-2.55),(6.0,z+2.55),(-6.0,z+2.55))] for z in (T0+3.7,T0+11.9)]
    al=fl+ic_[0]+ic_[1];f=[]
    for t in tessellate_polygon([fl,ic_[0][::-1],ic_[1][::-1]]):
        idx=[t_ if t_<n else (n+3-(t_-n) if t_<n+4 else n+4+3-(t_-n-4)) for t_ in t];A,B_,D=[al[i] for i in idx]
        if (B_.x-A.x)*(D.y-A.y)-(B_.y-A.y)*(D.x-A.x)>0: idx=idx[::-1]
        f.append(idx[::-1])
    m.add([(0,p.x,p.y) for p in al],f,'Nickel')
    F=[(0,p.x,p.y) for p in fl];B=[(L,p.x,p.y) for p in fl];m.add(F+B,[[i,(i+1)%n,(i+1)%n+n,i+n] for i in range(n)],'Nickel');m.add(B,[list(range(n))[::-1]],'Nickel')
    for q in ic_:
        a=[(0,p.x,p.y) for p in q];b=[(11,p.x,p.y) for p in q];m.add(a+b,[[i,(i+1)%4,(i+1)%4+4,i+4][::-1] for i in range(4)],'Steel');m.add(b,[[0,1,2,3]],'Hole')
        z=(q[0].y+q[2].y)/2;bx(m,.9,10.5,-5.6,5.6,z+.2,z+2.1,'White')
        for i in range(4): bx(m,1.4,8.5,-3.5+i*2.33-.5,-3.5+i*2.33+.5,z+.05,z+.21,'Gold')
    for s in (-1,1): spring(m,1.6,s*2.9,cz+h/2+.02);bx(m,2.5,7.5,s*6.72-.05,s*6.72+.05,cz-2,cz+1.2,'Steel')
    for p in (4,11):
        for s in (-1,1): bx(m,p,p+1.8,s*6.75-.2,s*6.75+.2,-1.2,T0+1,'Tin')
    m.base=None
def minidp(m,x,y,ang=0,L=14.0):
    m.base=place(x,y,ang);w,h=8.2,5.6;cz=T0+h/2+.1
    side(m,0,rrect(0,cz,w,h,.4),[(3.6,cz+2.2),(-3.6,cz+2.2),(-3.6,cz-1.1),(-2.6,cz-2.2),(2.6,cz-2.2),(3.6,cz-1.1)],L,9,-1,'Nickel','Steel','Hole');bx(m,1.2,8.5,-2.5,2.5,cz-.6,cz+.6,'Black')
    for s in (-1,1): spring(m,1.5,s*1.9,cz+h/2+.02,4.6,1.7);bx(m,5,6.6,s*4.15-.2,s*4.15+.2,-.8,T0+3,'Tin')
    for i in range(10): bx(m,L-.1,L+1.1,(i-4.5)*.7-.15,(i-4.5)*.7+.15,T0,T0+.25,'Tin')
    m.base=None
def elko(m,x,y,d=8.0,h=10.0,ang=0):
    """SMD elektrolitik kondansator"""
    m.base=place(x,y,ang);a=d/2+.15;k=1.6;o=lambda z:[(-a,-a,z),(a-k,-a,z),(a,-a+k,z),(a,a-k,z),(a-k,a,z),(-a,a,z)]
    loft(m,[o(T0+.1),o(T0+1.1)],'Black',cap='Black');cyl(m,0,0,T0+1.1,d/2-.35,d/2-.1,.5,'Alu',28,cap=False);cyl(m,0,0,T0+1.6,d/2-.1,d/2-.1,h-2.1,'Alu',28,cap=False);cyl(m,0,0,T0+h-.5,d/2-.1,d/2-.45,.5,'Alu',28)
    r=d/2-.5;n=10;m.add([(r*math.cos(math.radians(130+100*i/n)),r*math.sin(math.radians(130+100*i/n)),T0+h+.01) for i in range(n+1)],[list(range(n+1))],'Black')
    for s in (-1,1): bx(m,s*(a+.3)-.7,s*(a+.3)+.7,-.5,.5,T0,T0+.25,'Tin')
    m.base=None
def bobin(m,x,y,w=7.2,h=4.0,lab=None,mt='BobGri',turn=0,ang=0):
    m.base=place(x,y,ang);box(m,0,0,T0+.1,w,w,h,mt,bev=.45);
    for s in (-1,1): bx(m,s*(w/2)-.5,s*(w/2)+.5,-1.6,1.6,T0,T0+.9,'Tin')
    if lab: label(m,lab,0,0,T0+h+.115,*((w*.35,w*.7) if turn%2 else (w*.7,w*.35)),turn=turn)
    m.base=None
def fmc(m,x,y,rows=40,cols=10):
    """FMC HPC soket: 40 x 10 kontak, 1,27 mm; x,y ortasi, uzun kenar y"""
    w,l,h=cols*1.27+1.0,rows*1.27+5.6,8.2;z=T0+h;o=[(x+a,y+b) for a,b in rect(w/2,l/2)];i_=[(x+a,y+b) for a,b in rect(cols*.635+.05,rows*.635+.6)]
    loft(m,[[(p,q,T0+.3) for p,q in o],[(p,q,z) for p,q in o],[(p,q,z) for p,q in i_],[(p,q,z-2.2) for p,q in i_]],'Black');m.add([(p,q,z-2.2) for p,q in i_],[[0,1,2,3]],'Chip')
    for c_ in range(cols):
        u=x+(c_-(cols-1)/2)*1.27;bx(m,u-.36,u+.36,y-rows*.635,y+rows*.635,z-2.2,z-.55,'Black')
        for r in range(rows):
            v=y+(r-(rows-1)/2)*1.27;m.add([(u-.24,v-.3,z-.54),(u+.24,v-.3,z-.54),(u+.24,v+.3,z-.54),(u-.24,v+.3,z-.54)],[[0,1,2,3]],'Gold')
    for s in (-1,1): bx(m,x-3,x+3,y+s*(l/2+.5)-.7,y+s*(l/2+.5)+.7,T0+.3,T0+5.5,'Black',bev=.3)
    for s in (-1,1):
        for r in range(rows): v=y+(r-(rows-1)/2)*1.27;bx(m,x+s*(w/2+.35)-.35,x+s*(w/2+.35)+.35,v-.2,v+.2,T0,T0+.4,'Tin')
def fanli(m,x,y,s=30.0,sub=31.0,clip=(36.5,31.6),z1=11.0,fh=10.0):
    """pimli sogutucu, sari kelepce, 30 mm fan"""
    box(m,x,y,T0+.4,sub,sub,.9,'Subst',open_bottom=False);box(m,x,y,T0+1.3,s-4,s-4,1.4,'Nickel');z=T0+2.7;box(m,x,y,z,s-1,s-1,2,'Heat',bev=.2,open_bottom=False)
    n=11
    for i in range(n):
        for j in range(n): box(m,x+(i-(n-1)/2)*2.62,y+(j-(n-1)/2)*2.62,z+2,1.25,1.25,z1-2,'Heat')
    a,b=clip[0]/2,clip[1]/2;zc=T0+2.4
    for q in (-1,1): bx(m,x-a,x+a,y+q*(b-.7)-.7,y+q*(b-.7)+.7,zc,zc+3.4,'ClipSari',bev=.2);bx(m,x+q*(a-1.4)-1.4,x+q*(a-1.4)+1.4,y-b,y+b,zc,zc+2.6,'ClipSari',bev=.2);bx(m,x+q*(a+.1)-.9,x+q*(a+.1)+.9,y-1.2,y+1.2,zc-1.6,zc+3.6,'ClipSari')
    bx(m,x-a,x+a,y-.7,y+.7,zc+2.6,zc+3.4,'ClipSari')
    f0=z+z1;f1=f0+fh;R_=s/2-1.1;k=40
    circ=lambda r:[Vector((x+r*math.cos(2*math.pi*i/k),y+r*math.sin(2*math.pi*i/k),0)) for i in range(k)]
    c4=1.8;h2=s/2;ou=[Vector((x+p,y+q,0)) for p,q in ((-h2+c4,-h2),(h2-c4,-h2),(h2,-h2+c4),(h2,h2-c4),(h2-c4,h2),(-h2+c4,h2),(-h2,h2-c4),(-h2,-h2+c4))]
    inn=circ(R_);fl=ou+inn;fs=[]
    for t in tessellate_polygon([ou,inn]):
        A,B_,D=[fl[i] for i in t];t=list(t)
        if (B_.x-A.x)*(D.y-A.y)-(B_.y-A.y)*(D.x-A.x)<0: t=t[::-1]
        fs.append(t)
    m.add([(p.x,p.y,f1) for p in fl],fs,'Fan');m.add([(p.x,p.y,f0) for p in fl],[t[::-1] for t in fs],'Fan')
    loft(m,[[(p.x,p.y,z_) for p in ou] for z_ in (f0,f1)],'Fan');o=m.smooth;m.smooth=True;tubeinner(m,x,y,f0,R_,fh,'Fan',k);m.smooth=o
    hr=s*.27;cyl(m,x,y,f0+1.4,hr,hr,fh-2.4,'FanGobek',32);cyl(m,x,y,f0+fh-1.0,hr,hr-.5,.35,'FanGobek',32);cyl(m,x,y,f0+fh-.65,.9,.9,.03,'Hole',12)
    for i in range(4): t=math.pi/4+i*math.pi/2;m.add([(x+math.cos(t)*r+math.cos(t+1.57)*w_,y+math.sin(t)*r+math.sin(t+1.57)*w_,f0+q) for r in (hr-1,R_+.1) for w_ in (-.7,.7) for q in (.1,1.1)],[[0,2,6,4][::-1],[1,3,7,5],[0,1,5,4],[2,3,7,6][::-1]],'Fan')
    nb=7
    for i in range(nb):
        t0=2*math.pi*i/nb;g=[]
        for r in (hr-.05,(hr+R_)/2,R_-.45):
            for u in range(5):
                t=t0+(u/4)*.72+(r-hr)*.022;g.append((x+r*math.cos(t),y+r*math.sin(t),f0+fh-1.4-(u/4)*(fh-3.6)))
        fcs=[[p*5+q,p*5+q+1,p*5+q+6,p*5+q+5] for p in range(2) for q in range(4)];o=m.smooth;m.smooth=True;m.add(g,[f_[::-1] for f_ in fcs],'FanKanat');m.add([(p,q,r_-.35) for p,q,r_ in g],fcs,'FanKanat');m.smooth=o
    for p in (-1,1):
        for q in (-1,1): u,v=x+p*(h2-2.6),y+q*(h2-2.6);cyl(m,u,v,f1-.2,1.9,1.6,1.1,'Tant',18);bx(m,u-1.1,u+1.1,v-.2,v+.2,f1+.88,f1+.92,'Hole');bx(m,u-.2,u+.2,v-1.1,v+1.1,f1+.88,f1+.92,'Hole')
def fanfis(m,x,y,ang=0):
    """3 pinli fan basligi ve takili fis"""
    m.base=place(x,y,ang);box(m,0,0,T0,7.6,5.8,3.2,'Beyaz',bev=.2);bx(m,-3.8,3.8,2.0,2.9,T0+3.2,T0+8,'Beyaz')
    for i in range(3): pin(m,(i-1)*2.5,-.2,T0+3.0,T0+9.5,'Tin',.3)
    m.base=None
def oled(m,x,y,w=30.0,l=11.6,ang=0):
    """0,91 inc 128x32 cam OLED; serit kablo solda"""
    m.base=place(x,y,ang);box(m,0,0,T0+.1,w-1,l-1,.6,'Black');box(m,0,0,T0+.7,w,l,1.25,'OledCam',bev=.06,open_bottom=False);bx(m,-w/2+3.9,w/2-.4,-l/2+2.4,l/2-1.0,T0+1.955,T0+1.965,'Hole')
    bx(m,-w/2-1.4,-w/2+3.2,-l/2+.8,l/2-.8,T0+1.95,T0+2.2,'Black');n=8
    pr=[(-w/2-1.4+1.0*math.cos(math.pi/2+math.pi*i/n)-.0,T0+1.1+1.05*math.sin(math.pi/2+math.pi*i/n)) for i in range(n+1)]
    vs=[(p,q,z_) for p,z_ in pr for q in (-l/2+.8,l/2-.8)];m.smooth=True;m.add(vs,[[i*2,i*2+1,i*2+3,i*2+2] for i in range(n)],'Polyimid');m.smooth=False
    m.base=None
def usb_c(m,x,y,ang=0,L=7.8):
    m.base=place(x,y,ang);w,h=9.0,3.2;cz=T0+h/2+.05
    side(m,0,rrect(0,cz,w,h,1.5,6),rrect(0,cz,w-.6,h-.6,1.25,6),L,6.2,-1,'Nickel','Steel','Hole');bx(m,.9,6,-3.3,3.3,cz-.35,cz+.35,'Black')
    for i in range(12):
        for q in (-1,1): bx(m,1.2,4.6,(i-5.5)*.5-.12,(i-5.5)*.5+.12,cz+q*.36-.02,cz+q*.36+.02,'Gold')
    for i in range(12): bx(m,L-.1,L+.7,(i-5.5)*.5-.13,(i-5.5)*.5+.13,T0,T0+.2,'Tin')
    for s in (-1,1):
        for p in (1.8,5.6): bx(m,p,p+1.3,s*4.45-.25,s*4.45+.25,-.7,T0+1.2,'Tin')
        bx(m,5.0,5.5,s*1.9-.3,s*1.9+.3,cz+h/2,cz+h/2+.02,'Hole')
    m.base=None
def fpc(m,x,y,n=40,p=.5,ang=0,d=5.0,h=2.0,govde='Beyaz',kapak='Black',pay=1.8):
    """serit kablo soketi; bacaklar yerel -y tarafinda, agiz +y"""
    m.base=place(x,y,ang);w=n*p+2*pay
    box(m,0,.35,T0+.05,w,d-.7,h,govde,open_bottom=False,bev=.05);box(m,0,-d/2+.6,T0+.05,w-1.0,1.2,h-.15,kapak,bev=.1)
    for s in (-1,1): bx(m,s*(w/2-.25)-.25,s*(w/2-.25)+.25,-d/2,-d/2+1.4,T0+.05,T0+h,govde);bx(m,s*(w/2+.4)-.4,s*(w/2+.4)+.4,d/2-2.4,d/2-.4,T0,T0+.4,'Tin')
    bx(m,-w/2+pay-.3,w/2-pay+.3,d/2-.02,d/2+.02,T0+.4,T0+h-.6,'Hole')
    for i in range(n): bx(m,(i-(n-1)/2)*p-p*.24,(i-(n-1)/2)*p+p*.24,-d/2-.75,-d/2+.1,T0,T0+.18,'Tin')
    m.base=None
def tactmini(m,x,y,w=4.2,l=3.4,h=1.5):
    box(m,x,y,T0+.05,w-.2,l-.2,h-.35,'Beyaz');box(m,x,y,T0+h-.3,w,l,.3,'Nickel',bev=.06)
    k=24;m.add([(x+1.65*math.cos(2*math.pi*i/k),y+1.2*math.sin(2*math.pi*i/k),T0+h+.01) for i in range(k)],[list(range(k))],'Hole')
    for sx in (-1,1):
        for sy in (-1,1): bx(m,x+sx*(w/2)-.05*(sx>0)-.7*(sx<0),x+sx*(w/2)+.7*(sx>0)+.05*(sx<0),y+sy*1.35-.32,y+sy*1.35+.32,T0,T0+.22,'Tin')
def sod(m,x,y,w=2.6,h=1.7,d=1.0,v=False):
    xf=rot(x,y,90 if v else 0)
    for s in (-1,1): box(m,s*(w/2+.1),0,T0,.7,h*.6,.3,'Tin',xf=xf)
    box(m,0,0,T0+.05,w-.3,h,d,'Chip',bev=.12,xf=xf);box(m,-w/2+.55,0,T0+d+.05,.25,h*.8,.01,'SegFace',xf=xf)
def dcmetal(m,x,y,ang=0,w=10.2,h=10.8):
    """metal kilifli DC jak"""
    m.base=place(x,y,ang);cz=T0+h/2
    side(m,0,rrect(0,cz,w,h,.5),[(3.2*math.cos(2*math.pi*i/20),cz+3.2*math.sin(2*math.pi*i/20)) for i in range(20)],8.4,8,-1,'Nickel','Hole','Hole');tubex(m,1.0,8,1.0,1.0,0,cz,'Nickel');discx(m,1.0,0,1.0,0,cz,'Nickel')
    bx(m,7.6,11.7,-w/2+.2,w/2-.2,T0,T0+h-.4,'Black',bev=.2);bx(m,8.3,9.0,-1.6,1.6,T0+h-.02,T0+h+.02,'Hole')
    for p,q in ((11.7,0),(6.0,0)): bx(m,p-.3,p+.3,q-1.2,q+1.2,-1.2,T0+3,'Tin')
    m.base=None
def kanatli(m,x,y,w=19.0,l=18.8,h=6.0,n=9,z=1.6):
    """yatay kanatli siyah sogutucu"""
    box(m,x,y,T0+z,w,l,1.5,'Heat',open_bottom=False,bev=.1)
    for i in range(n): v=y+(i-(n-1)/2)*(l-.7)/(n-1);bx(m,x-w/2,x+w/2,v-.35,v+.35,T0+z+1.5,T0+z+h,'Heat',bev=.12)
def sot6(m,x,y,ang=0,n=(3,3),w=2.9,l=1.7):
    xf=rot(x,y,ang);box(m,0,0,T0+.08,w,l,1.05,'Chip',bev=.12,xf=xf)
    for s,k in zip((-1,1),n):
        for i in range(k): box(m,(i-(k-1)/2)*(.95 if k!=2 else 1.9),s*(l/2+.45),T0,.42,.9,.3,'Tin',xf=xf)
# ═════════ DE2'nin kendi parcalari (yakin cekim fotograflardan) ═════════
def altigen(m,x,y,z0,r,d,mt,dis=True,delik=1.45):
    cyl(m,x,y,z0,r,r,d,mt,6,cap=False);ring(m,x,y,z0+d,delik,r-.35,mt,12);k=6
    m.add([(x+q*math.cos(math.pi*2*i/k),y-q*math.sin(math.pi*2*i/k),z0+d) for q in (r,) for i in range(k)]+[(x+(r-.35)*math.cos(math.pi*2*i/12),y-(r-.35)*math.sin(math.pi*2*i/12),z0+d) for i in range(12)],[[i,(i+1)%6,6+(2*i+1)%12,6+2*i] for i in range(6)]+[[(i+1)%6,6+(2*i+2)%12,6+(2*i+1)%12] for i in range(6)],mt)
    m.add([(x+delik*math.cos(2*math.pi*i/12),y-delik*math.sin(2*math.pi*i/12),z0+d-q) for q in (0,4) for i in range(12)],[[i,(i+1)%12,(i+1)%12+12,i+12][::-1] for i in range(12)]+[list(range(12,24))],'Hole')
def ayak_de2(m,x,y,ust=0,h=14.0):
    """pirinc altigen ayak, ucunda seffaf silikon kilif; ust>0: kartin ustune de pirinc direk, yoksa yildiz vida"""
    r=2.9
    cyl(m,x,y,-h+2.6,r,r,h-2.6,'Brass',6,cap=False)
    k=24;prof=[(3.0,-h),(3.0,-h+3.6),(3.55,-h+4.6),(3.55,-3.0),(3.7,-2.9),(3.7,-2.6)]
    o=m.smooth;m.smooth=True;loft(m,[[(x+q*math.cos(2*math.pi*i/k),y+q*math.sin(2*math.pi*i/k),z) for i in range(k)] for q,z in prof],'Silikon');m.smooth=o
    ring(m,x,y,-2.6,2.6,3.7,'Silikon',k);ring(m,x,y,-h,0.01,3.0,'Silikon',k,up=False)
    if ust:
        ring(m,x,y,T0+.02,1.6,3.6,'Gold',28);altigen(m,x,y,T0+.02,r,ust,'Brass')
    else: vidabas(m,x,y)
def vidabas(m,x,y): standoff(m,x,y,.01,'Brass')
def surgu_de2(m,x,y):
    """DPDT surgulu anahtar: pertinaks taban, bukulmus sac kapak, yan tirnaklar, uclarda lehim halkasi; kol uygulamada"""
    z=T0;a,b=2.85,6.25;top=T0+5.0;iw,il=1.75,3.55
    bx(m,x-a+.1,x+a-.1,y-b+.1,y+b-.1,z+.55,z+1.6,'Pert')
    r=lambda p,q,zz:[(x+u,y+v,zz) for u,v in rect(p,q)]
    loft(m,[r(a,b,z+1.45),r(a,b,top-.35),r(a-.12,b-.12,top-.1),r(a-.35,b-.35,top),r(iw,il,top),r(iw,il,top-.3)],'SwSac')
    loft(m,[r(iw,il,top-.3),r(iw,il,top-2.4)],'Pert');m.add(r(iw,il,top-2.4),[[0,1,2,3]],'Hole')
    for s in (-1,1):
        for v in (-4.3,0,4.3): bx(m,x+s*a-.18*(s>0)-.02,x+s*a+.18*(s<0)+.02,y+v-.75,y+v+.75,z+.7,z+1.5,'SwSac')
        for v in (-4,0,4): bx(m,x+s*1.6-.25,x+s*1.6+.25,y+v-.35,y+v+.35,-1.4,z+.6,'Tin')
    bx(m,x-.95,x+.95,y-b-.14,y-b+.02,z-.6,top-1.0,'SwSac');bx(m,x-.95,x+.95,y+b-.02,y+b+.14,z-.6,top-1.0,'SwSac')
    cyl(m,x,y-b-.75,T0+.01,1.1,1.0,.16,'Gold',18);cyl(m,x,y-b-.75,T0+.17,.55,.5,.25,'Tin',12);cyl(m,x,y+b+.35,T0+.01,1.0,.9,.12,'Gold',18)
def hane_de2(m,x,y,w=7.75,l=13.0,h=7.0):
    """tek haneli gosterge: beyaz govde, gri yuz, altta ayak boslugu ve 10 bacak"""
    sh=math.tan(math.radians(7));z=T0+h
    box(m,x,y,T0+.9,w,l,h-1.1,'HexGovde',open_bottom=False);box(m,x,y,z-.2,w,l,.2,'HexYuz',bev=.05)
    for sx in (-1,1):
        for sy in (-1,1): bx(m,x+sx*(w/2-.6)-.6,x+sx*(w/2-.6)+.6,y+sy*(l/2-.45)-.45,y+sy*(l/2-.45)+.45,T0,T0+.9,'HexGovde')
    for i in range(5):
        for s in (-1,1): cyl(m,x+(i-2)*1.27*1.0,y+s*5.1,-1.3,.26,.26,T0+2.3,'Tin',8)
    x0=x-.35
    for s in segs(): m.add([(x0+p-q*sh,y+q,z+.012) for p,q in s],[list(range(6))],'HexSeg')
    cyl(m,x0+3.05,y+4.75,z+.004,.5,.5,.008,'HexSeg',16)
def sma_dik(m,x,y,cap=True):
    """dik SMA: kare taban, dort bacak, disli govde, turuncu koruma kapagi"""
    box(m,x,y,T0+.6,6.4,6.4,1.7,'Gold',bev=.12,open_bottom=False)
    for sx in (-1,1):
        for sy in (-1,1): u,v=x+sx*2.54,y+sy*2.54;bx(m,u-.5,u+.5,v-.5,v+.5,-2.6,T0+.7,'Gold');cyl(m,u,v,T0+.01,1.15,1.05,.12,'Gold',16)
    cyl(m,x,y,T0+2.3,2.6,2.6,1.4,'Gold',24,cap=False);k=28
    if cap:
        pr=[(4.35,3.4),(4.7,3.7),(4.7,5.2),(4.45,5.4),(4.45,10.2),(4.15,11.4),(3.3,12.2),(2.0,12.65),(.7,12.8)]
        o=m.smooth;m.smooth=True;loft(m,[[(x+r*math.cos(2*math.pi*i/k),y+r*math.sin(2*math.pi*i/k),T0+z) for i in range(k)] for r,z in pr],'Turuncu',cap='Turuncu');m.smooth=o
        ring(m,x,y,T0+3.4,2.6,4.35,'Turuncu',k,up=False)
        for i in range(14): t=2*math.pi*i/14;box(m,4.5,0,T0+5.6,.35,.7,4.3,'Turuncu',bev=.08,xf=Matrix.Translation((x,y,0))@Matrix.Rotation(t,4,'Z'))
def irda(m,x,y):
    """yan bakan IrDA alici-verici: metal kilif, sekiz bacak solda, iki mercek saga"""
    box(m,x-.2,y,T0+.1,2.6,8.4,3.9,'Chip',bev=.15);loft(m,[[(x+u,y+v,z) for u,v in ((-1.2,-4.5),(1.25,-4.5),(1.7,-3.9),(1.7,3.9),(1.25,4.5),(-1.2,4.5))] for z in (T0+.6,T0+4.1,T0+4.25)],'Sac',cap='Sac')
    for i in range(8): v=y+(i-3.5)*.95;bx(m,x-2.5,x-1.2,v-.22,v+.22,T0,T0+.25,'Tin')
    for s in (-1.9,1.9): q=place(x,y,0);m.base=q;tubex(m,1.65,2.5,1.45,1.0,s,T0+2.1,'Mercek',18);discx(m,2.5,0,1.0,s,T0+2.1,'Mercek',18);m.base=None
def bobin_de2(m,x,y,w=12.6,h=6.6,lab=None):
    a=w/2;k=w*.21;oc=lambda s,z:[(x+s*p,y+s*q,z) for p,q in ((-a+k,-a),(a-k,-a),(a,-a+k),(a,a-k),(a-k,a),(-a+k,a),(-a,a-k),(-a,-a+k))]
    loft(m,[oc(1,T0+.1),oc(1,T0+1.2)],'Chip',cap='Chip');cyl(m,x,y,T0+1.2,w*.40,w*.40,h-2.4,'Bakir',36,cap=False);loft(m,[oc(1,T0+h-1.4),oc(1,T0+h-.3),oc(.95,T0+h)],'Tant',cap='Tant')
    ring(m,x,y,T0+h+.004,w*.37,w*.43,'Chip',40);cyl(m,x,y,T0+h+.002,w*.37,w*.37,.006,'Chip',40)
    if lab: label(m,lab,x,y,T0+h+.02,w*.36,w*.2)
    for s in (-1,1): bx(m,x+s*(a-.2)-.7,x+s*(a-.2)+.7,y-1.6,y+1.6,T0,T0+.35,'Tin')
def lcd_de2(m,x,y,w=80.0,h=36.0,z=T0+3.0):
    """16x2 LCD: kendi mavi karti, kaplamali delikler, 16 lehim, metal cerceve, A/K pedleri; cam ust yuzu T0+10.4"""
    box(m,x,y,z,w,h,1.6,'LcdPcb',open_bottom=False);t=z+1.6
    for sx in (-1,1):
        for sy in (-1,1):
            u,v=x+sx*(w/2-2.9),y+sy*(h/2-2.9);cyl(m,u,v,t,2.35,2.35,.03,'Gold',28);cyl(m,u,v,t+.03,1.45,1.45,.01,'Hole',20);cyl(m,u,v,T0,2.4,2.4,z-T0,'Brass',6,cap=False)
            if sx<0: cyl(m,u,v,t+.03,1.35,1.2,.8,'Nickel',20)
    for sy in (-7,1.2): bx(m,x+w/2-6.0,x+w/2-2.6,y+sy-1.6,y+sy+1.6,t,t+.05,'Gold');cyl(m,x+w/2-4.3,y+sy,t+.05,.55,.55,.01,'Hole',12)
    bw,bh=71.2,27.0;rr=lambda a,b,r:[(x+p,y+q) for p,q in rrect(0,0,2*a,2*b,r,4)]
    gl=T0+10.4;tp=gl+1.0
    L=[(bw/2,bh/2,1.6,t),(bw/2,bh/2,1.6,tp-1.6),(bw/2-.5,bh/2-.5,1.5,tp-.5),(bw/2-1.6,bh/2-1.6,1.3,tp),(33.6,9.2,.8,tp),(33.0,8.4,.8,tp-.35),(32.5,7.2,.35,gl)]
    o=m.smooth;m.smooth=False;loft(m,[[(p,q,zz) for p,q in rr(a,b,r)] for a,b,r,zz in L],'LcdBezel');m.smooth=o
    pts=rr(32.5,7.2,.35);m.add([(p,q,gl) for p,q in pts],[list(range(len(pts)))],'LcdGlass')
    for sy in (-1,1): bx(m,x-33.5,x+33.5,y+sy*(bh/2-2.6)-.25,y+sy*(bh/2-2.6)+.25,tp-.02,tp+.03,'Hole')   # cercevedeki kivrim cizgisi
    for sx in (-29,-10,10,29):
        for sy in (-1,1): bx(m,x+sx-1.1,x+sx+1.1,y+sy*(bh/2+.35)-.45,y+sy*(bh/2+.35)+.45,t,t+.35,'LcdBezel')
    for sy in (-1,1): bx(m,x-bw/2-.35,x-bw/2+.05,y+sy*8-1.6,y+sy*8+1.6,t,t+4.2,'LcdBezel')
    for i in range(16):
        u=x-w/2+8.3+i*2.52;v=y-h/2+2.1;cyl(m,u,v,t,1.12,1.05,.05,'Tin',14);cyl(m,u,v,t+.05,1.0,.42,1.1,'Tin',14);cyl(m,u,v+.1,t+1.15,.36,.3,.5,'Tin',10);cyl(m,u,v,T0,.4,.4,z-T0,'Gold',8,cap=False)
    box(m,x-w/2+8.3+7.5*2.52,y-h/2+2.1,T0,40.6,2.5,z-T0,'Black')
    return gl
def pleksi(m,x0,y0,x1,y1,z,delikler,d=3.0,r=3.0):
    """ust koruma levhasi (yalniz .blend icin, web modelinde yok)"""
    o=[Vector((cx+r*math.cos(math.radians(a0+15*i)),cy+r*math.sin(math.radians(a0+15*i)),0)) for cx,cy,a0 in ((x0+r,y0+r,180),(x1-r,y0+r,270),(x1-r,y1-r,0),(x0+r,y1-r,90)) for i in range(7)];n=len(o)
    m.add([(p.x,p.y,zz) for zz in (z,z+d) for p in o],[[i,(i+1)%n,(i+1)%n+n,i+n] for i in range(n)]+[list(range(n,2*n)),list(range(n))[::-1]],'Pleksi')
    for u,v in delikler: vidabas_z(m,u,v,z+d)
def pleksi_poli(m,o,z,delikler,d=3.0):
    """serbest bicimli koruma levhasi (yalniz .blend icin)"""
    n=len(o);m.add([(a,b,zz) for zz in (z,z+d) for a,b in o],[[i,(i+1)%n,(i+1)%n+n,i+n] for i in range(n)]+[list(range(n,2*n)),list(range(n))[::-1]],'Pleksi')
    for u,v in delikler: vidabas_z(m,u,v,z+d)
def vidabas_z(m,x,y,z):
    k=24;o=m.smooth;m.smooth=True;loft(m,[[(x+r*math.cos(2*math.pi*i/k),y+r*math.sin(2*math.pi*i/k),z+h) for i in range(k)] for r,h in ((2.75,0),(2.75,.55),(2.45,1.25),(1.8,1.75),(1.0,1.95))],'Nickel',cap='Nickel');m.smooth=o
    for a,b in ((1.1,.26),(.26,1.1)): bx(m,x-a,x+a,y-b,y+b,z+1.93,z+1.965,'Hole')
# ═════════ DE1-SoC ═════════
def kutubas(m,x,y,n,p=2.54,L=20.3,w=8.9,h=9.0,ang=0,nk=2.25,s=.32):
    """2xn kutulu baslik; centik yerel +y duvarinda"""
    m.base=place(x,y,ang);a,b=L/2,w/2;t=1.15;zt=T0+h;z=T0+2.2
    bx(m,-a,a,-b,b,T0,z,'Black');bx(m,-a,a,-b,-b+t,z-.01,zt,'Black',bev=.12)
    for q in (-1,1): bx(m,q*(a-t/2)-t/2,q*(a-t/2)+t/2,-b+t,b-t,z-.01,zt,'Black');bx(m,min(q*nk,q*a),max(q*nk,q*a),b-t,b,z-.01,zt,'Black',bev=.12)
    for i in range(n):
        for q in (-.5,.5): pin(m,(i-(n-1)/2)*p,q*p,z,T0+h-1.2,s=s)
    m.base=None
def usb_mini(m,x,y,ang=0):
    m.base=place(x,y,ang);w,h=7.7,3.95;cz=T0+h/2+.05;po=[(w/2,cz+h/2),(-w/2,cz+h/2),(-w/2,cz-.3),(-w/2+.9,cz-h/2),(w/2-.9,cz-h/2),(w/2,cz-.3)];q=.35
    side(m,0,po,[(w/2-q,cz+h/2-q),(-w/2+q,cz+h/2-q),(-w/2+q,cz-.2),(-w/2+1.05,cz-h/2+q),(w/2-1.05,cz-h/2+q),(w/2-q,cz-.2)],7.4,6,-1,'Nickel','Steel','Hole');bx(m,.9,6,-2.1,2.1,cz-.1,cz+.6,'Black')
    spring(m,1.2,0,cz+h/2+.02,3.6,1.7)
    for i in range(5): bx(m,7.3,9.2,(i-2)*.8-.25,(i-2)*.8+.25,T0,T0+.25,'Tin')
    for s in (-1,1):
        for p in (.9,6.2): bx(m,p,p+1.9,s*4.3-.6,s*4.3+.6,T0-.01,T0+.4,'Tin')
    m.base=None
def key12m(m,x,y):
    """12 mm tus, metal kapakli; yuvarlak baslik uygulamada"""
    box(m,x,y,T0+.1,12,12,3.0,'Black',bev=.1);k=32;z=T0+3.45
    o_=[(x+u,y+v,z) for u,v in rect(5.85,5.85)];c_=[(x+3.75*math.cos(2*math.pi*i/k-math.pi),y+3.75*math.sin(2*math.pi*i/k-math.pi),z) for i in range(k)];f=[]
    for j in range(4):
        for i in range(8): a=j*8+i;f.append([k+j,c1,a] if 0 else [k+j,(a+1)%k,a])
        f.append([k+j,k+(j+1)%4,((j+1)*8)%k])
    m.add(c_+o_,f,'Steel');loft(m,[[(p,q,T0+2.7) for p,q,_ in o_],o_],'Steel');m.add([(p,q,zz) for zz in (z,z-1.2) for p,q,_ in c_],[[(i+1)%k,i,i+k,(i+1)%k+k][::-1] for i in range(k)]+[list(range(k,2*k))],'Hole')
    for sx in (-1,1):
        for sy in (-1,1): cyl(m,x+sx*4.7,y+sy*4.7,z,.75,.6,.22,'Black',14)
        for sy in (-1,1): bx(m,x+sx*2.5-.5,x+sx*2.5+.5,y+sy*6.6-.6,y+sy*6.6+.6,-1.4,T0+.5,'Tin');cyl(m,x+sx*2.5,y+sy*6.95,T0+.01,1.1,1.0,.1,'Gold',16)
def dip(m,x,y,n=6,ang=0,bott=True,gov='Black'):
    """SMD dip anahtar"""
    m.base=altyuz(x,y,ang) if bott else place(x,y,ang);L=n*1.27+1.2;box(m,0,0,T0+.1,L,5.6,2.3,gov,bev=.12)
    for i in range(n):
        u=(i-(n-1)/2)*1.27;bx(m,u-.38,u+.38,-1.3,1.3,T0+2.38,T0+2.42,'Hole');bx(m,u-.33,u+.33,.1,1.2,T0+2.4,T0+2.75,'White')
        for s in (-1,1): bx(m,u-.25,u+.25,s*3.5-.9,s*3.5+.9,T0,T0+.25,'Tin')
    m.base=None
def sma_acik(m,x,y):
    """kapaksiz dik SMA"""
    box(m,x,y,T0+.6,6.4,6.4,1.7,'Gold',bev=.12,open_bottom=False)
    for sx in (-1,1):
        for sy in (-1,1): u,v=x+sx*2.54,y+sy*2.54;bx(m,u-.5,u+.5,v-.5,v+.5,-2.6,T0+.7,'Gold')
    n=24;P_=lambda r,z:[(x+r*math.cos(2*math.pi*i/n),y+r*math.sin(2*math.pi*i/n),T0+z) for i in range(n)]
    o=m.smooth;m.smooth=True;loft(m,[P_(3.1,2.3),P_(3.1,9.2),P_(2.85,9.4),P_(2.3,9.4),P_(2.3,4.4)],'Gold');m.smooth=o;m.add(P_(2.3,4.4),[list(range(n))],'White');cyl(m,x,y,T0+4.4,.65,.65,3.6,'Gold',12);cyl(m,x,y,T0+8.0,.35,.35,.02,'Hole',10)
    for z in (4.2,5.2,6.2,7.2): ring(m,x,y,T0+z,3.1,3.28,'Gold',n);ring(m,x,y,T0+z-.35,3.1,3.28,'Gold',n,up=False);loft(m,[P_(3.28,z-.35),P_(3.28,z)],'Gold')
def hsmc(m,x,y,L=62.0,w=7.6,h=4.6):
    """dikey HSMC soketi: uc bolmeli siyah govde, iki temas sirasi"""
    bx(m,x-w/2,x+w/2,y-L/2,y+L/2,T0,T0+1.4,'Black')
    for s in (-1,1): bx(m,x+s*(w/2-.7)-.7,x+s*(w/2-.7)+.7,y-L/2,y+L/2,T0+1.39,T0+h,'Black',bev=.15)
    for v in (-L/2+1.5,-L/6-.3,L/6+.3,L/2-1.5): bx(m,x-w/2+1.4,x+w/2-1.4,y+v-1.5,y+v+1.5,T0+1.39,T0+h,'Black',bev=.15)
    bx(m,x-.55,x+.55,y-L/2+3,y+L/2-3,T0+1.39,T0+h-.7,'Chip')
    for b in range(3):
        c=y+(b-1)*(L-3)/3
        for i in range(30):
            for s in (-1,1): v=c+(i-14.5)*.5;bx(m,x+s*.62-.07,x+s*.62+.07,v-.12,v+.12,T0+1.4,T0+h-.9,'Gold')
    for i in range(110):
        for s in (-1,1): v=y+(i-54.5)*.54;bx(m,x+s*(w/2+.35)-.4,x+s*(w/2+.35)+.4,v-.1,v+.1,T0,T0+.2,'Tin')
def finish():
    bpy.context.view_layer.update();obs=[o for o in c.objects if o.type=='MESH'];tri=sum(len(p.vertices)-2 for o in obs for p in o.data.polygons)
    co=[Vector(v) for o in obs for v in o.bound_box];b=[round(f(v[i] for v in co),2) for i in range(3) for f in (min,max)];print('KART',PFX,'obj',len(obs),'ucgen',tri,'kutu',b);return b
EXTRA=[('AudPink','e58aa0',0,.45),('AudBlue','6fb2dd',0,.45),('AudGreen','a9d99a',0,.45),('AudYellow','e2c33c',0,.5),('CapRed','c4261c',0,.38),('OscLid','cdb277',1,.32),('LedGrn','3f7d3f',0,.3),('LedYel','a58a2a',0,.3),('LcdPcb','0e5f86',0,.45),('LcdBezel','15181a',.2,.45),('LcdGlass','5f8f6c',0,.12),('Beige','b9ab86',0,.55),('Pert','7d4a22',0,.65),('JmpBlue','2559c4',0,.42),('DispFace','1b2026',0,.55),('SegOff','c3c6c4',0,.45),('Rubber','101113',0,.8),('Heat','232528',.6,.45),('BtnBlue','2a4d78',.2,.4),('Alu','c3c6ca',.9,.38),('BobGri','8f9296',.3,.5),('ClipSari','e6cf5a',0,.5),('Fan','1c1d1f',0,.55),('FanGobek','26282b',0,.45),('FanKanat','303338',0,.4),('Beyaz','e6e4dc',0,.5),('OledCam','0b1524',.1,.08),('Polyimid','b8791e',0,.4),('TantSari','d9a02c',0,.5),('VgaMavi','1d57b8',0,.42),('Silikon','d9dcdc',0,.35),('SwSac','c9c4b4',.82,.3),('HexGovde','e6e7e2',0,.5),('HexYuz','55636a',0,.55),('HexSeg','cdd2c2',0,.4),('Turuncu','dc4425',0,.45),('Sac','b7bcc0',.7,.4),('Mercek','2a1c22',0,.12),('Bakir','9c5a2c',.7,.4),('Pleksi','dfeef5',0,.05),('KeyBlue','1c66b4',.05,.4)]
