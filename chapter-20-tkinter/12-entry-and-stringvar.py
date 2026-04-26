import tkinter as tk;

window = tk.Tk();

str_var = tk.StringVar();

entry = tk.Entry(textvariable=str_var);
entry.pack();

def print_str_var():
    print(str_var.get());

print_btn = tk.Button(text="Print StringVar Value", command=print_str_var);
print_btn.pack();

def change_str_var():
    print("Changing StringVar value to: Set Value");
    str_var.set("Set Value");

change_btn = tk.Button(text="Change StringVar Value", command=change_str_var);
change_btn.pack();

tk.mainloop();