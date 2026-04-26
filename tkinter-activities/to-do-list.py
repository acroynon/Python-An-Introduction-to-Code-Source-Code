import tkinter as tk

def add_item():
    item = entry_item.get()
    if item:
        todo_list.insert(tk.END, item)
        entry_item.delete(0, tk.END)

def remove_item():
    try:
        index = todo_list.curselection()[0]
        todo_list.delete(index)
    except IndexError:
        pass # No item selected

root = tk.Tk()
root.title("To-Do List")

entry_item = tk.Entry(root, width=30)
entry_item.pack(pady=5)

tk.Button(root, text="Add Item", command=add_item).pack()
todo_list = tk.Listbox(root, width=40)
todo_list.pack(pady=10)

tk.Button(root, text="Remove Selected", command=remove_item).pack()

# Default items
for task in ["Do laundry", "Cut Grass"]:
    todo_list.insert(tk.END, task)

root.mainloop()