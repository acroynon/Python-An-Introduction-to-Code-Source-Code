import tkinter as tk;

window = tk.Tk();
window.geometry("100x100");

label = tk.Label(window, text="Label Value");
label.place(x=50, y=75);

tk.mainloop();