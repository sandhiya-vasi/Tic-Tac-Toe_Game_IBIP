import pygame
import sys

# -----------------------------
# INITIALIZE
# -----------------------------
pygame.init()

WIDTH = 600
HEIGHT = 800

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Tic Tac Toe")

clock = pygame.time.Clock()

# -----------------------------
# COLORS
# -----------------------------
BACKGROUND = (18, 8, 35)
DARK_BOX = (40, 12, 70)
PURPLE = (135, 30, 220)
BLUE = (60, 130, 255)
PINK = (255, 45, 140)
GREEN = (40, 210, 130)
WHITE = (245, 245, 255)
GRAY = (180, 180, 190)

# -----------------------------
# FONTS
# -----------------------------
title_font = pygame.font.Font(None, 70)
button_font = pygame.font.Font(None, 40)
mark_font = pygame.font.Font(None, 145)
message_font = pygame.font.Font(None, 55)
small_font = pygame.font.Font(None, 30)

# -----------------------------
# GAME VARIABLES
# -----------------------------
board = [""] * 9
current_player = "X"
winner = None
screen_state = "HOME"

# Scores
score_x = 0
score_o = 0
score_tie = 0


# -----------------------------
# DRAW TEXT
# -----------------------------
def draw_text(text, font, color, center):
    image = font.render(text, True, color)
    rectangle = image.get_rect(center=center)
    screen.blit(image, rectangle)


# -----------------------------
# DRAW BUTTON
# -----------------------------
def draw_button(rectangle, text, color):
    pygame.draw.rect(
        screen,
        color,
        rectangle,
        border_radius=18
    )

    pygame.draw.rect(
        screen,
        WHITE,
        rectangle,
        width=2,
        border_radius=18
    )

    draw_text(
        text,
        button_font,
        WHITE,
        rectangle.center
    )


# -----------------------------
# RESET GAME
# -----------------------------
def reset_game():
    global board
    global current_player
    global winner

    board = [""] * 9
    current_player = "X"
    winner = None


# -----------------------------
# RESET SCORES
# -----------------------------
def reset_scores():
    global score_x
    global score_o
    global score_tie

    score_x = 0
    score_o = 0
    score_tie = 0


# -----------------------------
# CHECK WINNER
# -----------------------------
def check_winner():

    winning_combinations = [
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),
        (2, 4, 6)
    ]

    for a, b, c in winning_combinations:

        if (
            board[a] != ""
            and board[a] == board[b]
            and board[b] == board[c]
        ):
            return board[a]

    # Check tie
    if all(cell != "" for cell in board):
        return "TIE"

    return None


# -----------------------------
# DRAW SCOREBOARD
# -----------------------------
def draw_scoreboard(y=125):

    scoreboard = pygame.Rect(
        60,
        y,
        480,
        50
    )

    pygame.draw.rect(
        screen,
        DARK_BOX,
        scoreboard,
        border_radius=15
    )

    pygame.draw.rect(
        screen,
        PURPLE,
        scoreboard,
        width=2,
        border_radius=15
    )

    draw_text(
        f"X: {score_x}",
        small_font,
        BLUE,
        (145, y + 25)
    )

    draw_text(
        f"TIE: {score_tie}",
        small_font,
        WHITE,
        (300, y + 25)
    )

    draw_text(
        f"O: {score_o}",
        small_font,
        PINK,
        (455, y + 25)
    )


# -----------------------------
# HOME SCREEN
# -----------------------------
def draw_home():

    screen.fill(BACKGROUND)

    draw_text(
        "TIC TAC TOE",
        title_font,
        WHITE,
        (WIDTH // 2, 100)
    )

    draw_text(
        "NEON EDITION",
        small_font,
        PINK,
        (WIDTH // 2, 150)
    )

    # Decorative X O X
    draw_text(
        "X",
        mark_font,
        BLUE,
        (150, 280)
    )

    draw_text(
        "O",
        mark_font,
        PINK,
        (300, 280)
    )

    draw_text(
        "X",
        mark_font,
        BLUE,
        (450, 280)
    )

    # Current scores
    draw_scoreboard(350)

    # Start button
    start_button = pygame.Rect(
        100, 420, 400, 70
    )

    draw_button(
        start_button,
        "START GAME",
        PURPLE
    )

    # Instructions button
    instructions_button = pygame.Rect(
        100, 510, 400, 70
    )

    draw_button(
        instructions_button,
        "HOW TO PLAY",
        BLUE
    )

    # Exit button
    exit_button = pygame.Rect(
        100, 600, 400, 70
    )

    draw_button(
        exit_button,
        "EXIT",
        PINK
    )


# -----------------------------
# INSTRUCTIONS SCREEN
# -----------------------------
def draw_instructions():

    screen.fill(BACKGROUND)

    draw_text(
        "HOW TO PLAY",
        title_font,
        WHITE,
        (WIDTH // 2, 100)
    )

    instructions = [
        "Player X starts the game.",
        "Players take turns.",
        "Tap an empty square to play.",
        "Get 3 marks in a row to win.",
        "Rows, columns and diagonals count.",
        "Fill all squares = TIE."
    ]

    y = 200

    for text in instructions:

        draw_text(
            text,
            small_font,
            GRAY,
            (WIDTH // 2, y)
        )

        y += 55

    back_button = pygame.Rect(
        100, 600, 400, 75
    )

    draw_button(
        back_button,
        "BACK TO HOME",
        PURPLE
    )


# -----------------------------
# GAME SCREEN
# -----------------------------
def draw_game():

    screen.fill(BACKGROUND)

    draw_text(
        "TIC TAC TOE",
        title_font,
        WHITE,
        (WIDTH // 2, 50)
    )

    turn_color = BLUE if current_player == "X" else PINK

    draw_text(
        "PLAYER " + current_player + "'S TURN",
        small_font,
        turn_color,
        (WIDTH // 2, 100)
    )

    # Scoreboard
    draw_scoreboard(120)

    # -------------------------
    # BOARD SETTINGS
    # -------------------------
    board_size = 510
    cell_size = board_size // 3

    start_x = (WIDTH - board_size) // 2
    start_y = 185

    # -------------------------
    # DRAW BOARD
    # -------------------------
    for index in range(9):

        row = index // 3
        column = index % 3

        x = start_x + column * cell_size
        y = start_y + row * cell_size

        rectangle = pygame.Rect(
            x + 5,
            y + 5,
            cell_size - 10,
            cell_size - 10
        )

        pygame.draw.rect(
            screen,
            DARK_BOX,
            rectangle,
            border_radius=15
        )

        pygame.draw.rect(
            screen,
            PURPLE,
            rectangle,
            width=4,
            border_radius=15
        )

        # X
        if board[index] == "X":

            draw_text(
                "X",
                mark_font,
                BLUE,
                rectangle.center
            )

        # O
        elif board[index] == "O":

            draw_text(
                "O",
                mark_font,
                PINK,
                rectangle.center
            )

    # -------------------------
    # HOME BUTTON
    # -------------------------
    home_button = pygame.Rect(
        200,
        720,
        200,
        55
    )

    draw_button(
        home_button,
        "HOME",
        PURPLE
    )


# -----------------------------
# RESULT SCREEN
# -----------------------------
def draw_result():

    screen.fill(BACKGROUND)

    # -------------------------
    # RESULT MESSAGE
    # -------------------------
    if winner == "X":

        draw_text(
            "PLAYER X",
            title_font,
            BLUE,
            (WIDTH // 2, 80)
        )

        draw_text(
            "WINS!",
            message_font,
            WHITE,
            (WIDTH // 2, 140)
        )

    elif winner == "O":

        draw_text(
            "PLAYER O",
            title_font,
            PINK,
            (WIDTH // 2, 80)
        )

        draw_text(
            "WINS!",
            message_font,
            WHITE,
            (WIDTH // 2, 140)
        )

    else:

        draw_text(
            "IT'S A TIE!",
            title_font,
            WHITE,
            (WIDTH // 2, 110)
        )

    # -------------------------
    # SCOREBOARD
    # -------------------------
    draw_scoreboard(175)

    # -------------------------
    # SMALL RESULT BOARD
    # -------------------------
    board_size = 330
    cell_size = board_size // 3

    start_x = (WIDTH - board_size) // 2
    start_y = 250

    for index in range(9):

        row = index // 3
        column = index % 3

        x = start_x + column * cell_size
        y = start_y + row * cell_size

        rectangle = pygame.Rect(
            x + 4,
            y + 4,
            cell_size - 8,
            cell_size - 8
        )

        pygame.draw.rect(
            screen,
            DARK_BOX,
            rectangle,
            border_radius=12
        )

        pygame.draw.rect(
            screen,
            PURPLE,
            rectangle,
            width=3,
            border_radius=12
        )

        if board[index] == "X":

            draw_text(
                "X",
                button_font,
                BLUE,
                rectangle.center
            )

        elif board[index] == "O":

            draw_text(
                "O",
                button_font,
                PINK,
                rectangle.center
            )

    # -------------------------
    # TRY AGAIN BUTTON
    # -------------------------
    try_button = pygame.Rect(
        100,
        610,
        400,
        65
    )

    draw_button(
        try_button,
        "TRY AGAIN",
        GREEN
    )

    # -------------------------
    # HOME BUTTON
    # -------------------------
    home_button = pygame.Rect(
        100,
        700,
        400,
        65
    )

    draw_button(
        home_button,
        "HOME",
        PURPLE
    )


# -----------------------------
# HANDLE GAME BOARD CLICK
# -----------------------------
def play_move(x, y):

    global current_player
    global winner
    global screen_state
    global score_x
    global score_o
    global score_tie

    board_size = 510
    cell_size = board_size // 3

    start_x = (WIDTH - board_size) // 2
    start_y = 185

    # Check if touch is inside board
    if not (
        start_x <= x < start_x + board_size
        and
        start_y <= y < start_y + board_size
    ):
        return

    column = (x - start_x) // cell_size
    row = (y - start_y) // cell_size

    # Safety check
    if column < 0 or column > 2:
        return

    if row < 0 or row > 2:
        return

    index = row * 3 + column

    # Empty cell only
    if board[index] != "":
        return

    # Place mark
    board[index] = current_player

    # Check winner
    winner = check_winner()

    # Game finished
    if winner is not None:

        if winner == "X":
            score_x += 1

        elif winner == "O":
            score_o += 1

        elif winner == "TIE":
            score_tie += 1

        screen_state = "RESULT"

        return

    # Change player
    if current_player == "X":
        current_player = "O"

    else:
        current_player = "X"


# -----------------------------
# HANDLE TOUCH / MOUSE
# -----------------------------
def handle_click(x, y):

    global running
    global screen_state

    # -------------------------
    # HOME SCREEN
    # -------------------------
    if screen_state == "HOME":

        # Start Game
        if 100 <= x <= 500 and 420 <= y <= 490:

            reset_game()

            screen_state = "GAME"

        # How To Play
        elif 100 <= x <= 500 and 510 <= y <= 580:

            screen_state = "INSTRUCTIONS"

        # Exit
        elif 100 <= x <= 500 and 600 <= y <= 670:

            running = False

    # -------------------------
    # INSTRUCTIONS SCREEN
    # -------------------------
    elif screen_state == "INSTRUCTIONS":

        if 100 <= x <= 500 and 600 <= y <= 675:

            screen_state = "HOME"

    # -------------------------
    # GAME SCREEN
    # -------------------------
    elif screen_state == "GAME":

        # Home
        if 200 <= x <= 400 and 720 <= y <= 775:

            reset_game()
            reset_scores()

            screen_state = "HOME"

        else:

            play_move(x, y)

    # -------------------------
    # RESULT SCREEN
    # -------------------------
    elif screen_state == "RESULT":

        # Try Again
        if 100 <= x <= 500 and 610 <= y <= 675:

            # Do NOT reset scores
            reset_game()

            screen_state = "GAME"

        # Home
        elif 100 <= x <= 500 and 700 <= y <= 765:

            reset_game()
            reset_scores()

            screen_state = "HOME"


# -----------------------------
# MAIN LOOP
# -----------------------------
running = True

while running:

    # -------------------------
    # DRAW SCREEN
    # -------------------------
    if screen_state == "HOME":

        draw_home()

    elif screen_state == "INSTRUCTIONS":

        draw_instructions()

    elif screen_state == "GAME":

        draw_game()

    elif screen_state == "RESULT":

        draw_result()

    pygame.display.flip()

    # -------------------------
    # EVENTS
    # -------------------------
    for event in pygame.event.get():

        # Window close
        if event.type == pygame.QUIT:

            running = False

        # ---------------------
        # MOUSE CLICK
        # ---------------------
        elif event.type == pygame.MOUSEBUTTONDOWN:

            x, y = event.pos

            handle_click(x, y)

        # ---------------------
        # TOUCH SCREEN
        # ---------------------
        elif event.type == pygame.FINGERDOWN:

            x = int(event.x * WIDTH)
            y = int(event.y * HEIGHT)

            handle_click(x, y)

    clock.tick(60)


# -----------------------------
# EXIT
# -----------------------------
pygame.quit()
sys.exit()