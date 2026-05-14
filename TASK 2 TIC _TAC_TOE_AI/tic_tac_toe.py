import tkinter as tk
from tkinter import messagebox
import math

# =========================
# MAIN WINDOW
# =========================

window = tk.Tk()
window.title("Tic-Tac-Toe AI")
window.geometry("500x600")
window.configure(bg="#1e1e1e")

# =========================
# GAME VARIABLES
# =========================

board = [" " for _ in range(9)]
buttons = []

human = "X"
ai = "O"

game_over = False

# =========================
# CHECK WINNER
# =========================

def check_winner(board, player):

    win_conditions = [
        [0,1,2],
        [3,4,5],
        [6,7,8],
        [0,3,6],
        [1,4,7],
        [2,5,8],
        [0,4,8],
        [2,4,6]
    ]

    for condition in win_conditions:
        if (
            board[condition[0]] == player and
            board[condition[1]] == player and
            board[condition[2]] == player
        ):
            return True

    return False

# =========================
# CHECK DRAW
# =========================

def check_draw(board):
    return " " not in board

# =========================
# MINIMAX ALGORITHM
# =========================

def minimax(board, depth, is_maximizing):

    if check_winner(board, ai):
        return 1

    if check_winner(board, human):
        return -1

    if check_draw(board):
        return 0

    if is_maximizing:

        best_score = -math.inf

        for i in range(9):

            if board[i] == " ":

                board[i] = ai

                score = minimax(board, depth + 1, False)

                board[i] = " "

                best_score = max(score, best_score)

        return best_score

    else:

        best_score = math.inf

        for i in range(9):

            if board[i] == " ":

                board[i] = human

                score = minimax(board, depth + 1, True)

                board[i] = " "

                best_score = min(score, best_score)

        return best_score

# =========================
# AI MOVE
# =========================

def ai_move():

    best_score = -math.inf
    move = -1

    for i in range(9):

        if board[i] == " ":

            board[i] = ai

            score = minimax(board, 0, False)

            board[i] = " "

            if score > best_score:
                best_score = score
                move = i

    if move != -1:

        board[move] = ai

        buttons[move].config(text=ai, fg="#00ffcc")

        if check_winner(board, ai):
            messagebox.showinfo("Game Over", "AI Wins!")
            disable_buttons()

        elif check_draw(board):
            messagebox.showinfo("Game Over", "It's a Draw!")
            disable_buttons()

# =========================
# PLAYER MOVE
# =========================

def player_move(index):

    if board[index] == " " and not game_over:

        board[index] = human

        buttons[index].config(text=human, fg="#ffcc00")

        if check_winner(board, human):
            messagebox.showinfo("Game Over", "You Win!")
            disable_buttons()
            return

        elif check_draw(board):
            messagebox.showinfo("Game Over", "It's a Draw!")
            disable_buttons()
            return

        ai_move()

# =========================
# DISABLE BUTTONS
# =========================

def disable_buttons():

    for button in buttons:
        button.config(state="disabled")

# =========================
# RESET GAME
# =========================

def reset_game():

    global board

    board = [" " for _ in range(9)]

    for button in buttons:
        button.config(text="", state="normal")

# =========================
# TITLE
# =========================

title = tk.Label(
    window,
    text="Tic-Tac-Toe AI",
    font=("Arial", 24, "bold"),
    bg="#1e1e1e",
    fg="white"
)

title.pack(pady=20)

# =========================
# GAME FRAME
# =========================

game_frame = tk.Frame(window, bg="#1e1e1e")
game_frame.pack()

# =========================
# CREATE BUTTONS
# =========================

for i in range(9):

    button = tk.Button(
        game_frame,
        text="",
        font=("Arial", 28, "bold"),
        width=5,
        height=2,
        bg="#2d2d2d",
        fg="white",
        activebackground="#444",
        command=lambda i=i: player_move(i)
    )

    button.grid(row=i//3, column=i%3, padx=5, pady=5)

    buttons.append(button)

# =========================
# RESET BUTTON
# =========================

reset_button = tk.Button(
    window,
    text="Restart Game",
    font=("Arial", 14, "bold"),
    bg="#4CAF50",
    fg="white",
    padx=10,
    pady=5,
    command=reset_game
)

reset_button.pack(pady=20)

# =========================
# RUN APPLICATION
# =========================

window.mainloop()