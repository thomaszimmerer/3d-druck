# Skådis-Netzteilhalter senkrecht

Parametrischer Halter, mit dem Netzteile hochkant an der IKEA-Skådis-Lochwand hängen.

![Vorschau](vorschau.png)

## Aufbau
- Schale, oben offen; das Netzteil wird von oben eingeschoben
- Vorne zwei Lippen (8 mm), dazwischen offen
- Boden offen, nur Auflagerand rundum (Kabel nach unten)
- Vorne 14 mm Kabeldurchführung durch Rand und Frontwand
- Seitliche Lüftungsfenster
- Oben Skådis-Haken, 40 mm darunter Stützzapfen; ab ca. 45 mm Außenbreite automatisch 2 Haken (40 mm Abstand)

## Varianten

| Netzteil (B × T) | Halterhöhe | Bodenrand | Außenmaß (B × T × H) | Datei |
|---|---|---|---|---|
| 56 × 34,5 (Synology) | 80 | 4 | 63,6 × 42,1 × 80 | [`netzteilhalter-56x34.5-h80.stl`](stl/netzteilhalter-56x34.5-h80.stl) |
| 59 × 36 (Mercusys, Kabel rechts versetzt) | 80 | 3 | 66,6 × 43,6 × 80 | [`netzteilhalter-59x36-h80-rand3.stl`](stl/netzteilhalter-59x36-h80-rand3.stl) |
| 60 × 36 (Dockingstation) | 80 | 5 | 67,6 × 43,6 × 80 | [`netzteilhalter-60x36-h80.stl`](stl/netzteilhalter-60x36-h80.stl) |
| 23 × 15 (USB-LAN-Stick, senkrecht) | 60 | 4 | 30,6 × 22,6 × 60 | [`lan-stick-23x15-h60-senkrecht.stl`](stl/lan-stick-23x15-h60-senkrecht.stl) – ersetzt durch den [LAN-Stick-Clip](../lan-stick-clip/) |

## Drucken
Aufrecht (Boden aufs Bett), **mit Support** (Tree, nur auf Druckplatte), PETG, ca. 45–48 g.

## Feste Werte (bewährt)

| Wert | mm |
|---|---|
| Spiel pro Seite | 0,8 |
| Wandstärke | 3 |
| Skådis-Schlitz | 5 × 15, Raster 40, Platte 5 |
| Haken | 4,6 breit, Steg 5 hoch, Zahn 3 dick, greift 4 über Schlitz-Oberkante |
| Stützzapfen | 10 hoch |
| Halterhöhe min. | ca. 60 (sonst passt der Zapfen nicht in den unteren Schlitz) |

## Neue Variante
- **OpenSCAD:** [`quelle/netzteilhalter-senkrecht.scad`](quelle/netzteilhalter-senkrecht.scad) öffnen → Customizer: `psu_breite`, `psu_tiefe`, `halter_hoehe`, ggf. `boden_rand`, `kabel_breite` → F6 → als STL exportieren
- **Python:** `python3 quelle/generator.py out.stl '{"psu_breite":56,"psu_tiefe":34.5,"halter_hoehe":80,"boden_rand":4}'` (benötigt `manifold3d trimesh numpy`)

## Montage
Schräg ansetzen, Haken in die Schlitze, nach unten an die Platte kippen.
