// Skadis-Switchhalter (z. B. Mercusys MS108GP) – parametrisch
// Switch liegt flach an der Rueckplatte zwischen zwei Stirnwaenden mit Lippen.
// Kein Knubbel mehr; stattdessen Federzunge mit Nase (Schnapper) an einer Stirnwand.
//
// hochkant = true : lange Seite senkrecht, Stirnwaende oben/unten, Ports-Seite links offen,
//                   Schnapper oben links, Eckanschlaege rechts. Switch seitlich von links einschieben.
// hochkant = false: lange Seite waagerecht, Einschieben von oben, Schnapper links oben.
//
// Modell ist in Druck-Lage: Bei hochkant liegt die RECHTE Kante (Eckanschlaege) auf dem Bett,
// +X zeigt im montierten Zustand nach OBEN. Support nur fuer die zwei Hakenzaehne (Tree, nur Druckplatte).
// Hinweis: Die STLs haben 1 mm gerundete Aussenkanten (skadis_switchhalter_generator.py, Parameter rundung,
// Rastnase bleibt scharf). Diese .scad erzeugt dieselbe Form mit scharfen Kanten (Minkowski waere in OpenSCAD sehr langsam).
// Abnehmen: Federzunge nach aussen druecken, Switch herausziehen.

/* [Switch] */
sw_l   = 171;   // lange Seite (zwischen den Stirnwaenden)
sw_h   = 98;    // kurze Seite
sw_t   = 27;    // Dicke (von der Wand nach vorn)
spiel  = 0.5;   // Luft pro Seite

/* [Halter] */
hochkant = true;
platte_t = 3;     // Rueckplatte
wand     = 3;     // Stirnwaende
lippe    = 4;     // wie weit die Lippen vorn ueber den Switch greifen
lippe_t  = 2.5;
stopp_l  = 6;     // Eckanschlaege (Laenge von der Wand nach innen)
stopp_h  = 3;
snapper  = "auto"; // [auto, links, rechts, beide, keine]  auto = richtig fuer die Lage
finger_l = 35;    // Laenge der Federzunge
nase     = 1.6;   // wie weit die Nase nach innen greift
fenster  = true;

/* [Skadis – Werte vom Testhaken, nicht aendern] */
loch_h     = 15;
raster_x   = 40;
raster_z   = 40;
platte     = 5;
haken_b    = 4.6;
haken_steg = 5;
haken_zahn = 3;
haken_ueber = 4;
zapfen_h   = 10;

iw = sw_l + 2*spiel;  ow = iw + 2*wand;
z0 = stopp_h;  z1 = z0 + sw_h + 2*spiel;
H  = z1 + 0.8 + nase + 0.6;
yi = platte_t + sw_t + 2*spiel;  Y = yi + lippe_t;
hl = loch_h + haken_ueber;
spalt = platte + 0.4;

function cols_for(w) = let(step = 2*raster_x, k = floor(floor((w - 12)/step)/2))
    k > 0 ? [for (i = [-k:k]) w/2 + i*step] : (w >= 2*raster_x + 10 ? [w/2 - raster_x, w/2 + raster_x] : [w/2]);
win_cols = cols_for(ow);
snap = snapper != "auto" ? snapper : (hochkant ? "rechts" : "links");
seiten = snap == "links" ? [0] : snap == "rechts" ? [1] : snap == "beide" ? [0,1] : [];
fy0 = platte_t + 4;  fy1 = yi - 5;

module poly_xz(pts, y0, dy) { translate([0, y0 + dy, 0]) rotate([90,0,0]) linear_extrude(dy) polygon(pts); }

module haken_quer() {
    zh = H - hl;
    for (x = cols_for(ow)) {
        translate([x - haken_b/2, -spalt, zh]) cube([haken_b, spalt + 0.01, haken_steg]);
        translate([x - haken_b/2, -spalt - haken_zahn, zh]) cube([haken_b, haken_zahn, hl]);
        for (zz = [zh - raster_z : -raster_z : 0])
            translate([x - haken_b/2, -platte, zz]) cube([haken_b, platte + 0.01, zapfen_h]);
    }
}
module haken_hochkant() {
    xh = ow - hl;
    for (c = cols_for(H)) {
        z = H - c;
        translate([xh, -spalt, z - haken_b/2]) cube([haken_steg, spalt + 0.01, haken_b]);
        translate([xh, -spalt - haken_zahn, z - haken_b/2]) cube([hl, haken_zahn, haken_b]);
        for (xx = [xh - raster_z : -raster_z : 0])
            translate([xx, -platte, z - haken_b/2]) cube([zapfen_h, platte + 0.01, haken_b]);
    }
}

module nase_an(s) {
    xi = s == 0 ? wand : ow - wand;  d = s == 0 ? 1 : -1;
    poly_xz([[xi, z1], [xi + d*nase, z1], [xi + d*nase, z1 + 0.8], [xi, z1 + 0.8 + nase]], fy0, fy1 - fy0);
}
module schlitze(s) {
    xw = s == 0 ? 0 : ow - wand;
    translate([xw - 1, fy0 - 1, H - finger_l]) cube([wand + 2, 1, H]);
    translate([xw - 1, fy1,     H - finger_l]) cube([wand + 2, 1, H]);
}

difference() {
    union() {
        cube([ow, platte_t, H]);
        for (x = [0, ow - wand]) translate([x, 0, 0]) cube([wand, Y, H]);
        translate([wand, yi, 0]) cube([lippe, lippe_t, H]);
        translate([ow - wand - lippe, yi, 0]) cube([lippe, lippe_t, H]);
        translate([wand, platte_t, 0]) cube([stopp_l, yi - platte_t, z0]);
        translate([ow - wand - stopp_l, platte_t, 0]) cube([stopp_l, yi - platte_t, z0]);
    }
    if (fenster && len(win_cols) > 1) for (j = [0:len(win_cols)-2]) {
        l = win_cols[j] + 7;  r = win_cols[j+1] - 7;  g = 6;  ww = (r - l - g)/2;
        lo = hochkant ? 20 : 12;  top = hochkant ? H - 18 : H - 12;
        nseg = top - lo < 110 ? 1 : 2;  seg = (top - lo - 6*(nseg - 1))/nseg;
        for (xl = [l, l + ww + g], q = [0:nseg-1]) {
            zb = lo + q*(seg + 6);  zr = zb + seg - ww/2;
            poly_xz([[xl,zb],[xl+ww,zb],[xl+ww,zr],[xl+ww/2,zr+ww/2],[xl,zr]], -1, platte_t + 2);
        }
    }
    for (s = seiten) schlitze(s);
}
for (s = seiten) nase_an(s);
if (hochkant) haken_hochkant(); else haken_quer();
