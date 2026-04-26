import tkinter as tk;

window = tk.Tk();

label = tk.Label(window, text="Label", bg="blue", fg="white");
label.grid(row=0, column=0);

button = tk.Button(window, text="Button", bg="green", fg="black");
button.grid(row=0, column=1);

tk.mainloop();