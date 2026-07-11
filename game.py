import random

# ==========================================
# AVAILABLE COLORS
# ==========================================

colors = [
    "red",
    "blue",
    "green",
    "yellow",
    "purple",
    "orange",
    "cyan",
    "pink"
]

# ==========================================
# GAME VARIABLES
# ==========================================

game_pattern = []
player_pattern = []

score = 0
lives = 3
game_active = False


# ==========================================
# START NEW GAME
# ==========================================

def start_new_game():

    global score, lives, game_active

    score = 0
    lives = 3
    game_active = True

    game_pattern.clear()
    player_pattern.clear()

    add_new_color()


# ==========================================
# ADD NEW COLOR
# ==========================================

def add_new_color():

    player_pattern.clear()

    color = random.choice(colors)

    game_pattern.append(color)

    print("\n----------------------------")
    print("Round :", len(game_pattern))
    print("Score :", score)
    print("Lives :", lives)
    print("Pattern :", game_pattern)
    print("----------------------------")


# ==========================================
# PLAYER CLICK
# ==========================================

def player_click(color):

    global score, lives, game_active

    if not game_active:
        return "game_over"

    expected = game_pattern[len(player_pattern)]

    # --------------------------------------
    # WRONG BUTTON
    # --------------------------------------

    if color != expected:

        lives -= 1

        player_pattern.clear()

        if lives <= 0:

            game_active = False

            return "game_over"

        return "retry"

    # --------------------------------------
    # CORRECT BUTTON
    # --------------------------------------

    player_pattern.append(color)

    # Finished entire sequence
    if len(player_pattern) == len(game_pattern):

        score += 1

        add_new_color()

        return "round_complete"

    # Continue entering sequence
    return "continue"


# ==========================================
# GET GAME PATTERN
# ==========================================

def get_pattern():
    return game_pattern


# ==========================================
# GET SCORE
# ==========================================

def get_score():
    return score


# ==========================================
# GET LIVES
# ==========================================

def get_lives():
    return lives


# ==========================================
# GET EXPECTED COLOR
# ==========================================

def get_expected_color():

    if len(player_pattern) < len(game_pattern):
        return game_pattern[len(player_pattern)]

    return ""


# ==========================================
# GAME STATUS
# ==========================================

def is_game_active():
    return game_active