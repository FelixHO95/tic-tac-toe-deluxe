# Erstellt ein neues, leeres Tic-Tac-Toe-Spielfeld.
def create_board():

    # Die Liste enthält 9 leere Felder für unser 3x3-Spielfeld.
    board = ["", "", "", "", "", "", "", "", ""]

    # Gibt das neue Spielfeld zurück.
    return board

# Setzt das Zeichen eines Spielers auf ein freies Spielfeld.
def make_move(board, index, player):

    # Überprüft, ob der Index zwischen 0 und 8 liegt.
    if index < 0 or index > 8:
        return False

    # Überprüft, ob das ausgewählte Feld bereits besetzt ist.
    if board[index] != "":
        return False

    # Überprüft, ob das Spielerzeichen gültig ist.
    if player != "X" and player != "O":
        return False

    # Speichert das Zeichen des Spielers im ausgewählten Feld.
    board[index] = player

    # Gibt True zurück, wenn der Spielzug erfolgreich war.
    return True
# Überprüft, ob Spieler X oder Spieler O gewonnen hat.
def check_winner(board):

    # Alle 8 möglichen Gewinnkombinationen.
    winning_combinations = [
        (0, 1, 2),  # Obere Reihe
        (3, 4, 5),  # Mittlere Reihe
        (6, 7, 8),  # Untere Reihe
        (0, 3, 6),  # Linke Spalte
        (1, 4, 7),  # Mittlere Spalte
        (2, 5, 8),  # Rechte Spalte
        (0, 4, 8),  # Diagonale von links oben nach rechts unten
        (2, 4, 6)   # Diagonale von rechts oben nach links unten
    ]

    # Prüft jede mögliche Gewinnkombination einzeln.
    for a, b, c in winning_combinations:

        # Alle 3 Felder müssen gleich und dürfen nicht leer sein.
        if board[a] != "" and board[a] == board[b] == board[c]:

            # Gibt das Zeichen des Gewinners zurück.
            return board[a]

    # Falls niemand gewonnen hat, gibt die Funktion None zurück.
    return None

# Überprüft, ob das Spiel unentschieden ausgegangen ist.
def is_draw(board):

    # Falls bereits jemand gewonnen hat, ist es kein Unentschieden.
    if check_winner(board) is not None:
        return False

    # Überprüft alle Felder des Spielfelds.
    for field in board:

        # Sobald ein leeres Feld gefunden wird, läuft das Spiel noch.
        if field == "":
            return False

    # Alle Felder sind besetzt und niemand hat gewonnen.
    return True



# Führt die Tests nur aus, wenn game_logic.py direkt gestartet wird.
if __name__ == "__main__":

    # TEST: Erstellt ein neues Spielfeld.
    board = create_board()

    # TEST: Prüft, ob das neue Spielfeld leer ist.
    print("Neues Spielfeld:", board)

    # TEST: Prüft die Unentschieden-Erkennung.
    board = ["X", "O", "X",
             "X", "O", "O",
             "O", "X", "X"]

    print("Unentschieden:", is_draw(board))
