import tkinter as tk;

def onClick():
    inp = entry.get();
    print(inp);

window = tk.Tk();

entry = tk.Entry(window);
entry.pack();

button = tk.Button(window, text="Click Me", command=onClick);
button.pack();

tk.mainloop();