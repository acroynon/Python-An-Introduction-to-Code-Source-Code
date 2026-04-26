import tkinter as tk;

window = tk.Tk();

label = tk.Label(window, text="Label Value");
label.pack();

button = tk.Button(window, text="Button Value");
button.pack();

label_value = label["text"];
button_value = button["text"];

print(label_value);
print(button_value);

tk.mainloop();