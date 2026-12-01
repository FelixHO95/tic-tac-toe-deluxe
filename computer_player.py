# Importiert das Modul random für zufällige Computerzüge.
import random

# Importiert unsere Funktionen für Spielzüge und Gewinnerkennung.
from game_logic import make_move, check_winner

# Sucht nach einem Spielzug, mit dem ein Spieler sofort gewinnen kann.
def find_winning_move(board, player):

    # Prüft nacheinander alle neun Positionen.
    for index in range(9):

        # Nur freie Felder kommen als Spielzug infrage.
        if board[index] == "":

            # Erstellt eine Kopie, damit das echte Spielfeld unverändert bleibt.
            test_board = board.copy()

            # Setzt das Spielerzeichen nur auf dem Testspielfeld.
            test_board[index] = player

            # Prüft, ob dieser Spielzug zu einem Sieg führt.
            if check_winner(test_board) == player:

                # Gibt die Position des möglichen Gewinnzugs zurück.
                return index

    # Es gibt aktuell keinen direkten Gewinnzug.
    return None

# Wählt einen gültigen Spielzug für den Computer aus.
def choose_computer_move(board, difficulty="easy"):

    # Erstellt eine leere Liste für alle freien Spielfelder.
    free_fields = []

    # Überprüft jedes Feld auf dem Spielfeld.
    for index in range(9):

        # Falls das Feld leer ist, speichern wir seinen Index.
        if board[index] == "":
            free_fields.append(index)

    # Falls kein freies Feld mehr existiert, ist kein Zug möglich.
    if len(free_fields) == 0:
        return None

    # Im schweren Modus spielt der Computer strategisch.
    if difficulty == "hard":

        # Prüft zuerst, ob der Computer O sofort gewinnen kann.
        winning_move = find_winning_move(board, "O")

        # Falls ein Gewinnzug möglich ist, wird dieser ausgewählt.
        if winning_move is not None:
            return winning_move

        # Prüft, ob Spieler X im nächsten Zug gewinnen könnte.
        blocking_move = find_winning_move(board, "X")

        # Falls X gewinnen könnte, blockiert der Computer dieses Feld.
        if blocking_move is not None:
            return blocking_move

    # Im einfachen Modus oder ohne direkten Gewinn-/Blockierzug
    # wählt der Computer zufällig eines der freien Felder.
    computer_move = random.choice(free_fields)

    # Gibt den ausgewählten Feldindex zurück.
    return computer_move

# Führt die Tests nur beim direkten Start dieser Datei aus.
if __name__ == "__main__":

    # TEST 1: Der Computer kann sofort gewinnen.
    board = [
        "O", "O", "",
        "X", "X", "",
        "", "", ""
    ]

    # Der schwere Computer muss Feld 2 wählen.
    move = choose_computer_move(board, "hard")

    # Zeigt den ausgewählten Gewinnzug an.
    print("Computer gewinnt mit Feld:", move)


    # TEST 2: Der Computer muss einen Sieg von X verhindern.
    board = [
        "X", "X", "",
        "O", "", "",
        "", "", "O"
    ]

    # Der schwere Computer muss Feld 2 blockieren.
    move = choose_computer_move(board, "hard")

    # Zeigt den ausgewählten Blockierzug an.
    print("Computer blockiert mit Feld:", move)