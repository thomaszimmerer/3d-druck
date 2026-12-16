import sys, json, manifold3d as m, trimesh
# Koordinaten wie montiert = wie gedruckt: X Laenge, Y von der Platte nach vorn, Z senkrecht (oben)
P = dict(sw_l=171, sw_h=98, sw_t=27, spiel=0.5, platte_t=3, wand=3, lippe=4, lippe_t=2.5,
         stopp_l=6, stopp_h=3, snapper="auto", finger_l=35, nase=1.6,
         loch_h=15, raster_x=40, raster_z=40, platte=5, haken_b=4.6, haken_steg=5,
         haken_zahn=3, haken_ueber=4, zapfen_h=10, fenster=True,
         krallen=False, kralle_unten=20, kralle_oben=42, hochkant=False, rundung=1.0)

def cube(x, y, z, s): return m.Manifold.cube(s).translate((x, y, z))
def poly_xz(pts, y0, dy):
    # Polygon in X/Z, extrudiert entlang Y
    cs = m.CrossSection([pts])
    return m.Manifold.extrude(cs, dy).rotate((90, 0, 0)).translate((0, y0 + dy, 0))

def build(p):
    w, pt, sp = p['wand'], p['platte_t'], p['spiel']
    iw = p['sw_l'] + 2*sp; ow = iw + 2*w
    z0 = p['stopp_h']; z1 = z0 + p['sw_h'] + 2*sp          # Switch liegt zwischen z0 und z1
    n = p['nase']; H = z1 + 0.8 + n + 0.6                   # Gesamthoehe
    yi = pt + p['sw_t'] + 2*sp; Y = yi + p['lippe_t']       # Innentiefe / Gesamttiefe
    b = cube(0, 0, 0, (ow, pt, H))                          # Rueckplatte
    bands = [(0, p['kralle_unten']), (H - p['kralle_oben'], p['kralle_oben'])] if p['krallen'] else [(0, H)]
    for zb, hh in bands:                                    # Seitenwaende (bei hochkant nur Krallen oben/unten)
        for x in (0, ow - w):
            b += cube(x, 0, zb, (w, Y, hh))
        b += cube(w, yi, zb, (p['lippe'], p['lippe_t'], hh))  # Lippen vorn
        b += cube(ow - w - p['lippe'], yi, zb, (p['lippe'], p['lippe_t'], hh))
    b += cube(w, pt, 0, (p['stopp_l'], yi - pt, z0))        # Eckanschlaege unten
    b += cube(ow - w - p['stopp_l'], pt, 0, (p['stopp_l'], yi - pt, z0))
    # Fenster in der Rueckplatte (spitzes Dach -> stuetzfrei)
    cols = hook_cols(p, ow)
    if p['fenster'] and p['hochkant']:
        cols = [9.0, ow/2, ow - 9.0]
    if p['fenster']:
        for a, c in zip(cols[:-1], cols[1:]):
            l, r = a + 7, c - 7; g = 6; ww = (r - l - g)/2
            for xl in (l, l + ww + g):
                top = H - 12; lo = 12
                if p['hochkant']: lo, top = 20, H - 18
                nseg = 1 if top - lo < 110 else 2; seg = (top - lo - 6*(nseg - 1))/nseg
                for k in range(nseg):
                    zb = lo + k*(seg + 6); zr = zb + seg - ww/2
                    pts = [(xl, zb), (xl + ww, zb), (xl + ww, zr), (xl + ww/2, zr + ww/2), (xl, zr)]
                    b -= poly_xz(pts, -1, pt + 2)
    # Schnapper: Federzunge in der Stirnwand, oben frei, Nase greift ueber die Switch-Oberkante
    fy0, fy1 = pt + 4, yi - 5
    if p['snapper'] == 'auto': p['snapper'] = 'rechts' if p['hochkant'] else 'links'
    nasen = []
    seiten = {'links': [0], 'rechts': [1], 'beide': [0, 1], 'keine': []}[p['snapper']]
    for s in seiten:
        xw = 0 if s == 0 else ow - w
        zf = H - p['finger_l']
        b -= cube(xw - 1, fy0 - 1, zf, (w + 2, 1, H))       # Schlitze links/rechts der Zunge
        b -= cube(xw - 1, fy1, zf, (w + 2, 1, H))
        xi = w if s == 0 else ow - w; d = 1 if s == 0 else -1
        pts = [(xi, z1), (xi + d*n, z1), (xi + d*n, z1 + 0.8), (xi, z1 + 0.8 + n)]
        if d < 0: pts = pts[::-1]
        nasen.append(poly_xz(pts, fy0, fy1 - fy0))
    # Skadis-Haken: quer -> Haken entlang Z oben; hochkant (90 Grad gedreht, X zeigt nach oben) -> Haken entlang X
    hb, spalt, hl = p['haken_b'], p['platte'] + 0.4, p['loch_h'] + p['haken_ueber']
    if not p['hochkant']:
        cols = hook_cols(p, ow); zh = H - hl
        for x in cols:
            b += cube(x - hb/2, -spalt, zh, (hb, spalt + 0.01, p['haken_steg']))
            b += cube(x - hb/2, -spalt - p['haken_zahn'], zh, (hb, p['haken_zahn'], hl))
            zz = zh - p['raster_z']
            while zz >= 0:
                b += cube(x - hb/2, -p['platte'], zz, (hb, p['platte'] + 0.01, p['zapfen_h'])); zz -= p['raster_z']
    else:
        cols = hook_cols(p, H); xh = ow - hl
        for c in cols:
            z = H - c
            b += cube(xh, -spalt, z - hb/2, (p['haken_steg'], spalt + 0.01, hb))
            b += cube(xh, -spalt - p['haken_zahn'], z - hb/2, (hl, p['haken_zahn'], hb))
            xx = xh - p['raster_z']
            while xx >= 0:
                b += cube(xx, -p['platte'], z - hb/2, (p['zapfen_h'], p['platte'] + 0.01, hb)); xx -= p['raster_z']
    if p['rundung'] > 0:                      # morphologisches Oeffnen: nur konvexe Aussenkanten werden rund
        sp_ = m.Manifold.sphere(p['rundung'], 16)
        b = b.minkowski_difference(sp_).minkowski_sum(sp_)
    for n_ in nasen: b += n_                  # Rastnase bleibt scharfkantig
    return b, dict(aussen_b=ow, hoehe=H, tiefe=Y, haken=cols)

def hook_cols(p, ow):
    step = 2*p['raster_x']; k = int((ow - 12) // step) // 2
    if k == 0: return [ow/2 - p['raster_x'], ow/2 + p['raster_x']] if ow >= 2*p['raster_x'] + 10 else [ow/2]
    return [ow/2 + i*step for i in range(-k, k + 1)]

if __name__ == '__main__':
    if len(sys.argv) > 2: P.update(json.loads(sys.argv[2]))
    man, info = build(P)
    mesh = man.to_mesh(); t = trimesh.Trimesh(mesh.vert_properties[:, :3], mesh.tri_verts)
    t.export(sys.argv[1]); print(info, t.is_watertight, t.bounds.round(1).tolist(), round(t.volume/1000*1.27, 1), 'g PETG')
