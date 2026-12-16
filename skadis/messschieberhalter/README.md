# Skådis-Messschieberhalter (Preisser 150 mm)

Halter für einen klassischen Preisser-Messschieber (150 mm, Nonius 0,05 mm) an der IKEA-Skådis-Lochwand.

![Ansichten](bilder/ansichten.png)

## So hält er

- Der Messschieber hängt **an seinen geschlossenen Backen**, die Schiene hängt frei nach unten.
- Zwei Auflagen sind exakt der Backenkontur nachgeformt: links unter den Außenbacken
  (Ecke Backen/Daumenauflage), rechts unter den Innenschnäbeln (Ecke rechte Schlittenkante).
- Vorne halten zwei Lippen den Messschieber. **Entnehmen:** ca. 4,4 mm anheben, nach vorne ziehen.
  Über dem Halter wird kein Platz gebraucht.
- Aufhängung: zwei klassische Skådis-L-Haken im 40-mm-Raster.

Die Kontur wurde aus einem Foto mit Meterstab als Maßstab vermessen:

![Kontur auf Foto](bilder/kontur-auf-foto.jpg)

## Drucken

| | |
|---|---|
| Datei | [`messschieberhalter-preisser-150.stl`](messschieberhalter-preisser-150.stl) |
| Drucklage | so wie er hängt (Unterkante aufs Bett) |
| Support | nein (45°-Schrägen unter den Auflagen) |
| Material | PETG oder PLA, ca. 20 cm³ |
| Maße | ca. 71 × 37 mm (Rückplatte), 25 mm tief inkl. Haken |

## Anpassen

Der Halter wird mit [`quelle/generator.py`](quelle/generator.py) erzeugt
(`pip install manifold3d trimesh numpy`, dann `python3 generator.py`).
Wichtige Parameter oben im Skript:

| Parameter | Wert | Bedeutung |
|---|---|---|
| `backen_d` | 6,0 mm | Dicke der Messschieberbacken |
| `spiel_y` | 0,5 mm | Luft je Seite im Backenschlitz (Schlitz = 7 mm) |
| `spiel_z` | 0,4 mm | Luft zwischen Backenunterkante und Auflage |
| `abstand` | 4,0 mm | Abstand Messschieber zur Rückplatte |
| `lippe_h` | 4,0 mm | Höhe der vorderen Lippen über der Auflage |

Für andere Messschieber müssen die Konturpunkte `contL` / `contR` neu vermessen werden.

## Verlauf

- v1–v2: Schacht bzw. Gabel für die Schiene (verworfen: zu viel Platz nach oben nötig)
- v3–v4: Auflage nach Backenkontur, dann links + rechts, symmetrische Haken
- v5–v8: klassische L-Haken, kompakte Platte, organischer Unterrand, 7-mm-Schlitz, Fasen
