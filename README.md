# 3d-druck

Eigene 3D-Druck-Konstruktionen – vor allem Halter für die IKEA-Skådis-Lochwand.
Alle Teile sind nach echten Maßen konstruiert und parametrisch, jeder Ordner enthält STL, Quelle und Druckhinweise.

GitHub zeigt jede `.stl`-Datei als drehbare 3D-Vorschau an – einfach anklicken.
Zum Herunterladen in der Dateiansicht oben rechts auf **Download raw file** klicken.

## Projekte

| Projekt | Inhalt | Status |
|---|---|---|
| [Messschieberhalter](skadis/messschieberhalter/) | Preisser-Messschieber 150 mm, hängt an den Backen | Probedruck ausstehend |
| [Netzteilhalter senkrecht](skadis/netzteilhalter/) | Parametrischer Halter für Steckernetzteile, 4 Varianten | STLs fertig |
| [Switchhalter MS108GP](skadis/switchhalter-ms108gp/) | Mercusys 8-Port-Switch, hochkant oder quer, mit Schnapper | STLs fertig |
| [Mini-PC-Halter GMKtec G10](skadis/minipc-halter-g10/) | Mini-PC mit 10 mm Luftspalt für die Ansaugung | STLs fertig |
| [LAN-Stick-Clip](skadis/lan-stick-clip/) | Clip für USB-C-LAN-Adapter, quer | STLs fertig |
| [Halteplatten Steckdosenleiste](skadis/steckdosenleiste-premium-line/) | Brennenstuhl Premium-Line 10-fach, 4 Haken je Seite | STLs fertig, Probedruck ausstehend |
| [Kabelkanal-Lasche](skadis/kabelkanal-lasche/) | Verdrahtungskanal 100 × 50, angeschraubt mit M3 | STL fertig, Probedruck ausstehend |
| [Technikwand](skadis/technikwand/) | Wandplan und Druckliste für alle Technik-Halter | Druckliste fertig |
| [Testhaken](skadis/testhaken/) | Teststück zum Prüfen der Hakenmaße | getestet, passt |

## Allgemeine Druckhinweise

- Material: PETG (PLA geht für leichte Teile auch)
- 0,2 mm Schichthöhe, 3 Wände, 15–20 % Infill
- **Support: bei allen Haltern nötig** (Tree-Support, nur auf Druckplatte) – v. a. unter den Haken bzw. Hakenzähnen
- Drucklage steht im README des jeweiligen Projekts

## Skådis-Hakenmaße (getestet)

Hakenbreite 4,6 mm (Schlitz 5 × 15 mm), Plattenstärke 5 mm + 0,4 mm Luft, Lochraster 40 mm.

## Quellen neu erzeugen

Die Python-Generatoren brauchen `pip install manifold3d trimesh numpy`. Die `.scad`-Dateien lassen sich in OpenSCAD über den Customizer anpassen.

## Lizenz

[CC BY-NC-SA 4.0](LICENSE.md) – Nachdrucken, Anpassen und Weitergeben mit Namensnennung erlaubt,
kein kommerzieller Verkauf, Ableitungen unter gleicher Lizenz.

*„IKEA“ und „Skådis“ sind Marken der Inter IKEA Systems B.V. Dieses Projekt steht in keiner Verbindung zu IKEA.*
