import tkinter as tk
import random

scores = {"wins": 0, "losses": 0, "draws": 0}

def play(player_choice):
    options = ["rock", "paper", "scissors"]
    computer_choice = random.choice(options)
    
    # Determine the winner
    if player_choice == computer_choice:
        result = "It's a draw!"
        scores["draws"] += 1
        color = "blue"
    elif (player_choice == "rock" and computer_choice == "scissors") or \
         (player_choice == "paper" and computer_choice == "rock") or \
         (player_choice == "scissors" and computer_choice == "paper"):
        result = "You Win!"
        scores["wins"] += 1
        color = "green"
    else:
        result = "You lose!"
        scores["losses"] += 1
        color = "red"

    # Update Labels
    outcome_label.config(text=f"Computer chose: {computer_choice.capitalize()}\n{result}", fg=color)
    score_label.config(text=f"Wins: {scores['wins']} | Losses: {scores['losses']} | Draws: {scores['draws']}")

root = tk.Tk()
root.title("Rock Paper Scissors")
root.geometry("400x350")

title_label = tk.Label(root, text="Make your choice!", font=("Arial", 16, "bold"))
title_label.pack(pady=10)

button_frame = tk.Frame(root)
button_frame.pack(pady=20)

# Create buttons for each choice
tk.Button(button_frame, text="Rock", width=10, command=lambda: play("rock")).grid(row=0, column=0, padx=5)
tk.Button(button_frame, text="Paper", width=10, command=lambda: play("paper")).grid(row=0, column=1, padx=5)
tk.Button(button_frame, text="Scissors", width=10, command=lambda: play("scissors")).grid(row=0, column=2, padx=5)

# Label to show the result of the current round
outcome_label = tk.Label(root, text="Click a button to start!", font=("Arial", 12))
outcome_label.pack(pady=20)

# Label to show scores
score_label = tk.Label(root, text="Wins: 0 | Losses: 0 | Draws: 0", font=("Arial", 10, "bold"))
score_label.pack(side="bottom", pady=20)

root.mainloop()