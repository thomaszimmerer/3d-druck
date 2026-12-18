# Skådis-Lasche für Verdrahtungskanal 100 × 50

Lasche zum Aufhängen eines Verdrahtungskanals (Boden 98,5 mm breit, 50 mm tief, z. B. DIN50-100) an der Skådis-Platte. Der Kanal wird von innen angeschraubt – ohne Kleben.

![Vorschau](bilder/vorschau.png)

- Lasche 50 × 60 × 8 mm, sitzt hinter der mittleren Lochreihe des Kanals
- 4 klassische Haken (Zahn nach unten), gleiches Profil wie bei den [Halteplatten für die Steckdosenleiste](../steckdosenleiste-premium-line/): 13 mm hoch, 9,5 mm tief, 4,6 mm breit, Steg 6,4 mm
- Waagerechtes Langloch 30 mm, seitlicher Mutterschlitz für M3

## Drucken
[`kabelkanal-lasche.stl`](kabelkanal-lasche.stl) – liegt schon in Drucklage (**kopfüber**, Zähne zeigen nach oben), **mit Support** (Tree, nur auf Druckplatte).
PETG, 3 Stück à ca. 31 g.

## Montage
Pro Lasche: **M3-Schraube, M3-Mutter, große Scheibe** (DIN 9021, 3,2 × 9).
Schraubenlänge: Boden 2 mm → M3 × 8 oder × 10 · durch einen 8-mm-Steg → M3 × 14 oder × 16 (länger nicht, sonst stößt die Spitze an die Skådis-Platte).

1. Kanal auf Länge kürzen (bei 76 cm Platte ca. 72 cm).
2. Mutter seitlich in den Schlitz schieben, Lasche von innen mit Schraube + Scheibe durch ein kleines Loch (4 × 8 mm) der mittleren Lochreihe anschrauben.
3. **Laschenabstand 200 mm** – Vielfaches von 40 (Skådis-Raster) und 50 (Abstand der kleinen Löcher). Bei 72 cm: eine Lasche in der Mitte, je eine 200 mm links und rechts.
4. Alle 12 Haken gerade einstecken, Kanal ca. 7 mm nach unten schieben.

## Quelle
[`quelle/generator.py`](quelle/generator.py) – `python3 generator.py kabelkanal-lasche.stl`
