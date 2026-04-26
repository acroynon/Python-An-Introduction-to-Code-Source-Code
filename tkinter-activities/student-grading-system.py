import tkinter as tk

def calculate_grade():
    try:
        score = int(entry_score.get())
        if score < 60: letter = "F"
        elif score < 70: letter = "D"
        elif score < 80: letter = "C"
        elif score < 90: letter = "B"
        else: letter = "A"
        label_result.config(text=f"Grade: {letter}", fg="black")
    except ValueError:
        label_result.config(text="Enter a valid number", fg="red")

root = tk.Tk()
root.title("Grader")
root.geometry("250x150")

tk.Label(root, text="Enter Score (0-100):").pack(pady=5)
entry_score = tk.Entry(root)
entry_score.pack()

tk.Button(root, text="Calculate", command=calculate_grade).pack(pady=10)
label_result = tk.Label(root, text="", font=("Arial", 12, "bold"))
label_result.pack()

root.mainloop()