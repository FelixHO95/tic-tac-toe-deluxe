Tic-Tac-Toe Deluxe
Ein Tic-Tac-Toe-Spiel in Python mit grafischer Benutzeroberfläche (Tkinter), Zwei-Spieler-Modus und Computergegner. Das Projekt entstand im Rahmen der Lehrveranstaltung Softwareentwicklung – Digital Innovation als gemeinsame Arbeit von zwei Studierenden.
Funktionen
Spieler vs. Spieler: Zwei Personen spielen abwechselnd mit `X` und `O` am selben Computer.
Spieler vs. PC: Eine Person spielt mit `X` gegen den Computer mit `O`.
Zwei Schwierigkeitsgrade:
Einfach (`easy`): Der Computer wählt zufällig ein freies Feld.
Schwer (`hard`): Der Computer nutzt einen direkten Gewinnzug oder blockiert einen unmittelbar drohenden Sieg. Andernfalls wählt er zufällig ein freies Feld. Der schwere Modus ist nicht unbesiegbar.
Spielregeln: Gültige Spielzüge, Sieger und Unentschieden werden automatisch erkannt.
Punktestand: Siege von `X` und `O` sowie Unentschieden werden über mehrere Runden gezählt.
Neues Spiel: Startet eine neue Runde, ohne den bisherigen Punktestand zu löschen.
Punkte zurücksetzen: Setzt alle drei Zähler auf null zurück.
Spielmodus wechseln: Wechselt zwischen dem Zwei-Spieler- und dem Computer-Modus und setzt dabei die laufende Runde sowie den Punktestand zurück.
Voraussetzungen
Python 3 mit Tkinter (bei vielen Python-Installationen bereits enthalten)
pytest nur zum Ausführen der automatisierten Tests
Für das Spiel selbst sind keine zusätzlichen Python-Pakete erforderlich. Die Benutzeroberfläche verwendet Tkinter, der Computergegner das Python-Standardmodul `random`.
Spiel starten
Das Repository herunterladen oder klonen:
```bash
   git clone https://github.com/FelixHO95/tic-tac-toe-deluxe.git
   cd tic-tac-toe-deluxe
   ```
Die Datei `game_gui.py` mit Thonny öffnen und mit F5 starten.
Alternativ kann das Spiel über ein Terminal gestartet werden:
```bash
   python game_gui.py
   ```
Unter Windows kann je nach Python-Installation stattdessen `py game_gui.py` erforderlich sein.
Den Spielmodus und bei Spieler vs. PC den Schwierigkeitsgrad auswählen. Durch Anklicken eines freien Feldes wird ein Spielzug durchgeführt.
> **Wichtig:** `game_gui.py`, `game_logic.py` und `computer_player.py` müssen gemeinsam im Projektordner liegen, damit die Imports funktionieren.
Projektstruktur
```text
tic-tac-toe-deluxe/
├── README.md                 # Projektbeschreibung und Anleitung
├── .gitignore                # Von Git ausgeschlossene Dateien
├── game_gui.py               # Tkinter-Benutzeroberfläche und Spielerinteraktion
├── game_logic.py             # Spielfeld, Spielzüge, Sieger und Unentschieden
├── computer_player.py        # Computergegner (easy und hard)
├── test_game_logic.py        # Automatisierte Tests der Spielregeln
└── test_computer_player.py   # Automatisierte Tests des Computergegners
```
Technischer Aufbau
Die Anwendung trennt Darstellung und Spiellogik:
`game_gui.py` stellt das Spiel dar und verarbeitet Mausklicks, Spielmodus, Schwierigkeitsauswahl und Punktestand.
`game_logic.py` verwaltet das Spielfeld als Liste mit neun Positionen (`0` bis `8`). `create_board()` erstellt das Spielfeld, `make_move()` überprüft und setzt Spielzüge, `check_winner()` erkennt Gewinnkombinationen und `is_draw()` erkennt Unentschieden.
`computer_player.py` wählt mit `choose_computer_move(board, difficulty)` einen freien Feldindex aus. Die Funktion verändert das Spielfeld dabei nicht; das Setzen übernimmt `make_move()`.
Die grafische Oberfläche importiert die Backend-Funktionen, statt die Spielregeln selbst nochmals zu implementieren.
Automatisierte Tests
Die Backend-Funktionen sind mit 15 pytest-Tests überprüft:
9 Tests in `test_game_logic.py`: Spielfelderstellung, gültige und ungültige Spielzüge, Gewinnkombinationen und Unentschieden.
6 Tests in `test_computer_player.py`: gültige Computerzüge, volles Spielfeld, unverändertes Spielfeld, direkter Gewinnzug, Gewinnen und Blockieren im schweren Modus.
Zum Ausführen der Tests muss `pytest` installiert sein:
```bash
python -m pip install pytest
python -m pytest -v test_game_logic.py test_computer_player.py
```
Ergebnis des gemeinsamen Integrationstests: Alle 15 Tests bestanden. Zusätzlich wurden die Spielfunktionen manuell in Thonny überprüft.
Die automatisierten Tests prüfen das Backend; sie ersetzen keine eigenen Tests der grafischen Benutzeroberfläche.
Zusammenarbeit und Versionsverwaltung
Das Projekt wurde von einem Zweierteam mit Git und GitHub entwickelt:
Backend: Spiellogik, Computergegner und automatisierte Tests im Branch `feature/game-logic`.
Frontend: Tkinter-Oberfläche und Integration der Backend-Funktionen im Branch `feature/game-gui`.
Die Änderungen wurden über Pull Requests besprochen und in den Hauptbranch `main` übernommen.
Vor dem abschließenden Merge wurden Frontend und Backend auf dem lokalen Branch `test/integration` gemeinsam getestet.
Repository: https://github.com/FelixHO95/tic-tac-toe-deluxe
Einsatz generativer KI
ChatGPT wurde beim Lernen, bei der schrittweisen Implementierung und beim Verstehen und Beheben von Fehlermeldungen als Unterstützung verwendet. Code und Ergebnisse wurden durch eigene Ausführung, manuelle Funktionstests und automatisierte pytest-Tests kontrolliert. Eine ausführlichere Reflexion über den KI-Einsatz gehört zur gemeinsamen Projektdokumentation.
Bekannte Einschränkungen
Der schwere Computergegner erkennt direkte Gewinn- und Blockiermöglichkeiten, verwendet darüber hinaus jedoch eine zufällige Zugauswahl.
Der Punktestand wird während der Programmausführung verwaltet und nicht dauerhaft gespeichert.
Die automatisierten Tests decken die Backend-Funktionen ab, nicht die gesamte Tkinter-Oberfläche.
