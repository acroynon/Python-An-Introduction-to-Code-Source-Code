import tkinter as tk;

window = tk.Tk();

label = tk.Label(window, text="Label Value");
label.pack();

button = tk.Button(window, text="Button Value");
button.pack();

label["text"] = "New Label Value";
button["text"] = "New Button Value";

tk.mainloop();