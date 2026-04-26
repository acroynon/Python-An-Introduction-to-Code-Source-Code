import tkinter as tk;

window = tk.Tk();

str_var = tk.StringVar();

label = tk.Label(window, textvariable=str_var);
label.pack();

str_var.set("New Value");
print(str_var.get());

tk.mainloop();