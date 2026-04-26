import tkinter as tk
from tkinter import messagebox

users = [("john", "pass123"), ("bob", "password1")]

def attempt_login():
    username = entry_user.get()
    password = entry_pass.get()
    if (username, password) in users:
        messagebox.showinfo("Login", "Successful Login")
    else:
        messagebox.showerror("Login", "Failed Login")

root = tk.Tk()
root.title("Login")
root.geometry("250x200")

tk.Label(root, text="Username:").pack()
entry_user = tk.Entry(root)
entry_user.pack(pady=5)

tk.Label(root, text="Password:").pack()
entry_pass = tk.Entry(root, show="*")
entry_pass.pack(pady=5)

tk.Button(root, text="Login", command=attempt_login).pack(pady=10)

root.mainloop()