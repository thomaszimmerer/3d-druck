# Skådis-Netzteilhalter senkrecht – Generator (manifold3d)
# Aufruf: python3 generator.py out.stl '{"psu_breite":56,"psu_tiefe":34.5,"halter_hoehe":80,"boden_rand":4}'
#         python3 generator.py test   -> Testhaken (Kanten 1 mm gerundet; '{"rundung":0}' = scharf)
import sys, manifold3d as m, numpy as np, trimesh
P=dict(psu_hoehe=120,psu_breite=60,psu_tiefe=35,spiel=0.8,wand=3,halter_hoehe=0,lippe=8,kabel_breite=14,
loch_h=15,raster_x=40,raster_z=40,platte=5,haken_b=4.6,haken_steg=5,haken_zahn=3,haken_ueber=4,zapfen_h=10)
def cube(x,y,z,s): return m.Manifold.cube(s).translate((x,y,z))
def haken(x,z):
    p=P;sp=p['platte']+0.4
    return cube(x-p['haken_b']/2,-sp,z,(p['haken_b'],sp+0.01,p['haken_steg'])) + \
           cube(x-p['haken_b']/2,-sp-p['haken_zahn'],z,(p['haken_b'],p['haken_zahn'],p['loch_h']+p['haken_ueber']))
def zapfen(x,z):
    p=P;return cube(x-p['haken_b']/2,-p['platte'],z,(p['haken_b'],p['platte']+0.01,p['zapfen_h']))
def halter():
    p=P;w=p['wand'];iw=p['psu_breite']+2*p['spiel'];id_=p['psu_tiefe']+2*p['spiel']
    ow=iw+2*w;od=id_+2*w;H=p['halter_hoehe'] or max(55,p['psu_hoehe']*0.6)
    b=cube(0,0,0,(ow,od,H))
    cut=cube(w,w,w,(iw,id_,H))+cube(w+p['lippe'],w+id_-0.01,w+12,(iw-2*p['lippe'],w+1,H))
    br=p.get('boden_rand',4)
    if br>0: cut+=cube(w+br,w+br,-1,(iw-2*br,id_-2*br,w+2))
    kb=p.get('kabel_breite',14)
    if kb>0: cut+=cube(ow/2-kb/2,w+max(br,0),-1,(kb,od,w+13))
    if H>40 and id_>20:
        for sx in (-1,ow-w+1): cut+=cube(sx,w+6,w+10,(w+2,id_-12,H-w-22))
    b=b-cut
    n=max(1,int((ow-p['haken_b'])//p['raster_x'])+1);zh=H-(p['loch_h']+p['haken_ueber'])
    for i in range(n):
        x=ow/2+(i-(n-1)/2)*p['raster_x'];b+=haken(x,zh)
        if zh-p['raster_z']>=0: b+=zapfen(x,zh-p['raster_z'])
    return b,(ow,od,H,n)
def test():
    p=P;tw=20;th=p['raster_z']+p['loch_h']+10
    return cube(-tw/2,0,0,(tw,p['wand'],th))+haken(0,th-(p['loch_h']+p['haken_ueber']))+zapfen(0,th-(p['loch_h']+p['haken_ueber'])-p['raster_z'])
def save(man,fn):
    mesh=man.to_mesh();t=trimesh.Trimesh(mesh.vert_properties[:,:3],mesh.tri_verts);t.export(fn);return t
if __name__=='__main__':
    import json
    if len(sys.argv)>2: P.update(json.loads(sys.argv[2]))
    if sys.argv[1]=='test':
        b=test(); r=P.get('rundung',1.0)
        if r>0:  # morphologisches Oeffnen: nur konvexe Aussenkanten werden rund (wie Switch-/G10-Halter)
            s_=m.Manifold.sphere(r,16); b=b.minkowski_difference(s_).minkowski_sum(s_)
        t=save(b,'skadis-testhaken.stl')
    else:
        h,info=halter();t=save(h,sys.argv[1]);print(info)
    print(t.is_watertight,t.bounds)
