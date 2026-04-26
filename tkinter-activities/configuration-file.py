import tkinter as tk
from tkinter import messagebox

class ConfigRow:
    def __init__(self, parent, key="", value=""):
        self.frame = tk.Frame(parent)
        self.frame.pack(fill="x", pady=2)
        
        tk.Label(self.frame, text="Key:").pack(side="left")
        self.entry_key = tk.Entry(self.frame, width=15)
        self.entry_key.insert(0, key)
        self.entry_key.pack(side="left", padx=5)
        
        tk.Label(self.frame, text="Value:").pack(side="left")
        self.entry_value = tk.Entry(self.frame, width=20)
        self.entry_value.insert(0, value)
        self.entry_value.pack(side="left", padx=5)
        
        self.remove_btn = tk.Button(self.frame, text="X", fg="white", bg="#ff4444", 
                                    command=self.destroy_row)
        self.remove_btn.pack(side="right")

    def destroy_row(self):
        self.frame.destroy()
        app.rows.remove(self)

class ConfigManager:
    def __init__(self, root):
        self.root = root
        self.root.title("Dynamic Config Manager")
        self.root.geometry("450x400")
        self.rows = []

        # Top Controls
        self.controls = tk.Frame(root)
        self.controls.pack(fill="x", padx=10, pady=10)
        
        tk.Button(self.controls, text="+ Add Row", command=self.add_empty_row).pack(side="left", padx=5)
        tk.Button(self.controls, text="Save Config", bg="#4CAF50", fg="white", command=self.save_to_file).pack(side="left", padx=5)
        tk.Button(self.controls, text="Load Config", bg="#2196F3", fg="white", command=self.load_from_file).pack(side="left", padx=5)

        # Scrollable Area Setup
        self.canvas_frame = tk.Frame(root)
        self.canvas_frame.pack(fill="both", expand=True, padx=10, pady=5)

        self.canvas = tk.Canvas(self.canvas_frame)
        self.scrollbar = tk.Scrollbar(self.canvas_frame, orient="vertical", command=self.canvas.yview)
        self.scrollable_content = tk.Frame(self.canvas)

        self.scrollable_content.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )

        self.canvas.create_window((0, 0), window=self.scrollable_content, anchor="nw")
        self.canvas.configure(yscrollcommand=self.scrollbar.set)

        self.canvas.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")

        # Load initial example row
        self.add_row("first_name", "John")

    def add_row(self, k="", v=""):
        new_row = ConfigRow(self.scrollable_content, k, v)
        self.rows.append(new_row)

    def add_empty_row(self):
        self.add_row("", "")

    def save_to_file(self):
        try:
            with open("config.txt", "w") as f:
                for row in self.rows:
                    key = row.entry_key.get().strip()
                    val = row.entry_value.get().strip()
                    if key: # Don't save empty keys
                        f.write(f"{key}={val}\n")
            messagebox.showinfo("Success", "Configuration saved to config.txt")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save: {e}")

    def load_from_file(self):
        try:
            with open("config.txt", "r") as f:
                # Clear current rows
                for row in self.rows[:]:
                    row.destroy_row()
                
                for line in f:
                    if "=" in line:
                        key, val = line.strip().split("=", 1)
                        self.add_row(key, val)
        except FileNotFoundError:
            messagebox.showwarning("Warning", "No config.txt found to load.")

if __name__ == "__main__":
    root = tk.Tk()
    app = ConfigManager(root)
    root.mainloop()