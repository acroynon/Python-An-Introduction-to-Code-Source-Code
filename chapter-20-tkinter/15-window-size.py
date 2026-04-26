import tkinter as tk;

window = tk.Tk();
window.geometry("400x200");

label = tk.Label(window, text="Label");
button = tk.Button(window, text="Button");

label.pack();
button.pack();

tk.mainloop();