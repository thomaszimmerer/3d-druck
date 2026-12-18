# Skådis-Switchhalter Mercusys MS108GP

Halter für den 8-Port-Switch Mercusys MS108GP (171 × 98 × 27 mm) – ohne Druckpunkt auf der Unterseite (schont den Typenaufkleber).

## Aufbau
- Switch liegt flach an der Rückplatte, Lippen an beiden Stirnwänden halten ihn vorn
- **Schnapper:** Federzunge in der Stirnwand, Nase greift 1,6 mm über die Switch-Kante
- Rückplatte mit Fenstern (spitzes Dach → stützfrei druckbar)
- Außenkanten 1 mm gerundet (nur in den STLs), Rastnase bleibt scharfkantig

## Varianten

| Variante | Datei | Aufbau | Drucken |
|---|---|---|---|
| **hochkant** (aktuell) | [`switchhalter-ms108gp-hochkant.stl`](switchhalter-ms108gp-hochkant.stl) | Stirnwände oben/unten, Port-Seite links offen, Schnapper oben links, 2 Haken (80 mm) mit je 3 Stützzapfen, 105 × 178 mm | liegt schon in Drucklage (rechte Kante aufs Bett), mit Support (Tree, nur auf Druckplatte), ca. 74 g PETG |
| quer | [`switchhalter-ms108gp-quer.stl`](switchhalter-ms108gp-quer.stl) | Einschieben von oben, unten zwei Eckanschläge (6 mm), 3 Haken (80 mm) | so wie er hängt, mit Support (Tree, nur auf Druckplatte), ca. 69 g PETG |

## Montage / Abnehmen
1. Halter schräg ansetzen, Haken in die Schlitze, nach unten kippen.
2. Switch einschieben, bis der Schnapper klickt.
3. Abnehmen: Zunge außen an der Stirnwand wegdrücken, Switch herausziehen.

## Quelle
- [`quelle/switchhalter.scad`](quelle/switchhalter.scad) – parametrisch (Maße, Spiel 0,5 mm, `snapper` = links/rechts/beide/keine, `hochkant`), scharfkantig
- [`quelle/generator.py`](quelle/generator.py) – mit Kantenrundung: `python3 generator.py out.stl '{"hochkant":true}'`
