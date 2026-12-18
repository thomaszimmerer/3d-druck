# Skådis-Halter Mini-PC GMKtec G10

Halter für den Mini-PC GMKtec G10 mit guter Belüftung – Ersatz für die mitgelieferte VESA-Platte, bei der der Lüfter aus nur wenigen Millimetern Spalt zur Wand ansaugte.

![Vorschau](bilder/vorschau.png)

## Aufbau
- PC hängt mit **Anschlüssen unten, Abluftschlitzen links**, Bodengitter (Ansaugung) zur Wand
- **10 mm Luftspalt** vor dem Bodengitter, nach allen Seiten offen, dazu zwei Fenster in der Rückplatte
- Gehalten **nur an den vier Ecken** (12 mm): unten Auflage + 3-mm-Lippe, oben Lippe, hinten Abstandsklotz auf den Gummifüßen – Anschlüsse und Abluft bleiben frei
- Keine Schrauben
- Skådis: 2 Haken oben (80 mm Abstand) + je 2 Stützzapfen
- PC-Maße: Anschlussseite 102,5 mm (gemessen), Lüftungsseite 98, Dicke 42; Spiel 0,75 mm je Seite
- Außenmaße 110 × 104 mm, 59 mm tief (+ Haken), Außenkanten 1 mm gerundet

## Drucken
[`minipc-halter-gmktec-g10.stl`](minipc-halter-gmktec-g10.stl) – so wie er hängt (Unterkante aufs Bett), **mit Support** (Tree, nur auf Druckplatte), PETG, ca. 64 g.

## Montage
1. Halter schräg ansetzen, Haken in die Schlitze, nach unten kippen.
2. PC von oben senkrecht einschieben, bis er unten aufsitzt; Kabel danach unten einstecken.
3. Abnehmen: nach oben herausziehen. Über dem Halter ca. 10 cm Platz lassen.

## Quelle
- [`quelle/g10-halter.scad`](quelle/g10-halter.scad) – parametrisch, scharfkantig
- [`quelle/generator.py`](quelle/generator.py) – mit Kantenrundung (`rundung`): `python3 generator.py out.stl`
