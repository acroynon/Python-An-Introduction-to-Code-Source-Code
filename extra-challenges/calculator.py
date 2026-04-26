import tkinter as tk

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Calculator")
        
        self.stored_value = 0    
        self.operator = None     
        self.new_number = True   

        # Grid configuration for responsiveness
        for i in range(4):
            self.root.columnconfigure(i, weight=1)
        for i in range(1, 7):
            self.root.rowconfigure(i, weight=1)

        # --- Display ---
        self.display = tk.Entry(root, font=("Arial", 32), borderwidth=5, relief="flat", justify="right")
        self.display.grid(row=0, column=0, columnspan=3, padx=10, pady=30, sticky="nsew")
        self.display.insert(0, "0")

        # --- Dedicated Clear Button ---
        # Placed at the top right for easy access
        tk.Button(root, text="C", font=("Arial", 18, "bold"), bg="#ff4444", fg="white",
                  command=self.clear).grid(row=0, column=3, padx=5, pady=30, sticky="nsew")

        # --- Button Layout ---
        buttons = [
            '7', '8', '9', '/',
            '4', '5', '6', '*',
            '1', '2', '3', '-',
            '0', '.', '=', '+'
        ]

        row = 1
        col = 0
        for button in buttons:
            # Use a default argument in lambda to capture the current button value
            action = lambda x=button: self.on_click(x)
            
            # Special styling for operators vs numbers
            bg_color = "#f0f0f0"
            if button in ['/', '*', '-', '+', '=']:
                bg_color = "#e0e0e0"
            if button == '=':
                bg_color = "#4CAF50" # Green for equals

            tk.Button(root, text=button, font=("Arial", 18, "bold"), bg=bg_color,
                      command=action).grid(row=row, column=col, padx=5, pady=5, sticky="nsew")
            
            col += 1
            if col > 3:
                col = 0
                row += 1

    def on_click(self, char):
        if char.isdigit() or char == '.':
            self.handle_number(char)
        elif char in ['+', '-', '*', '/']:
            self.handle_operator(char)
        elif char == '=':
            self.calculate()

    def handle_number(self, num):
        current = self.display.get()
        if self.new_number:
            self.display.delete(0, tk.END)
            if num == '.':
                self.display.insert(tk.END, "0.")
            else:
                self.display.insert(tk.END, num)
            self.new_number = False
        else:
            if num == '.' and '.' in current:
                return
            self.display.insert(tk.END, num)

    def handle_operator(self, op):
        # Calculate running total if an operator is already pending
        if self.operator is not None:
            self.calculate()
        
        try:
            self.stored_value = float(self.display.get())
            self.operator = op
            self.new_number = True
        except ValueError:
            self.clear()

    def calculate(self):
        if self.operator is None:
            return

        try:
            second_value = float(self.display.get())
            if self.operator == '+':
                result = self.stored_value + second_value
            elif self.operator == '-':
                result = self.stored_value - second_value
            elif self.operator == '*':
                result = self.stored_value * second_value
            elif self.operator == '/':
                result = "Error" if second_value == 0 else self.stored_value / second_value
            
            # Clean up integer results (e.g., 4.0 -> 4)
            if isinstance(result, float) and result.is_integer():
                result = int(result)

            self.display.delete(0, tk.END)
            self.display.insert(0, str(result))
            self.operator = None
            self.new_number = True
            
        except ValueError:
            self.clear()

    def clear(self):
        self.display.delete(0, tk.END)
        self.display.insert(0, "0")
        self.stored_value = 0
        self.operator = None
        self.new_number = True

root = tk.Tk()
calc = Calculator(root)
root.mainloop()