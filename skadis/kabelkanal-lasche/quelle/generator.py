# Aufruf: python3 generator.py kabelkanal-lasche.stl
# Skådis-Lasche für Verdrahtungskanal 100 x 50 (Boden 98,5 breit), Befestigung M3 + Mutter + große Scheibe
# Kanalboden: kleine Löcher 4 x 8 alle 50 mm, dazwischen Langlöcher; 3 Reihen im Abstand 25 mm. Laschenabstand 200 mm (40er- und 50er-Raster)
# Koordinaten wie montiert: X entlang Kanal, Y Tiefe (0 = Skådis-Front, + Richtung Kanal), Z vertikal
import sys, numpy as np, trimesh, manifold3d as m
B_, H_, D_ = 50.0, 60.0, 8.0          # Laschenbreite (2 Hakenspalten à 40), Höhe, Dicke
LL, LB = 30.0, 3.4                     # Langloch: Länge (> 25 mm Lochabstand im Kanal), Breite für M3
MU_SW, MU_D, MU_Y0 = 5.8, 2.8, 2.5     # Mutterschlitz M3: Schlüsselweite+Spiel, Dicke+Spiel, Abstand von der Wandseite
STEG, ZAHN_UNTEN, ZAHN_D, SPALT, HB = 6.4, 6.6, 4.8, 4.7, 4.6   # bewährtes Hakenprofil
cube = lambda s, t: m.Manifold.cube(s).translate(t)
def haken_unten(xc, zs):
    return cube((HB, SPALT+0.01, STEG), (xc-HB/2, -SPALT, zs)) + cube((HB, ZAHN_D, STEG+ZAHN_UNTEN), (xc-HB/2, -SPALT-ZAHN_D, zs-ZAHN_UNTEN))
teil = cube((B_, D_, H_), (-B_/2, 0, -H_/2))
# Langloch (waagerecht, durchgehend in Y), runde Enden
r = LB/2
ll = cube((LL-LB, D_+2, LB), (-(LL-LB)/2, -1, -r))
for sx in (-(LL-LB)/2, (LL-LB)/2):
    ll += m.Manifold.cylinder(D_+2, r, r, 32).rotate((-90,0,0)).translate((sx, -1, 0))
teil -= ll
# Mutterschlitz: waagerechter Kanal, seitlich (rechts) offen, Mutter lässt sich entlang des Langlochs schieben
teil -= cube((B_/2 + LL/2 + 1, MU_D, MU_SW), (-LL/2 - 1, MU_Y0, -MU_SW/2))
# 4 klassische Haken (Zahn nach unten), 2 Reihen x 2 Spalten im 40er-Raster
z_oben = H_/2 - STEG - 0.5
for xc in (-20, 20):
    for zs in (z_oben, z_oben - 40):
        teil += haken_unten(xc, zs)
teil = teil.rotate((0,180,0))          # Drucklage kopfüber: Zähne zeigen nach oben
me = teil.to_mesh(); t = trimesh.Trimesh(me.vert_properties[:, :3], me.tri_verts)
t.apply_translation((0,0,-t.bounds[0][2])); t.export(sys.argv[1] if len(sys.argv)>1 else "kabelkanal-lasche.stl")
print("watertight", t.is_watertight, "g", round(t.volume/1000*1.27,1), "bounds", t.bounds.round(1).tolist())
