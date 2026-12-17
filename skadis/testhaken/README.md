# Skådis-Testhaken

Kleines Teststück zum Prüfen, ob die Hakenmaße an der eigenen Skådis-Platte passen – vor dem Druck großer Halter.

- Datei: [`skadis-testhaken.stl`](skadis-testhaken.stl)
- Ergebnis: passt an der IKEA-Skådis-Platte, Maße für alle Halter übernommen
- Alle Außenkanten 1 mm gerundet (wie Switch- und G10-Halter), Hakenmaße unverändert
- Hakenbreite 4,6 mm, Plattenstärke 5 mm + 0,4 mm Luft, Lochraster 40 mm
- Neu erzeugen: `python3 ../netzteilhalter/quelle/generator.py test` (scharfkantig: `... test '{"rundung":0}'`)

![Vorschau](vorschau.png)
