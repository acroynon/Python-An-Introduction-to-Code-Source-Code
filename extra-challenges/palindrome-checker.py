import tkinter as tk
import re

def check_palindrome():
    user_input = entry.get()
    clean_text = re.sub(r"\s+", "", user_input).lower();
    
    # Reverse the string using slicing [start:stop:step]
    # A step of -1 reads the string backwards
    reversed_text = clean_text[::-1]
    
    # Compare and update the label
    if clean_text == "":
        result_label.config(text="Please enter something!", fg="orange")
    elif clean_text == reversed_text:
        result_label.config(text=f"'{user_input}' is a palindrome", fg="green")
    else:
        result_label.config(text=f"'{user_input}' is not a palindrome.", fg="red")

root = tk.Tk()
root.title("Palindrome Checker")
root.geometry("400x250")

instructions = tk.Label(root, text="Enter a word or phrase:", font=("Arial", 12))
instructions.pack(pady=10)

entry = tk.Entry(root, font=("Arial", 14), width=30)
entry.pack(pady=5)

check_button = tk.Button(root, text="Check Palindrome", command=check_palindrome, 
                         font=("Arial", 10, "bold"), bg="#4CAF50", fg="white")
check_button.pack(pady=20)

result_label = tk.Label(root, text="", font=("Arial", 12, "italic"))
result_label.pack(pady=10)

root.mainloop()