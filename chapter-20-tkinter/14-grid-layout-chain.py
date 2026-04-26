import tkinter as tk;

window = tk.Tk();

label_a = tk.Label(window, text="Label A").grid(row=0, column=0);
label_b = tk.Label(window, text="Label B").grid(row=0, column=1);
label_c = tk.Label(window, text="Label C").grid(row=1, column=0);

tk.mainloop();