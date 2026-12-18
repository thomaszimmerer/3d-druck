# Skådis-Halteplatten für Brennenstuhl Premium-Line 10-fach

Nachbau der mitgelieferten Wandplatte der Brennenstuhl Premium-Line (Art. 1955500100) – gleiche Führung und gleiche Rastzunge, statt der Schraubaugen ein Skådis-Ohr mit **4 klassischen Haken** (Zahn nach unten). Zwei Platten: links und rechts (gespiegelt).

![Vorschau](bilder/vorschau.png)

- Platte 75 × 47,7 × 2,9 mm (Original 75 × 47,9 × 3, leicht Untermaß), Längskanten 0,5 mm gefast
- Rastzunge 19 × 14,5 mm, freies Ende außen 3 mm hoch, sitzt wie beim Original (23 mm von der Außenkante)
- Ohr 3 mm über der Platte = bündig mit der Endkappe; Innenkante ist der Anschlag
- Haken 13 mm hoch, 9,5 mm tief (4,7 Platte + 4,8 Zahn), 4,6 mm breit, Steg 6,4 mm; 2 Reihen × 2 Spalten im 40-mm-Raster
- Hakenspalten 7,5 und −32,5 mm von der Plattenaußenkante → bei 549 mm Leiste + 2 × 13 mm Überstand passen beide Platten genau ins Raster

## Drucken
[`halteplatte-links.stl`](halteplatte-links.stl) und [`halteplatte-rechts.stl`](halteplatte-rechts.stl) – liegen schon in Drucklage (**kopfüber**, alle Zähne zeigen nach oben), **mit Support** (Tree, nur auf Druckplatte).
PETG, **4 Wände, mind. 40 % Infill**, je ca. 30 g.

Tipp: erst eine Platte drucken und prüfen (gleitet sie, rastet die Zunge ein, passen die Haken ins Raster), dann die zweite.

## Montage
1. Beide Platten von außen in die Endkappen schieben, bis die Zunge einrastet.
2. Alle 8 Haken gerade in die Schlitze stecken.
3. Leiste ca. 7 mm nach unten schieben – fertig.

## Quelle
[`quelle/generator.py`](quelle/generator.py) – `python3 generator.py halteplatte-links.stl halteplatte-rechts.stl` (nutzt die Rastermaße aus `../netzteilhalter/quelle/generator.py`)
