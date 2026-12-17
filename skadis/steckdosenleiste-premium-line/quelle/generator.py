# Aufruf: python3 generator.py halteplatte-links.stl halteplatte-rechts.stl
# Skådis-Halteplatte für Brennenstuhl Premium-Line (Nachbau der Wandplatte mit Skådis-Ohr)
# Koordinaten wie montiert: X entlang der Leiste (0 = Außenkante Platte), Y = Tiefe (0 = Skådis-Front), Z = vertikal
import sys, os, numpy as np, trimesh, manifold3d as m
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "netzteilhalter", "quelle")); import generator as B  # Grundmaße (Raster) vom Netzteilhalter
B.P['haken_b'] = 4.6            # Maße vom bewährten Haken des Nutzers
PL, PB, PD = 75.0, 47.7, 2.9    # Platte (gemessen 75 x 47,9 x 3, leicht Untermaß)
FASE = 0.5
ANSCHLAG = 13.0                 # Innenkante Ohr = Anschlag an Endkappe (Original: Innenkante Schraubaugen)
KAPPE = 3.0                     # Endkappe steht 3 mm über die Platte (Annahme) -> Ohr so dick
Z_FREI, Z_L, Z_B, Z_T, Z_H, SCHLITZ = 23.0, 19.0, 14.5, 1.5, 3.0, 1.0   # Rastzunge
HX = 7.5                        # Hakenspalte innen (Abstand von Außenkante); 2. Spalte HX-40
OHR_X0 = HX - 40 - B.P['haken_b']/2 - 3
yb, yt = KAPPE, KAPPE + PD      # Platte liegt hinter der Kappenebene
h = PB/2
def prism_x(poly, L, x0=0):
    cs = m.CrossSection([poly]).extrude(L).to_mesh()
    v = cs.vert_properties[:, :3][:, [2,0,1]]; v[:,0] += x0
    return m.Manifold(m.Mesh(vert_properties=np.ascontiguousarray(v,dtype=np.float32), tri_verts=cs.tri_verts))
c = FASE
platte = prism_x([(yb+c,-h),(yt-c,-h),(yt,-h+c),(yt,h-c),(yt-c,h),(yb+c,h),(yb,h-c),(yb,-h+c)], PL)
# Klassische Skådis-Haken (wie IKEA): gerade einstecken, dann nach unten schieben.
# Steg 6,4 hoch durch den Schlitz, Zahn hinter der Platte 6,6 mm nach unten; Gesamthöhe 13 < Schlitz 15.
STEG, ZAHN_UNTEN, ZAHN_D, SPALT = 6.4, 6.6, 4.8, 4.7   # bewährter Haken: Höhe 13, Tiefe 9,5 (4,7 Platte + 4,8 Zahn), Steg 6,4
def haken_unten(xc, zs):                   # zs = Unterkante Steg (liegt auf Schlitzunterkante)
    b, sp = B.P['haken_b'], SPALT
    steg = m.Manifold.cube((b, sp+0.01, STEG)).translate((xc-b/2, -sp, zs))
    zahn = m.Manifold.cube((b, ZAHN_D, STEG+ZAHN_UNTEN)).translate((xc-b/2, -sp-ZAHN_D, zs-ZAHN_UNTEN))
    return steg + zahn
z_oben = h - STEG - 0.5                     # obere Hakenreihe: Stegoberkante knapp unter Plattenoberkante
z_unten = z_oben - B.P['raster_z']          # untere Hakenreihe (40 mm Raster)
ohr_top = h
ohr = m.Manifold.cube((ANSCHLAG-OHR_X0, yt, ohr_top+h)).translate((OHR_X0, 0, -h))
teil = platte + ohr
# Rastzunge: Schlitz rundum (U), Zunge schräg, freies Ende außen 3 mm über Platte
teil -= m.Manifold.cube((Z_L+SCHLITZ, PD+0.2, Z_B+2*SCHLITZ)).translate((Z_FREI-SCHLITZ, yb-0.1, -Z_B/2-SCHLITZ))
zx1 = Z_FREI + Z_L
zunge = m.CrossSection([[(Z_FREI, yb-Z_H),(zx1+0.5, yb),(zx1+0.5, yb+Z_T),(Z_FREI, yb-Z_H+Z_T)]]).extrude(Z_B).translate((0,0,-Z_B/2))
teil += zunge
for xc in (HX, HX-40):
    teil += haken_unten(xc, z_unten) + haken_unten(xc, z_oben)
def save(man, fn):
    man = man.rotate((0,180,0))             # Drucklage: kopfüber (Oberkante aufs Bett) -> alle Zähne zeigen nach oben, kein Support
    me = man.to_mesh(); t = trimesh.Trimesh(me.vert_properties[:, :3], me.tri_verts)
    t.apply_translation((0,0,-t.bounds[0][2])); t.export(fn)
    print(fn, "watertight", t.is_watertight, "g", round(t.volume/1000*1.27,1), "bounds", t.bounds.round(1).tolist())
save(teil, sys.argv[1] if len(sys.argv)>1 else "halteplatte-links.stl")
save(teil.mirror((1,0,0)), sys.argv[2] if len(sys.argv)>2 else "halteplatte-rechts.stl")
