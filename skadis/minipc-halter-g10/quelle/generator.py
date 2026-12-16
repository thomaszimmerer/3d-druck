"""Skadis-Halter fuer Mini-PC GMKtec G10 – Generator (manifold3d -> STL)
Koordinaten wie montiert = wie gedruckt:
  X von links nach rechts (von vorn gesehen), Y von der Wand nach vorn, Z nach oben.
PC haengt: Anschluesse unten, Abluftschlitze links, Bodengitter (Ansaugung) zur Wand.
Gehalten nur an den vier Ecken: Auflage + Lippe unten, Lippe oben, Abstandsklotz hinten.
Einsetzen: PC oben hinter die Lippen schieben, unten ueber die 3-mm-Lippe einschwenken, absetzen.
"""
import sys, json
import manifold3d as m

P = dict(
    pc_b=102.5, pc_h=98, pc_t=42,  # Breite (Anschlussseite, gemessen), Hoehe (Lueftungsseite), Dicke
    spiel=0.75,                    # Luft pro Seite
    luft=10,                      # freier Abstand Rueckplatte -> PC-Boden (Ansaugung)
    platte_t=3, wand=3,
    ecke=12,                      # Breite der Eckhalter (frei: Anschluesse, Schlitze)
    boden_t=3,                    # Auflage unten
    lippe_unten=3,                # wie hoch die untere Lippe ueber die Auflage geht
    lippe_oben=10,                # wie weit die obere Lippe den Deckel ueberdeckt (innen)
    lippe_t=2.5,
    seite_unten=18, seite_oben=14,  # Hoehe der seitlichen Eckwaende (oben: Schlitz beginnt 18 mm unter Kante)
    steg_oben=22, steg_t=5,        # vorderer Steg fuer die obere Lippe (Tiefe 5 mm, ausserhalb der Schlitze)
    fenster=True,
    rundung=1.0,                  # Aussenkanten runden (mm, 0 = scharf); Innenmasse bleiben gleich
    # Skadis – Werte vom bewaehrten Testhaken, nicht aendern
    loch_h=15, raster_x=40, raster_z=40, platte=5, haken_b=4.6, haken_steg=5,
    haken_zahn=3, haken_ueber=4, zapfen_h=10,
)

def cube(x, y, z, s): return m.Manifold.cube(s).translate((x, y, z))
def poly_xz(pts, y0, dy):
    cs = m.CrossSection([pts])
    return m.Manifold.extrude(cs, dy).rotate((90, 0, 0)).translate((0, y0 + dy, 0))

def hook_cols(p, w):
    step = 2*p['raster_x']; k = int(((w - 12)//step)//2)
    if k > 0: return [w/2 + i*step for i in range(-k, k+1)]
    return [w/2 - p['raster_x'], w/2 + p['raster_x']] if w >= 2*p['raster_x'] + 10 else [w/2]

def build(p):
    w, pt, sp, kb = p['wand'], p['platte_t'], p['spiel'], p['ecke']
    iw = p['pc_b'] + 2*sp; ow = iw + 2*w
    z0 = p['boden_t']; z1 = z0 + p['pc_h'] + 2*sp
    H = z1 + 1.5
    yb = pt + p['luft']                       # PC-Boden
    yi = yb + p['pc_t'] + 2*sp                # Deckel-Ebene (Innenseite Lippen)
    Y = yi + p['lippe_t']
    b = cube(0, 0, 0, (ow, pt, H))            # Rueckplatte
    for links in (True, False):
        xw = 0 if links else ow - w           # Seitenwand
        xi = w if links else ow - w - kb      # Ecke innen
        # unten: Seitenwand, Auflage, Lippe, Abstandsklotz
        b += cube(xw, 0, 0, (w, Y, p['seite_unten']))
        b += cube(xi, 0, 0, (kb, Y, z0))
        b += cube(xi, yi, 0, (kb, p['lippe_t'], z0 + p['lippe_unten']))
        b += cube(xi, pt, z0, (kb, p['luft'], kb))
        # oben: Seitenwand, Lippe (Unterkante 45 Grad -> stuetzfrei), Abstandsklotz
        zs = z1 - p['seite_oben']; zt = z1 - p['steg_oben']
        b += cube(xw, 0, zs, (w, Y, H - zs))                  # niedrige Wand ueber ganze Tiefe
        b += cube(xw, 0, zt, (w, yb, H - zt))                 # hinten (hinter PC-Boden) voll hoch
        b += cube(xw, Y - p['steg_t'], zt, (w, p['steg_t'], H - zt))  # vorn Steg fuer die Lippe
        zl = z1 - p['lippe_oben']
        if links: pts = [(w, zl - kb), (w + kb, zl), (w + kb, H), (w, H)]
        else:     pts = [(ow - w - kb, zl), (ow - w, zl - kb), (ow - w, H), (ow - w - kb, H)]
        b += poly_xz(pts, yi, p['lippe_t'])
        # Klotz oben mit 45-Grad-Unterseite
        if links: pk = [(w, z1 - 2*kb), (w + kb, z1 - kb), (w + kb, z1), (w, z1)]
        else:     pk = [(ow - w - kb, z1 - kb), (ow - w, z1 - 2*kb), (ow - w, z1), (ow - w - kb, z1)]
        b += poly_xz(pk, pt, p['luft'])
    cols = hook_cols(p, ow)
    # Fenster in der Rueckplatte vor dem Ansauggitter (spitzes Dach -> stuetzfrei)
    if p['fenster']:
        l, r = cols[0] + 7, cols[-1] - 7; g = 6; ww = (r - l - g)/2
        lo, top = 20, H - 26
        for xl in (l, l + ww + g):
            zr = top - ww/2
            b -= poly_xz([(xl, lo), (xl+ww, lo), (xl+ww, zr), (xl+ww/2, top), (xl, zr)], -1, pt + 2)
    # Skadis-Haken oben + Stuetzzapfen darunter
    hl = p['loch_h'] + p['haken_ueber']; spalt = p['platte'] + 0.4; hb = p['haken_b']
    zh = H - hl
    for x in cols:
        b += cube(x - hb/2, -spalt, zh, (hb, spalt + 0.01, p['haken_steg']))
        b += cube(x - hb/2, -spalt - p['haken_zahn'], zh, (hb, p['haken_zahn'], hl))
        zz = zh - p['raster_z']
        while zz >= 0:
            b += cube(x - hb/2, -p['platte'], zz, (hb, p['platte'] + 0.01, p['zapfen_h']))
            zz -= p['raster_z']
    if p['rundung'] > 0:                      # morphologisches Oeffnen: nur konvexe Kanten werden rund
        s = m.Manifold.sphere(p['rundung'], 16)
        b = b.minkowski_difference(s).minkowski_sum(s)
    return b, dict(ow=ow, H=H, Y=Y, yb=yb, yi=yi, z0=z0, z1=z1, cols=cols)

if __name__ == '__main__':
    p = dict(P)
    if len(sys.argv) > 2: p.update(json.loads(sys.argv[2]))
    out = sys.argv[1] if len(sys.argv) > 1 else 'Skadis_G10_Halter.stl'
    body, info = build(p)
    import trimesh
    mesh = body.to_mesh()
    t = trimesh.Trimesh(vertices=mesh.vert_properties[:, :3], faces=mesh.tri_verts)
    t.export(out)
    print(json.dumps({k: (round(v, 2) if isinstance(v, float) else v) for k, v in info.items()}),
          'Volumen cm3:', round(body.volume()/1000, 1), 'PETG g ~', round(body.volume()/1000*1.27, 0))
