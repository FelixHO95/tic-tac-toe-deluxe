# SCHRITT 1 – Bibliotheken und Backend importieren
# Tkinter ermöglicht die Erstellung der Benutzeroberfläche.
# Vorhandene Funktionen des Projektpartners importieren.

import tkinter as tk

from game_logic import create_board
from game_logic import make_move
from game_logic import check_winner
from game_logic import is_draw
from computer_player import choose_computer_move


# SCHRITT 2 – Hauptfenster erstellen
# Titel und Farben entsprechend der Designvorlage festlegen.

window = tk.Tk()
window.title("Tic-Tac-Toe Deluxe")

BACKGROUND = "#111727"
PANEL = "#1E293C"
TEXT = "#F8FAFC"
MUTED = "#A5B0C2"
X_COLOR = "#60A5FA"
O_COLOR = "#FB923C"
ACCENT = "#2463E9"
HOVER = "#334155"

window.configure(bg=BACKGROUND)
window.resizable(True, True)


# SCHRITT 3 – Spielvariablen initialisieren
# Spieler X beginnt jede neue Spielrunde.

board = create_board()
current_player = "X"
game_over = False

# Liste zum Speichern der neun Spielfelder.
buttons = []

# Variablen für Spielmodus und Schwierigkeitsgrad.
game_mode = tk.StringVar(value="computer")
difficulty = tk.StringVar(value="easy")

# Variablen für den Punktestand.
score_x = 0
score_o = 0
score_draw = 0

# Speichert einen eventuell geplanten Computerzug.
computer_job = None

# Größe eines einzelnen Spielfeldes in Pixeln.
CELL_SIZE = 76


# SCHRITT 4 – Abgerundete Spielfelder zeichnen
# Canvas ermöglicht eine individuelle grafische Gestaltung.

def rounded_rectangle(canvas, x1, y1, x2, y2, radius, color):

    points = [
        x1 + radius, y1,
        x2 - radius, y1,
        x2, y1,
        x2, y1 + radius,
        x2, y2 - radius,
        x2, y2,
        x2 - radius, y2,
        x1 + radius, y2,
        x1, y2,
        x1, y2 - radius,
        x1, y1 + radius,
        x1, y1
    ]

    canvas.create_polygon(
        points,
        smooth=True,
        fill=color,
        outline=""
    )


# SCHRITT 5 – Grafisches Spielfeld aktualisieren
# Die Werte aus dem Backend werden grafisch dargestellt.

def update_board():

    for index in range(9):

        cell = buttons[index]

        # Bisherigen Inhalt des Spielfeldes entfernen.
        cell.delete("all")

        # Abgerundeten Hintergrund zeichnen.
        rounded_rectangle(
            cell,
            1, 1,
            CELL_SIZE - 1,
            CELL_SIZE - 1,
            9,
            PANEL
        )

        # Spieler X als hellblaues Kreuz darstellen.
        if board[index] == "X":

            cell.create_line(
                24, 24, 52, 52,
                fill=X_COLOR,
                width=5,
                capstyle=tk.ROUND
            )

            cell.create_line(
                52, 24, 24, 52,
                fill=X_COLOR,
                width=5,
                capstyle=tk.ROUND
            )

        # Spieler O als orangefarbenen Kreis darstellen.
        elif board[index] == "O":

            cell.create_oval(
                22, 22, 54, 54,
                outline=O_COLOR,
                width=5
            )


# SCHRITT 6 – Aktuellen Spieler anzeigen
# Die Statusanzeige wird nach jedem Spielzug aktualisiert.

def update_status():

    if game_mode.get() == "computer" and current_player == "O":

        status_label.config(
            text="Computer ist an der Reihe",
            fg=TEXT
        )

    else:

        status_label.config(
            text="Spieler " + current_player + " ist an der Reihe",
            fg=TEXT
        )


# SCHRITT 7 – Punktestand aktualisieren
# Die Spielergebnisse werden in drei Kästchen angezeigt.

def update_score():

    score_x_label.config(text=str(score_x))
    score_o_label.config(text=str(score_o))
    score_draw_label.config(text=str(score_draw))


# SCHRITT 8 – Spielende überprüfen
# Gewinnerkennung und Unentschieden-Erkennung erfolgen mithilfe der Funktionen aus game_logic.py.

def check_game_end():

    global game_over
    global score_x, score_o, score_draw

    # Überprüfen, ob ein Spieler gewonnen hat.
    winner = check_winner(board)

    if winner is not None:

        game_over = True

        # Gewinner in der Statusanzeige ausgeben.
        if game_mode.get() == "computer" and winner == "O":

            status_label.config(
                text="Der Computer hat gewonnen!",
                fg=O_COLOR
            )

        else:

            status_label.config(
                text="Spieler " + winner + " hat gewonnen!",
                fg=X_COLOR if winner == "X" else O_COLOR
            )

        # Punktestand des Gewinners erhöhen.
        if winner == "X":
            score_x += 1
        else:
            score_o += 1

        update_score()

        return True

    # Überprüfen, ob das Spiel unentschieden ausgegangen ist.
    if is_draw(board):

        game_over = True
        score_draw += 1

        status_label.config(
            text="Unentschieden!",
            fg=TEXT
        )

        update_score()

        return True

    # Das Spiel ist noch nicht beendet.
    return False


# SCHRITT 9 – Spieler wechseln
# Nach einem gültigen Spielzug wird zwischen X und O gewechselt.

def switch_player():

    global current_player

    if current_player == "X":
        current_player = "O"
    else:
        current_player = "X"

    update_status()


# SCHRITT 10 – Computergegner einbinden
# Der Computer erhält seinen Spielzug aus computer_player.py.

def computer_turn():

    global computer_job

    computer_job = None

    # Computer darf nur während seines eigenen Zuges spielen.
    if game_over:
        return

    if game_mode.get() != "computer":
        return

    if current_player != "O":
        return

    # Backend wählt ein freies Spielfeld für den Computer.
    index = choose_computer_move(
        board,
        difficulty.get()
    )

    # Überprüfen, ob ein Spielzug möglich ist.
    if index is not None:

        # Spielzug mithilfe des Backends ausführen.
        if make_move(board, index, "O"):

            update_board()

            # Überprüfen, ob das Spiel beendet ist.
            if not check_game_end():

                switch_player()


# SCHRITT 11 – Mausklick auf ein Spielfeld verarbeiten
# Diese Funktion wird beim Anklicken eines Feldes ausgeführt.

def on_click(index):

    global computer_job

    # Nach Spielende sind keine weiteren Spielzüge erlaubt.
    if game_over:
        return

    # Während des Computerzuges sind keine Spielereingaben erlaubt.
    if game_mode.get() == "computer" and current_player == "O":
        return

    # make_move überprüft, ob der Spielzug gültig ist.
    if not make_move(board, index, current_player):
        return

    # Grafisches Spielfeld aktualisieren.
    update_board()

    # Überprüfen, ob das Spiel beendet ist.
    if check_game_end():
        return

    # Zum nächsten Spieler wechseln.
    switch_player()

    # Im Einzelspielermodus führt der Computer seinen Zug aus.
    if game_mode.get() == "computer" and current_player == "O":

        # Kurze Verzögerung für einen natürlichen Spielablauf.
        computer_job = window.after(500, computer_turn)


# SCHRITT 12 – Neue Spielrunde starten
# Das Spielfeld wird geleert.
# Der bisherige Punktestand bleibt erhalten.

def reset_game():

    global board
    global current_player
    global game_over
    global computer_job

    # Einen noch ausstehenden Computerzug abbrechen.
    if computer_job is not None:

        window.after_cancel(computer_job)
        computer_job = None

    # Neues Spielfeld mithilfe des Backends erstellen.
    board = create_board()

    current_player = "X"
    game_over = False

    # Spielfeld und Statusanzeige aktualisieren.
    update_board()
    update_status()


# SCHRITT 13 – Punktestand zurücksetzen
# Alle bisherigen Spielergebnisse werden gelöscht.

def reset_score():

    global score_x, score_o, score_draw

    score_x = 0
    score_o = 0
    score_draw = 0

    update_score()


# SCHRITT 14 – Spielmodus und Schwierigkeit wechseln
# Beim Wechsel des Spielmodus beginnt ein neues Spiel.

def change_mode(selection):

    if selection == "Spieler vs. PC":

        game_mode.set("computer")
        opponent_label.config(text="Computer O")
        difficulty_menu.config(state="normal")

    else:

        game_mode.set("two_player")
        opponent_label.config(text="Spieler O")
        difficulty_menu.config(state="disabled")

    reset_game()
    reset_score()


# Ausgewählten Schwierigkeitsgrad an das Backend übergeben.
def change_difficulty(selection):

    if selection == "Einfach":
        difficulty.set("easy")
    else:
        difficulty.set("hard")


# SCHRITT 15 – Überschrift erstellen
# Spieltitel und Deluxe-Schriftzug entsprechend der Vorlage.

title = tk.Label(
    window,
    text="TIC TAC TOE",
    font=("Arial", 19, "bold"),
    fg=TEXT,
    bg=BACKGROUND
)

title.pack(pady=(12, 3))

subtitle = tk.Label(
    window,
    text="D E L U X E",
    font=("Arial", 10),
    fg=MUTED,
    bg=BACKGROUND
)

subtitle.pack(pady=(0, 10))

# Horizontale Trennlinie unterhalb der Überschrift.
separator = tk.Frame(
    window,
    bg=HOVER,
    height=1
)

separator.pack(fill="x", padx=16, pady=(0, 10))


# SCHRITT 16 – Punktestand erstellen
# Drei separate Kästchen oberhalb des Spielfeldes anzeigen.

score_frame = tk.Frame(window, bg=BACKGROUND)
score_frame.pack(fill="x", padx=16)

# Alle drei Kästchen erhalten die gleiche Breite.
for col in range(3):

    score_frame.columnconfigure(
        col,
        weight=1,
        uniform="score"
    )


# Kästchen für Spieler X erstellen.
x_frame = tk.Frame(score_frame, bg=PANEL)
x_frame.grid(row=0, column=0, padx=3, sticky="nsew")

tk.Label(
    x_frame,
    text="Spieler X",
    font=("Arial", 10),
    fg=X_COLOR,
    bg=PANEL
).pack(pady=(7, 2))

score_x_label = tk.Label(
    x_frame,
    text="0",
    font=("Arial", 19, "bold"),
    fg=X_COLOR,
    bg=PANEL
)

score_x_label.pack(pady=(0, 7))


# Kästchen für Unentschieden erstellen.
draw_frame = tk.Frame(score_frame, bg=PANEL)
draw_frame.grid(row=0, column=1, padx=3, sticky="nsew")

tk.Label(
    draw_frame,
    text="Unentschieden",
    font=("Arial", 10),
    fg=TEXT,
    bg=PANEL
).pack(pady=(7, 2))

score_draw_label = tk.Label(
    draw_frame,
    text="0",
    font=("Arial", 19, "bold"),
    fg=TEXT,
    bg=PANEL
)

score_draw_label.pack(pady=(0, 7))


# Kästchen für Spieler O bzw. Computer erstellen.
o_frame = tk.Frame(score_frame, bg=PANEL)
o_frame.grid(row=0, column=2, padx=3, sticky="nsew")

opponent_label = tk.Label(
    o_frame,
    text="Computer O",
    font=("Arial", 10),
    fg=O_COLOR,
    bg=PANEL
)

opponent_label.pack(pady=(7, 2))

score_o_label = tk.Label(
    o_frame,
    text="0",
    font=("Arial", 19, "bold"),
    fg=O_COLOR,
    bg=PANEL
)

score_o_label.pack(pady=(0, 7))


# SCHRITT 17 – Statusanzeige erstellen
# Zeigt den aktuellen Spieler oder das Spielergebnis an.

status_label = tk.Label(
    window,
    text="Spieler X ist an der Reihe",
    font=("Arial", 12),
    fg=TEXT,
    bg=BACKGROUND
)

status_label.pack(pady=(12, 7))


# SCHRITT 18 – Grafisches 3 x 3-Spielfeld erstellen
# Zwei verschachtelte Schleifen erzeugen neun Spielfelder.

board_frame = tk.Frame(window, bg=BACKGROUND)
board_frame.pack()

for row in range(3):
    for col in range(3):

        # Eindeutigen Index des Spielfeldes berechnen.
        index = row * 3 + col

        # Quadratisches Spielfeld mit Canvas erstellen.
        cell = tk.Canvas(
            board_frame,
            width=CELL_SIZE,
            height=CELL_SIZE,
            bg=BACKGROUND,
            highlightthickness=0,
            bd=0,
            cursor="hand2"
        )

        # Spielfeld im Raster positionieren.
        cell.grid(
            row=row,
            column=col,
            padx=3,
            pady=3
        )

        # Mausklick mit der Spielzugfunktion verbinden.
        cell.bind(
            "<Button-1>",
            lambda event, i=index: on_click(i)
        )

        # Spielfeld in der Liste speichern.
        buttons.append(cell)


# SCHRITT 19 – Button für ein neues Spiel erstellen
# Der breite blaue Button entspricht der Designvorlage.

restart_button = tk.Button(
    window,
    text="Neues Spiel",
    font=("Arial", 11, "bold"),
    bg=ACCENT,
    fg=TEXT,
    activebackground=HOVER,
    activeforeground=TEXT,
    relief="flat",
    bd=0,
    cursor="hand2",
    command=reset_game
)

restart_button.pack(
    fill="x",
    padx=19,
    pady=(10, 8),
    ipady=7
)


# SCHRITT 20 – Spielmodus und Schwierigkeit auswählen
# Zwei Auswahlfelder unterhalb des Neustart-Buttons erstellen.

settings_frame = tk.Frame(window, bg=BACKGROUND)
settings_frame.pack(fill="x", padx=16)

# Beide Auswahlfelder erhalten die gleiche Breite.
settings_frame.columnconfigure(0, weight=1, uniform="settings")
settings_frame.columnconfigure(1, weight=1, uniform="settings")


# Auswahlfeld für den Spielmodus erstellen.
mode_frame = tk.Frame(settings_frame, bg=PANEL)

mode_frame.grid(
    row=0,
    column=0,
    padx=3,
    sticky="nsew"
)

tk.Label(
    mode_frame,
    text="Spielmodus",
    font=("Arial", 10),
    fg=MUTED,
    bg=PANEL
).pack(pady=(5, 0))

mode_display = tk.StringVar(value="Spieler vs. PC")

mode_menu = tk.OptionMenu(
    mode_frame,
    mode_display,
    "Spieler vs. PC",
    "Spieler vs. Spieler",
    command=change_mode
)

mode_menu.config(
    font=("Arial", 11),
    bg=PANEL,
    fg=TEXT,
    activebackground=HOVER,
    activeforeground=TEXT,
    relief="flat",
    bd=0,
    highlightthickness=0,
    cursor="hand2"
)

mode_menu["menu"].config(
    bg=PANEL,
    fg=TEXT,
    activebackground=HOVER,
    activeforeground=TEXT
)

mode_menu.pack(fill="x", padx=5, pady=(0, 4))


# Auswahlfeld für den Schwierigkeitsgrad erstellen.
difficulty_frame = tk.Frame(settings_frame, bg=PANEL)

difficulty_frame.grid(
    row=0,
    column=1,
    padx=3,
    sticky="nsew"
)

tk.Label(
    difficulty_frame,
    text="Schwierigkeit",
    font=("Arial", 10),
    fg=MUTED,
    bg=PANEL
).pack(pady=(5, 0))

difficulty_display = tk.StringVar(value="Einfach")

difficulty_menu = tk.OptionMenu(
    difficulty_frame,
    difficulty_display,
    "Einfach",
    "Schwer",
    command=change_difficulty
)

difficulty_menu.config(
    font=("Arial", 11),
    bg=PANEL,
    fg=TEXT,
    activebackground=HOVER,
    activeforeground=TEXT,
    disabledforeground=MUTED,
    relief="flat",
    bd=0,
    highlightthickness=0,
    cursor="hand2"
)

difficulty_menu["menu"].config(
    bg=PANEL,
    fg=TEXT,
    activebackground=HOVER,
    activeforeground=TEXT
)

difficulty_menu.pack(fill="x", padx=5, pady=(0, 4))


# SCHRITT 21 – Punktestand zurücksetzen
# Dezenter Button unterhalb der Auswahlfelder.

reset_score_button = tk.Button(
    window,
    text="Punkte zurücksetzen",
    font=("Arial", 9),
    bg=BACKGROUND,
    fg=MUTED,
    activebackground=BACKGROUND,
    activeforeground=TEXT,
    relief="flat",
    bd=0,
    cursor="hand2",
    command=reset_score
)

reset_score_button.pack(pady=(5, 8))


# SCHRITT 22 – Fenstergröße anpassen und Spiel starten
# Spielfeld beim Programmstart zeichnen.

update_board()
update_score()
update_status()

# Benötigte Fenstergröße automatisch berechnen.
window.update_idletasks()

window_width = max(460, window.winfo_reqwidth())
window_height = window.winfo_reqheight()

# Fenster mittig auf dem Bildschirm positionieren.
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

position_x = max(0, (screen_width - window_width) // 2)
position_y = max(0, (screen_height - window_height) // 2)

window.geometry(
    f"{window_width}x{window_height}"
    f"+{position_x}+{position_y}"
)

# Das Fenster bleibt geöffnet und reagiert auf Benutzereingaben.
window.mainloop()
