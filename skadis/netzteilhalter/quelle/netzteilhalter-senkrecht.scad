// Skadis-Netzteilhalter, senkrecht – parametrisch
// Netzteil steht hochkant, wird von oben eingeschoben.
// Druckrichtung: so wie montiert (Boden aufs Druckbett), PETG empfohlen.
// Alle Maße in mm.

/* [Netzteil] */
psu_hoehe  = 200;   // lange Seite, steht senkrecht
psu_breite = 56;    // von links nach rechts (parallel zur Wand)
psu_tiefe  = 34.5;   // von der Wand nach vorne
spiel      = 0.8;   // Luft pro Seite

/* [Halter] */
wand        = 3;    // Wandstärke
halter_hoehe = 80;   // 0 = automatisch (60 % der Netzteilhöhe, mind. 55)
lippe       = 8;    // wie weit die Frontlippen das Netzteil vorn überdecken
boden_rand  = 4;    // Boden offen fürs Kabel, nur Rand rundum (0 = geschlossener Boden)
kabel_breite = 14;  // Kabeldurchführung vorne unten (0 = keine)
nur_testhaken = false; // true = nur kleines Teststück mit Haken drucken

/* [Skadis] */
loch_b     = 5;     // Schlitzbreite Skadis
loch_h     = 15;    // Schlitzhöhe Skadis
raster_x   = 40;    // Abstand der Schlitze in einer Reihe
raster_z   = 40;    // Abstand Schlitze untereinander (gleiche Spalte)
platte     = 5;     // Plattenstärke Skadis
haken_b    = 4.6;   // Hakenbreite (passt in 5 mm Schlitz)
haken_steg = 5;     // Höhe des waagerechten Stegs
haken_zahn = 3;     // Dicke des Zahns hinter der Platte
haken_ueber = 4;    // wie weit der Zahn über die Schlitz-Oberkante greift
zapfen_h   = 10;    // Höhe des unteren Stützzapfens

$fn = 32;

iw = psu_breite + 2*spiel;
id = psu_tiefe  + 2*spiel;
ow = iw + 2*wand;
od = id + 2*wand;
H  = halter_hoehe > 0 ? halter_hoehe : max(55, psu_hoehe*0.6);

n_haken = max(1, floor((ow - haken_b) / raster_x) + 1);
z_haken = H - (loch_h + haken_ueber);  // Unterkante Hakensteg
z_zapfen = z_haken - raster_z;         // Unterkante unterer Zapfen

module haken() {
    spalt = platte + 0.4;
    // waagerechter Steg durch die Platte
    translate([-haken_b/2, -spalt, 0]) cube([haken_b, spalt + 0.01, haken_steg]);
    // Zahn hinter der Platte, greift nach oben
    translate([-haken_b/2, -spalt - haken_zahn, 0])
        cube([haken_b, haken_zahn, loch_h + haken_ueber]);
}

module zapfen() {
    translate([-haken_b/2, -platte, 0]) cube([haken_b, platte + 0.01, zapfen_h]);
}

module haken_reihe(z0, with_zapfen=true) {
    for (i = [0:n_haken-1]) {
        x = ow/2 + (i - (n_haken-1)/2) * raster_x;
        translate([x, 0, z0]) haken();
        if (with_zapfen && z0 - raster_z >= 0)
            translate([x, 0, z0 - raster_z]) zapfen();
    }
}

module halter() {
    difference() {
        cube([ow, od, H]);
        // Innenraum, oben offen
        translate([wand, wand, wand]) cube([iw, id, H]);
        // Frontöffnung zwischen den Lippen
        translate([wand + lippe, wand + id - 0.01, wand + 12])
            cube([iw - 2*lippe, wand + 1, H]);
        // Boden offen fürs Kabel, nur Auflagerand rundum
        if (boden_rand > 0)
            translate([wand + boden_rand, wand + boden_rand, -1])
                cube([iw - 2*boden_rand, id - 2*boden_rand, wand + 2]);
        // Kabeldurchführung vorne: durch Rand und Frontwand, geht in die Frontöffnung über
        if (kabel_breite > 0)
            translate([ow/2 - kabel_breite/2, wand + boden_rand, -1])
                cube([kabel_breite, od, wand + 13]);
        // Lüftungs-/Sparfenster in den Seiten
        for (sx = [-1, ow - wand + 1])
            if (H > 40 && id > 20)
                translate([sx, wand + 6, wand + 10])
                    cube([wand + 2, id - 12, H - wand - 22]);
    }
    haken_reihe(z_haken);
}

module testhaken() {
    tw = max(20, haken_b + 12);
    th = raster_z + loch_h + 10;
    translate([-tw/2, 0, 0]) cube([tw, wand, th]);
    translate([0, 0, th - (loch_h + haken_ueber)]) haken();
    translate([0, 0, th - (loch_h + haken_ueber) - raster_z]) zapfen();
}

if (nur_testhaken) testhaken(); else halter();
