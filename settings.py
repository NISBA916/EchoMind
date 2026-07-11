# ==========================================
# ECHOMIND SETTINGS
# ==========================================

difficulty = "Medium"

starting_lives = 3


def get_flash_speed():

    if difficulty == "Easy":
        return 1200

    elif difficulty == "Hard":
        return 500

    else:
        return 800