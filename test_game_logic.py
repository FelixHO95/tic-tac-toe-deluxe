# Importiert die Funktionen, die wir automatisiert testen möchten.
from game_logic import create_board, make_move, check_winner, is_draw

# Überprüft, ob ein neues Spielfeld korrekt erstellt wird.
def test_create_board():

    # Erstellt ein neues Spielfeld.
    board = create_board()

    # Überprüft, ob das Spielfeld genau 9 Felder enthält.
    assert len(board) == 9

    # Überprüft, ob alle 9 Felder leer sind.
    assert board == ["", "", "", "", "", "", "", "", ""]
    
# Überprüft, ob ein gültiger Spielzug funktioniert.
def test_valid_move():

    # Erstellt ein neues, leeres Spielfeld.
    board = create_board()

    # Spieler X setzt sein Zeichen in die Mitte.
    result = make_move(board, 4, "X")

    # Überprüft, ob der Spielzug erfolgreich war.
    assert result is True

    # Überprüft, ob das X an Position 4 steht.
    assert board[4] == "X"


# Überprüft, ob ein bereits besetztes Feld geschützt wird.
def test_occupied_field():

    # Erstellt ein neues, leeres Spielfeld.
    board = create_board()

    # Spieler X besetzt die Mitte.
    make_move(board, 4, "X")

    # Spieler O versucht, dasselbe Feld zu besetzen.
    result = make_move(board, 4, "O")

    # Überprüft, ob der zweite Spielzug abgelehnt wurde.
    assert result is False

    # Überprüft, ob das ursprüngliche X erhalten bleibt.
    assert board[4] == "X"
    
    
# Überprüft, ob ein waagrechter Sieg erkannt wird.
def test_horizontal_win():

    # Erstellt ein Spielfeld, auf dem X die obere Reihe besetzt.
    board = [
        "X", "X", "X",
        "O", "O", "",
        "", "", ""
    ]

    # Prüft, ob Spieler X als Gewinner erkannt wird.
    assert check_winner(board) == "X"


# Überprüft, ob ein senkrechter Sieg erkannt wird.
def test_vertical_win():

    # Erstellt ein Spielfeld, auf dem O die linke Spalte besetzt.
    board = [
        "O", "X", "",
        "O", "X", "",
        "O", "", ""
    ]

    # Prüft, ob Spieler O als Gewinner erkannt wird.
    assert check_winner(board) == "O"


# Überprüft, ob ein diagonaler Sieg erkannt wird.
def test_diagonal_win():

    # Erstellt ein Spielfeld, auf dem X diagonal gewonnen hat.
    board = [
        "X", "O", "",
        "O", "X", "",
        "", "", "X"
    ]

    # Prüft, ob Spieler X als Gewinner erkannt wird.
    assert check_winner(board) == "X"
    
# Überprüft, ob ein vollständig besetztes Spielfeld
# ohne Gewinner als Unentschieden erkannt wird.
def test_draw():

    # Erstellt ein volles Spielfeld ohne Gewinnkombination.
    board = [
        "X", "O", "X",
        "X", "O", "O",
        "O", "X", "X"
    ]

    # Das Spiel muss als Unentschieden erkannt werden.
    assert is_draw(board) is True


# Überprüft, ob ein noch laufendes Spiel kein Unentschieden ist.
def test_no_draw():

    # Erstellt ein neues, leeres Spielfeld.
    board = create_board()

    # Spieler X besetzt die Mitte.
    make_move(board, 4, "X")

    # Da noch Felder frei sind, ist es kein Unentschieden.
    assert is_draw(board) is False


# Überprüft, ob ein Sieg nicht als Unentschieden erkannt wird.
def test_win_is_not_draw():

    # Erstellt ein vollständig besetztes Spielfeld,
    # auf dem Spieler X die obere Reihe gewonnen hat.
    board = [
        "X", "X", "X",
        "O", "O", "X",
        "O", "X", "O"
    ]

    # Trotz voller Belegung ist es kein Unentschieden.
    assert is_draw(board) is False