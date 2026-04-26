import tkinter as tk;

def onClick():
    print("Button clicked");

window = tk.Tk();

button = tk.Button(window, text="Hello World", command=onClick);

button.pack();

tk.mainloop();