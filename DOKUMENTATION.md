# Dokumentation Hausmodell

Stand: 19.10.2026

## Überblick

Das Projekt bildet ein Einfamilienhaus aus der Zeit um 1950 als 3D-Modell nach: Erdgeschoss, Obergeschoss und Dach, innen mit Wänden, Türen, Treppen und Einbauten. Aus dem Modell sind Druckdaten für ein stapelbares Modell entstanden, bei dem sich Dach und Obergeschoss abheben lassen.

Das Haus misst außen 11,98 × 9,41 m, die Außenwände sind 0,38 m stark.

## Blender-Dateien

Alle Dateien wurden mit Blender 5.2.2 LTS erstellt.

| Datei | Inhalt | Wofür |
|---|---|---|
| `haus.blend` | Haus mit Umgebung: Straße, Zaun, Bäume, Nachbarhäuser, Hügel | Außenansichten und Kameraflüge |
| `haus_light.blend` | Haus ohne Umgebung | Ansichten des ganzen Hauses mit Terrasse |
| `haus_light_ohne_terrasse.blend` | Haus ohne Umgebung, Terrasse, Terrassenstufe und Kelleraußentreppe | Grundlage für das aktuelle Druckset |
| `haus_eg.blend` | nur das Erdgeschoss, ohne Decke | Blick in die Räume |
| `haus_og.blend` | nur das Obergeschoss, ohne Decke | Blick in die Räume |

`haus.blend` enthält vier Szenen: `Scene` für Außenansichten sowie `Drohnenflug`, `Drohnenflug_2` und `Rundflug` für die Kamerafahrten. `Drohnenflug_2` ist der neueste Flug: einmal ums Haus, durch die Terrassentür, durch beide Geschosse und zum Südfenster wieder hinaus (54 Sekunden).

Das Haus ist in allen fünf Dateien auf demselben Stand. Wer etwas am Haus ändert, sollte die Änderung in allen fünf Dateien nachziehen.

## Aufbau des Modells

### Außen

- Putz hell-blaugrau, Faschen und Gesims grau, Dach mit roten Ziegeln
- Fenster ohne Sprossen; acht Fenster haben ein festes Unterlicht von 30 cm
- Haustür basaltgrau (RAL 7012) mit Glasstreifen, Sandsteingewände

### Erdgeschoss

- Windfang mit Tür zur Diele, von dort die Kellertreppe
- Wohnen und Essen durch einen Sturz verbunden
- Durchreiche zwischen Küche und Essen (76 × 62,5 cm, Brüstung 1,00 m)
- Treppe ins Obergeschoss, unten und oben gewendelt

### Obergeschoss

- Zimmer 15, 16, 17 und 19; Zimmer 17 hat Türen zum Flur und zu Zimmer 16
- Raumspartreppe aus Holz zum Dachboden, darunter Stauraum
- Einbauschrank mit Waschtischnische in Zimmer 17
- Wandschränke in Zimmer 15 und 16

### Farben innen

| Bereich | Farbe |
|---|---|
| Flur, Treppenhaus, Diele | `#FFD39B` |
| Zimmer und Windfang | `#CAE1FF` |
| Zimmer 16 | `#CAFF70` |
| Boden Obergeschoss | `#FFA54F` |
| Boden Erdgeschoss | `#8B7355` |
| Innentüren und Zargen | `#F3EFE2` (Altweiß) |

Die Farben erscheinen nur mit der Farbdarstellung „Standard“ so wie angegeben. Für Außenansichten ist „AgX“ eingestellt.

## Maße und Koordinaten

- Einheit ist Meter. X zeigt nach Osten, Y nach Norden, Z nach oben.
- Höhen der Fußböden: Keller −2,35 · Erdgeschoss 0,00 · Obergeschoss 3,00 · Dachgeschoss 6,00
- Das Gelände liegt bei −0,60.

## 3D-Druck

Das Modell besteht aus drei Teilen, die übereinander gesteckt werden: Erdgeschoss, Obergeschoss und Dach. Stifte mit 3 mm Durchmesser an den Ecken halten die Teile in Position.

| Ordner | Maßstab | Drucker | Stand |
|---|---|---|---|
| `3D/Bambu_Lab_P1S_ohne_Terrasse/` | 1:60 | Bambu Lab P1S | aktuell; noch nicht gedruckt |
| `3D/Bambu_Lab_P1S_ohne_Terrasse_1-90/` | 1:90 | Bambu Lab P1S | 67 % des Sets 1:60, Wände verstärkt (mind. 1,2 mm), Stifte Ø 2,6 mm, Löcher Ø 3,0 mm; mit Projektdatei (ca. 17 h, ca. 410 g) und Druckanleitung; mit Version 0.9.3 erfolgreich gedruckt |

Jeder Ordner enthält die drei Teile als STL, eine Blender-Datei mit den Druckteilen und eine Druckanleitung als PDF. Im Ordner 1:90 liegt statt der Blender-Datei das Skript `erzeuge_1-90.py`, das die drei Teile aus dem Set 1:60 erzeugt. Das Dach 1:90 ist unten mit einer 1,44 mm starken Bodenplatte geschlossen und hat eine flache Unterseite; offen stand es nur mit Rahmen und schmalen Stegen auf der Druckplatte und löste sich. Die Fenster im Westgiebel sind wie im Set 1:60 offen.

Das Set 1:90 ist mit Version 0.9.3 erfolgreich gedruckt worden. Beide Größen sind auf denselben Stand gebracht, daher sollte auch das Set 1:60 funktionieren; gedruckt ist es bisher noch nicht.

Die älteren Drucksets – 1:60 mit Terrasse (`3D/Bambu_Lab_P1S/`) und 1:50 für den Bambu Lab A2L (`3D/Bambu_Lab_A2L/`, `Haus_M1-50_A2L.stl`) – wurden am 19.10.2026 entfernt. Sie sind in der Git-Historie und im Quellcode-Archiv von Release 0.9.2 noch enthalten.

### Aktuelles Druckset

Im Ordner `3D/Bambu_Lab_P1S_ohne_Terrasse/` liegt zusätzlich `Haus_M1-60_P1S_Projekt.3mf`. Die Datei lässt sich direkt in Bambu Studio öffnen: Sie enthält alle drei Teile auf je einer Druckplatte, fertig eingestellt und gesliced.

| Teil | Größe | Druckzeit | Material |
|---|---|---|---|
| Erdgeschoss | 201 × 177 × 60 mm | 8 h 57 min | 294 g |
| Obergeschoss | 201 × 160 × 48 mm | 9 h 02 min | 276 g |
| Dach | 209 × 174 × 81 mm | 9 h 25 min | 247 g |
| Zusammen | Höhe ca. 18 cm | ca. 27 h | ca. 820 g |

Einstellungen der Projektdatei:

- Düse 0,4 mm, Schichthöhe 0,16 mm, 3 Wände
- Füllung 15 % Gyroid
- Baumstützen nur auf der Druckplatte, beim Erdgeschoss ausgeschaltet
- kein Brim, Druckplatte Textured PEI
- Material Bambu PLA Basic

Dach und Sockel des Erdgeschosses sind bei diesem Set hohl, das spart Material und Druckzeit. Die Stützen sind beim Erdgeschoss ausgeschaltet, weil der Slicer sonst den hohlen Sockel füllt.

Am 19.10.2026 wurden zwei zu dünne Stellen verstärkt, beide als zusätzlicher Körper im Teil (`verstaerke_1-60.py`):

- Raumspar-Bodentreppe im Obergeschoss: Wangen und Stufen waren 0,2–0,7 mm stark, jetzt mindestens 1,2 mm.
- Traufkästen am Dach: Der Boden war 0,34 mm stark und lag 0,45 mm über der Druckplatte. Die Kästen sind jetzt ausgefüllt und stehen auf der Platte, ihre Enden an den Dachecken sind geschlossen.

Am 28.11.2026 wurden die beiden Fenster im Westgiebel des Dachs geöffnet (`oeffne_westfenster_1-60.py`). Sie waren nur ein flacher Rahmen auf geschlossener Wand; jetzt sind sie wie die Ostfenster gebaut, mit Laibung, innerem Rahmen und Öffnung. Wie an den Ostfenstern stützt der Slicer den Sturz von innen. Das Dach ist dabei zu einem wasserdichten Körper vereinigt worden.

Weitere Hinweise zum Drucken und Zusammenstecken stehen in der Druckanleitung im jeweiligen Ordner.

### Druckteile prüfen

`3D/pruefe_druckteile.py` prüft die Teile eines Sets:

- Topologie: wasserdicht, offene und nicht-mannigfaltige Kanten, Anzahl der Körper
- Wandstärke: Anteil der Fläche unter 1,0, 1,2 und 1,6 mm sowie die dünnsten Stellen
- Stifte und Löcher: Durchmesser, Höhe bzw. Tiefe und Wand ums Loch; die Stiftmitten findet das Skript selbst

Aufruf aus dem Hauptordner:

```
python3 3D/pruefe_druckteile.py 3D/Bambu_Lab_P1S_ohne_Terrasse/Haus_M1-60_*.stl
```

Das Skript braucht numpy, trimesh und rtree und ist mit Python 3.14 getestet.

### Druckanleitungen erzeugen

`3D/druckanleitung.py` erzeugt die Druckanleitung eines Sets als PDF. Maße, Druckzeiten und Material liest es aus den STL-Dateien und der geslicten Projektdatei, die Bilder rendert Blender. Nach einer Änderung an den Teilen oder einem neuen Slicen genügt ein neuer Lauf:

```
python3 3D/druckanleitung.py 1-60
python3 3D/druckanleitung.py 1-90
```

Das Skript braucht reportlab, pillow und trimesh, `blender` im Pfad und die Schrift Arial (macOS).

## Bekannte Einschränkungen

- Die Wandschränke im Obergeschoss sind im Text der Druckanleitungen nicht erwähnt.
- Erdgeschoss und Obergeschoss 1:90 wurden am 18.10.2026 aus den 1:60-Teilen vor der Verstärkung erzeugt, das Dach am 28.11.2026 aus dem verstärkten Dach 1:60 mit geöffneten Westfenstern. Ein neuer Lauf von `erzeuge_1-90.py` würde auch das Obergeschoss mit der verstärkten Treppe erzeugen.
