# Aufruf: python3 generator.py lan-stick-clip-quer.stl
# Skådis-Clip für Ugreen USB-C-LAN-Stick, quer hängend, Stick wird von vorn eingeklipst
import sys, numpy as np, trimesh, manifold3d as m
import os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "netzteilhalter", "quelle")); import generator as B  # Haken-Geometrie vom Netzteilhalter
# Stick 60 lang x 23 hoch x 15 tief (quer)
st_h, st_t = 23, 15
spiel = 0.2
w, rueck, lipT, lip = 1.8, 2.5, 1.6, 1.5   # Wand, Rückplatte, Lippendicke, Überdeckung
L = 40 + B.P['haken_b']                   # Cliplänge = Hakenabstand 40 + Hakenbreite
ih, it = st_h + 2*spiel, st_t + 2*spiel
Ht = ih + 2*w
yf = rueck + it                           # Vorderkante Stick
yl = yf + lipT
prof = [(0,0),(yl,0),(yl,w+0.3),(yf+0.4,w+lip),(yf,w+lip),(yf,w),(rueck,w),(rueck,Ht-w),(yf,Ht-w),
        (yf,Ht-w-lip),(yf+0.4,Ht-w-lip),(yl,Ht-w-0.3),(yl,Ht),(0,Ht)]
cs = m.CrossSection([prof])
pr = cs.extrude(L).to_mesh()
v = pr.vert_properties[:, :3][:, [2,0,1]]          # (a,b,e) -> x=e, y=a, z=b
body = m.Manifold(m.Mesh(vert_properties=np.ascontiguousarray(v,dtype=np.float32), tri_verts=pr.tri_verts))
z0 = Ht - (B.P['loch_h'] + B.P['haken_ueber'])
for xc in (B.P['haken_b']/2, B.P['haken_b']/2 + 40):
    body += B.haken(xc, z0)
mesh = body.to_mesh()
t = trimesh.Trimesh(mesh.vert_properties[:, :3], mesh.tri_verts)
t.export(sys.argv[1])
print("watertight", t.is_watertight, "vol g", round(t.volume/1000*1.27,1), "bounds", t.bounds.round(1).tolist(), "Ht", Ht, "L", L)
