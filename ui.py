import customtkinter as ctk
from PIL import Image
import settings
from settings import get_flash_speed
from game import (
    start_new_game,
    get_pattern,
    player_click,
    get_score,
    get_expected_color,
    get_lives
)

# ==========================================
# CUSTOMTKINTER SETTINGS
# ==========================================

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


# ==========================================
# CREATE WINDOW
# ==========================================

def create_window():

    app = ctk.CTk()

    app.title("EchoMind")

    app.geometry("1200x700")

    app.resizable(True, True)

    # ==========================================
    # BACKGROUND IMAGES
    # ==========================================

    menu_bg = ctk.CTkImage(
        light_image=Image.open("background.png"),
        dark_image=Image.open("background.png"),
        size=(1200,700)
    )

    game_bg = ctk.CTkImage(
        light_image=Image.open("background2.png"),
        dark_image=Image.open("background2.png"),
        size=(1200,700)
    )

    # ==========================================
    # MENU FRAME
    # ==========================================

    menu_frame = ctk.CTkFrame(
        app,
        width=1200,
        height=700,
        fg_color="transparent"
    )

    menu_frame.place(x=0, y=0)

    ctk.CTkLabel(
        menu_frame,
        image=menu_bg,
        text=""
    ).place(x=0, y=0)

    # ==========================================
    # GAME FRAME
    # ==========================================

    game_frame = ctk.CTkFrame(
        app,
        width=1200,
        height=700,
        fg_color="transparent"
    )

    ctk.CTkLabel(
        game_frame,
        image=game_bg,
        text=""
    ).place(x=0, y=0)

    # ==========================================
    # SCORE LABEL
    # ==========================================

    score_label = ctk.CTkLabel(
        game_frame,
        text="Score : 0",
        font=("Segoe UI",24,"bold"),
        text_color="white",
        fg_color="transparent"
    )

    score_label.place(
        relx=0.5,
        y=40,
        anchor="center"
    )

    # ==========================================
    # STATUS LABEL
    # ==========================================

    status_label = ctk.CTkLabel(
        game_frame,
        text="👀 Watch Carefully...",
        font=("Segoe UI",20,"bold"),
        text_color="white",
        fg_color="transparent"
    )

    status_label.place(
        relx=0.5,
        y=80,
        anchor="center"
    )

    # ==========================================
    # BUTTON SETTINGS
    # ==========================================

    button_size = 110
    radius = 55

    # Player clicks only after animation
    player_turn = False
        # ==========================================
    # BUTTON POSITIONS
    # ==========================================

    positions = {

        "red": (160, 170),
        "blue": (380, 170),
        "green": (600, 170),
        "yellow": (820, 170),

        "purple": (160, 370),
        "orange": (380, 370),
        "cyan": (600, 370),
        "pink": (820, 370)

    }

    # ==========================================
    # NORMAL COLORS
    # ==========================================

    normal_colors = {

        "red": "#E53935",
        "blue": "#1E88E5",
        "green": "#43A047",
        "yellow": "#FDD835",

        "purple": "#8E24AA",
        "orange": "#FB8C00",
        "cyan": "#00BCD4",
        "pink": "#EC407A"

    }

    # ==========================================
    # FLASH COLORS
    # ==========================================

    flash_colors = {

        "red": "#FF6B6B",
        "blue": "#64B5F6",
        "green": "#81C784",
        "yellow": "#FFF176",

        "purple": "#BA68C8",
        "orange": "#FFB74D",
        "cyan": "#80DEEA",
        "pink": "#F48FB1"

    }

    # ==========================================
    # STORE BUTTONS
    # ==========================================

    buttons = {}

    # ==========================================
    # PLACEHOLDER
    # (Real function comes in Part 4)
    # ==========================================

    def button_pressed(color):
        pass

    # ==========================================
    # CREATE ALL BUTTONS
    # ==========================================

    for color in positions:

        btn = ctk.CTkButton(

            game_frame,

            text="",

            width=button_size,

            height=button_size,

            corner_radius=radius,

            fg_color=normal_colors[color],

            hover_color=flash_colors[color],

            command=lambda c=color: button_pressed(c)

        )

        btn.place(

            x=positions[color][0],

            y=positions[color][1]

        )

        buttons[color] = btn
            # ==========================================
    # FLASH SEQUENCE
    # ==========================================

    def flash_sequence(index=0):

        nonlocal player_turn

        player_turn = False

        pattern = get_pattern()

        if index >= len(pattern):

            player_turn = True

            status_label.configure(
                text="👉 Your Turn!",
                text_color="white"
            )

            return

        color = pattern[index]

        buttons[color].configure(
            fg_color=flash_colors[color]
        )

        app.after(
            800,
            lambda c=color, i=index: restore_button(c, i)
        )


    # ==========================================
    # RESTORE BUTTON
    # ==========================================

    def restore_button(color, index):

        buttons[color].configure(
            fg_color=normal_colors[color]
        )
        
        app.after(
    get_flash_speed() // 2,
            lambda: flash_sequence(index + 1)
        )


    # ==========================================
    # REPLAY BUTTON
    # ==========================================

    replay_btn = ctk.CTkButton(

        game_frame,

        text="🔁 Replay",

        width=120,

        command=lambda: flash_sequence(0)

    )

    replay_btn.place(x=20, y=70)


    # ==========================================
    # BACK BUTTON
    # ==========================================

    def back_to_menu():

        game_frame.place_forget()

        menu_frame.place(x=0, y=0)


    back_btn = ctk.CTkButton(

        game_frame,

        text="← Back",

        width=120,

        command=back_to_menu

    )

    back_btn.place(x=20, y=20)


        # ==========================================
    # GAME OVER POPUP
    # ==========================================

    def show_game_over():

        popup = ctk.CTkToplevel(app)

        popup.title("EchoMind - Game Over")

        popup.geometry("520x800")

        popup.resizable(False, False)

        popup.grab_set()

        popup.configure(fg_color="#1B1F3B")

        # ==========================================
        # Trophy
        # ==========================================

        trophy = ctk.CTkLabel(

            popup,

            text="🏆",

            font=("Segoe UI Emoji", 60),

            text_color="gold"

        )

        trophy.pack(pady=(20, 5))

        # ==========================================
        # GAME OVER
        # ==========================================

        title = ctk.CTkLabel(

            popup,

            text="GAME OVER",

            font=("Segoe UI", 34, "bold"),

            text_color="#FF4D4D"

        )

        title.pack(pady=(0,15))

        # ==========================================
        # REPORT CARD
        # ==========================================

        report = ctk.CTkFrame(

            popup,

            width=400,

            height=200,

            corner_radius=20,

            fg_color="#2E335A"

        )

        report.pack(pady=10)

        report.pack_propagate(False)

        ctk.CTkLabel(

            report,

            text="🧠 EchoMind Report",

            font=("Segoe UI",24,"bold"),

            text_color="white"

        ).pack(pady=(20,15))

        ctk.CTkLabel(

            report,

            text=f"🏆  Final Score : {get_score()}",

            font=("Segoe UI",19)

        ).pack(pady=5)

        ctk.CTkLabel(

            report,

            text=f"❤️  Lives Left : {get_lives()}",

            font=("Segoe UI",19)

        ).pack(pady=5)

        ctk.CTkLabel(

            report,

            text=f"⭐  Round Reached : {len(get_pattern())}",

            font=("Segoe UI",19)

        ).pack(pady=5)

        # ==========================================
        # MOTIVATION
        # ==========================================

        if get_score() < 5:

            message = "🌱 Good start!\nKeep practicing."

        elif get_score() < 10:

            message = "👏 Nice memory!\nYou're improving."

        elif get_score() < 20:

            message = "🔥 Excellent!\nYour memory is getting stronger."

        else:

            message = "👑 Memory Master!\nOutstanding Performance!"

        ctk.CTkLabel(

            popup,

            text=message,

            font=("Segoe UI",18,"bold"),

            text_color="white"

        ).pack(pady=20)

        # ==========================================
        # PLAY AGAIN
        # ==========================================

        def play_again():

            popup.destroy()

            open_game()

        play_btn = ctk.CTkButton(

            popup,

            text="🔄 PLAY AGAIN",

            width=150,

            height=20,

            corner_radius=18,

            fg_color="#00C853",

            hover_color="#00A843",

            font=("Segoe UI",18,"bold"),

            command=play_again

        )

        play_btn.pack(pady=(10,10))

        # ==========================================
        # MAIN MENU
        # ==========================================

        def menu():

            popup.destroy()

            game_frame.place_forget()

            menu_frame.place(x=0,y=0)

        menu_btn = ctk.CTkButton(

            popup,

            text="🏠 MAIN MENU",

            width=150,

            height=20,

            corner_radius=18,

            fg_color="#2979FF",

            hover_color="#1565C0",

            font=("Segoe UI",18,"bold"),

            command=menu

        )

        menu_btn.pack(pady=10)

        # ==========================================
        # EXIT
        # ==========================================

        exit_btn = ctk.CTkButton(

            popup,

            text="✖ EXIT",

            width=150,

            height=20,

            corner_radius=18,

            fg_color="#E53935",

            hover_color="#C62828",

            font=("Segoe UI",17,"bold"),

            command=app.destroy

        )

        exit_btn.pack(pady=(10,20))
            # ==========================================
    # BUTTON CLICK
    # ==========================================

    def button_pressed(color):
       
        nonlocal player_turn

        # Ignore clicks while computer is flashing
        if not player_turn:
            return

        result = player_click(color)

        # --------------------------------------
        # Correct button (sequence not finished)
        # --------------------------------------

        if result == "continue":

            status_label.configure(
                text="✅ Correct!",
                text_color="lime"
            )

        # --------------------------------------
        # Round completed
        # --------------------------------------

        elif result == "round_complete":
            
            player_turn = False

            score_label.configure(
                text=f"Score : {get_score()}"
            )

            status_label.configure(
                text="🎉 Round Complete!",
                text_color="lime"
            )

            app.after(1500, lambda: flash_sequence(0))

        # --------------------------------------
        # Wrong button (Retry)
        # --------------------------------------

        elif result == "retry":
            
            player_turn = False

            status_label.configure(
                text=f"❌ Wrong! Try Again! ({get_lives()} lives left)",
                text_color="orange"
            )

            app.after(1500, lambda: flash_sequence(0))

        # --------------------------------------
        # Game Over
        # --------------------------------------

        elif result == "game_over":
            
            player_turn = False

            status_label.configure(
                text="💀 Game Over!",
                text_color="red"
            )

            app.after(500, show_game_over)
    def open_settings():

        window = ctk.CTkToplevel(app)

        window.title("EchoMind Settings")

        window.geometry("420x420")

        window.resizable(False, False)

        window.grab_set()

        # ---------------------------
        # Difficulty
        # ---------------------------

        ctk.CTkLabel(

            window,

            text="Difficulty",

            font=("Segoe UI", 20, "bold")

        ).pack(pady=(20, 5))

        difficulty_box = ctk.CTkOptionMenu(

            window,

            values=["Easy", "Medium", "Hard"]

        )

        difficulty_box.set(settings.difficulty)

        difficulty_box.pack()

        # ---------------------------
        # Lives
        # ---------------------------

        ctk.CTkLabel(

            window,

            text="Lives",

            font=("Segoe UI", 20, "bold")

        ).pack(pady=(30, 5))

        lives_box = ctk.CTkOptionMenu(

            window,

            values=["1", "3", "5"]

        )

        lives_box.set(str(settings.starting_lives))

        lives_box.pack()

        # ---------------------------
        # Save Settings
        # ---------------------------

        def save_settings():

            settings.difficulty = difficulty_box.get()

            settings.starting_lives = int(lives_box.get())

            window.destroy()

        ctk.CTkButton(

            window,

            text="💾 Save",

            width=220,

            command=save_settings

        ).pack(pady=40)
    # ==========================================
    # OPEN GAME
    # ==========================================

    def open_game():

        menu_frame.place_forget()

        game_frame.place(x=0, y=0)

        score_label.configure(
            text="Score : 0"
        )

        status_label.configure(
            text="👀 Watch Carefully...",
            text_color="white"
        )

        start_new_game()

        app.after(
            1000,
            lambda: flash_sequence(0)
        )


    # ==========================================
    # MENU BUTTONS
    # ==========================================

    start_btn = ctk.CTkButton(

        menu_frame,

        text="▶ START GAME",

        width=320,

        height=40,

        font=("Segoe UI",22,"bold"),

        fg_color="#19B5FE",

        command=open_game

    )

    start_btn.place(
        relx=0.5,
        rely=0.70,
        anchor="center"
    )


    settings_btn = ctk.CTkButton(

    menu_frame,

    text="⚙ SETTINGS",

    width=320,

    height=40,

    font=("Segoe UI",22,"bold"),

    fg_color="#7B1FA2",

    command=open_settings

)

    settings_btn.place(
        relx=0.5,
        rely=0.77,
        anchor="center"
    )


    exit_btn = ctk.CTkButton(

        menu_frame,

        text="✖ EXIT",

        width=320,

        height=40,

        font=("Segoe UI",22,"bold"),

        fg_color="#D32F2F",

        command=app.destroy

    )

    exit_btn.place(
        relx=0.5,
        rely=0.84,
        anchor="center"
    )


    # ==========================================
    # START APPLICATION
    # ==========================================

    app.mainloop()