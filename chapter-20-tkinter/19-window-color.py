import tkinter as tk;

window = tk.Tk();

label = tk.Label(window, text="Label");
label.grid(row=0, column=0);

button = tk.Button(window, text="Button");
button.grid(row=0, column=1);

window.configure(bg="blue");

tk.mainloop();