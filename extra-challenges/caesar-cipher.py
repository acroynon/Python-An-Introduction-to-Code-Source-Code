import tkinter as tk

def caesar_cipher(text, shift, direction):
    result = ""
    
    # If direction is left, we move backwards (negative shift)
    if direction == "Left":
        shift = -shift
        
    for char in text:
        if char.isalpha():
            # Determine if we use 'A' or 'a' as the starting point (ASCII)
            start = ord('A') if char.isupper() else ord('a')
            
            # 1. Convert char to 0-25 (char - start)
            # 2. Apply shift
            # 3. Use % 26 to handle the "wrap around"
            # 4. Convert back to ASCII
            new_char = chr((ord(char) - start + shift) % 26 + start)
            result += new_char
        else:
            # If it's a space or punctuation, don't change it
            result += char
    return result

def process_text(mode):
    text = entry_text.get()
    try:
        shift = int(entry_shift.get())
    except ValueError:
        # Handling the error in the Text widget instead of Label
        label_output.config(state="normal")
        label_output.delete("1.0", tk.END)
        label_output.insert(tk.END, "Shift must be a number!")
        label_output.config(state="disabled")
        return

    direction = var_direction.get()
    
    # To decode, we just flip the logic (if it was left shift 3, we do right shift 3)
    if mode == "decode":
        shift = -shift
        
    encrypted_text = caesar_cipher(text, shift, direction)
    
    # Update the highlightable Text widget
    label_output.config(state="normal")
    label_output.delete("1.0", tk.END)
    label_output.insert(tk.END, f"Result: {encrypted_text}")
    label_output.config(state="disabled")

root = tk.Tk()
root.title("Caesar Cipher Tool")
root.geometry("450x400")

# Input Text
tk.Label(root, text="Enter Text:", font=("Arial", 10)).pack(pady=5)
entry_text = tk.Entry(root, width=40, font=("Arial", 12))
entry_text.pack()

# Shift Amount
tk.Label(root, text="Shift Amount:", font=("Arial", 10)).pack(pady=5)
entry_shift = tk.Entry(root, width=10, font=("Arial", 12))
entry_shift.pack()

# Direction Radio Buttons
var_direction = tk.StringVar(value="Left")
tk.Label(root, text="Shift Direction:", font=("Arial", 10)).pack(pady=5)
tk.Radiobutton(root, text="Left", variable=var_direction, value="Left").pack()
tk.Radiobutton(root, text="Right", variable=var_direction, value="Right").pack()

btn_frame = tk.Frame(root)
btn_frame.pack(pady=20)

tk.Button(btn_frame, text="Encrypt", width=12, bg="#4CAF50", fg="white", 
          command=lambda: process_text("encode")).grid(row=0, column=0, padx=10)

tk.Button(btn_frame, text="Decrypt", width=12, bg="#2196F3", fg="white", 
          command=lambda: process_text("decode")).grid(row=0, column=1, padx=10)

# Output - Changed to a Text widget for highlight/copy capability
label_output = tk.Text(root, font=("Arial", 12, "bold"), height=2, width=40, bg="#f0f0f0")
label_output.insert(tk.END, "Result will appear here")
label_output.config(state="disabled")
label_output.pack(pady=20)

root.mainloop()