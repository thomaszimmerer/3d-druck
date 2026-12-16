# Skådis-Messschieberhalter – parametrischer Generator
# Benötigt: pip install manifold3d trimesh numpy
# Aufruf: python3 generator.py  -> schreibt die STL ins aktuelle Verzeichnis
# Kontur der Backen aus Foto vermessen (20,7 px/mm), wichtige Werte: backen_d, spiel_y, spiel_z, abstand, lippe_h

import manifold3d as m, trimesh, numpy as np, math
S=20.7; O=(1204,1160)
mm=lambda pts:[((x-O[0])/S,(O[1]-y)/S) for x,y in pts]
contL=mm([(560,941),(640,964),(720,988),(840,1020),(920,1040),(1040,1071),(1080,1083),(1120,1093),(1160,1113),(1188,1140),(1196,1150)])
contR=mm([(1781,905),(1830,903),(1850,898),(1870,895),(1890,887),(1910,885),(1930,876),(1950,874),(1970,866),(1990,853),(2010,845),(2030,832)])
backen_d=6.0; spiel_y=0.5; sz=0.4; abstand=4.0; w=3.0; lippe_t=2.5; lippe_h=4.0; fase=0.8
slot=backen_d+2*spiel_y; y1=w+abstand; y2=y1+slot; y3=y2+lippe_t; d=y3-w; lh=lippe_h+sz

def area(p): p=np.asarray(p); return 0.5*np.sum(p[:,0]*np.roll(p[:,1],-1)-np.roll(p[:,0],-1)*p[:,1])
def ccw(p): return list(p) if area(p)>0 else list(p)[::-1]
def to_manifold(V,F):
    t=trimesh.Trimesh(np.asarray(V),np.asarray(F),process=True); t.merge_vertices(); t.fix_normals()
    return m.Manifold(m.Mesh(vert_properties=np.asarray(t.vertices,np.float32),tri_verts=np.asarray(t.faces,np.uint32)))
def prism_xz(poly,ya,yb,f=0.0,edge_f=None):
    """Prisma aus XZ-Polygon von y=ya bis yb; Vorderkante (yb) mit echter Fase f.
       edge_f: Liste Faktoren je Kante (0 = diese Kante nicht fasen)."""
    P=np.array(ccw(poly),float); n=len(P)
    if edge_f is not None and area(poly)<0: edge_f=list(edge_f)[::-1]; edge_f=edge_f[1:]+edge_f[:1]
    if f>0:
        ef=np.ones(n) if edge_f is None else np.array(edge_f,float)
        Q=[]
        for i in range(n):
            a,b,c=P[i-1],P[i],P[(i+1)%n]
            e1=b-a; e2=c-b
            n1=np.array([-e1[1],e1[0]])/np.linalg.norm(e1); n2=np.array([-e2[1],e2[0]])/np.linalg.norm(e2)
            d1=f*ef[i-1]; d2=f*ef[i]
            # Schnittpunkt der versetzten Kanten
            A=np.array([e1,-e2]).T; rhs=(b+n2*d2)-(b+n1*d1)
            if abs(np.linalg.det(A))<1e-9: Q.append(b+n1*d1)
            else:
                s=np.linalg.solve(A,rhs); Q.append(b+n1*d1+e1*s[0])
        Q=np.array(Q); ym=yb-f
    else: Q=P; ym=yb
    V=[];F=[]
    for p in P: V.append([p[0],ya,p[1]])
    for p in P: V.append([p[0],ym,p[1]])
    off=2*n
    if f>0:
        for q in Q: V.append([q[0],yb,q[1]])
        rings=[0,n,2*n]
    else: rings=[0,n]
    for r0,r1 in zip(rings[:-1],rings[1:]):
        for i in range(n):
            j=(i+1)%n; F+=[[r0+i,r0+j,r1+j],[r0+i,r1+j,r1+i]]
    tb=m.triangulate([P]); tt=m.triangulate([Q])
    for t in tb: F.append([t[2],t[1],t[0]])
    for t in tt: F.append([rings[-1]+t[0],rings[-1]+t[1],rings[-1]+t[2]])
    return to_manifold(V,F)
def gusset(x0,x1,zb):
    tri=[[w-0.01,zb+0.01],[y3,zb+0.01],[w-0.01,zb-d]]
    cs=m.CrossSection([tri]); cs=cs if cs.area()>0 else m.CrossSection([tri[::-1]])
    Mx=np.array([[0,0,1,0],[1,0,0,0],[0,1,0,0]],float)
    return m.Manifold.extrude(cs,x1-x0).transform(Mx).translate([x0,0,0])
def rounded_cs(poly,r):
    cs=m.CrossSection([ccw(poly)])
    return cs.offset(-r,m.JoinType.Round,quality=24).offset(r,m.JoinType.Round,quality=24)\
             .offset(r,m.JoinType.Round,quality=24).offset(-r,m.JoinType.Round,quality=24)
# --- Auflagen
xr=-0.5; zbL=-10.0
topL=[(x,z-sz) for x,z in contL if x<=xr]+[(xr,contL[-1][1]-sz)]; XL=topL[0][0]
wiegeL=topL+[(xr,-3.5),(-2.2,-5.2),(-2.2,zbL),(XL,zbL)]
lipL=[(-2.2,zbL),(XL,zbL)]+[(x,z+lh) for x,z in topL]+[(xr,-3.5),(-2.2,-5.2)]
xl=contR[0][0]+0.5; zbR=contR[0][1]-12
zi=np.interp(xl,[p[0] for p in contR],[p[1] for p in contR])
topR=[(xl,zi-sz)]+[(x,z-sz) for x,z in contR if x>xl]; XR=topR[-1][0]
wiegeR=topR+[(XR,zbR),(xl,zbR)]
lipR=[(xl,zbR)]+[(x,z+lh) for x,z in topR]+[(XR,zbR)]
def lip_body(lip,top_idx):
    n=len(lip); ef=[0.0]*n
    for k in top_idx: ef[k]=1.0   # letzte Kante (unten, zurück zum Start) nicht fasen
    return prism_xz(lip,y2,y3,fase,ef)
body=prism_xz(wiegeL,w-0.01,y2+0.01)+lip_body(lipL,range(2,2+len(topL)-1))+prism_xz(wiegeR,w-0.01,y2+0.01)+lip_body(lipR,range(1,len(topR)))
body+=gusset(XL,-2.2,zbL)+gusset(xl,XR,zbR)
# --- Rückplatte: bündig mit den Auflagen, keine Fase (sauberer Anschluss)
ztop=14.0; zL=zbL-d; zR=zbR-d; px0,px1=XL,XR
xa,xb=-2.2,xl
curve=[(xa+(xb-xa)*t, zL+(zR-zL)*(0.5-0.5*math.cos(math.pi*t))) for t in np.linspace(0,1,24)]
outline=[(px0,ztop),(px0,zL)]+curve+[(px1,zR),(px1,ztop)]
body+=prism_xz(outline,0,w+0.01)
# --- klassische Skådis-L-Haken (wie v5/v6, bewährte Maße) mit gerundeten Ecken
xc=(XL+XR)/2; hx=[xc-20,xc+20]; hb=4.6; arm_h=5.0; arm_l=5.4; bt=3.0; bl=7.0
za=ztop-3-arm_h
def arc(cx,cz,r,a0,a1,n=8): return [(cx+r*math.cos(a0+(a1-a0)*k/n), cz+r*math.sin(a0+(a1-a0)*k/n)) for k in range(n+1)]
yb=-arm_l-bt; R=3.0; r=1.0
prof=[(0.5,za),(0.5,za+arm_h)]
prof+=arc(yb+R,za+arm_h-R,R,math.pi/2,math.pi)            # Außenbogen oben hinten
prof+=arc(yb+r,za-bl+r,r,math.pi,1.5*math.pi,4)           # Beinende hinten
prof+=arc(-arm_l-r,za-bl+r,r,1.5*math.pi,2*math.pi,4)     # Beinende vorne
prof+=[(-arm_l,za)]
Mx=np.array([[0,0,1,0],[1,0,0,0],[0,1,0,0]],float)
cs=m.CrossSection([ccw(prof)])
rs=0.8
for x in hx:
    hk=m.Manifold.extrude(cs,hb).transform(Mx).translate([x-hb/2,0,0])
    rr=m.CrossSection([ccw([(x-hb/2,za-bl),(x+hb/2,za-bl),(x+hb/2,za+arm_h),(x-hb/2,za+arm_h)])]).offset(-rs,m.JoinType.Round).offset(rs,m.JoinType.Round,quality=16)
    cut=m.Manifold.extrude(rr,20).transform(np.array([[1,0,0,0],[0,0,-1,0],[0,1,0,0]],float)).translate([0,1.0,0])
    body+=hk^cut
mesh=body.to_mesh(); t=trimesh.Trimesh(mesh.vert_properties[:,:3],mesh.tri_verts); t.merge_vertices()
M=np.eye(4); M[0,0]=-1; t.apply_transform(M); t.fix_normals()
print(t.is_watertight,len(t.split(only_watertight=False)),t.bounds.round(1).tolist(),round(t.volume/1000,1),'cm3')
t.export('messschieberhalter-preisser-150.stl')
