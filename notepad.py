import tkinter as tk
from tkinter import filedialog

def save_file():
    file_path = filedialog.asksaveasfilename(defaultextension=".txt")
    if file_path:
        with open(file_path, "w") as f:
            f.write(text.get("1.0", tk.END))

root = tk.Tk()
root.title("Simple Notepad")

text = tk.Text(root)
text.pack(expand=True, fill="both")

menu = tk.Menu(root)
file_menu = tk.Menu(menu)
file_menu.add_command(label="Save", command=save_file)
menu.add_cascade(label="File", menu=file_menu)
root.config(menu=menu)

root.mainloop()
