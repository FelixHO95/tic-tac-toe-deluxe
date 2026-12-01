# Importiert die Funktionen des Computergegners für unsere Tests.
from computer_player import choose_computer_move, find_winning_move


# Überprüft, ob der Computer ein freies Feld auswählt.
def test_computer_chooses_free_field():

    # Erstellt ein Spielfeld mit bereits besetzten Positionen.
    board = [
        "X", "", "O",
        "", "X", "",
        "", "", ""
    ]

    # Der Computer entscheidet sich für eine freie Position.
    move = choose_computer_move(board)

    # Nur diese Positionen sind noch frei.
    free_fields = [1, 3, 5, 6, 7, 8]

    # Überprüft, ob der Computer ein erlaubtes Feld gewählt hat.
    assert move in free_fields


# Überprüft, was passiert, wenn das Spielfeld voll ist.
def test_computer_full_board():

    # Erstellt ein vollständig besetztes Spielfeld.
    board = [
        "X", "O", "X",
        "X", "O", "O",
        "O", "X", "X"
    ]

    # Auf einem vollen Spielfeld ist kein Spielzug möglich.
    move = choose_computer_move(board)

    # Der Computer muss None zurückgeben.
    assert move is None


# Überprüft, dass die Zugauswahl das Spielfeld nicht verändert.
def test_computer_does_not_change_board():

    # Erstellt ein Spielfeld mit einigen besetzten Positionen.
    board = [
        "X", "", "O",
        "", "X", "",
        "", "", ""
    ]

    # Speichert eine Kopie des ursprünglichen Spielfelds.
    original_board = board.copy()

    # Der Computer wählt einen Spielzug aus.
    choose_computer_move(board)

    # Das Spielfeld muss nach der Auswahl unverändert sein.
    assert board == original_board
    
# Überprüft, ob ein direkter Gewinnzug erkannt wird.
def test_find_winning_move():

    # Spieler O benötigt nur noch das Feld 2 zum Gewinnen.
    board = [
        "O", "O", "",
        "X", "X", "",
        "", "", ""
    ]

    # Sucht den möglichen Gewinnzug für Spieler O.
    move = find_winning_move(board, "O")

    # Der Gewinnzug muss auf Feld 2 liegen.
    assert move == 2


# Überprüft, ob der schwere Computer selbst gewinnen kann.
def test_hard_computer_wins():

    # Der Computer O hat zwei Zeichen in der oberen Reihe.
    board = [
        "O", "O", "",
        "X", "X", "",
        "", "", ""
    ]

    # Der schwere Computer wählt seinen nächsten Zug.
    move = choose_computer_move(board, "hard")

    # Der Computer muss den direkten Gewinnzug auswählen.
    assert move == 2


# Überprüft, ob der schwere Computer den Gegner blockiert.
def test_hard_computer_blocks():

    # Spieler X könnte mit Feld 2 die obere Reihe gewinnen.
    board = [
        "X", "X", "",
        "O", "", "",
        "", "", "O"
    ]

    # Der schwere Computer sucht einen geeigneten Zug.
    move = choose_computer_move(board, "hard")

    # Der Computer muss Feld 2 blockieren.
    assert move == 2