# ARC – Automation, Robotics & Control – Übersicht

Startseite für die drei Versuche des ARC-Labors (Prof. Dr.-Ing. Frank Bender, DHBW Stuttgart) – Version **V1.1**.
Je Versuch ein Bild, eine kurze Beschreibung und zwei Links:

| Versuch | Simulation & Steuerung | Demo |
|---|---|---|
| Braccio-Manipulator | `../BraccioRobotSim/index.html` | `…?demo` – Förderband-Sortierung mit Greiferkamera |
| ROBKIT1 Mobiler Roboter | `../MobileRobotSim/index.html` | `…?demo` – Rundfahrt Bürogebäude mit Lidar-SLAM (`?demo=dhbw`: Schriftzug DHBW) |
| Mobile FR3 Duo | `../MobileFR3DuoSim/index.html` | `…?demo=sort` – Würfel in zwei Kisten sortieren und ins Regal bringen (`?demo`: Labor: Holen & Ablegen) |

Der Parameter `?demo` startet die Demo des jeweiligen Simulators direkt nach dem Laden. Vollbild erlaubt der Browser
erst nach einem Mausklick: Die Demo läuft daher zunächst im Fenster, der erste Klick schaltet auf Vollbild, **Esc** beendet sie.

## Starten

- **Windows:** `start.bat` doppelklicken (benötigt Python), **macOS:** `start.command`. Der Webserver (`serve.py`, Port 8090,
  nur auf diesem Rechner erreichbar) bedient den ganzen Ordner `WebApps`, damit die relativen Links auf die Simulatoren funktionieren.
  Aufruf: http://localhost:8090/RobotikLabor/
- **Ohne Server:** `index.html` direkt öffnen geht auch; der Mobile FR3 Duo zeigt dann statt der CAD-Modelle das vereinfachte Modell.
- **Online:** https://papillon220.github.io/ARC-Labor/ (Repository `ARC-Labor`, GitHub Pages; der lokale Ordner heißt weiter
  `RobotikLabor`). Die relativen Links zeigen auf die Pages der Simulatoren BraccioRobotSim und MobileRobotSim (öffentlich).
  MobileFR3DuoSim ist privat: Online (Hostname `*.github.io`, zum Testen lokal `index.html?online`) zeigt der Demo-Link auf die
  öffentliche Demo-Fassung `../ARC-FR3DuoDemo/` (erzeugt mit `node tools/build-public-demo.js` in MobileFR3DuoSim), und
  „Simulation & Steuerung“ ist ausgegraut („nur im Labornetz verfügbar“).

## Dateien

```
index.html      Übersichtsseite (HTML, CSS und etwas JavaScript für Hell/Dunkel in einer Datei)
img/            Bilder der Versuche: braccio.jpg (Standbild der Simulation, Ansicht von vorne), robkit1.jpg (Foto aus MobileRobotSim, freigestellt auf hellem Verlauf),
                fr3duo.jpg (Bild der Simulation mit den CAD-Modellen, abgedunkelte Umgebung für höheren Kontrast)
                dhbw_primaerlogo.png / dhbw_primaerlogo_weiss.png (DHBW-Primärlogo, Corporate Design 2026, für helles / dunkles Farbschema)
ARC_Logos.jpeg  Vorlage der ARC-Logos (nur lokal, nicht im Repository); in index.html als SVG nachgebaut: Variante 01 im hellen, Variante 03 im dunklen Farbschema (Schriftzug ARC als Pfad nachgezeichnet, R mit offener Rundung)
serve.py        lokaler Webserver (Wurzel = WebApps, Cache-Control: no-store)
start.bat       Start unter Windows
start.command   Start unter macOS
```

Bilder austauschen: Dateien in `img/` gleich benannt ersetzen (Format 4:3, etwa 960 × 720 Pixel).
