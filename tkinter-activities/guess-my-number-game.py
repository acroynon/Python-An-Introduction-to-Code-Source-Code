import tkinter as tk
import random

answer = random.randint(0, 100)

def check_guess():
    try:
        guess = int(entry_guess.get())
        if guess == answer:
            label_hint.config(text="Correct! You guessed it!", fg="green")
        elif guess < answer:
            label_hint.config(text="Too low! Try again.", fg="blue")
        else:
            label_hint.config(text="Too high! Try again.", fg="red")
    except ValueError:
        label_hint.config(text="Please enter a number", fg="orange")

root = tk.Tk()
root.title("Guess My Number")
root.geometry("300x200")

tk.Label(root, text="Guess the number (0-100):").pack(pady=10)
entry_guess = tk.Entry(root)
entry_guess.pack()

tk.Button(root, text="Guess", command=check_guess).pack(pady=10)
label_hint = tk.Label(root, text="")
label_hint.pack()

root.mainloop()