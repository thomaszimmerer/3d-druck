// Skadis-Halter fuer Mini-PC GMKtec G10 – parametrisch
// PC haengt: Anschluesse unten, Abluftschlitze links, Bodengitter (Ansaugung) zur Wand.
// Gehalten nur an den vier Ecken (Anschluesse und Schlitze bleiben frei):
//   unten Auflage + 3-mm-Lippe, oben Lippe, hinten Abstandsklotz (Luftspalt vor dem Gitter).
// Einsetzen: PC von oben senkrecht einschieben. Abnehmen: nach oben herausziehen.
// Druck: so wie montiert (Unterkante aufs Bett), ohne Support, PETG.
// Koordinaten: X links->rechts (von vorn), Y Wand->vorn, Z oben.
// Hinweis: Die STL hat 1 mm gerundete Aussenkanten (skadis_g10_generator.py, Parameter rundung).
// Diese .scad erzeugt dieselbe Form mit scharfen Kanten (Minkowski waere in OpenSCAD sehr langsam).

/* [PC] */
pc_b  = 102.5; // Breite (Anschlussseite, unten) – gemessen
pc_h  = 98;    // Hoehe (Seite mit Abluftschlitzen)
pc_t  = 42;    // Dicke (Boden -> Deckel)
spiel = 0.75;  // Luft pro Seite

/* [Halter] */
luft        = 10;  // freier Abstand Rueckplatte -> PC-Boden (Ansaugung)
platte_t    = 3;
wand        = 3;
ecke        = 12;  // Breite der Eckhalter
boden_t     = 3;   // Auflage unten
lippe_unten = 3;   // Lippe unten (Hoehe ueber Auflage)
lippe_oben  = 10;  // Ueberdeckung oben (innen)
lippe_t     = 2.5;
seite_unten = 18;  // Hoehe der seitlichen Eckwaende unten
seite_oben  = 14;  // ... oben (oberster Schlitz beginnt 18 mm unter der Kante)
steg_oben   = 22;  // vorderer Steg / hinterer Teil der Seitenwand oben (ausserhalb der Schlitze)
steg_t      = 5;   // Tiefe des vorderen Stegs
fenster     = true;

/* [Skadis – Werte vom Testhaken, nicht aendern] */
loch_h = 15; raster_x = 40; raster_z = 40; platte = 5;
haken_b = 4.6; haken_steg = 5; haken_zahn = 3; haken_ueber = 4; zapfen_h = 10;

iw = pc_b + 2*spiel;  ow = iw + 2*wand;
z0 = boden_t;  z1 = z0 + pc_h + 2*spiel;  H = z1 + 1.5;
yi = platte_t + luft + pc_t + 2*spiel;  Y = yi + lippe_t;
kb = ecke;

function cols_for(w) = let(step = 2*raster_x, k = floor(floor((w - 12)/step)/2))
    k > 0 ? [for (i = [-k:k]) w/2 + i*step] : (w >= 2*raster_x + 10 ? [w/2 - raster_x, w/2 + raster_x] : [w/2]);
cols = cols_for(ow);

module poly_xz(pts, y0, dy) { translate([0, y0 + dy, 0]) rotate([90,0,0]) linear_extrude(dy) polygon(pts); }

module ecken() {
    for (links = [true, false]) {
        xw = links ? 0 : ow - wand;
        xi = links ? wand : ow - wand - kb;
        // unten
        translate([xw, 0, 0]) cube([wand, Y, seite_unten]);
        translate([xi, 0, 0]) cube([kb, Y, z0]);
        translate([xi, yi, 0]) cube([kb, lippe_t, z0 + lippe_unten]);
        translate([xi, platte_t, z0]) cube([kb, luft, kb]);
        // oben
        zs = z1 - seite_oben;  zl = z1 - lippe_oben;
        translate([xw, 0, zs]) cube([wand, Y, H - zs]);
        zt = z1 - steg_oben;
        translate([xw, 0, zt]) cube([wand, platte_t + luft, H - zt]);
        translate([xw, Y - steg_t, zt]) cube([wand, steg_t, H - zt]);
        if (links) {
            poly_xz([[wand, zl - kb], [wand + kb, zl], [wand + kb, H], [wand, H]], yi, lippe_t);
            poly_xz([[wand, z1 - 2*kb], [wand + kb, z1 - kb], [wand + kb, z1], [wand, z1]], platte_t, luft);
        } else {
            poly_xz([[ow - wand - kb, zl], [ow - wand, zl - kb], [ow - wand, H], [ow - wand - kb, H]], yi, lippe_t);
            poly_xz([[ow - wand - kb, z1 - kb], [ow - wand, z1 - 2*kb], [ow - wand, z1], [ow - wand - kb, z1]], platte_t, luft);
        }
    }
}

module haken() {
    hl = loch_h + haken_ueber;  spalt = platte + 0.4;  zh = H - hl;
    for (x = cols) {
        translate([x - haken_b/2, -spalt, zh]) cube([haken_b, spalt + 0.01, haken_steg]);
        translate([x - haken_b/2, -spalt - haken_zahn, zh]) cube([haken_b, haken_zahn, hl]);
        for (zz = [zh - raster_z : -raster_z : 0])
            translate([x - haken_b/2, -platte, zz]) cube([haken_b, platte + 0.01, zapfen_h]);
    }
}

difference() {
    cube([ow, platte_t, H]);
    if (fenster) {
        l = cols[0] + 7;  r = cols[len(cols)-1] - 7;  g = 6;  ww = (r - l - g)/2;
        lo = 20;  top = H - 26;  zr = top - ww/2;
        for (xl = [l, l + ww + g])
            poly_xz([[xl, lo], [xl + ww, lo], [xl + ww, zr], [xl + ww/2, top], [xl, zr]], -1, platte_t + 2);
    }
}
ecken();
haken();
